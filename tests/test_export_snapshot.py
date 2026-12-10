"""Check snapshot validation without changing a live CVAT task."""

from contextlib import redirect_stderr, redirect_stdout
import csv
from io import StringIO
import math
import os
from pathlib import Path
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch
import uuid

from scripts import export_snapshot


def cuboid(shape_id, frame=0, **changes):
    points = [1., 2., 3., 0., 0., -0.5, 4., 2., 1.5] + [0.] * 7
    for name, value in changes.items():
        points['x y z rx ry yaw l w h'.split().index(name)] = value
    return NS(id=shape_id, frame=frame, points=points,
              type=NS(value='cuboid'), label_id=1, occluded=False)


class ExportSnapshotTest(unittest.TestCase):
    def setUp(self):
        self.folder = Path(__file__).resolve().parents[1] / 'local' / 'tmp' / str(uuid.uuid4())
        self.folder.mkdir(parents=True)
        self.out = self.folder / 'snapshot.csv'
        self.addCleanup(self.folder.rmdir)
        self.addCleanup(lambda: self.out.unlink(missing_ok=True))

    def run_export(self, shapes):
        task = NS(get_annotations=lambda: NS(tracks=[], tags=[], shapes=shapes),
                  get_meta=lambda: NS(frames=[NS(name='s04f00.pcd'), NS(name='s04f03.pcd')]),
                  get_labels=lambda: [NS(id=1, name='Car')])
        args = ['export_snapshot.py', '--host', 'http://localhost:8080', '--user', 'test',
                '--task', '47', '--out', str(self.out)]
        output = StringIO()
        with (patch.object(export_snapshot, 'make_client') as factory,
              patch('sys.argv', args), patch.dict(os.environ, CVAT_PASSWORD='test-only'),
              redirect_stderr(output), redirect_stdout(output)):
            factory.return_value.__enter__.return_value.tasks.retrieve.return_value = task
            try:
                export_snapshot.main()
                status = 0
            except SystemExit as exc:
                status = exc.code
        return status, output.getvalue()

    def test_reports_all_invalid_shapes_and_writes_no_partial_snapshot(self):
        shapes = [cuboid(10), cuboid(11, ry=0.06), cuboid(12, frame=1, h=0),
                  cuboid(13, x=math.nan)]
        status, output = self.run_export(shapes)
        self.assertEqual(status, 2)
        self.assertIn('shape_id=11', output)
        self.assertIn('s04f03 (CVAT frame=1), shape_id=12', output)
        self.assertIn('shape_id=13', output)
        self.assertNotIn('shape_id=10', output)
        self.assertIn('ry=0.06 rad', output)
        self.assertFalse(self.out.exists())
        self.assertEqual(shapes[1].points[4], 0.06)

    def test_valid_snapshot_preserves_geometry_and_normalizes_yaw(self):
        status, _ = self.run_export([cuboid(10)])
        self.assertEqual(status, 0)
        with self.out.open(encoding='utf-8', newline='') as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['id'], '10')
        self.assertEqual(float(rows[0]['l']), 4.)
        self.assertAlmostEqual(float(rows[0]['yaw']), math.tau - 0.5)

    def test_existing_snapshot_is_preserved(self):
        self.out.write_text('original snapshot', encoding='utf-8')
        status, _ = self.run_export([cuboid(10)])
        self.assertEqual(status, 2)
        self.assertEqual(self.out.read_text(encoding='utf-8'), 'original snapshot')
