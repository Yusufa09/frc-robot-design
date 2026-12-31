# Electronics and wiring

How to place electronics and route wires, in either CAD tool. Unless a source is given, this is one designer's method from Reissimpson's skill, marked **[R]**. **No robot has been wired from it yet**, so call results model checks. A manual or manufacturer's guide beats it.

## What has to fit
Reserve space for all of it in the layout, because it is what gets left out most.

- **Controller:** Systemcore, required in 2027. [doc: firstinspires.org/community-blog/2026-systemcore-pricing-and-availability] It doesn't power servos directly, and relays are off the approved list. [part 2]
- **One main power distribution device**, with a spare slot or two. The Thrifty PowerHub is newly approved. [part 2] 4099 uses the REV PDH.
- **Battery** with its connector, and a **120 A main breaker** reachable from outside.
- **Radio**, lights visible. A VH-109 V2 is out, and V1 and V1.5 stay supported. [part 2] The catalog's model is the V1.5, so measure a V2 before making its mount.
- **Robot signal light**, visible.
- **Gyro** near the robot's center, mounted solidly. An absolute encoder on each swerve module.
- **Every power and CAN wire.** Both ends of each CAN bus terminated. CANivore may add buses in 2027 only. [part 1]
- Often: cameras that see past every mechanism, game piece sensors, and an encoder or hard-stop zeroing on each pivot and elevator.

**2027 motor cap: 18 motors.** Swerve uses 8, which leaves 10. [part 1] 2910 ran 20 in 2026, down from 21 [t/521705/47], so a copied 2026 layout may need motors combined. Count them at the sketch.

Sources: [part 1](https://www.firstinspires.org/community-blog/2026-event-robot-rule-preview-for-2027-season-part-1) and [part 2](https://www.firstinspires.org/community-blog/2026-event-robot-rule-preview-for-2027-season-part-2) of the 2027 rule preview. **Both are drafts: check the 2027 manual.** `[t/N/P]` is chiefdelphi.com/t/N/P.

## Placing it
- Battery low and near the middle, with a straight way out. Hold it from above with a small lip and quick-release pins. [R]
- No device should need a mechanism removed to reach it. Keep the controller's ports open, and about 30 mm clear in front of every plug. [R]
- Battery cable is stiff, so its bend often decides where the breaker goes. [R]
- Reissimpson hangs electronics upside down under a pan on top of the rails. 4099's layout is a steel bellypan and brainpan: keep that unless the team asks.

## Wire sizes

| Breaker | Smallest wire (2026 rule R622, Table 8-4) | Usual bend radius [R] | Least bend radius [R] |
|---|---|---|---|
| Main, battery leads | 6 AWG as drawn by the tool. Check the manual | 28 mm | 24 mm |
| 31 to 40 A | 12 AWG | 12 mm | 7.8 mm |
| 21 to 30 A | 14 AWG | 10 mm | 6.6 mm |
| 6 to 20 A | 18 AWG | 8 mm | 4.2 mm |
| CAN pair | Signal | 7 mm | 3 mm |

If a bend is too tight, move the lane or the port. Don't lower the limit.

## Order of work [R]
1. **Connection list:** from, to, gauge, breaker, plug at each end. Add up breaker slots and the CAN order here.
2. **Real plugs first.** Every wire ends in a plug that is pushed into something. Take ports from the part's own model.
3. **Lanes:** a few shared straight runs along X or Y, flat on a pan, rail or plate, past things to tie to. Keep them off mechanisms, cameras, screw heads and the battery's path.
4. **Cables into lanes**, in an order that avoids crossings.
5. **Openings, edge guards and ties last**, then the pan's cut-outs around them.

## Holding wires [R]
- A tie at least every 100 mm, never more than 150 mm of free wire, one close to every plug and both sides of every joint. Clamp near motors, where vibration breaks crimps.
- **Tie to what is already there. No printed part just to hold a wire.** In order: two holes a tube already has, round a standoff or rib, two slots in an existing plate, round another tied cable, and only then a printed holder.
- Tie slots are 1/8 x 3/16 in with round ends, long way along the wire, at least 3 mm from any other opening.
- Every edge a wire crosses gets a grommet or guard. Every opening passes its largest plug.
- **At a pivot**, run the cable along the pivot's axis through a hollow tube, clamped both sides, so it twists instead of stretching. Otherwise leave a loop between two ties. Step the joint through its full travel.
- An elevator takes a small cable chain. This has only been drawn as a stand-in.
- The battery, any motor and any cover must come out without cutting another mechanism's ties.

## Laying them in Claude
`wires.py` routes the cables, sets bends, adds ties, and prints lengths, weight and tie slots for the pan:

```
python claude-cad/robot-wiring/wires.py robot/wires.json robot/project
{"lanes": {"left": {"from": [-137, -150, 44.45], "to": [-137, 250, 44.45]}},
 "cables": [
  {"name": "FL drive", "kind": "power", "awg": 12, "breaker": 40, "from": "drivebase.electronics.pdh.right_10",
   "lanes": ["left"], "to": "drivebase.chassis.drive_fl.power"},
  {"name": "CAN 1", "kind": "can", "from": "drivebase.electronics.controller.can_0", "lanes": ["left"], "to": "drivebase.chassis.drive_fl.can_a"}]}
```

- Set each lane's `sheet` to the pan's thickness in mm. The default is 3.175.
- Plugs: PDH `right_1` to `right_10`, `left_1` to `left_10`, `battery_left`, `battery_right`, `can`. Systemcore `power`, `can_0` to `can_4`, `rsl`, `ethernet`. Radio `power`, `ethernet_a`, `ethernet_b`. Battery `terminal_a`, `terminal_b`. Breaker `stud_a`, `stud_b`. Kraken with its board `power`, `can_a`, `can_b`.
- Battery leads are kind `plus` or `minus`, 6 AWG, with no lane.
- Keep going until it prints no FIX line. Then build with `show_wires` at 1 and read the overlap list. A wire ending about 2 mm inside its own plug is right.
- Red goes to plus at both ends. The tool handles the PDH. Compare the other end with the real plug, and use `{"port": "...", "swap": true}` to turn a pair.
- It doesn't draw moving loops, grommets, guards, ring terminals or Ethernet.

In Onshape, model the devices, the lanes' clearance, openings and tie slots. Full wires cost many API calls, so ask before drawing them.

## Checks
Report each as pass, fail or not checked:
1. Every row of the list is drawn, with both ends in a plug, and plus and minus match.
2. No wire runs into a part in any position, and no bend is under its limit.
3. No free stretch over 150 mm, except battery leads.
4. The largest plug fits every opening, and every crossed edge is guarded.
5. Wire weight is in the robot's total. Allow about 6 lb for wires and connectors until it is known. [R]
