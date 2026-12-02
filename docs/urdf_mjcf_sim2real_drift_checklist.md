# Unitree URDF vs. MuJoCo MJCF Sim-to-Real Drift Acceptance Checklist (G1, H2 & R1)

> **Fail-Closed Policy**: Every physical hardware verification item below starts as `PENDING`. Run `scripts/audit_urdf_mjcf_drift.py` before sim-to-real policy export or physical replay on complete Unitree humanoids.

## 1. Upstream Sim-to-Real Drift Issues Audited

| Upstream Reference | Affected Hardware | Drift Risk If Unchecked | Automated Pre-Flight Gate |
| --- | --- | --- | --- |
| [`unitree_mujoco#136`](https://github.com/unitreerobotics/unitree_mujoco/issues/136) | Unitree H2 / H2-X | Wrist pitch joint limits in MJCF drifting from URDF | Checks matched URDF vs. MJCF `range` (`<= 0.02 rad`) and `axis` orientation |
| [`xr_teleoperate#341`](https://github.com/unitreerobotics/xr_teleoperate/issues/341) | Unitree G1 EDU | `mid360_joint` LiDAR mount extrinsics out of sync between URDF and simulator | Checks URDF `<origin xyz>` vs. MJCF `<body/site pos>` (`<= 5 mm`) |
| [`unitree_mujoco#134`](https://github.com/unitreerobotics/unitree_mujoco/issues/134) | Unitree G1 / H2 / R1 | Link/body inertial mass mismatch altering sim-to-real CoM dynamics | Checks per-body and total mass delta (`<= 2.0%`) |
| [`unitree_rl_mjlab#32`](https://github.com/unitreerobotics/unitree_rl_mjlab/issues/32) / [`#68`](https://github.com/unitreerobotics/unitree_rl_mjlab/issues/68) | Unitree G1 EDU / H2 | `deploy.yaml` waist `action_scale` drift (`0.55` vs. `0.35`) or ankle `default_joint_pos` outside URDF limits | Audits `action_scale` against `--max-waist-scale` and `default_joint_pos` against URDF `[lower, upper]` |

## 2. Complete-Robot Bench Sign-Off Matrix (`PENDING`)

| Complete Unitree Robot Platform | Required Pre-Flight Verification | Bench Status |
| --- | --- | --- |
| **Unitree G1 / G1 EDU (23 / 29-DOF)** | URDF + MJCF + `deploy.yaml` pass `audit_urdf_mjcf_drift.py` (`exit 0`), `unitree_mujoco` DDS dry-run, overhead gantry + E-stop | `PENDING` |
| **Unitree H2 / H2-X (Full-Size Humanoid)** | Wrist/ankle limits & body masses verified against official URDF, `unitree_rl_mjlab` cross-check, heavy-load gantry (research & static display scope only) | `PENDING` |
| **Unitree R1 (Humanoid)** | Exact body DOF, ankle limits, and `unitree_sdk2` transport verified prior to energizing motors | `PENDING` |

## 3. GUMA Software Ecosystems & Engineering Support

- **Explore GUMA Motion Studio (7-Mode Performance Console, MuJoCo + SONIC v1.1 Simulation-Screened Pool)**: <https://www.lllrobots.com/en/motion-studio.html?utm_source=github&utm_medium=repo&utm_campaign=unitree-urdf-mjcf-drift-auditor>
- **Launch GUMA Robots Studio Zero-Login 3D Virtual Sandbox**: <https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=repo&utm_campaign=unitree-urdf-mjcf-drift-auditor>
- **Get an itemized Unitree G1 / H2 / R1 quote + 1-on-1 Sim-to-Real Onboarding**: <https://www.lllrobots.com/en/contact.html?source=g1-edu&utm_source=github&utm_medium=repo&utm_campaign=unitree-urdf-mjcf-drift-auditor#rfq-form>
- **WhatsApp Business**: [+86 199 0379 9558](https://wa.me/8619903799558)
