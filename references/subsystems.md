# Choosing subsystems

What each type of mechanism is good for, what went wrong for teams that built it, and what it takes to make. Use it to pick an architecture, before sizing anything with `design-guide.md`.

**How to read the evidence.** Almost all of this is teams reporting on their own robots, not controlled tests. `[t/N/P]` is chiefdelphi.com/t/N/P, where P is the post. Binder names are listed under Sources. **[judgment]** marks a conclusion of this guide that no source states. Numbers are what one team ran in one game: use them as a first guess, then calculate and prototype.

## Contents
1. Decide in this order  2. Match the mechanism to the shop  3. Drivetrain  4. Intake  5. Indexer and hopper  6. Shooter, hood, turret  7. Elevator  8. Arm and pivot  9. Telescoping arm  10. Wrist  11. End effector  12. Climber  13. How the choices affect each other  14. Failures that keep coming back  15. Sources

## 1. Decide in this order
1. **List actions, not mechanisms.** Points per second for each scoring cycle, travel included. [971 deck]
2. **Count what the team can afford.** 1732 gives each team a budget of "robot points" and spends it on functions. Three functions at 10/10 beat five at 6/10. [1732]
3. **Remove degrees of freedom.** Each joint adds a motor, a sensor, wires that move, backlash and code. Ask whether the drivetrain, a second scoring side or a fixed angle can do its job.
4. **Follow the game piece.** Intake, handoff, storage, scorer. Find the bottleneck, because a great scorer that is not fed scores nothing. [1732]
5. **Prototype in two rounds.** First "does it work at all", then "how good can it get". Write down the variables and results. [971 deck]
6. **Keep a risk list.** A risky mechanism needs a backup plan and an early test.

Robots that show it:
- 1561 (2023) built a full-width aluminum intake of over 20 lb on a robot over 135 lb, and dropped it days before its first event. [t/436896/1]
- 2910 (2026) reached the finals after replacing its robot with a deliberately simpler one. See `top-teams-2026.md`.
- 254 (2023) chose not to pick up tipped cones, because it was hard and rarely needed at high level. [254 2023 p. 8]

## 2. Match the mechanism to the shop
The levels are **[judgment]**, based on what the teams cited here had.

| Level | Tools | Drive | Pick up | Move the piece | Score | Climb |
|---|---|---|---|---|---|---|
| A. Hand tools | Drill press, saw, basic printer | Kit tank, or bought swerve | Fixed intake through a bumper gap, or human-loaded | Sloped floor with an agitator | Fixed hood, one or two shot distances. One-joint arm | One joint with hooks |
| B. Plate and tube | CNC router, printers, bought gearboxes. **4099 is here** | Bought swerve | Slapdown over the bumper, or a rack-driven linear intake | Powered belts or rollers into one or more lanes | Adjustable hood, bought-parts elevator, dead-axle arm | Winch with ratchet, or a bought telescope kit |
| C. Precision | Mill, lathe, sponsor laser, tube laser, bending | Modified modules | Shared pivots, coaxial drives | Dye rotor, turret feed | Turret, belt-in-tube elevator, telescoping arm, differential wrist | Multi-stage, moving between bars |

- Level A can compete. The 2026 Everybot was designed for common tools, a basic printer and about $1,500 beyond the kit. It drove, collected from the floor, stored, shot and climbed. [t/510331/1, /2]
- **Go up one level in one subsystem at a time**, and do it in the offseason. Experienced designers say the same about turrets and twisting wrists. [t/501812/4]
- Being able to build it is not enough. Ask whether you can control it and practice with it. [1732]

## 3. Drivetrain

| Type | Choose it when | Good | Bad |
|---|---|---|---|
| Swerve | Default if you can buy and program it | Moves any direction, so aligning is quick and defense is easier to escape | Cost, two motors a wheel, gear and tread upkeep |
| Tank, 6 or 8 wheel | Low budget, new team, rough field | Simple, cheap, strong | Cannot strafe. Must turn to line up |
| Mecanum | Rarely | Strafes cheaply | Little pushing power [FIRST L1] |

At the 2022 championship 63% of playoff robots and 22 of 24 on Einstein used swerve. [t/410032/1]

