# Building in Onshape through the API

`scripts/onshape_cad.py` already handles everything in this file. Read it before writing new calls or when something behaves oddly. Everything here was observed in December 2026.

## Alternatives
Community MCP servers can also drive Onshape (for example `gpambrozio/onshape-mcp` and `hedless/onshape-mcp`), and Onshape has an official FeatureScript MCP server. None were tested here. If the user has one connected, use it for the building and this skill for the design and checks.

FRCDesign is also building its own plugin for AI agents, with part search and assembly checks. It was not released as of 2026-12-29 (the source is in `skill/` of github.com/frcdesign/FRCDesignApp). If `frcdesign/agent-plugin` exists when you read this, tell the user about it.

## Starting from the 2D sketch
Take pivots, lengths and positions from the approved sketch (`references/sketch.md`) as exact. Its axes match these scripts: inches, X forward, Y left, Z up from the carpet.

## Finding purchased parts
MKCad is no longer maintained. **FRCDesignLib replaced it**, and `scripts/find_part.py` searches it without using any Onshape API calls.

1. Look for the part: `python find_part.py mk5n`, or by part number, size or vendor.
2. See what can be chosen: `python find_part.py --options "SDS MK5n"`.
3. Insert it: `assembly.insert([part("SDS MK5n", side="B", at=(x, y, z))])`. Put everything into one `insert`, since up to 40 parts cost one call.
4. **Check the origin and direction** before trusting the position. They differ from part to part.
5. If the part is not there, look in the second catalog: `python claude-cad/frc-parts/frcparts.py search ...`, then `get` for the manufacturer's STEP. The user can import it in the browser without API calls. Otherwise use a link from the user or ask. Never invent one. A plain block is fine if it is labeled a mockup.

Use `assets/cots_parts.json` only to match the exact versions on the team's 2025 offseason robot. Look parts up as they are needed and do not copy the library: Onshape's terms forbid bulk collection.

Tested live on 2026-12-29: MK5n A and B, SystemCore, bumper stud and nut, brass flywheel, Kraken X44, MAXPlanetary and Stealth Wheel all arrived with the options asked for.

**MK5n origin** [CAD]: z = 0 is the top face of the frame tube, 3.75 in above the floor. The mounting flange matches an origin 0.5 in in from both outer faces, at the corner hole. Side A reaches toward -x and +y from there. Turn it for the other corners, and check the first one in a picture.

## FRCDesign FeatureScripts
`scripts/frc_features.py` adds these as normal editable features, one call each. All 20 were run and measured on 2026-12-29. `python frc_features.py robotGear` lists a feature's settings.

| Feature | Use it for | Checked result |
|---|---|---|
| `robotFrame` | Punched tube along a sketch line, by vendor and wall | 20 in of WCP 2x1x1/8: size, 312 hole openings and volume exact |
| `robotNutStrip` | Nut strip along a line | 1/2 in WCP #10-32, 4 in |
| `robotShaft` | Vendor shaft from a point | WCP 1/2 in rounded hex, 10 in, 0.541 in across |
| `robotSpacer` | Spacers | 1/2 in hex, 0.75 in OD |
| `robotGear` | Spur gears, pairs, racks, bevels | 36T and 18T: right diameters, 1.35 in apart |
| `robotPulley` | HTD, GT2 and RT25 pulleys | 24T HTD: 1.459 in OD |
| `frcBeltCalculator` | Belts, simple or many pulleys | 100T on 18T and 36T fits the `belt_center()` spacing |
| `robotBeltTuner` | How far to move a tensioner | 0.186 in, the same by hand |
| `robotBearing`, `robotBushing` | Cuts the bore and adds mate connectors | 1.125 and 0.75 in bores |
| `robotBearingHat` | Bearing retention and its screw holes | 2 in centers, in both parts |
| `robotFillet` | Dogbone corners for a router bit | Four 1/8 in corners |
| `quickRib`, `robotLighten` | Ribs, then pockets | Pockets, walls and hole rings right |
| `robotGrid` | Hole grid on a face | 64 holes on 1/2 in spacing |
| `robotSplineProfile`, `robotPrintAdapter` | SplineXL and hex-insert bores | Cut into the hub as asked |
| `primitive`, `multiExtrude`, `multiRevolve` | Quick solids; touching regions stay separate parts | Volumes exact |

