# Worked example: a 2026 (REBUILT) robot designed by Claude

Read this for process, not to copy. The game was about fuel (foam balls). It was CAD and simulation only and had not been built as of December 2026, so nothing here is proven on a field.

**Starting limit, now lifted:** the project was a blind test of AI design, so the only 2026 material allowed was the game manual and FIRST's kickoff files. The team ended that test in December 2026. 2026 robots and other top teams' robots are now fine to study, and this design should be compared with them. Claude's training may include 2026 knowledge, which was disclosed.

## Result
A low robot that passes under the 22.25 in trench, collects in front and shoots backward in three lanes, with a simple low climb. 29.5 x 25 in frame, 21.75 in tall, about 97 lb without battery and bumpers and before small wiring, about 18 to 20 fuel.

Why: fuel was 1 point each and the low climb 10, so scoring rate won. The trench fixed the height. The 32.25 in gap between tower uprights fixed the width, so the robot could lift straight up inside it.

## Mistakes, and what caught them

| Mistake | Caught by |
|---|---|
| Battery trapped under the hopper | The user asking about it |
| Breaker buried, no climber lock, no radio, light or cameras | Audit against the electrical rules |
| Cross tubes through side plates, shaft through a belt, motors into bumpers | Overlap check |
| Intake shafts through side plates when folded | Overlap check in the folded pose |
| Hopper left most fuel stuck | Flow simulation |
| Intake threw fuel back out | Flow simulation |
| Intake joint turned about the wrong axis; limits stuck at zero | Driving the joints and reading positions |
| Duplicate motors after a rebuild | Counting parts |
| First capacity estimate (24) was too high | Overfilling in simulation |
| Every plate vented while about 18 lb under the weight limit, leaving the intake arm weakest | The team, on review |

The pattern: planning on paper gave a sound layout, and every serious error was found by a check that tried to use the robot.

## Prototype order
Hopper floor, then one shooter lane, then intake, then climber. The first two decide whether the archetype survives.