**Gear ratio: choose acceleration.** Teams keep starting fast and ending slower:
- 118 (2022) went from L3 to L1 after defense exposed its acceleration. Drivers preferred both slower ratios. [t/413580/4]
- 2358 (2026) moved its **MK5n from R2 to R1** for acceleration and to stop brownouts. [2358 p. 3]
- 254 and 2910 did the same in 2026. See `top-teams-2026.md`.
- Counterexamples: 2056 (2024) and 254 (2022 to 2024) ran the fast L3 ratio on open fields. Long sprints can justify it.

**Center of gravity.** Penn State tested braking at 1 g, about the traction limit. A wheel lifts once the CG is higher than x / a, where x is the horizontal distance from the CG to the front wheel contact and a is the braking in g. **At 1 g, keep the CG no higher than that distance.** Check every position, mostly the extended ones, and add margin, because impacts were not tested. [t/527255/1]
- Ballast low is normal: 254 (2023) added two steel bellypans of 15.5 lb each. [254 2023 p. 11] 2056 added steel bar in 2023 and 2024. This supports 4099's steel pans.
- In code, limit drive speed by lift height. Teams did it in 2018, and one still tipped after clipping a wall. [t/341327/4, /6]

**Frame.** 2x1x1/8 in tube is the usual choice. A 3x1 rail lowers the pan (254 in 2024 and 2025, 2056 in 2025). An under-bumper intake cuts the front rail, so it must be replaced with plate or solid bar: 2056 switched its intake side plates from polycarbonate to aluminum and braced them to the pan after its first event. [2056 2024 p. 8]

## 4. Intake
The rule everyone repeats is "touch it, own it": wide, powered, and faster than the robot.

| Type | Choose it when | Good | Bad |
|---|---|---|---|
| **Slapdown** (one pivot) | Default over the bumper | Fewest parts, quick, can fold up when hit | Stows tall. Swings through space the robot may need |
| **Four-bar** | Height is tight and it must stow flat over something | Lies low, controls the roller's path | More joints to break. 2910's polycarbonate links snapped in 2026. 1155 replaced its four-bar with a slapdown mid-season [t/513022/7] |
| **Linear** (rack or slides) | The hopper should grow with it, or there is no room to swing | Low, can push pieces toward the scorer | Rack teeth and binding |
| **Under the bumper** | Flat pieces such as notes | Protected, nothing to deploy | Only as wide as the gap between modules, uses pan space, weakens the frame, hard for the driver to see |
| **Bumper gap, fixed** | Level A, or as a fallback | No moving parts, very strong | Narrow, and the frame is open at the front |
| **Human-loaded** | The station is quick and uncontested | Simplest | No loose pieces, weak auto |

Over against under the bumper was argued for 180 posts in 2024. The most useful answer was that both work at a high level, so pick one early and spend the time testing. [t/450659/78]

**Starting numbers**
- Roller surface speed at least twice the robot's top speed. [FRCDesign 2C] Treat it as a target, because strong robots differ: 254 ran 40 ft/s in 2017 and 32 ft/s in 2018, but only about 15 ft/s in 2024 on an 18 ft/s robot.
- Pivot reduction 30:1 to 42:1 with one Kraken [FRCDesign 2C]. 2056 ran 51:1 on an X44, 1323 ran 42.67:1 and 64:1.
- Hard piece, soft roller. Soft piece, hard roller. [FRCDesign 2C, t/396734/4] Add grip before adding compression.

**Surviving hits.** There are two answers, and mixing them fails:
- **Give way.** 4414 (2026) drives each side of its linear intake with its own motor, so one side can collapse alone. [t/519602/103] Low holding current also helps: 7769 dropped from 45 A to 5 A once deployed. [t/521008/15] A friction clutch at the pivot does the same. [t/409144/17]
- **Do not move.** 2910 never got its folding polycarbonate intake right in 2026: it cracked plates, broke pivot chains and sheared a roller bolt. The rebuild went back to a heavy pivoting arm, a style the team already knew. [t/521705/25] Both sides driven from one shaft also adds stiffness. [t/428584/247]

