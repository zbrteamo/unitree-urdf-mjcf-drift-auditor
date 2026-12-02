#!/usr/bin/env python3
"""Zero-dependency unit test suite (10 tests) for audit_urdf_mjcf_drift.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from audit_urdf_mjcf_drift import audit_drift, main as drift_main

BASE_URDF = """<robot name="unitree_synthetic_min">
  <link name="pelvis"><inertial><mass value="6.0"/></inertial></link>
  <link name="torso"><inertial><mass value="8.0"/></inertial></link>
  <joint name="waist_yaw_joint" type="revolute">
    <axis xyz="0 0 1"/><limit lower="-1.57" upper="1.57"/>
  </joint>
  <joint name="left_wrist_pitch_joint" type="revolute">
    <axis xyz="0 1 0"/><limit lower="-1.20" upper="1.20"/>
  </joint>
  <joint name="left_ankle_pitch_joint" type="revolute">
    <axis xyz="0 1 0"/><limit lower="-0.87" upper="0.52"/>
  </joint>
  <joint name="mid360_joint" type="fixed">
    <origin xyz="0.0002835 0.00003 0.40618" rpy="0 0 0"/>
  </joint>
</robot>
"""

BASE_MJCF = """<mujoco model="unitree_synthetic_min">
  <worldbody>
    <body name="pelvis" pos="0 0 0.8">
      <inertial mass="6.0"/>
      <body name="torso" pos="0 0 0.1">
        <inertial mass="8.0"/>
        <joint name="waist_yaw_joint" axis="0 0 1" range="-1.57 1.57"/>
        <joint name="left_wrist_pitch_joint" axis="0 1 0" range="-1.20 1.20"/>
        <joint name="left_ankle_pitch_joint" axis="0 1 0" range="-0.87 0.52"/>
        <site name="mid360_joint" pos="0.0002835 0.00003 0.40618"/>
      </body>
    </body>
  </worldbody>
</mujoco>
"""

BASE_DEPLOY = """joint_names: [waist_yaw_joint, left_wrist_pitch_joint, left_ankle_pitch_joint]
action_scale: [0.35, 0.25, 0.25]
default_joint_pos: [0.0, 0.0, -0.20]
"""


class TestAuditUrdfMjcfDrift(unittest.TestCase):
    def _write(self, td: str, urdf: str = BASE_URDF, mjcf: str = BASE_MJCF, dep: str = BASE_DEPLOY):
        p = Path(td)
        u, m, d = p / "robot.urdf", p / "robot.xml", p / "deploy.yaml"
        u.write_text(urdf, encoding="utf-8")
        m.write_text(mjcf, encoding="utf-8")
        d.write_text(dep, encoding="utf-8")
        return u, m, d

    def test_aligned_urdf_mjcf_and_deploy_yaml_passes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            u, m, d = self._write(td)
            res = audit_drift(u, m, d)
            self.assertTrue(res["passed"], res)
            self.assertEqual(res["matched_joints_count"], 3)
            self.assertEqual(drift_main(["--urdf", str(u), "--mjcf", str(m), "--deploy-yaml", str(d)]), 0)

    def test_h2_wrist_pitch_limit_drift_rejected_issue136(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad_mjcf = BASE_MJCF.replace('name="left_wrist_pitch_joint" axis="0 1 0" range="-1.20 1.20"', 'name="left_wrist_pitch_joint" axis="0 1 0" range="-0.80 0.80"')
            u, m, d = self._write(td, mjcf=bad_mjcf)
            res = audit_drift(u, m, d)
            self.assertFalse(res["passed"])
            self.assertTrue(any("unitree_mujoco#136" in e for e in res["errors"]))

    def test_joint_axis_sign_flip_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad_mjcf = BASE_MJCF.replace('name="left_wrist_pitch_joint" axis="0 1 0"', 'name="left_wrist_pitch_joint" axis="0 -1 0"')
            u, m, d = self._write(td, mjcf=bad_mjcf)
            res = audit_drift(u, m, d)
            self.assertFalse(res["passed"])
            self.assertTrue(any("axis mismatch" in e for e in res["errors"]))

    def test_g1_mid360_joint_origin_drift_rejected_issue341(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad_mjcf = BASE_MJCF.replace('pos="0.0002835 0.00003 0.40618"', 'pos="0.05 0.00 0.45"')
            u, m, d = self._write(td, mjcf=bad_mjcf)
            res = audit_drift(u, m, d)
            self.assertFalse(res["passed"])
            self.assertTrue(any("mid360_joint" in e and "xr_teleoperate#341" in e for e in res["errors"]))

    def test_body_mass_drift_rejected_issue134(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad_mjcf = BASE_MJCF.replace('mass="8.0"', 'mass="9.2"')
            u, m, d = self._write(td, mjcf=bad_mjcf)
            res = audit_drift(u, m, d)
            self.assertFalse(res["passed"])
            self.assertTrue(any("unitree_mujoco#134" in e for e in res["errors"]))

    def test_deploy_yaml_waist_action_scale_055_rejected_mjlab32(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad_dep = BASE_DEPLOY.replace("[0.35, 0.25, 0.25]", "[0.55, 0.25, 0.25]")
            u, m, d = self._write(td, dep=bad_dep)
            res = audit_drift(u, m, d, max_waist_action_scale=0.35)
            self.assertFalse(res["passed"])
            self.assertTrue(any("unitree_rl_mjlab#32/#68" in e for e in res["errors"]))

    def test_deploy_yaml_scalar_waist_scale_055_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad_dep = BASE_DEPLOY + "waist_action_scale: 0.55\n"
            u, m, d = self._write(td, dep=bad_dep)
            res = audit_drift(u, m, d, max_waist_action_scale=0.35)
            self.assertFalse(res["passed"])
            self.assertTrue(any("waist_action_scale=0.55" in e for e in res["errors"]))

    def test_ankle_default_joint_pos_outside_urdf_limits_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad_dep = BASE_DEPLOY.replace("[0.0, 0.0, -0.20]", "[0.0, 0.0, -1.10]")
            u, m, d = self._write(td, dep=bad_dep)
            res = audit_drift(u, m, d)
            self.assertFalse(res["passed"])
            self.assertTrue(any("outside URDF limits" in e for e in res["errors"]))

    def test_unrelated_zero_overlap_models_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            unrelated = '<mujoco><worldbody><body name="foo"><joint name="bar" range="-1 1"/></body></worldbody></mujoco>'
            u, m, d = self._write(td, mjcf=unrelated)
            res = audit_drift(u, m, d)
            self.assertFalse(res["passed"])
            self.assertTrue(any("Zero matching joint names" in e for e in res["errors"]))

    def test_cli_returns_nonzero_on_drift_and_missing_file(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad_dep = BASE_DEPLOY.replace("[0.35, 0.25, 0.25]", "[0.55, 0.25, 0.25]")
            u, m, d = self._write(td, dep=bad_dep)
            self.assertEqual(drift_main(["--urdf", str(u), "--mjcf", str(m), "--deploy-yaml", str(d)]), 1)
            self.assertEqual(drift_main(["--urdf", str(Path(td) / "missing.urdf"), "--mjcf", str(m)]), 1)


if __name__ == "__main__":
    unittest.main()
