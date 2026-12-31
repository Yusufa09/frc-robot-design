# Detailing a mechanism

Fasteners, shafts, pivots, motor choice, service access and the review habits that turn a layout into something that bolts together. Pick the mechanism with `subsystems.md` and size it with `design-guide.md` first.

**Where this comes from.** Lines marked **[R]** are from [Reissimpson's skill](https://github.com/Reissimpson/claude-frc-design-tools): one designer's rules, drawn from more than 120 corrections on their own designs, mostly without other sources. Treat them as good defaults, not facts. `[t/N/P]` is chiefdelphi.com/t/N/P. **On 4099, `team-4099.md` wins every conflict.** The ones already settled are marked.

## Contents
1. Fasteners  2. Shafts and rollers  3. Pivots and quick release  4. Belts, chain and ratios  5. Motors  6. Mechanism defaults  7. Printed parts  8. Design habits  9. Service test  10. Review before showing  11. Safety  12. Handoff

## 1. Fasteners
- #10-32 for almost everything, 1/4-20 where torque is very high. #10 clearance hole: 0.201 in. Nuts are nylock. Screws under the robot are countersunk. [R]
- Thread into a part instead of using a loose nut where you can: tube plugs, nut strip, tapped standoffs, inserts in prints. [R] Rivets where the back can't be reached. [R]
- Don't tap #10-32 into the edge of 1/4 in plate. It leaves 0.03 in of wall each side. [calc: (0.25 - 0.19) / 2]
- Put a crush block in any tube that a through-bolt squeezes. [R]
- Threadlocker on screws into tapped metal, never near polycarbonate.
- **Every screw needs a straight driver path with its neighbors installed**, and every nut needs room for a wrench. If not, change the joint now. [R]
- Keep holes on the 1/2 in grid, and pick tube lengths that keep the pattern lined up at both ends. [R]

## 2. Shafts and rollers
- **Every shaft needs a bearing at each end, something that stops it sliding, and something that carries the torque.** Name all three. Fill gaps with spacers.
- 1/2 in rounded hex for rotating shafts, 3/8 in for standoffs and tight gearboxes. [R] 4099 also uses SplineXL. Rounded hex runs in round bearings, about 13.75 mm for 1/2 in: check the exact part.
- Hold shafts with a screw in a tapped end. [R] *4099: tapped shaft ends are not on its confirmed shop list, so ask, or buy pre-tapped shaft or use collars.*
- **Simplest roller:** live hex with compliant wheels. **Lighter and quicker to spin up:** dead shaft, stub rollers, polycarbonate tube. [R]
- **Grip:** skateboard grip tape over a silicone sleeve. 1678 switched in 2026 and found it easier to maintain and longer lasting. [t/521535/26]

## 3. Pivots and quick release
- Dead-axle and bearing choices are in `subsystems.md`, section 8.
- **A long arm or intake never mounts straight to its pivot.** A hub stays on the axle, and the arm bolts to the hub, so the mechanism comes off with a few screws while axle, bearings and gearing stay. [R]
- Send a hit into the frame through a hard stop, not through the gearbox. [R]
- A polycarbonate intake plate on an aluminum hub flexes at the outer edge. Reissimpson prefers this, and calls the plate a swap part with spares. *2910's polycarbonate linkages snapped in 2026 (`design-guide.md`, section 5), so compare aluminum first and don't put polycarbonate on the pivot itself.*

## 4. Belts, chain and ratios
- Belt: 9 mm wide for rollers, hoods and feeders, 15 mm for elevators and heavy loads. Cut both holes in one plate so the spacing holds. [R]
- Chain for arms, heavy pivots, elevators and climbers. It needs a tensioner and something that keeps it on. [R]
- **Leave at least two ratios that fit the same plate.** Gears with the same total tooth count share a center distance: 12:60 and 14:58 are both 1.800 in. [calc] Belt pulleys with the same total nearly do, so recheck each pair.
- Keep the shooter's angle or exit adjustable with a hole row, slot or swap plate. [R]

## 5. Motors
- **Count them at the sketch.** The 2027 preview caps a robot at 18, and swerve uses 8. See `wiring.md`.
- X60 for work that is hard and long: drive, shooters, pivots that hold or take hits. X44 for steering, rollers and light joints. Decide on heat, not peak power: 1678's X44 intake pivot often overheated in 2026, and an X60 fixed it. [t/521535/37]
- At least three bolts a motor, two of them on opposite sides of its center, so it never hangs from one side. [R]
- **Any motor comes out alone**, with the robot assembled. [R]
- First numbers, one line each: arm torque = sum of mass x g x horizontal distance at the worst angle, at no more than about 30% of stall after losses [R]. Loaded speed is about 80% of free speed [R]. Tipping in g = distance from CG to the tipping edge / CG height. Hold back 10 to 15% of the weight at layout [R].

## 6. Mechanism defaults
From Reissimpson's corrections on two full robots, a placer and a ball shooter. [R] Use them where `subsystems.md` gives no better evidence.
- **Intake:** as wide as possible, every roller powered, a small powered bottom roller instead of a fixed ramp. One axle across the full width keeps both sides together. A 2x1 crash bar in front, close to the rollers.
- **Elevator:** tension the belt by hand from outside with nothing removed. The top crossbar stands on edge.
- **Arm:** one rotation, one motor, ending on a hard stop. It rests high enough for the piece to come fully in first.
- **End effector:** thin and straight, two plates, motor near the arm.
- **Climber:** whatever must touch first does. Place it for where the bar or cage ends up, and draw the rope, chain and ground. Follow the load from hook to frame tube, never through a thin pan.
- **Shooter:** belt the hood rollers to the flywheel instead of adding a motor. Judge it by seconds to empty the robot.
- **Hopper:** smooth inside, corner plates outside. Give a sliding hopper's catch a little play.
- **Drive rails:** don't thin them to save weight. 1678 went from 1/8 to 1/16 in, the rails bent slightly near slots after repeated hits, and 0.090 in side tubes fixed it. [t/521535/37]

## 7. Printed parts
- For any screw that holds in a print, use `printed-threads.md`.
- PLA+ for spacers, mounts and light pulleys, carbon-fiber nylon for loaded parts, TPU for grip. PLA+ softens near 55 to 60 C, so keep it off motor faces. Lay the load along the layers. [R]
- Don't print a main pivot or anything whose failure drops an arm. [R, unconfirmed]
- Print a spacer into the part beside it instead of leaving it loose. [R]

## 8. Design habits [R]
1. **Every part earns its place.** If the part beside it already does the work, remove it. If two can be one, merge them.
2. **Material follows the load.** Thick at bearings, joints and impacts. *4099: this never means venting. See the rule below.*
3. **Moving parts tuck in.** Motors low and close to what they drive. Belts and gears inside the plates.
4. **Hands come first.** Anything swapped or tightened is reachable with everything else in place.
5. **Picture it working.** What touches first, how the piece turns, where it ends up.
6. **Start from something proven**, then make it smaller.
7. **Draw a plate as circles around what it holds, joined by tangent lines.** End it at the last thing it holds.
8. **Share the frame, not each other's plates**, so one change doesn't rebuild the robot.
9. **Repeat parts.** One roller, bearing stack or standoff length in several places means one spare fits all.

**Lightening:** Reissimpson lightens every structural plate. **This skill does not: vent only when the robot is overweight** (`design-guide.md`, section 5). When you must, finish every hole first, run ribs between loaded points in triangles, start from 1/4 in ribs and a 1/2 in wall around edges and holes [R], round pocket corners to at least 1/8 in, keep plate solid where game pieces slide, and rerun the stress check.

## 9. Service test
Write the steps to remove each of these. Simplify any that needs another mechanism off first: any single motor, the intake and each long arm, the battery, the bumpers, a swerve module. [R]

## 10. Review before showing
The faults Reissimpson had to correct most often. [R] Fix what fails, and tell the user only what still fails or wasn't checked.
1. **Fixed everywhere.** For each correction, find every other place it occurs.
2. **Nothing is loose.** Name what holds each part in every direction.
3. **It looks like the real part.** No unnamed stand-ins.
4. **Fewest parts.** Remove any without a reason.
5. **The load has a path** to the frame.
6. **It does its job.** Step the real-size piece through every position. Trace every motor to what it turns: a pulley on a dead axle drives nothing. Check the direction of every roller.
7. **Hands can reach it.**
8. **Nothing is left out:** wires, connectors, inserts, sensors, clearances.
9. **Matching ends match.**
10. **Guess the next message.** Look from every side, write down the three likeliest corrections, and fix them first.

**Reading feedback:** number every ask in a message and answer each. "Beef up" means more material where the load goes. "Clean up" means fewer parts.

**Keep a log.** Copy `assets/design-log.md` into the project. Read it at the start of each round, and add a row for every correction in the same turn. When a rule shows up twice, propose adding it to this skill.

## 11. Safety
- List pinch points, stored energy (springs, raised arms, flywheels, batteries, air) and anything that can fall. Design each out, then guard what is left. [R]
- Every powered joint has a physical hard stop.
- First power-up: wheels off the ground, low current limits, one mechanism at a time, a hand on the breaker. [R]
- Say a feature is meant to reduce a risk, never that the robot is safe. A mentor reviews flywheels, climbers and springs before they run.

## 12. Handoff
- Name every custom part by stock, subsystem and number. 4099's own numbering is in `team-4099.md`.
- Parts list: name, part number, quantity, link, and for custom parts the stock and machine. Open each link. Never guess a part number.
- Print files with material, orientation and quantity.
- Never call it ready to cut or order until the user says so, and never while a custom part still mounts to a stand-in.