What broke, and the fix:
- **Rack teeth.** 7769 sheared polycarbonate teeth every 2 to 3 matches at its state championship and used up all its spares. 4414 chipped teeth until **both** of its stacked 1/4 in polycarbonate plates had teeth. [t/521008/15, t/519602/103]
- **Crash bar.** 1155's 1x1 tube failed on its first impact, and a 2x1 lasted the event. [t/513022/8]
- **Pivot plate.** 6995's pocketed 7075 sprocket plate nearly failed under defense with no spare. It doubled the plate and went from 1/4 to 1/2 in polycarbonate sides. [t/523317/9]
- **Threadlocker** on polycarbonate was blamed for cracking around motor holes. [t/155822/5]
- **Backpressure** from a full hopper stalled 2358's rollers. Making the last two rollers passive fixed it. [2358 p. 5]
- **SRPP** (a fiber-reinforced plastic) at 0.2 in is used for plates that take hits, and 0.1 in deforms. 4414 avoided it for racks over tooth wear. [t/521033/2, t/519602/103] Not in 4099's stock, so ask.

**Always stow quickly.** 254 found that drivers push harder when the intake protects itself after every pickup, even compared with a strong one that stays down. [t/420256/58]

**4099 default [judgment]:** slapdown, dead-axle pivot, both sides driven from one cross shaft, roller motor kept in the frame by running its power through the pivot shaft. Sides from 1/4 in plate. Bring spare side plates **and** spare pivot plates.

## 5. Indexer and hopper
For many small balls, this limits scoring more often than the shooter does.

| Type | Choose it when | Good | Bad |
|---|---|---|---|
| **Powered floor into wide lanes** | High volume with a wide shooter | Fast, no single choke point, buildable from belts and tube | Needs a wide shooter. Aim the whole robot |
| **Floor narrowing to one lane** | Feeding a turret on a budget | Simple parts | Balls wedge where it narrows |
| **Spindexer** | Few balls, one stream, always ready | Even spacing, good for a turret | Many iterations. One team needed over 25 [t/379329/18] |
| **Dye rotor** (from paintball) | High volume into one turret | Very fast single stream | Precision build, large bearings. 4414 was on version 10 at championships [t/519602/99] |
| **Serializer** for one or two pieces | Large pieces | Compact, sensors can sort | Two pieces arriving together |

**What causes jams**
- **Narrowing to one ball.** 1155 still jammed in 2026 when two balls reached the wheels together. [t/513022/8] 135 found its mecanum wheels wedged balls against the wall and redesigned around a splitter, untested when posted. [t/510234/28]
- **Bridging.** Balls lock above the exit when the hopper is full. One spindexer fed well under 50 balls and clumped above that. A taller core with an irregular top fixed it for another team. [t/516406/1, /7]
- **Rigid pockets.** Loose, flexible brushes jammed less than fixed fins, and a cleaner, slicker wall helped. [t/379329/65]
- **Falling time.** 2358 estimated that a single opening passes about 5 balls per second, because each must drop into place. More openings are what help. [2358 p. 7]
- **One motor for two jobs.** 135 lost its intake whenever the floor jammed, until each had a motor. [t/510234/28]

**Design in:** a powered path with no dead spots, separate motors, a reverse command, and a way to shake the hopper. 7769 pumped its intake in and out. [t/521008/7] Rigid 2017 balls and sticky 2020 balls needed opposite fixes, so retest every year. [t/383384/27]

Simple can be quick: a 2017 hopper with only a spinning floor and a shaped outlet, with no CNC or printed parts, fed 5 balls per second. [t/383384/12]

**4099 default [judgment]:** a powered, sloped floor feeding a wide shooter. Take a single-lane feed only if the strategy needs a turret.

## 6. Shooter, hood, turret

| Type | Choose it when | Good | Bad |
|---|---|---|---|
| **Flywheel with hood** | Default for balls | Rapid fire, range set by speed and angle | Spin-up, recovery between shots, wear changes the shot |
| **Double-sided wheels** | Rings, or balls that must not spin | Controls spin | More motors and parts |
| **Wide drum** | High volume | No single-file feed | Heavy, power hungry, no turret |
| **Catapult or puncher** | One piece at a time, odd shapes, few spots | No spin-up. Left-right error is small | Slow to reload, bulky, limited spots |

Whether catapults are truly more repeatable is disputed. [t/151722/26, /41, /46] 254 rejected one in 2017 because it was slow and packaged badly. [254 2017 p. 16]

