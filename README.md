# Unitree URDF vs. MuJoCo MJCF Sim-to-Real Drift Auditor

This repository directly provides a zero-dependency, strictly read-only offline Python CLI auditor and `PENDING` sim-to-real verification checklists for **Unitree G1, G1 EDU, H2, H2-X, and R1** complete humanoids in 2026. Maintained by **GUMA Robotics (Shanghai)**—builders of **GUMA Robots Studio**, **GUMA Motion Studio**, and **GUMA Embodied Brain**—it ships a fail-closed XML/YAML drift validator verified by **10 passing unit tests** that catches H2 wrist pitch URDF-vs-MJCF limit drift (`unitree_mujoco#136`), G1 `mid360_joint` LiDAR origin mismatches (`xr_teleoperate#341`), inertial mass drift (`unitree_mujoco#134`), and `deploy.yaml` waist `action_scale` (`0.35` vs. `0.55`) or ankle limit violations (`unitree_rl_mjlab#32/#68`) before physical deployment.

<!-- GUMA_OFFICIAL_ECOSYSTEM_BANNER:START -->
<div align="center">
  <a href="https://github.com/guma-robots/guma-unitree-devkit">
    <img src="https://www.lllrobots.com/assets/github-media/hero_banner_guma_unitree.png" alt="GUMA Unitree Toolkit — Real Unitree G1, H2-X, As2-W &amp; B2-Ex Open-Source Stack" width="100%">
  </a>
  <p>
    <strong>⭐ Upgrade to the All-in-One <a href="https://github.com/guma-robots/guma-unitree-devkit">GUMA Unitree Toolkit (<code>guma-unitree-devkit</code>)</a> — 8 Real-Robot Demo GIFs &amp; 1-Command CLI</strong><br>
    Unitree G1 Stage Choreography · G1-Boxing Battle · Autonomous Box Carrying · Quest 3 + SONIC Teleop · 9-Layer Semantic SLAM · As2-W / B2-Ex Oilfield Patrol
  </p>
  <p>
    <a href="https://github.com/guma-robots/guma-unitree-devkit"><strong>⭐ Star guma-unitree-devkit</strong></a> ·
    <a href="https://github.com/guma-robots"><strong>GitHub Org (guma-robots)</strong></a> ·
    <a href="https://www.lllrobots.com/en/opensource-hub.html?utm_source=github&utm_medium=readme_banner_v2&utm_campaign=unitree-urdf-mjcf-drift-auditor"><strong>Open-Source Hub</strong></a> ·
    <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_banner_v2&utm_campaign=unitree-urdf-mjcf-drift-auditor"><strong>Zero-Login 3D Sandbox</strong></a>
  </p>
  <sub>Production consoles for genuine Unitree whole robots: <strong>GUMA Robots Studio</strong> &amp; <strong>GUMA Motion Studio</strong></sub>
</div>
<!-- GUMA_OFFICIAL_ECOSYSTEM_BANNER:END -->

<!-- TOP_SANDBOX_3D_CTA:START -->
## Interactive 3D Sandbox & 1080P Real-Robot Demos

