"""Geometric edge cases for the three added review rules; all scenes synthetic."""
import importlib.util
import math
from pathlib import Path
import unittest

import numpy as np

spec = importlib.util.spec_from_file_location('submission_checks',Path(__file__).resolve().parents[1]/'ket-qua/checks.py')
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


def box(ident,x=10.,y=0.,z=-.8,yaw=0.,l=4.4,w=1.8,h=1.6,occ=False):
    return dict(id=str(ident),frame='s04f00',cls='Car',x=x,y=y,z=z,yaw=yaw,l=l,w=w,h=h,occluded=occ)


class AddedRulesTest(unittest.TestCase):
    def test_oriented_duplicate_rejects_neighbor_and_vertical_separation(self):
        a=box(1,yaw=.7);b=box(2,x=10.02,yaw=.7)
        self.assertAlmostEqual(checks.bev_iou(a,a),1.)
        self.assertGreater(checks.bev_iou(a,b),.9)
        ctx=checks.Context(np.zeros((0,4)),[a,b])
        self.assertEqual(checks.rule_duplicate(a,ctx),['E6'])
        for separated in [box(3,x=16.,yaw=.7),box(4,z=4.,yaw=.7)]:
            self.assertEqual(checks.rule_duplicate(a,checks.Context(np.zeros((0,4)),[a,separated])),[])

    def test_occlusion_requires_blocked_rays_and_preserves_occluded_true(self):
        near=box(1,x=8.);far=box(2,x=20.)
        ctx=checks.Context(np.zeros((0,4)),[near,far])
        self.assertEqual(checks.rule_occlusion(far,ctx),['E8'])
        self.assertEqual(checks.rule_occlusion(near,ctx),[])
        offset=box(3,x=8.,y=5.)
        self.assertEqual(checks.rule_occlusion(far,checks.Context(np.zeros((0,4)),[offset,far])),[])
        self.assertEqual(checks.rule_occlusion(dict(far,occluded=True),ctx),[])

    def test_yaw_axis_flags_rotation_but_not_front_back_reversal(self):
        rng=np.random.default_rng(24)
        xy=np.c_[rng.uniform(-2.,2.,4000),rng.uniform(-.38,.38,4000)]
        angle=math.radians(35)
        xy=xy@np.array([[math.cos(angle),math.sin(angle)],[-math.sin(angle),math.cos(angle)]])
        pts=np.c_[xy[:,0]+10,xy[:,1],np.full(len(xy),-.8),np.zeros(len(xy))]
        b=box(1,l=4.4,w=2.5)
        self.assertEqual(checks.rule_yaw(b,checks.Context(pts,[b])),['E1'])
        aligned=dict(b,yaw=angle)
        reversed_box=dict(b,yaw=angle+math.pi)
        for correct_axis in [aligned,reversed_box]:
            self.assertEqual(checks.rule_yaw(correct_axis,checks.Context(pts,[correct_axis])),[])


if __name__=='__main__':
    unittest.main()