**Making shots repeat**
- More wrap gives the ball longer to reach wheel speed. More inertia recovers faster but spins up slower. [FRCDesign 2A]
- **Gear for the speed you need at 8 V.** 118's hood wheel was tuned near its motor's top speed, so it missed whenever the battery sagged. [t/413580/4]
- Belts on the flywheel, with pulleys over 24 teeth. Two bearings per shaft, never three. [FRCDesign 2A]
- Back rollers cut backspin, which matters if balls bounce out. [FRCDesign 2A]
- Solid urethane or silicone wheels. Compliant wheels grow or fail at speed. [FRCDesign 2A]
- Reference builds: 254 (2022) 9 in wheel, two motors, five back rollers, 35 degree hood. 2358 (2026) two X60s geared up 4:3 to 3 in wheels with 0.5 in compression. 2056 (2024) 5/8 in compression on a foam ring.

**Hood.** Fixed is right for one or two distances and is what the Everybot uses. An adjustable hood on a sector gear covers a range with one small motor. 7769 credits a simple hood with no outside belt for surviving being pushed into field structure. [t/521008/5]

**Turret.** Choose it only if at least one of these is true: you must shoot while moving, the intake and shooter must face different ways, or defenders can stop you turning. With swerve, turning the robot is often enough. One poster credits 1323's 2019 swerve robot with near-instant aiming and no turret. [t/507936/27]

| Part | What works |
|---|---|
| Bearing | One large thin-section or X-contact bearing, clamped (254 used 12 in inside diameter in 2022 and 8 in in 2024). Lazy susans are not made for launch loads and have come apart [t/166460/3, /5] |
| Drive | 10DP or 20DP ring gear, or belt. Chain works but stretches. Two stacked 1/8 in laser-cut plates cut better than one 1/4 in [t/466302/18] |
| Speed | At least as fast as the robot turns. 118 ran about 600 degrees per second [t/413580/4] |
| Wires | Energy chain with a spring tensioner. 118 got 420 degrees, 254 got 720. Slip rings block the center feed and are hard to buy at the needed current [t/466302/7, /9]. 135's first wire storage would have torn the insulation [t/510234/28] |

**4099 default [judgment]:** a wide flywheel with an adjustable hood, aimed by the drivetrain. A 12 in ring gear fits the 24 x 20 in CNC, but the bearing, wiring and single-lane feed are the real cost. Prove a turret in the offseason first.

## 7. Elevator
Choose an elevator for straight vertical reach, heavy loads, or when extension limits are tight. It is easier to control than a multi-joint arm, and one team that built a double-jointed arm says it is the better option for most teams. [t/439819/15]

| | Cascade | Continuous |
|---|---|---|
| Motion | All stages move together | One stage at a time |
| Rigging | One loop and one tensioner **per stage** | One long run, one tensioner |
| Force | First stage has the most force, the carriage the most speed. Can climb from the first stage | Same everywhere. Needs less reduction |
| CG | Rises sooner | Stays low longer |
| Trouble | Many parts to tension | Stages can move in the wrong order. Friction and redirects matter |
| Parts | Most bought kits | Fewer |

[FRCDesign 2D, t/356610/12, /13]

**Rigging material**
- **Belt.** Compact gearbox and almost no upkeep once right, but it needs precision. 4414, 2056 and 1323 used 18 mm wide HTD 5 mm. 4414 warns against cheap open-ended belt and against many redirects. [t/428584/155] 4476 preferred belt over rope after using both, with 24T pulleys and maximum wrap. [t/503327/24]
- **Chain.** Best for the first stage of a cascade. Tolerant and strong, but heavy.
- **Dyneema.** Light and cheap. Early "stretch" is mostly knots settling. Check for chafing, use a ratchet to tension, and use a large spool. [t/503327/7, /9]
- **Beginner recipe:** chain on the first stage, Dyneema above, bought bearing blocks. [t/476703/2]

**Rules that prevent trouble**
- **Racking.** Friction from uneven pull grows with width over overlap, so leave generous overlap and pull on both sides. One team's cascade jammed with a rope on one side only and worked with two. [t/508433/1, /2]
- **Bearing span on the carriage.** Load per bearing = arm weight x horizontal distance / (span x bearings per corner). Impacts are usually worse than weight. [t/420256/44, /45]
- **3/4 in bearings.** 4414 had many smaller ones crack or wear into the tube. [t/428584/155]
- **Constant-force springs** wear out and are awkward: 4414 went through 3 to 4 sets in a season, and other designers avoid them. [t/428584/187, t/503327/9]
- Hard stop and zero sensor at the bottom.

