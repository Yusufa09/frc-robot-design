# Where this folder comes from

The tools here are from [claude-frc-design-tools](https://github.com/Reissimpson/claude-frc-design-tools) by Reissimpson, at commit `32d49d2`, under the MIT license in `LICENSE`. `references/sketch.md`, `wiring.md`, `printed-threads.md`, `detailing.md` and `build-claude.md` adapt its skills.

The license doesn't cover the manufacturers' CAD files that the catalog links to. Each manufacturer's own terms apply, so don't commit those files.

## Changed here

| File | Change |
|---|---|
| `robot-workflow/tools/pan.py` | Weight and cutting process follow the material. It used aluminum's density for every pan |
| `robot-wiring/wires.py`, `places.py`, `robot-workflow/tools/chassis.py` | Plug names in examples and output start at `main.asm`, as the tool needs. A wrong name gives a message instead of a crash |
| `robot-workflow/tools/finished.py` | `--also` adds a team's own requirements. A bumper cutout no longer counts as a bumper |
| `robot-workflow/starter/bumper_cutout_4099.part.txt` | New: Team 4099's bumper mounting plate, from the team's CAD |
| `printed-threads/` | The two cutter files, taken out of the thread skill's text |

Left out: the skill files (their content is in `references/`), the spreadsheet copy of the catalog, and the written-out example sketches, which `sketch.cjs recipe` makes again.

To update, compare the original repository with the commit above, and keep the changes in this table.
