"""Check PCD conversion, camera packaging, and preservation of existing CVAT tasks."""

from pathlib import Path
from types import SimpleNamespace
import shutil
import unittest
from unittest.mock import Mock
import uuid
import zipfile

import numpy as np

from scripts import upload_cvat as upload


class UploadTest(unittest.TestCase):
    def setUp(self):
        # Python 3.13 tempfile creates mode-0700 directories that the Windows
        # sandbox cannot reopen. Use an ordinary, isolated workspace directory.
        base = Path(__file__).resolve().parents[1] / "local" / "upload-tests"
        self.root = base / uuid.uuid4().hex
        self.root.mkdir(parents=True)
        self.addCleanup(self.cleanup, base.resolve())
        self.names = [f"s04f{i:02}" for i in range(6)]

    def cleanup(self, base):
        target = self.root.resolve()
        if target.parent != base:
            raise ValueError("Test cleanup escaped its workspace directory")
        shutil.rmtree(target)

    def task(self):
        task = Mock(id=42, dimension="3d")
        task.name = "DAY24-SEQ04-L1-NA"
        task.get_meta.return_value = SimpleNamespace(frames=[
            SimpleNamespace(name=f"pointcloud/{n}.pcd", related_files=7) for n in self.names])
        task.get_labels.return_value = [SimpleNamespace(name=n, type="cuboid") for n in upload.LABELS]
        task.get_jobs.return_value = [SimpleNamespace(id=99)]
        return task

    def test_pcd_preserves_xyz_and_has_integer_rgb(self):
        values = np.array([[1.25, -2, 3.5, -1], [8, 9.5, -6, 100]], dtype="<f4")
        path = self.root / "points.bin"
        values.tofile(path)
        header, body = upload.bin_to_pcd(path).split(b"DATA binary\n", 1)
        self.assertIn(b"TYPE F F F U", header)
        self.assertIn(b"POINTS 2", header)
        converted = np.frombuffer(body, dtype=[("xyz", "<f4", (3,)), ("rgb", "<u4")])
        np.testing.assert_array_equal(converted["xyz"], values[:, :3])
        self.assertEqual(converted["rgb"].tolist(), [0x282828, 0xFFFFFF])

    def test_nonfinite_point_cloud_is_rejected(self):
        path = self.root / "bad.bin"
        np.array([[np.nan, 0, 0, 0]], dtype="<f4").tofile(path)
        with self.assertRaisesRegex(ValueError, "NaN/Inf"):
            upload.bin_to_pcd(path)

    def test_missing_synchronized_camera_is_rejected(self):
        folder = self.root / "sequence_04" / "lidar"
        folder.mkdir(parents=True)
        np.zeros((1, 4), dtype="<f4").tofile(folder / "100.bin")
        with self.assertRaisesRegex(ValueError, "camera"):
            upload.frame_sources(self.root, ["s04f00"])

    def test_bundle_links_each_camera_to_its_pcd(self):
        lidar = self.root / "100.bin"
        np.zeros((2, 4), dtype="<f4").tofile(lidar)
        camera = self.root / "100.jpg"
        camera.write_bytes(b"camera-test-data")
        bundle = self.root / "bundle.zip"
        upload.build_bundle([{"frame": "s04f00", "lidar": lidar,
                              "cameras": {c: camera for c in upload.CAMERAS}}], bundle)
        with zipfile.ZipFile(bundle) as z:
            self.assertEqual(set(z.namelist()), {"pointcloud/s04f00.pcd"} | {
                f"related_images/s04f00_pcd/{c}.jpg" for c in upload.CAMERAS})
            self.assertIsNone(z.testzip())

    def test_existing_task_is_reused_without_mutating_annotations(self):
        task = self.task()
        client = Mock()
        client.tasks.list.return_value = [task]
        result, jobs = upload.upload_task(client, task.name, self.names, self.root / "bundle.zip")
        self.assertIs(result, task)
        self.assertEqual(jobs[0].id, 99)
        client.tasks.create.assert_not_called()
        task.upload_data.assert_not_called()
        task.update_annotations.assert_not_called()
        task.remove.assert_not_called()

    def test_existing_frame_mismatch_stops_without_creating_or_removing(self):
        task = self.task()
        client = Mock()
        client.tasks.list.return_value = [task]
        with self.assertRaisesRegex(ValueError, "không khớp"):
            upload.upload_task(client, task.name, ["s04f59"], self.root / "bundle.zip")
        client.tasks.create.assert_not_called()
        task.upload_data.assert_not_called()
        task.remove.assert_not_called()

    def test_new_task_uses_one_job_and_five_cuboid_labels(self):
        task = self.task()
        client = Mock()
        client.tasks.list.return_value = []
        client.tasks.create.return_value = task
        upload.upload_task(client, task.name, self.names, self.root / "bundle.zip")
        spec = client.tasks.create.call_args.kwargs["spec"]
        self.assertEqual(spec["segment_size"], 6)
        self.assertEqual({l["name"] for l in spec["labels"]}, set(upload.LABELS))
        self.assertTrue(all(l["type"] == "cuboid" for l in spec["labels"]))
        self.assertTrue(task.upload_data.call_args.kwargs["wait_for_completion"])
        task.update_annotations.assert_not_called()


if __name__ == "__main__":
    unittest.main()