| Robot | Stages and rigging | Drive | Travel |
|---|---|---|---|
| 254, 2023 | One stage, belt | 1 Falcon, 4.64:1, 24T | 41.5 in in 0.4 s |
| 2056, 2025 | Two, continuous belt | 2 X60, 5:1, 30T | Full travel in about 0.6 s |
| 4414, 2023 | Continuous belt | 2 motors, 5.6:1, 36T | not stated |
| 1323, 2025 | Four, continuous belt | 1 X60, 6.875:1 | not stated |
| 254, 2018 | Continuous Dyneema, shifting | 12.06:1 and 42.44:1 | Goal under 0.75 s, and lift two robots |

**4099 default [judgment]:** two moving stages at most, 2x1 tube, bought bearing blocks, cascade with chain then Dyneema. Move to belt once one has been built in the offseason.

## 8. Arm and pivot
Choose one joint when the scoring points lie near one arc. It is the cheapest way to reach out **and** up.

| Type | Choose it when | Watch out for |
|---|---|---|
| **One joint** | Pick-up and scoring points fit one arc | Long lever, big swing, extension limits |
| **One joint on an elevator** | Many heights, and scoring front and back | More weight up high. Collisions with the elevator |
| **Double-jointed** | Reach that nothing simpler gives | Backlash, encoder mounts and chain skipping were harder than the controls [t/439819/15] |
| **Virtual four-bar** (chain keeps the end level) | The piece must stay at one angle | An extra chain to tension |

**How to build a pivot that lasts**
1. **Dead axle.** The arm turns on a fixed tube, 3/4 or 7/8 in or larger, on bronze bushings. 1/2 in hex bends or twists off under long arms, and steel hex does not really fix it. [t/421505/2]
2. **Large final sprocket bolted to the arm**, near its rim, so no torque goes through the axle. Use #25 for lighter arms and #35 for heavy ones. [t/425684/1]
3. **Chain for the last stage.** It absorbs shock that breaks gears. [t/439819/2, t/502388/2]
4. **Tensioner on every chain, no half links.** [t/502388/7]
5. **Few stages**, three or fewer counting the chain. Shim hex bores with 0.002 in tape, or bond gears with retaining compound. [FRCDesign 2B, t/428584/222, 2056 2023]
6. **Drive both sides** through one cross shaft if the arm is wide.
7. **Counterbalance** heavy, slow arms with gas springs. It cuts holding load but not inertia, and limits speed.
8. **Encoder on the arm side**, geared 1:1 off the big sprocket with a small belt. A robot with very low backlash can rely on the motor encoder and a hard stop, as 2056 did.
9. **Never score with the arm straight out.** 254 kept that pose out of its presets because a wall hit there has nothing to give. [t/420256/45]

| Arm | Reduction |
|---|---|
| 2056 shooter arm, 2024, one X60 | about 107:1 |
| 2056 shoulder and elbow, 2023, one Falcon each, gas springs on the shoulder | 133:1 and 138:1 |
| 2056 gripper arm, 2025, one X44 | 59:1 |
| 6328 second joint, 2023 | 228:1 |
| Rule of thumb for a big arm under 20 lb, two motors [t/425684/1] | 160:1 to 200:1 |

6328's second joint first used a three-stage planetary. Backlash, twist in the shaft and press-fit parts that could not be taken apart led to a full redesign with a dead axle. [FRCDesign 6328 pivot]

**4099 default [judgment]:** one joint, 7/8 in dead axle in bushings, planetary low in the robot, #25 or #35 chain to a large plate sprocket, 2x1 or 2x2 tube arm. All of it is tube, flat plate and bought parts.

## 9. Telescoping arm
An elevator packed inside nested tubes, usually on a pivot. It reaches far with one mechanism and stows small.
- **Good:** very versatile. 359 reused the idea across games. [t/492560/9]
- **Bad:** everything is inside tubes, so repairs are slow. One mentor whose teams saw success with it still would not recommend it again for that reason. [t/437301/5] 2079 chose an elevator because its telescopes had not worked. [t/482993/2]
- **2910's lessons from 2023 to 2025:** chain replaced belts that skipped and broke, extension motors moved off the arm to the drivebase, larger pulleys allowed real bearings and thicker string, and three shoulder motors did as well as four. [t/494648/68]
- **For climbing only**, a spring-extended, winch-retracted telescope is far simpler. Size its springs at about 1.5 to 2 times the weight they lift. [t/386560/2]

**4099 [judgment]:** not a first choice. Consider only a bought climbing kit.

