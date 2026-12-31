# FRC robot design skill for Claude

Teaches Claude how to design, CAD and check FIRST Robotics Competition robots. It covers general FRC design, plus a separate file on Team 4099's habits.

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
| `references/team-4099.md` | Team 4099's shop limits and design habits |
| `references/top-teams-2026.md` | Habits from top 2026 robots, filtered for what 4099 can build |
| `references/case-study-2026.md` | A worked example, including what went wrong |
| `scripts/` | Part search, FRCDesign FeatureScripts, spacing math, ball flow, stress, collision checks and an Onshape builder |
| `assets/` | Onshape part references and settings |

## Using it for another team

Replace `references/team-4099.md` with your own team's habits, and update the places in `SKILL.md` that mention it.

## Setup for the scripts

- Checking tools: `pip install numpy scipy shapely gmsh manifold3d mujoco`
- Onshape tools: put your access key and secret key on two lines in `~/.onshape_keys`. Never commit that file.

## Limits

The worked example was designed and simulated, not built. Treat simulated numbers as predictions to test on a prototype.
