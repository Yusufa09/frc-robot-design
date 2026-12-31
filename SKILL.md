---
name: frc-robot-design
description: Design, CAD, check or review FIRST Robotics Competition (FRC) robots and mechanisms, including swerve drivetrains, intakes, hoppers, indexers, shooters, elevators, arms and climbers. Use this skill whenever the user mentions FRC, a robot for a FIRST season or offseason, game manual strategy, robot archetypes, Onshape for robotics, MKCad, FRCDesignLib, Tube Converter, swerve modules, Kraken motors, belt or gear spacing, robot wiring, belly pans, a 2D robot sketch, screw threads in printed robot parts, or 3D Builds for a robot, or asks to CAD, review, or find problems in a competition robot, even if they only ask about one part. It builds in Onshape or in Claude, whichever the user picks. Also use it for anything about Team 4099's robots or design style.
---

# FRC robot design

Two kinds of knowledge live here. Keep them apart:

- **General FRC**: this file and most of `references/`. Applies to any team.
- **Team 4099's habits**: `references/team-4099.md`. Read it when the user is on 4099 or names it. For another team, ask for their equivalent instead of assuming these.

The rules change every season. Take sizes, weights and scoring only from the current manual, never from this skill or memory.

## Onshape or Claude: ask first

This skill can build CAD two ways. **Before making any CAD, ask which one the user wants**, unless they already said, gave an Onshape link, or named 3D Builds:

> Should I build this in **Onshape** (editable by your team, uses your API calls) or in **Claude** (quick, no Onshape calls, reaches Onshape only as a STEP file)?

Say which you'd pick: Claude for concepts, layouts and quick mechanisms, Onshape for the robot the team will cut. Don't ask for a question, a calculation, a review or the 2D sketch, since none of them depends on it. Ask once per project, and don't switch without asking.

| | Onshape | Claude |
|---|---|---|
| Guide | `references/onshape-api.md` | `references/build-claude.md` |
| Purchased parts | `scripts/find_part.py`, then `frcparts.py` for a STEP | `claude-cad/frc-parts/frcparts.py`, then `find_part.py` |
| Overlaps | `scripts/assembly_check.py` | The build's own overlap list, in every pose |

**Everything else is the same for both**: choosing mechanisms, the 2D sketch, 4099's rules, the buildable check and the completeness check.

## What to read when

| Task | Read |
|---|---|
| Choosing between types of drivetrain, intake, indexer, shooter, elevator, arm, wrist, end effector or climber | `references/subsystems.md` |
| Laying out or sizing a mechanism | `references/design-guide.md` |
| Making the 2D sketch the user approves before 3D | `references/sketch.md` |
| Detailing: fasteners, shafts, pivots, motors, service, review before showing | `references/detailing.md` |
| Electronics, wires, motor count | `references/wiring.md` |
| A screw that holds in a 3D print | `references/printed-threads.md` |
| Checking or reviewing any design | `references/verification.md` |
| Building or editing in Onshape | `references/onshape-api.md` |
| Building in Claude (3D Builds), or making a web viewer | `references/build-claude.md` |
| Anything for Team 4099 | `references/team-4099.md` |
| Borrowing ideas from top teams | `references/top-teams-2026.md` |
| Finding a released robot to study | `references/cad-library.md` |
| A worked example, with what went wrong | `references/case-study-2026.md` |

## Workflow

1. **Find the constraints first.** Ask for what files cannot tell you: machines, stock, maximum part size, budget, what they already own, and whether some seasons or robots are off limits. Read the team's past robots if they share them.
2. **Read the manual and field drawings.** Pull out the hard limits (perimeter, height, extension, weight, bumper zone) and the field gaps the robot must fit through. Field geometry often decides the archetype before scoring does.
3. **Pick a strategy from the points.** Compare points per second for each action, then choose what to give up. Say what the design cannot do. Pick each mechanism from `references/subsystems.md`, starting with the simplest one that does the job.
4. **Lay it out in 2D and stop for approval.** Place every shaft, roller, motor and belt plane as numbers in one robot coordinate system. For a robot or a mechanism that moves, make the interactive sketch in `references/sketch.md`, and count motors against the cap. Build nothing in 3D until the user says yes, unless they said not to wait. Most packaging problems show up here for free.
5. **Test the risky idea before detailing it.** Game-piece flow and shot geometry can be simulated in minutes. Do this before adding hardware, because it can change the whole layout.
6. **Build, then check in every position**, in the CAD tool the user picked. Detail with `references/detailing.md`, then wire, then pans. See the checklists below.
7. **Hand over honestly.** List what is not modeled, what is only simulated, and which prototype could still kill the design.

## Buildable check

