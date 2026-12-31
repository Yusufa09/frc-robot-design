# General FRC design guide

Basis for each number is in brackets: **[CAD]** measured from vendor models, **[doc]** a published source, **[calc]** calculated, **[judgment]** a rule of thumb worth testing.

## Contents
1. Choosing an archetype  2. Packaging  3. Swerve and frame  4. Motors, belts, chain, gears  5. Materials  6. Ball mechanisms  7. Climbers  8. Reference numbers from a champion-level robot

## 1. Choosing an archetype
To compare types of mechanism, with what worked and failed for other teams, use `subsystems.md`. This file is for layout and sizing. For fasteners, shafts, pivots and service access, use `detailing.md`.
- Rank actions by points per second including travel, not by points each.
- Look for field gaps that force a size: low passages, gaps between climbing uprights, ramps. One such gap can settle height or width.
- Match the shape to the cycle. If the robot collects facing one way and scores facing the other, putting the intake and shooter on opposite ends lets it do both without turning.
- When height is capped, storage is capped. Then throughput matters more than capacity.
- Name the fallback: what does the robot do if defenders block its only route?

## 2. Packaging
- Use one origin: floor at z = 0, center of the frame at x = y = 0. Model every part there and assemblies fall into place.
- Side plates flush with the inside of the frame side tubes leave a 1 in bay on top of each side tube. Belts, chain and gears fit there, still inside the frame. Two belt planes fit if pulleys are 0.5 in wide overall. [CAD]
- Mounting plates straight to the frame tubes avoids gussets and gives a direct load path.
- Kraken output shafts reach about 1.47 in past the mounting face. In a 1 in bay behind a 1/4 in plate that is too long: space the motor inward or trim. [CAD]
- The floor under a hopper is set by the swerve modules, not by the frame.
- Leave a straight path out for the battery before filling the middle with electronics.

## 3. Swerve and frame
MK5n [doc: swervedrivespecialties.com/products/mk5n-swerve-module and its Layout Drawing REV 1]:
- Top of the module 6.17 in above the floor with screws, 5.94 in without.
- Measured from the outer frame corner, it takes 7.50 in along one side and 5.00 in along the other. The mounting flanges reach 6.25 in along both.
- It comes in mirrored A and B layouts, so adjacent corners differ. Order and model both.
- Wheel center is about 2.6 in in from each outer edge. [scaled from the drawing, not a printed dimension]
- Bottom plate is 1.44 in above the floor. The main plate sits on top of the frame tube at 3.75 in, so a 2 in tall tube has its bottom at 1.75 in.
- Steering needs a Kraken X44. Drive can be a Kraken X60, NEO or NEO Vortex.
- Drive ratios R1 7.03, R2 6.03, R3 5.27. Free speed with a Kraken X60 on FOC: 14.4, 16.8, 19.2 ft/s.
- About 5.9 lb each, ready to run.
- Ramps: Team 254 says standard MK5n modules with 2 in tall rails cross the 2026 Bump (6.513 in tall, 15 degree ramps) well enough. [doc: 254 2026 binder p. 12; 2026 manual section 5.5] The clearance formula below assumes nothing scrapes, so it is stricter than that. Test other ramps with the real model. A riser kit raises the chassis 1 in. [doc: andymark.com/products/sds-mk5-riser-kit]

MK4n, from the vendor-library model with 4 in wheels [CAD]. **The two floor heights here are suspect:** they are exactly 1 in below the MK5n's, while SDS says its modules share one frame-to-floor height. Remeasure before using them. The ridge result below is doubtful for the same reason:
- Top of the module 6.8 in above the floor. Highest near the wheel, lower over the motors.
- Measured from the outer frame corner, it takes 9.0 in along one side and 6.7 in along the other, so opposite corners differ. Check both.
- Wheel center is 2.6 in in from each outer edge.
- Bottom plate is 0.44 in above the floor, frame tube bottom 0.75 in.
- **It cannot cross a 15 degree, 6.5 in tall ridge**: the housing hits first. Test ramps with the real model before promising it. The clearance needed at the peak is about 2ab/L x tan(slope), for wheels a and b from the peak and wheelbase L. [calc]

Frame tubes: 2x1 in, 1/8 in wall for the outer frame, because of collisions. [doc: FRCDesign materials page] A belly pan riveted under both cross and side tubes squares the frame.

## 4. Motors, belts, chain, gears
- Kraken X60: mounting holes on a 2.0 in circle, #10, 60 degrees apart. Pilot boss 0.75 in. Body about 1.2 in radius, 2.9 in long. [CAD]
- Kraken X44: mounting holes on a 1.375 in circle, 30 degrees apart. Same boss. Body 0.87 in radius with a lug to 1.0 in. [CAD]
- HTD 5 mm belts: use `belt_center()` to get spacing for a stock belt. Never pick the spacing first and hope.
- #25 chain usually will not land on a whole even link count, so plan a tensioner or turnbuckle.
- 20DP gears: center = (N1 + N2) / 40 in. An 8T pinion sold as "10T center distance" counts as 10.
- 1/2 in hex measures 0.577 in across corners. A rotating hex shaft needs a bore over 0.60 in, or a bearing.
- Common bearing: 1.125 in OD, 0.31 in wide, flange about 0.06 in proud. The flange can hit a pulley beside it.
- To reverse a roller, mesh two equal gears and take the second belt from the idler. `third_point()` places it.
- Pulling fuel or any ball between a top and bottom roller needs them turning opposite ways.

