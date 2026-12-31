# FRC robot design skill for Claude

Teaches Claude how to design, CAD and check FIRST Robotics Competition robots. It covers general FRC design, plus a separate file on Team 4099's habits. It can build in **Onshape** or in **Claude** (3D Builds), and asks which you want.

## Install

For Claude Code, clone it into your skills folder:

```bash
git clone https://github.com/Yusufa09/frc-robot-design.git ~/.claude/skills/frc-robot-design
```

Then ask about any FRC robot or mechanism, or type `/frc-robot-design`.

## What is inside

| Path | Contents |
|---|---|
| `SKILL.md` | Workflow, key lessons and a completeness checklist |
| `references/design-guide.md` | Packaging, swerve, motors, belts, materials, venting, ball mechanisms, climbers |
| `references/subsystems.md` | How to choose each subsystem: use cases, pros and cons, failures and starting numbers from many teams |
| `references/cad-library.md` | Released robots, CAD and drawings worth studying |
| `references/verification.md` | How to check a design before building it |
| `references/onshape-api.md` | Building in Onshape through its API |
| `references/build-claude.md` | Building in Claude, with real parts and a web viewer |
| `references/sketch.md` | The interactive 2D sketch you approve before 3D |
| `references/detailing.md` | Fasteners, shafts, pivots, motors, service access, review before showing |
| `references/wiring.md` | Electronics, wires and the motor cap |
| `references/printed-threads.md` | Screws that hold in 3D prints |
| `references/team-4099.md` | Team 4099's shop limits and design habits |
| `references/top-teams-2026.md` | Habits from top 2026 robots, filtered for what 4099 can build |
| `references/case-study-2026.md` | A worked example, including what went wrong |
| `scripts/` | Part search, FRCDesign FeatureScripts, spacing math, ball flow, stress, collision checks and an Onshape builder |
| `claude-cad/` | Tools for the Claude path: parts catalog, drivetrain, pan, wires, 2D sketch, viewer |
| `assets/` | Onshape part references and settings, and a blank design log |

## Using it for another team

Replace `references/team-4099.md` with your own team's habits, and update the places in `SKILL.md` that mention it.

## Setup for the scripts

- Checking tools: `pip install numpy scipy shapely gmsh manifold3d mujoco`
- Onshape tools: put your access key and secret key on two lines in `~/.onshape_keys`. Never commit that file.

- Claude path: Python 3.8 or later and Node 18 or later. No packages, and no Onshape key.

## Credits

The tools in `claude-cad/` and much of the detailing, wiring, sketch and printed thread guidance come from [claude-frc-design-tools](https://github.com/Reissimpson/claude-frc-design-tools) by Reissimpson, under the MIT license. See `claude-cad/NOTICE.md`.

## Limits

The worked example was designed and simulated, not built. Treat simulated numbers as predictions to test on a prototype.