**Never put a custom part in CAD that the team cannot make.** Get the team's machines and stock first (for 4099: `references/team-4099.md`, Shop limits). If they are unknown, ask before modeling. Do this before detailing, and again on the finished parts list.

1. List every custom part with its material, stock size, thickness, and the machine that makes it.
2. Every entry must match something the team has said it has, or a similar part of similar size on a robot it built. "Probably" is not a match.
3. If one does not match, in this order: redesign it as flat plate or tube, replace it with a bought part, or stop and ask. Do not model it and mention the problem later.
4. Watch for the usual offenders: welds, bends, plate outside the stock range or bigger than the machine can cut (4099: 24 x 20 in, except its ordered pans), pockets on two faces, angled holes, turned shafts, tapped shaft ends, and unusual materials.
5. A famous team using a part is not evidence that this team can make it.

Include the list in the handoff.

## Lessons that cost the most to learn

- **"No errors" is not "correct".** CAD software reported success on an intake that swung around a vertical axis and on joints whose limits were stuck at zero. Move every joint and look at real positions.
- **Check collisions in every position, not just as drawn.** An intake that was clear when deployed put its shafts through the side plates when folded.
- **Do not leave unpowered gaps in a ball path.** A hopper floor with an unpowered panel stalled most of the fuel in simulation. Balls can also spin in place on a level powered floor, so slope it toward the exit.
- **Rollers throw balls both ways.** A roller that pulls a ball in at the bottom throws one out at the top. Add a guard above intake rollers.
- **A disabled robot falls.** Motor brake mode only slows a climber. If the score is judged after power cuts, it needs a ratchet or another mechanical lock.
- **Do not vent unless the robot is overweight.** Vents (lightening pockets) exist to save weight, and they cost strength, stiffness and machine time. Start every plate solid, weigh the whole robot with allowances, and vent only what it takes to get under the limit. See `references/design-guide.md`, section 5.
- **Design the pit work too.** The battery, main breaker and bumpers are handled every match. It is easy to bury them under a mechanism.
- **Correct yourself when a check disagrees with you.** Several confident early claims in the worked example were wrong, and simulation or measurement is what showed it.

## Completeness check

Go through this before calling a robot finished. Each item was missed at least once in the worked example.

- [ ] Battery comes out by hand with bumpers on, and is strapped against a rollover
- [ ] Main breaker is reachable from outside, not under or beside moving parts
- [ ] Radio lights and the robot signal light can be seen
- [ ] Power distribution can be inspected
- [ ] Bumpers come off quickly and cover the required zone, and their mounts are modeled on the frame and lined up with the bumpers (4099: the cutouts in `references/team-4099.md`)
- [ ] Game pieces can be removed with the robot off
- [ ] Climber holds with no power
- [ ] Every joint has a hard stop, a sensor or zeroing plan, and slack for its wires
- [ ] Every shaft is retained at both ends, with spacers between parts
- [ ] Every plate and tube is actually attached to something
- [ ] Nothing overhangs the frame at match start
- [ ] Cameras can see what they aim at
- [ ] Weight includes an allowance for wiring and hardware
- [ ] Every vented plate has a weight reason; intake and other impact parts are solid
- [ ] Every custom part passed the buildable check, with its stock and machine listed
- [ ] Motors are under the season's cap
- [ ] Every motor has power and signal, with a route for its wires
- [ ] Any single motor, the intake, the battery and a swerve module come off without removing another mechanism
- [ ] No stand-in is left, or each is named with its reason

## Scripts

In `scripts/`. Run them with `scripts/` on the Python path. `frc_math.py`, `find_part.py`, `frc_features.py` and `onshape_client.py` need nothing extra; the others list what they need at the top.

| Script | Use |
|---|---|
| `frc_math.py` | Belt, chain and gear spacing, bolt circles, tooth and shaft stress, shot windows |
| `ball_flow.py` | Physics check that balls move through a path instead of stalling |
| `plate_fea.py` | Stress in a flat plate from its sketch |
| `assembly_check.py` | Overlaps in every pose, and whether a part can be lifted out |
| `find_part.py` | Find any part in FRCDesignLib, which replaced MKCad, ready to insert. No API calls |
| `frc_features.py` | FRCDesign's FeatureScripts: tube, shafts, gears, belts, pulleys, bearing holes, lightening |
| `onshape_client.py`, `onshape_cad.py` | Build editable features, assemblies and working joints in Onshape |

`claude-cad/` holds the tools for the Claude path: parts, drivetrain, pan, wires, 2D sketch and viewer. The 2D sketch and the parts search also serve Onshape. See `references/build-claude.md`.

## Reporting

Give results with their basis: measured in CAD, simulated with assumed friction, calculated, or judgment. Teams spend money and build weeks on these answers, so an unlabeled guess is expensive.
