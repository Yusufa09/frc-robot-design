# Checking a design

Run these in order. The early ones are cheap and can change everything. In Claude, use the build's own overlap list, poses, `sim.stress` and measurements in place of `assembly_check.py`, and read `build-claude.md`. The questions are the same.

## 1. Function, before detailing
- **Flow:** `ball_flow.py`. Compare designs with the same seeds. If results look too bad, suspect the simulation too: overlapping starting balls and wrong friction both faked failures here. Friction in MuJoCo takes the larger of the two surfaces unless a geom has priority.
- **Shots:** `frc_math.shot_window()` for the nearest, middle and farthest positions.
- **Field fit:** sweep the real robot shape over ramps and through gaps. Do not trust the frame outline.

## 2. Geometry
1. Export the full assembly once and run `assembly_check.py check` with a pose for every mechanism.
2. In each pose, read "moved N parts" and the extent. Purchased parts have vendor names, so a name filter leaves motors and screws behind. Use an `inside` box.
3. Read the "expected by name" list too. Those pairs are sorted by name alone, so a gear buried in the wrong gear lands there. A large volume, or one that grows in a pose, is a real collision until you have looked.
4. Test removal of the battery and anything serviced between matches, with the access panel open and closed. The closed test should fail; if it passes, the test is not working.
5. Compare the count of parts in the assembly with the count you meant to insert.
6. Real overlaps under about 0.01 cubic inch are usually hex bores or latches in slots. Look before ignoring them.

Then check the rules: perimeter, height in every pose, extension, start overhang, weight.

## 3. Strength
- `plate_fea.py` on plates that carry climbing, collision or belt loads. Hand-check one part so a units mistake cannot hide.
- Use 1.5x on climbing loads for jerk, and 150 lb for a hard hit on a side plate or intake. [judgment]
- Shafts and teeth: `hex_shaft_ksi()` and `lewis_ksi()`.
- Say what this leaves out: side hits, joints, fatigue, frame twist.

## 4. Weight and balance
- Read mass per part from the bill of materials. A total alone hides parts with no material.
- Compare the center of gravity with the climbing bar and the wheelbase, with the intake both in and out.
- Add an allowance for wiring and hardware and say how big it is.
- Venting decisions belong here, after this total, never before it. Under the limit means no vents.

## 5. Motion
Drive every joint through its range in the final assembly. Confirm that the right parts moved, in the right direction, that the frame stayed still, and that the limits stop it. A status of OK proves none of this.

## 6. Service and completeness
Write the steps to take out any single motor, the intake, the battery, the bumpers and a swerve module (`detailing.md`, section 9). Then run the ten-point review in `detailing.md`, section 10, before showing the design.

## 7. What only a prototype can answer
Ball compression, jamming, shot consistency and grip. Write these as tests with a pass mark, ordered by how much of the robot depends on them.