## 5. Materials
From FRCDesign's materials page [doc: frcdesign.org/design-handbook/structure/materials]:
- 1/16 in aluminum for light supports and pans, 1/8 in for structural plates and gussets, 1/4 in for high loads.
- 1/4 in polycarbonate for parts that take hits outside the frame. For intake arms and linkages compare aluminum first: Team 2910's polycarbonate linkages snapped in a 2026 match and it rebuilt them in aluminum. [doc: chiefdelphi.com/t/521705, post 17] Keep threadlocker away from polycarbonate.
- 6061-T6 for most parts, 7075 for high loads.

### Venting (lightening pockets)
**Only vent to fix a weight problem, and no more than needed.** This is a rule from an experienced team, and the numbers agree. An unvented plate is stronger, stiffer, faster to cut and easier to add holes to later.

1. Model every plate solid.
2. Total the weight, with allowances for wiring, hardware and changes during the season.
3. If it is under the limit, stop. Do not vent.
4. If it is over, vent the heaviest, least loaded plates first, a little at a time, and re-weigh after each.
5. Leave intakes, arms, hooks and anything outside the frame solid until there is no other choice. They take the hits and save the least.

Openings for wires, tools, sensors or seeing a mechanism are fine. Make them where they are needed, not as a pattern.

What venting did on the worked example, which was about 18 lb under the limit and did not need it [calc, in-plane only]:

| 1/4 in plates | Saved per pair | Safety factor, solid to vented |
|---|---|---|
| Polycarbonate intake arms, 150 lb frontal hit | 0.9 lb | 3.5 to 1.4 |
| 6061 hopper sides, 150 lb intake hit | 4.7 lb | 24 to 12 |
| 6061 main side plates, 150 lb push | 5.8 lb | 12 to 6.7 |

The two 6061 rows were run before `plate_fea.py` moved from a 40 to a 35 ksi yield, and the yield they used was not recorded. If it was 40, multiply them by 0.875. TBD until rerun.

The arms lost most of their strength for less than a pound. If a robot really is overweight, 0.24 in ribs and 0.42 in edges kept the two aluminum plates above 6. Try thinner plate too, since it may save the same weight with less machining.

Intake arms are the first thing to break: check them for a frontal hit, and make spares.

## 6. Ball mechanisms
Simulated with assumed friction for a 5.9 in, 0.47 lb foam ball. Treat as design direction, not guaranteed rates.
- **Floor:** slope it toward the exit, about 0.11 in per inch, and power it all the way. Flat belts beat rollers because there are no valleys. Results: three powered rollers followed by an unpowered panel passed about 20% with lane dividers in place. A fully powered roller bed without dividers passed about 90%. A sloped belt floor passed 100% in both setups. The unpowered section does the most damage.
- **Lanes:** dividers sort balls for a wide shooter but are where they stall, so keep the floor moving under them.
- **Over-bumper intake:** the first roller sits low and well outside the bumper so it pushes the ball up instead of squeezing it down. Collection ranged from about 80% to nearly 100% as it moved less than an inch, so make it adjustable on the prototype.
- **Speed:** 5 m/s roller surface speed collected as well as 7 and threw fewer balls back.
- **Compression:** 0.4 to 0.5 in was assumed for a foam ball. Prototype it.
- **Shooter:** with one driven side, ball speed is half the wheel surface speed. Whether you get backspin or topspin depends on which side of the ball the wheel is. A low robot that turns the ball upward from a flat feed gets topspin.
- **Hood:** pivot it on the flywheel shaft. Clearance never changes, and a belt from that shaft can drive a roller on the hood.
- Get hood angles and speeds from `shot_window()` over the whole shooting range before fixing the hood travel.

## 7. Climbers
- Lift straight up through a hook near the center of gravity, or the robot swings and drags.
- Check what the bar passes through as the robot rises: it can hit the robot's own top.
- Hook depth, height limit and bar tolerance fight each other. Work out the stack in numbers.
- Winch torque is small on a small spool. Holding with no power is the real problem: use a ratchet with a powered release.

## 8. Reference numbers from Team 254, 2025
[doc: media.team254.com/2025/09/985607eb-2025-Tech-Binder-254.pdf, pages 12 to 18]
- 29.5 in square frame of 3x1x1/8 in tube, 1/8 in belly pan 5/8 in off the floor, 18 motors.
- Elevator of 2x1x1/16 in tube, two Kraken X60s at 11:50, about 52 in in 0.3 s.
- Intake plates of 1/4 in polycarbonate and 1/4 in aluminum, roller surface about 15 ft/s, deploy in 0.15 s.
Some of their parts are welded or billet, so convert to what the team can make.
