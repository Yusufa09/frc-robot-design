# Building in Onshape through the API

`scripts/onshape_cad.py` already handles everything in this file. Read it before writing new calls or when something behaves oddly. Everything here was observed in December 2026.

## Alternatives
Community MCP servers can also drive Onshape (for example `gpambrozio/onshape-mcp` and `hedless/onshape-mcp`), and Onshape has an official FeatureScript MCP server. None were tested here. If the user has one connected, use it for the building and this skill for the design and checks.

## Access and limits
- The user creates a key under My account > Developer. Read and write is enough. Leave delete off. They paste it into `~/.onshape_keys` themselves. Never print it or ask for it in chat.
- Accepting the API agreement and creating keys are the user's decisions. Ask first.
- Calls per year: 2,500 on a Student or Standard plan. A full robot with rebuilds took about 1,900. Failed calls (4xx, 5xx) do not count. Source: onshape-public.github.io/docs/auth/limits.
- Some endpoints also have their own daily cap. **Reading a studio's feature list is one**: it ran out and asked for a 23 hour wait, while adding features still had thousands left. Save feature ids as you create them (`Studio.save_ids`). When capped, stop and tell the user. Do not route around it.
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
