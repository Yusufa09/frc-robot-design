# 2D sketch before any 3D

One page with the robot at real size, from the side, front and top. The user drags mechanisms through their travel, steps through the positions and types new sizes. It settles pivots, lengths and packaging while a change still takes seconds. **It works for both CAD paths**, needs no Onshape calls, and replaces drawing the side view by hand in step 4 of the workflow.

Use it for a whole robot, or any mechanism that moves. Skip it for a single part, a review or a question.

`node claude-cad/robot-sketch/tools/sketch.cjs`, with Node 18 or later:

| Command | Does |
|---|---|
| `new robot/my-robot.json --name "..." --length 27 --width 27` | A swerve frame with bumpers and electronics to start from |
| `edit robot/my-robot.json steps.json` | Applies edits. Fields and examples: `claude-cad/robot-sketch/DATA.md` |
| `check robot/my-robot.json` | Overlaps, height and reach in every position, and the shot |
| `page out-folder robot/my-robot.json` | A folder that opens in any browser |
| `recipe robot/my-robot.json out.md` | Every step and number needed to draw it again |

## Making one
1. **Limits.** Set `robot` to this season's limits and `src` to the rule numbers. A new sketch starts with the 2026 limits, so replace them.
2. **Pivots first.** One group for each mechanism, with its joint and travel. Then one position for each thing the robot does in a match.
3. **What touches the game piece:** rollers, wheels, arm, release angle. Then the plates and hopper around them.
4. **The game:** the piece at real size, the field element, and the piece's path through the robot. For a shooter, the shot and its goal.
5. **Detail last:** motors, battery, electronics.

Keep it simple: 3 to 5 sizes, straight lines, real arcs. Two finished examples are in `claude-cad/robot-sketch/sketches/`: `dumper-2026` (two joints and a shooter) and `reefscape-2025` (elevator, arm, intake, climber). Copy one and change it when it is close. They are one designer's robots, not 4099's.

## Show it, then stop
Give the page, two lines on why this layout, one alternative, and what is uncertain. **Build nothing in 3D until the user says yes**, unless they said not to wait.

With Claude artifacts, publish `claude-cad/robot-sketch/page/` as one private artifact, with `{"db": {"rules": [{"path": "sketches", "read": "view", "write": "interact"}]}, "sample": {}, "comments": {}, "dictation": {}, "user": {}}`, and write each sketch to the document `sketches/<id>`. The user may have changed it on the page, so read it again right before writing. Notes are in its `notes`: make the change, then set `done: true` and an `answer`. Never set `ok`, which is the user's own approval. Without artifacts, use `page` and send the folder.

## From the sketch to CAD
Take its pivots, lengths and positions as exact. Inches: X forward from the middle of the frame, Y left, Z up from the carpet.

- **Onshape:** the same axes as this skill's Onshape scripts, so the numbers go in as they are. Put them in the team's "Full System Sketch" and derive from it.
- **Claude:** `x = -Y * 25.4`, `y = X * 25.4`, `z = Z * 25.4`, into `layout.part.txt`.

## Limits
- Overlaps come from outlines in three views. A hollow L counts as full. The 3D check still decides.
- The shot has gravity and air drag, but no spin or wheel slowdown. Compare with `frc_math.shot_window()` and a prototype.
- The 2025 and 2026 field sizes came from summaries of the manuals. Check them before relying on one. A new season's field pieces go in `page/field.js`, and its game piece and limits in `page/library.js`.
- Swerve modules are outlines.
