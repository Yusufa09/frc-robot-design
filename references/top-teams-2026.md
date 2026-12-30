# Design habits from top 2026 robots

Taken from what the teams published, not from inspecting their CAD. Game: REBUILT (fuel, a 6.513 in Bump with 15 degree ramps). Copy the reason, not the part: some of these parts need a shop most teams do not have.

**Before using anything here, run the buildable check in `SKILL.md`.** For 4099 use the last column. Those conversions are judgment, not something these teams tested.

Sources:
- **[4414]** world champions: 2026.team4414.com
- **[2910]** finalists, second robot Re-Blitz, and first robot Blitz: binders and posts in chiefdelphi.com/t/521705
- **[254]** media.team254.com/2026/12/c0cb3d22-2026-technical-binder.pdf, page numbers given
- **[1690]** posts in chiefdelphi.com/t/520673
- Results: frc-events.firstinspires.org/2026/CMPTX/playoffs

## Habits worth copying

| Habit | Evidence | How 4099 can do it |
|---|---|---|
| Choose the simple architecture | 2910 replaced its first robot mid-season with an "aggressively simple" one and reached the finals. 254 picked a wide fixed shooter over a turret because it is simple and fast (p. 21) | Directly. Prefer fewer mechanisms over a clever one |
| Leave room to iterate | 2910 could not fix the first robot because it was too integrated. Rebuild gearboxes accept several ratios without new plates | Directly. Add hole patterns for two or three ratios while cutting the plate |
| Gear swerve for acceleration, not top speed | 254 R1 with an 11T pinion, about 12.5 ft/s (p. 12). 2910 moved from R2 to R1 for lower current. 4414 runs 7.67:1 on its own modules. 1690 started fast, then changed mid-season and called it much more agile | Start an MK5n at R1 unless the cycle distances say otherwise |
| Keep wheel tread fresh | 254 runs molded spike wheels (p. 12). 1690 switched to spikes and says their condition has a massive effect on grip | Buy, and plan spares |
| Make the intake survive hits | 2910's four-bar had polycarbonate linkages that snapped; the rebuild used aluminum, a slap-down arm and a 2x2 tube "bash bar" over the roller. 254 found it needed a strong beater bar tied to the side plates (p. 21) | The team has used thin polycarbonate intake sides, so ask how they held up, and compare aluminum arms from 1/4 in plate, doubled with standoffs if one is not enough, and a bolted 2x2 or 2x1 tube bar. See the exclusions for their exact parts |
| Power the whole ball path | 2910 replaced a passive polycarbonate floor with a powered one, and added a powered lower intake roller to collect at full speed | Directly. Agrees with our flow simulation |
| Feed with belts or rollers, but keep it smooth | 254 used eight rubber-backed 5 mm HTD belts, lighter than rollers (p. 15, 21). 2910 used ten powered 1.25 in rollers and reports a sustained maximum of 34 balls per second | Both use stock belts, tube and printed pulleys. Prototype the one that packages better |
| Let the intake empty the hopper | 254 and 2910 both retract the intake to push the last balls into the shooter | Directly |
| Add flywheel inertia | 254: steel flywheel geared up 52:14 from the roller (p. 17). 2910: flywheel at 6.7:1 | Buy it, as the team has done before. Check the rated speed first |
| Cut friction at the fast end | 1690 puts 3 mm GT2 belts, large pulleys or gears on the first stage. 2910 found chain ran freer than belt on its feeder | Both are stock. They disagree on belt against chain, so spin-test on your parts |
| Make gear and pulley pairs share one plate | 1690: both ends located by the same plate, close to the base of the shaft, with the motor boss held tightly | Ideal for flat plate. Bore the boss and bearing holes in one setup |
| Put a smooth skin under the robot | 254: 1/16 in UHMW under an aluminum pan (p. 12). 2910: polycarbonate under the chassis | The team's ordered steel bellypan does this job. Keep its underside free of screw heads and edges that catch |
| Keep service parts reachable | 254: battery at the front under a hinged floor, main breaker on a module (p. 12). 2910 requires key electronics reachable within 30 seconds | Directly. Make it a requirement in step 1 |
| Block CAD first | 4414 models power transmission and critical geometry exactly, leaves plate shapes simple, and builds final parts on top of the blocks | Directly. Fits step 4 of the workflow |
| Build a rough robot early | 254 built an AlphaBot in 2 weeks to test the architecture and give software a robot (p. 20) | If budget and people allow. Ask |

## Do not copy these parts for 4099

| Their part | Why it is out | Use instead |
|---|---|---|
| 0.6 in billet intake plates with partial-depth pockets [2910] | Thicker than 1/4 in stock. 2910 says the thickness only came from the stock it had on hand | Two 1/4 in plates with standoffs |
| Welded beater bar and tab-and-slot welded hopper floor [254, p. 13, 15] | Welding is not on the shop list | Bolted or riveted tube, plates and gussets |
| Titanium rack and kicker plates [254, p. 13] | Not in stock | 1/4 in aluminum, or change the geometry to lower the load |
| Bent C-channel and bent aluminum guards [4414], sheet metal brackets with PEM nuts [2910] | Bending and pressing are not on the shop list | Flat plate, tube, stock angle or printed parts |
| Copper flywheels and mass discs [4414] | Not in stock | Bought brass or steel flywheel |
| Custom swerve modules [4414], module lowering blocks [2910] | Custom drivetrain machining | Stock MK5n |
| Carbon fiber tube frames [254, p. 14, 15] | Not on the shop list, and cutting it needs dust control | Aluminum tube |
| Silicone-sleeved thin-wall rollers [254, p. 13, 16, 17] | Cutting tube is fine, but bearing seats and end plugs may need a lathe | Stock tube with bought or printed hubs |

If the team says it can now do one of these, or has a sponsor who can, update `references/team-4099.md` and drop the row.

## Not covered yet
- 1323, 4065 and 1538, the other three champions. No published binder found.
- Real part thicknesses and hole patterns: 2910 and 1690 released CAD, but it was not opened for this file.