## 10. Wrist
Each wrist axis adds weight at the worst place, the end of the arm.

| Type | Choose it when | Notes |
|---|---|---|
| **None** | A fixed angle or rollers can do it | Always try this first |
| **Pitch** | Pick-up and scoring angles differ | Put the motor at the arm's base and run chain or belt out |
| **Twist** | The piece must turn about the arm | Space the bearings far apart. Turning at the base keeps weight near the pivot, turning at the end moves less mass [t/501812/12] |
| **Differential** (pitch and twist) | Both, with little room | 1323 (2025) used printed bevel gears, two 61.6:1 gearboxes and 3.5 in bearings in a machined yoke. Level C |

A wrist that flops in brake mode is usually geared too low or driven by small sprockets. Bigger sprockets make the same chain slack matter less. [t/442907/2, /4]

## 11. End effector
- **Rollers beat claws** when the piece can be driven in: no timing, and it keeps pulling. Use a claw or an added pinch for pieces that must be held at an exact angle.
- **Put the squish in one place**, wheel or piece. [t/396734/4] Softer wheels grip better and wear faster. [t/507086/2]
- **Gear the grip for torque.** 2056 used 19.5:1 on 3 in compliant wheels to hold a large ball. Keep a small holding current.
- **Sensor at the point where the piece is truly held.** It triggers the stow, the handoff and the driver's light.
- **Keep the motor off the end.** 2056 moved it up the arm and ran a belt down the tube.
- **Expect the most redesigns here.** 687 went through five intakes in 2025, and 254 called acquisition its hardest problem of 2023. Make it a bolt-on module.

## 12. Climber
**Decide whether to climb first.** Compare its points with the cycles it costs. The Everybot team chose the middle level in 2026 because the top one forced teams to give up ground clearance, height, simplicity or hopper space. [t/510331/42]

| Type | Choose it when | Good | Bad |
|---|---|---|---|
| **One-joint hooks** | The bar can be reached by swinging | One motor, level A | Fixed geometry |
| **Winch and spring-raised hook** | Single lift | Light. 2056 (2025) weighed 4.5 lb | Rope handling |
| **Telescope and winch** | A high bar | Bought kits | Side loads. Only pulls one way |
| **Reuse the elevator or arm** | It already reaches | Saves a mechanism | Sizes the whole elevator for robot weight. On a cascade, hook to the first stage, since the carriage has the least force |
| **Windmill or multi-stage** | Moving between bars | Fast. 118 used three motors at 120:1 | Level C, heavy loads |
| **Pneumatic** | Already carrying air | 2056 (2024) wired it to retract when power is lost | Adds a compressor and tanks |

**Holding after power is cut**
- Brake mode is not a lock. It only resists while the motor is already turning, and one robot dropped at the buzzer in 2025. [t/495515/1, /9]
- It has sometimes been enough: 254 (2024) relied on it, and 125 sank only a few inches in 20 to 30 seconds at about 20:1 on a 1 in drum. [t/397818/77] One designer now prefers a friction brake, or gearing slow enough to hold in brake mode, because a missed hang can be retried. [t/397818/10] That same robot varied between drifting and holding. [t/397818/22]
- **Rule [judgment]:** design in a ratchet or latch. Leave it out only after a full-weight test, with a warm motor, for longer than the scoring window.
- Size the ratchet for the whole robot, shock included. 4322's was too weak. [t/477557/70] Give it a powered release, or a one-way winch gets one try.

**Other failures**
- 3467 snapped ratchet straps and changed to rope. It also broke about three gearbox output stages and rounded shafts, and steel hex fixed those. [t/473888/82]
- The winch pulls past the end of travel. Add a hard stop, a sensor and a current limit.
- Gear it from the breaker curve: 118 chose 60 A per motor for a climb under 10 seconds. [t/413580/4]
- Pull through the CG, or the robot tilts into the field. 254 (2022) needed a separate arm to stay level, with over 500 lb in the structure.
- Let the piece of field line itself up: wide printed guides, powered wheels or spring latches. 2056 and 1323 both used them in 2025.

**4099 default [judgment]:** one winch, Dyneema on a small spool, a ratchet with release, and hooks from doubled 1/4 in plate.

## 13. How the choices affect each other