What went wrong while testing, so you do not repeat it:
- **A setting left out is missing, not default, and the feature fails.** 19 of 21 failed this way at first. `custom()` now sends them all.
- **The dialog does not run through the API.** Set hole sizes, `holeStart` and switches such as `flanged` to match the part.
- **Do not copy settings from the source on GitHub.** The released belt, pulley and others are older and have different ones. The asset file holds the released settings.
- `robotBearing` and `robotBushing` do not make the bearing. Insert it with `find_part.py`.
- Spacers, gears, pulleys and hats come out as Onyx. Set the real material.
- `robotLighten` reports "Weight reduced by 100%". It was really 71%, so measure it. The rule on venting only when overweight still applies.
- `robotBeltTuner` refuses simple belts. Use `beltMode="COMPLEX"`.
- `robotFrame` starts its holes 0.5 in from the end unless told otherwise. 4099's tubes start at 0.3125 in, so set `holeStart=.3125` to match them.
- Assembly Mirror failed every time and is left out.
- One evaluate call can measure every part in a studio. Use it once at the end instead of one call per part.

## Access and limits
- The user creates a key under My account > Developer. Read and write is enough. Leave delete off. They paste it into `~/.onshape_keys` themselves. Never print it or ask for it in chat.
- Accepting the API agreement and creating keys are the user's decisions. Ask first.
- Calls per year: 2,500 on a Student or Standard plan. A full robot with rebuilds took about 1,900. Failed calls (4xx, 5xx) do not count. Source: onshape-public.github.io/docs/auth/limits.
- Some endpoints also have their own daily cap. **Reading a studio's feature list is one**: it ran out and asked for a 23 hour wait, while adding features still had thousands left. Save feature ids as you create them (`Studio.save_ids`). When capped, stop and tell the user. Do not route around it. The yearly count is at cad.onshape.com/user/developer: read it before a big job, and set a cap.
- Without delete permission, old tabs cannot be removed. Rename them `OLD - do not use` and tell the user.
- Onshape's terms forbid automated collection from public documents. Use parts the user already has, not a crawl of a library.
- Work in new private documents. Do not edit the team's files unless asked.
- The user may be dragging parts in the same document. If a pose changes on its own, check the document history before assuming a bug.

## Before spending calls
Set `onshape_client.DRY_RUN` to a function that returns a fake feature id and run the whole script offline. This catches bad geometry and typos for free. Run at most three or four scripts at once.

## Geometry
- Front plane: sketch x is world x, sketch y is world z, and the normal points to **-Y**. `Studio.yplate` hides that.
- Sketch regions that share an edge become one body. Draw a wall box as one outline with a hole.
- Extruding with inner loops filtered leaves holes open, so profile, holes and pockets can share one sketch.
- Parts are listed in creation order, which is how names are matched to them.
- These sketches are exact but have no constraints. Say so: a student cannot drag a dimension to resize them.
- `punched_tube` uses the real Tube Converter FeatureScript. Its holes start 0.313 in from each end, every 0.5 in, with three rows on the 2 in face. Match bolt holes to that.

## Materials and names
The whole batch fails if one material is not accepted. `assets/materials.json` holds five that work. Weight in the bill of materials is reliable; asking for one purchased part's mass can return zero.

## Assemblies
- Insert many parts per call with `transformedinstances`. Transforms are row-major with meters.
- Other documents can only be inserted from a version, and stay pinned to it. Release a new version and re-insert after changes.
- **Composite parts are hidden by default.** Many motors and wheels are composite. Always list with `includeNonSolids=true`, or groups will miss them and rebuilds will leave duplicates.
- Part ids repeat between documents. Match the document id too.
- Purchased parts need their own axis and origin checked. `cots_parts.json` includes measured boxes for some. Kraken motors: the mounting face is at z = 0 and the shaft points +z.

## Joints
- A group cannot hold parts inside subassemblies. Give each subassembly one connector at the robot origin, owned by a fixed part, and fasten those together. Then ground one to the assembly origin.
- A connector placed on a sketch point points along **world Z** whatever plane the sketch is on. For a shaft along Y, turn it 90 degrees about X (`axis_y=True`).
- Limits need the numeric SI `value` as well as the text. With text only, both limits become zero and the joint will not move.
- Put moving parts and fixed parts in separate groups, then join the groups with one mate.
- Finish with `Assembly.pose()` and check real transforms.

## Pictures
`picture()` saves a transparent PNG that looks black in some viewers. Flatten it onto white before showing it.
