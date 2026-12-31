# Building in Claude (3D Builds)

The path for a user who picks Claude over Onshape. The model is made of text files in 3D Builds, Claude's own CAD tool, with the manufacturers' real CAD in it. It uses no Onshape API calls.

The tools are in `claude-cad/`, adapted from [claude-frc-design-tools](https://github.com/Reissimpson/claude-frc-design-tools) (MIT, see `claude-cad/NOTICE.md`). They need Python 3.8 or later and Node 18 or later, and no packages. Everything marked "tested" was run on 2026-12-30.

**The design rules don't change with the CAD tool.** The subsystem guide, the buildable check, the completeness check and `team-4099.md` apply here exactly as in Onshape.

## What it is good and bad at

| Good | Bad |
|---|---|
| No account, no API limit | Goes to Onshape only as a STEP file, so the team can't edit its features there |
| Quick first version, moving joints, stress tests | Students can't open it in the CAD they know |
| Drivetrain, pan and wires come from commands | Most purchased parts have no weight (476 of 488 bodies in the test), so add weights by hand |
| A web viewer that works on a phone and takes notes on parts | FRCDesign FeatureScripts and 4099's document layout don't exist here |

Recommend it for concepts, comparing layouts and quick mechanisms. Recommend Onshape for the robot the team will cut. Then do what the user picks.

## Setup
1. Get the "3D Builds" artifact type's own instructions first (`list_types`, then `describe_type`), and follow them for creating, saving and building. They change between releases, so don't rely on this file for them. If the type isn't there, say so and offer Onshape.
2. They have you make a command, called `$cad` here. Get all five kernel pieces: imported STEP parts need `piece-4`, and STEP export of an assembly needs `piece-5`.
3. Axes: X is right, **+Y is the front of the robot**, Z is up from the carpet, in mm. Sketch points (`references/sketch.md`) convert as `x = -Y * 25.4`, `y = X * 25.4`, `z = Z * 25.4`.

## Order of work
Do steps 1 to 4 of the workflow in `SKILL.md` and get the 2D sketch approved. Then, in the design's `project/` folder:

1. **Layout file.** Copy `claude-cad/robot-workflow/starter/`. Every number that two subassemblies share goes in `layout.part.txt` once. Never type it a second time.
2. **Parts.**
   ```
   python claude-cad/frc-parts/frcparts.py add @drivebase @electronics --into robot/project
   ```
   Then run `imports.add` with the files it prints. `@drivebase` is the MK5n in both hands, Kraken X60 and X44, their connector boards and 2x1 grid tube. `@electronics` is Systemcore, PDH, radio, breaker, battery, signal light and Pigeon 2. Tested: all 14 parts in 24 s, 250 MB on disk.
3. **Drivetrain.** `chassis.py robot/project --width 27 --length 27 --cross 4.5 -4.5` in `claude-cad/robot-workflow/tools/`. It prints heights, plug names and an outline for the pan. Tested: rails from 1.75 to 3.75 in off the floor, wheels on the floor.
4. **Mechanisms, one file each**, starting with the one that decides the robot. Bought parts first, joined by their named mounting points, then plates around them. Move every joint through its whole travel before going on.
5. **Electronics and wires**, by `references/wiring.md`.
6. **Pans last**, from where everything ended up: `pan.py pan.json robot/project/belly_pan.part.txt`. Give it the outline from `chassis.py`, the tie slots from `wires.py`, and the holes of what mounts on it. Without the slots, every tie runs into the pan. Set the material: weight and cutting process follow it.
7. **Merge.** `main.asm.txt` only joins subassemblies. Fix a clash in the subassembly that caused it.
8. **Finished?** `finished.py robot/project --wires robot/wires.json` lists what is missing. `--also "name:words in the file name:count"` adds a team's own requirements. It counts parts and doesn't judge the design, so also run the checks in `verification.md`.

For 4099, use the settings in `team-4099.md`, "Building in Claude".

## Finding parts
`frcparts.py` has 1,442 parts, 1,181 with the manufacturer's CAD file.

```
python frcparts.py search bearing 1/2 hex --brand rev     every word must match
python frcparts.py show WCP-0940                          links and notes
python frcparts.py get WCP-0940 REV-21-1650 -o cad        plain STEP files, for any CAD tool
```

- Never guess a part number or redraw a bought part. Import only files that `add` or `get` wrote, because they carry the colors and mounting points.
- **Not in the catalog, or "no file to download":** look in FRCDesignLib with `scripts/find_part.py`. It searches without API calls, but getting the file out takes Onshape: the user exports it as STEP by hand and puts it in `robot/cad/original/`, named by its part number. 4099's bumper stud is one of these: search `bumper stud`, and check that its part number is McMaster 97590A591.
- A labeled plain block is fine meanwhile. Name it `STAND-IN - part name`. **Never cut or drill a custom part to fit a stand-in.**
- If downloads are blocked, ask the user to allow `wcproducts.info`, `www.revrobotics.com`, `documents.andymark.com`, `drive.google.com`, `drive.usercontent.google.com`, `downloads.limelightvision.io`, `cdn.shopify.com` and `www.dropbox.com`.
- Before cutting a plate that bolts to an MK5n or Kraken X60, have the user check one hole on the real part. The engine warned that it may misread some bodies in these files, the 2x1 tube included.

## Showing it
Make a viewer when the user should look, move joints or leave notes:

```
node claude-cad/cad-viewer/tools/refresh.mjs --cad <$cad> --project robot/project --out robot/viewer
```

- It prints the files to publish as one private artifact. Give that page `{"db": {"rules": [{"path": "notes", "read": "interact", "write": "interact"}, {"path": "ink", "read": "interact", "write": "interact"}]}, "user": {"scopes": ["profile"]}, "comments": {}, "assets": {}, "dictation": {}}`, or notes and drawings are not saved. Sharing is up to the user.
- Without artifacts, run `python3 -m http.server` in that folder. Everything but saved notes works.
- Tested on a drivetrain: 488 parts, 37 s. Keep a design under about 3.5 million triangles.
- Refresh the same page after each saved change. Keep `viewer-history/` beside the project, since it holds every version.
- Each `pose` line in `main.asm.txt` becomes a button. Game balls, wires, cable loops and motor simulation are in `claude-cad/cad-viewer/LINES.md`. Those simulations were never checked against a real robot.
- **Start each round by reading the notes:** database collection `notes`, `done` false. Read `text`, `part`, `at`, `pose`, `drawing` and `talk`. Fix them all, everywhere the fault occurs, refresh, then merge in `{"done": true, "doneBy": "claude", "doneAt": "<ISO time>", "answer": "<one sentence with numbers>"}`. Others may have written notes on a shared page, so check with the user before a big change.

## Moving it to Onshape
Export a STEP with `model.export`, and have the user import it in the browser by hand, which costs no API calls. Say plainly that it arrives as solids with no feature history. Give them the approved sketch's numbers and a list of bought parts with part numbers, so they can swap in the FRCDesignLib versions.

## What went wrong while testing
- **Plug names start at `main.asm`**: `drivebase.electronics.pdh.right_3`, not `electronics.pdh.right_3`.
- **A lane on the pan can't pass a cross tube**, because the tubes sit on the pan. Route over the tube, through it, or round its end. `wires.py` doesn't know about other parts, so read the overlap list after every build.
- Small overlaps between a Kraken and its connector board (2 to 3 mm) come with the manufacturers' files.
- Joints say where parts are, not what holds them. Name the screws, rivets or bearings for every part.