- **Zero-Login 25,645-Point Real-Robot 3D Virtual Sandbox**: [Launch GUMA Robots Studio 3D Sandbox](https://www.lllrobots.com/studio-demo/?lang=en&utm_source=github&utm_medium=readme_top&utm_campaign=unitree-urdf-mjcf-drift-auditor) — test multi-robot LiDAR point-cloud scenes, navigation paths, and fleet workflows directly in your browser with zero account signup.

- **1080P Real-Robot Autonomous Footage**: [Watch GUMA Robots Studio 1080P Demos](https://www.lllrobots.com/en/studio.html?utm_source=github&utm_medium=readme_top&utm_campaign=unitree-urdf-mjcf-drift-auditor) — real-hardware showroom navigation, autonomous box-carrying workflows, and deployment architecture.

- **1080P Performance & Motion Console**: [Explore GUMA Motion Studio 1080P Demos](https://www.lllrobots.com/en/motion-studio.html?utm_source=github&utm_medium=readme_top&utm_campaign=unitree-urdf-mjcf-drift-auditor) — 7-mode motion playback and live choreography control for complete Unitree humanoid platforms.
<!-- TOP_SANDBOX_3D_CTA:END -->

## 1. Upstream Sim-to-Real Drift Pitfalls & Included Tools

| Resource | Upstream Issue Addressed | What It Verifies (Read-Only, Fail-Closed) | Path |
| --- | --- | --- | --- |
| **URDF / MJCF / `deploy.yaml` Drift Auditor** | [`unitree_mujoco#136`](https://github.com/unitreerobotics/unitree_mujoco/issues/136), [`#134`](https://github.com/unitreerobotics/unitree_mujoco/issues/134), [`xr_teleoperate#341`](https://github.com/unitreerobotics/xr_teleoperate/issues/341), [`unitree_rl_mjlab#32`](https://github.com/unitreerobotics/unitree_rl_mjlab/issues/32) / [`#68`](https://github.com/unitreerobotics/unitree_rl_mjlab/issues/68) | Checks matched joint limits (`<= 0.02 rad`), joint axis direction, sensor/mount `xyz` extrinsics (`<= 5 mm`), body & total mass (`<= 2%`), waist `action_scale`, and `default_joint_pos` bounds (`exit 1` on drift) | [scripts/audit_urdf_mjcf_drift.py](scripts/audit_urdf_mjcf_drift.py) |
| **Zero-Dependency Unit Test Suite** | Offline CI verification | 10 deterministic unit tests covering aligned models and 9 fail-closed drift rejection modes | [scripts/test_audit_urdf_mjcf_drift.py](scripts/test_audit_urdf_mjcf_drift.py) |
| **Sanitized Synthetic Fixtures** | Reproducible CLI baseline | Minimal synthetic URDF, MJCF XML, and `deploy.yaml` passing fixtures | [configs/sample_unitree_min.urdf](configs/sample_unitree_min.urdf) · [MJCF](configs/sample_unitree_min.xml) · [deploy.yaml](configs/sample_deploy_pass.yaml) |
| **Sim-to-Real Drift Checklist** | G1 / H2 / R1 bench SOP | Per-model `PENDING` bench sign-off table covering URDF parity, MuJoCo dry-run, gantry, and E-stop | [docs/urdf_mjcf_sim2real_drift_checklist.md](docs/urdf_mjcf_sim2real_drift_checklist.md) |

### Quick Usage (Strictly Read-Only, Zero External Dependencies)

```bash
# 1. Run all 10 offline unit tests
python3 -m unittest discover -s scripts -v

# 2. Audit the sanitized synthetic baseline (exits 0)
python3 scripts/audit_urdf_mjcf_drift.py \
  --urdf configs/sample_unitree_min.urdf \
  --mjcf configs/sample_unitree_min.xml \
  --deploy-yaml configs/sample_deploy_pass.yaml
```

## 2. Verified Hardware Comparison Matrices

![Unitree G1 Trim & SDK2 Access Matrix](assets/diagram_01_g1_sdk2_matrix.webp)

![Unitree Quadrupeds Matrix (As2 EDU, B2, B2-W, Go2 EDU & Go2-W)](assets/diagram_04_quadrupeds_as2_b2_go2_matrix.webp)

![GUMA Robotics Global Hardware & 1-on-1 Coaching Flow](assets/diagram_02_guma_global_coaching_flow.webp)

## 3. Companion Unitree Open-Source Repositories (9-Repo Cluster)

- **Awesome Unitree Master Index (19 Official Repos + 9 Starters + 7 Gists)**: [awesome-unitree-sdk2-ros2](https://github.com/zbrteamo/awesome-unitree-sdk2-ros2) · [GitHub Pages Index](https://zbrteamo.github.io/awesome-unitree-sdk2-ros2/)

- **Unitree XR Teleoperation Dataset Auditor (`xr_teleoperate` & `televuer`)**: [unitree-xr-teleop-dataset-auditor](https://github.com/zbrteamo/unitree-xr-teleop-dataset-auditor)

- **Unitree SDK2 & CycloneDDS Doctor (`sport_lease`, `500ms` XML, ROS 2 Jazzy)**: [unitree-sdk2-dds-doctor](https://github.com/zbrteamo/unitree-sdk2-dds-doctor)

- **Unitree Isaac Lab 3.0 Sim-to-Real Migrator (PR `#152/#153/#155/#156`)**: [unitree-isaaclab3-sim2real-migrator](https://github.com/zbrteamo/unitree-isaaclab3-sim2real-migrator)

- **Unitree G1 EDU ROS 2 & Isaac Lab Quickstart**: [unitree-g1-ros2-isaaclab-quickstart](https://github.com/zbrteamo/unitree-g1-ros2-isaaclab-quickstart)

- **Unitree Go2 EDU ROS 2 Starter**: [unitree-go2-edu-ros2-starter](https://github.com/zbrteamo/unitree-go2-edu-ros2-starter)

- **Unitree R1-7a Hand-Eye Calibration**: [unitree-r1-7a-hand-eye-calibration](https://github.com/zbrteamo/unitree-r1-7a-hand-eye-calibration)

- **Multi-Model Developer Onboarding Notes**: [unitree-dev-onboarding-notes](https://github.com/zbrteamo/unitree-dev-onboarding-notes)

## 4. Honest Engineering Boundaries

- **Offline Model Audit vs. Physical Deployment**: `audit_urdf_mjcf_drift.py` is strictly read-only and checks offline XML/YAML files only. Physical deployment on Unitree G1 EDU, H2/H2-X, or R1 remains `PENDING` until `unitree_mujoco` DDS dry-run, overhead load-rated gantry, and hardware emergency stop verification pass on site.

- **Complete Robot & Software Scope**: **GUMA Motion Studio** provides a 7-mode performance console backed by a `140,946`-clip MuJoCo + SONIC v1.1 simulation-screened pool requiring physical floor rehearsal; **GUMA Robots Studio** targets standardized Unitree G1 EDU fleets (showroom autonomous navigation, 3D mapping, interactive deployment); **GUMA Embodied Brain** supports scoped custom integration. Unitree H2 / H2-X target full-size bipedal research and static display rather than commercial choreography, and Unitree Go2 / Go2-W factory WebRTC stacks remain excluded from remote SSH fleet automation.

## 5. Releases, GUMA Robots Studio Demos & 1-on-1 Onboarding

- **Download Verified `v1.0.0` Release Assets (Fixtures, Checklist & Real Test Output)**: <https://github.com/zbrteamo/unitree-urdf-mjcf-drift-auditor/releases/tag/v1.0.0>

- **Full Wave-8 Engineering Guide (Unitree URDF vs. MuJoCo MJCF Sim-to-Real Drift Audit)**: <https://www.lllrobots.com/en/insights/unitree-urdf-mujoco-mjcf-sim2real-drift-audit-guide.html?utm_source=github&utm_medium=repo&utm_campaign=unitree-urdf-mjcf-drift-auditor>

- **4-Step Read-Only Pre-Deploy Checklist Gist**: <https://gist.github.com/zbrteamo/f482092c93209bfb6e242e80c4af702f>

- **Explore GUMA Motion Studio (7-Mode Performance Console)**: <https://www.lllrobots.com/en/motion-studio.html?utm_source=github&utm_medium=repo&utm_campaign=unitree-urdf-mjcf-drift-auditor>

- **Launch GUMA Robots Studio Zero-Login 3D Virtual Sandbox**: <https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=repo&utm_campaign=unitree-urdf-mjcf-drift-auditor>

- **Get an itemized Unitree G1 / H2 / R1 quote + 1-on-1 Sim-to-Real Onboarding**: <https://www.lllrobots.com/en/contact.html?source=g1-edu&utm_source=github&utm_medium=repo&utm_campaign=unitree-urdf-mjcf-drift-auditor#rfq-form>

- **Unitree H2 & H2-X RL `mjlab` Sim-to-Real Guide**: <https://www.lllrobots.com/en/insights/unitree-h2-h2x-rl-mjlab-sim2real-research-guide.html?utm_source=github&utm_medium=repo&utm_campaign=unitree-urdf-mjcf-drift-auditor>

- **WhatsApp Business (Direct Engineering Desk)**: [+86 199 0379 9558](https://wa.me/8619903799558)

## 6. License

All Python scripts, unit tests, and fixtures are licensed under the **MIT License** ([`LICENSE`](LICENSE)). Written documentation (`README.md` and `docs/`) is licensed under **CC BY 4.0** ([`LICENSE-DOCS.md`](LICENSE-DOCS.md)). Contains zero credentials, internal hosts, or customer data.