| If you choose | It forces |
|---|---|
| Turret | A single-lane feed through the middle, a large bearing, cable chain, and a taller robot |
| Wide shooter | A wide floor and aiming with the drivetrain, but no choke point |
| Under-bumper intake | A cut front rail, less pan space, and narrow modules. The Everybot team says to use narrow ones at the front [t/510331/96] |
| Over-bumper intake | Stow volume above the frame, spares, and bumpers that still lift off |
| Linear intake | A clear slot front to back, but the hopper can grow and empty with it |
| Tall elevator | Low ballast, a wide base, speed limits by height, and wires in a chain |
| Pass-through (in one side, out the other) | An open middle, so split or side-mounted gearboxes. It saves a turn every cycle: 254 credits it for 2018 [t/507677/3] |
| Climbing with the elevator | Gearbox, bearings and rigging all sized for robot weight |
| Pneumatics | About 5 lb before cylinders [t/409144/31]. Worth it for two or three actions, rarely for one [t/407538/8] |
| Large hopper | A strong floor drive, anti-bridging, and an intake that can push against a full load |

**Handoffs are subsystems.** Every transfer needs its own centering, sensor and jam recovery. 2056 (2025) built two mechanisms only to straighten and hold a piece between its intake and gripper. If the intake can also score, a handoff disappears.

**Architectures to start from [judgment]**

| Game | Start with | Add only if needed |
|---|---|---|
| Many small balls | Wide floor intake, powered floor, wide hooded shooter | Turret |
| One or two large balls | Over-bumper intake, short serializer, hooded shooter | Turret, second intake |
| Flat rings or discs | Under-bumper or slapdown intake, pivoting shooter | Elevator for a second goal |
| Place at several heights | Elevator with one-joint arm and roller end effector, pass-through if possible | Wrist |
| Place near one arc | One-joint arm | Elevator |

## 14. Failures that keep coming back
- [ ] The part you did not bring a spare for. It is often the plate behind the one you expected to break.
- [ ] Mechanism tuned at 12 V. Check everything at 8 V.
- [ ] Polycarbonate gear teeth, sharp inside corners, and threadlocker on polycarbonate.
- [ ] Live 1/2 in hex carrying an arm or a climb.
- [ ] A chain or rope with no tensioner, or one that loosens.
- [ ] Two jobs on one motor, so one jam stops both.
- [ ] Wires that rub or run out of slack at the end of travel.
- [ ] Finishing too late to practice. Teams that won with simple robots name practice time as the difference. [125]

## 15. Sources
Read in December 2026. Chief Delphi posts are linked by number above.
- **FRCDesign 2A to 2D** (shooter, pivot, intake, elevator): frcdesign.org/learning-course/, Stage 2. Real mechanisms: frcdesign.org/mechanism-examples/
- **FIRST L1 to L4** mechanism guides, linked from firstinspires.org/resource-library/frc/technical-resources
- **254** binders: media.team254.com/2017/09/964207d8-technicalBinder2017.pdf, /2018/07/8fda07af-2018-Techbinder.pdf, /resources/Team_254_Tech_Binder_2019.pdf, /2022/10/8f2407a5-Team_254_Tech_Binder_2022.pdf, /2023/10/90bc07c6-2023-Tech-Binder-V6.pdf, /2024/10/8f2607a0-2024-Tech-Binder.pdf, /2025/09/985607eb-2025-Tech-Binder-254.pdf
- **2056** binders: 2056.ca/wp-content/uploads/2025/05/OPR25-2056-Technical-Binder.pdf, /2024/05/OPR24-2056-Technical-Binder.pdf, /2023/05/2023_Tech_Binder_OPR2056.pdf
- **1323** 2025 binder: linked in t/500435/1. **2358** 2026 report: chiefdelphi.com/uploads/short-url/nWiDkvSQfQe6ZgjU9INeJJjfAMB.pdf. **687** 2025 binder: linked in t/508594/1
- **971 deck**, strategy and prototyping: frc971.org/_files/ugd/00c1f8_fdb28dfbaa6e4924be08aa8141c9d76f.pdf
- **1732**, robot points: team1732.com/_files/ugd/ae4345_bf671208e1c142c2933438cb0ab87a3f.pdf
- **125**, Building To Your Capabilities: linked from team 125's Ask An Engineer series, static1.squarespace.com/static/586e6c73b3db2bba412e767c/t/59b4b8216f4ca36cb5fde575/1505015855772/Building+To+Your+Capabilities.pdf
- **Everybot 2026** documents and CAD: t/510331
