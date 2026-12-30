"""Find solid overlaps in an exported assembly, in every mechanism position, and test part removal.

  python assembly_check.py export  DID WID ASSEMBLY_EID out.gltf      (3-6 API calls)
  python assembly_check.py check   out.gltf [checks.json]

checks.json (inches, degrees):
{"ignore": [["Shaft", "Hub|Gear|Pulley"]],                       extra pairs that are meant to touch
 "poses":  {"intake up": [{"match": "Intake", "rotate_y": 95, "about": [12.4, 8.0]}],
            "climb":     [{"match": "Hook|Climb Tube", "translate": [0, 0, 8]}]},
 "remove": {"battery out the top": {"part": "Robot Battery", "to_z": 24, "without": "Hatch|Strap"}}}
rotate_y is positive toward +z for parts on the +x side.
A step can also use "inside": [[x0,y0,z0],[x1,y1,z1]] to move every body that lies wholly in that box. Use it for
mechanisms: motors, pulleys and screws have vendor names, so a name pattern alone leaves them behind.
Pairs that normally touch (EXPECTED below, plus "ignore") are matched by name only, so they can hide a real collision.
They are listed separately with their volumes: read that list too.
Needs numpy and manifold3d.
"""
import base64, json, math, re, sys, time
import numpy as np

EXPECTED = [("Shaft|Stub|Shoulder|Screw", "Hub|Wheel|Gear|Pulley|Sprocket|Bearing|Spool|Flange|Pinion|Collar|Spacer|Washer"),
            ("Belt|Chain", "Pulley|Sprocket|Roller|Hub"), ("Gear|Pinion|Sector", "Gear|Pinion|Sector"), ("Bearing", "Plate|Arm|Side"),
            ("screw|Rivet|Locknut|Dowel", "Plate|Tube|Arm|Bracket|Pan|Plug|Standoff|Spacer|Motor|Shaft|Hub|Washer|Locknut|Support|Guide|Side|Doubler|Guard|Hook")]


def export(did, wid, eid, out):
    from onshape_client import api
    t = api("POST", f"/assemblies/d/{did}/w/{wid}/e/{eid}/translations", {"formatName": "GLTF", "storeInDocument": False, "resolution": "medium"})["id"]
    for _ in range(20):
        time.sleep(6); q = api("GET", f"/translations/{t}")
        if q["requestState"] != "ACTIVE": break
    if q["requestState"] != "DONE": raise RuntimeError(q.get("failureReason"))
    open(out, "wb").write(api("GET", f"/documents/d/{did}/externaldata/{q['resultExternalDataIds'][0]}", raw=True))


def load(path):
    """[(name, vertices in inches, faces)] in assembly coordinates (z up)."""
    j = json.load(open(path)); buf = [base64.b64decode(b["uri"].split(",", 1)[1]) for b in j["buffers"]]
    kind, width = {5126: np.float32, 5125: np.uint32, 5123: np.uint16, 5121: np.uint8}, {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}

    def data(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; n, dt = width[a["type"]], np.dtype(kind[a["componentType"]])
        off, st = v.get("byteOffset", 0) + a.get("byteOffset", 0), v.get("byteStride") or dt.itemsize * n
        if st == dt.itemsize * n: return np.frombuffer(buf[v["buffer"]], dt, a["count"] * n, off).reshape(-1, n)
        return np.stack([np.frombuffer(buf[v["buffer"]], dt, n, off + st * q) for q in range(a["count"])])

    def matrix(n):
        if "matrix" in n: return np.array(n["matrix"]).reshape(4, 4).T
        M = np.eye(4)
        if "rotation" in n:
            x, y, z, w = n["rotation"]
            M[:3, :3] = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
        if "scale" in n: M[:3, :3] = M[:3, :3] * np.array(n["scale"])
        if "translation" in n: M[:3, 3] = n["translation"]
        return M

    out = []
    def walk(i, T, inst):
        n = j["nodes"][i]; T = T @ matrix(n)
        if n.get("extensions", {}).get("PTC_onshape_metadata", {}).get("entity_type") == "Instance": inst = n.get("name", "")
        if "mesh" in n:
            V, F, o = [], [], 0
            for p in j["meshes"][n["mesh"]]["primitives"]:
                if p.get("mode", 4) != 4: continue
                v = data(p["attributes"]["POSITION"]).astype(float); f = data(p["indices"]).reshape(-1, 3).astype(int) if "indices" in p else np.arange(len(v)).reshape(-1, 3)
                V.append(v); F.append(f + o); o += len(v)
            if V:
                v = (np.c_[np.vstack(V), np.ones(o)] @ T.T)[:, :3] / .0254; u, ix = np.unique(np.round(v, 4), axis=0, return_inverse=True); f = ix.reshape(-1)[np.vstack(F)]
                f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
                if len(f): out.append((n.get("name") or inst.replace("occurrence of ", ""), u, f))
        for c in n.get("children", []): walk(c, T, inst)
    for r in j["scenes"][j.get("scene", 0)]["nodes"]: walk(r, np.eye(4), "")
    return out


def solid(v, f):
    import manifold3d as m
    for merge in (False, True):
        try:
            me = m.Mesh(vert_properties=v.astype(np.float32), tri_verts=f.astype(np.uint32))
            if merge: me.merge()
            M = m.Manifold(me)
            if M.num_tri() > 0 and M.volume() > 0: return M
        except Exception: pass
    return None


def selected(s, n, v):
    if "inside" in s and not ((v.min(0) >= s["inside"][0]).all() and (v.max(0) <= s["inside"][1]).all()): return False
    return not (re.search(s["except"], n) if "except" in s else False) and bool(re.search(s.get("match", ""), n))


def move(parts, steps):
    out = []
    for n, v0, f in parts:
        v = v0
        for s in steps:
            if not selected(s, n, v0): continue
            if "translate" in s: v = v + np.array(s["translate"], float)
            if "rotate_y" in s:
                a, (cx, cz) = math.radians(s["rotate_y"]), s["about"]; x, z = v[:, 0] - cx, v[:, 2] - cz
                v = np.c_[cx + x * math.cos(a) - z * math.sin(a), v[:, 1], cz + x * math.sin(a) + z * math.cos(a)]
        out.append((n, v, f))
    return out


def overlaps(parts, ignore=(), tol=.004):
    """(unexpected, names of parts that could not be checked, expected by name).
    Rows are (volume, name, name, bounding box, index, index), largest first."""
    rules = EXPECTED + [tuple(x) for x in ignore]
    fine = lambda a, b: any((re.search(x, a, re.I) and re.search(y, b, re.I)) or (re.search(x, b, re.I) and re.search(y, a, re.I)) for x, y in rules)
    lo, hi = np.array([p[1].min(0) for p in parts]), np.array([p[1].max(0) for p in parts]); C, bad, res, known = {}, set(), [], []
    def g(i):
        if i not in C:
            C[i] = solid(*parts[i][1:])
            if C[i] is None: bad.add(parts[i][0])
        return C[i]
    for i in range(len(parts)):
        for q in np.where(((np.minimum(hi[i], hi[i + 1:]) - np.maximum(lo[i], lo[i + 1:])) > .012).all(1))[0] + i + 1:
            A, B = g(i), g(q)
            if A is None or B is None: continue
            X = A ^ B; vol = X.volume()
            if vol > tol: (known if fine(parts[i][0], parts[q][0]) else res).append((round(vol, 3), parts[i][0], parts[q][0], [round(x, 2) for x in X.bounding_box()], int(i), int(q)))
    return sorted(res, reverse=True), bad, sorted(known, reverse=True)


def blocked(parts, part, to_z, without="$^"):
    import manifold3d as m
    sel = [p for p in parts if re.search(part, p[0])]
    if not sel: raise ValueError(f"no part matches {part!r}")
    lo, hi = np.min([p[1].min(0) for p in sel], 0), np.max([p[1].max(0) for p in sel], 0); out = {}
    sweep = m.Manifold.cube([hi[0] - lo[0], hi[1] - lo[1], to_z - lo[2]]).translate([float(lo[0]), float(lo[1]), float(lo[2] + .03)])
    for n, v, f in parts:
        if re.search(part, n) or re.search(without, n): continue
        if (np.minimum(v.max(0), [hi[0], hi[1], to_z]) - np.maximum(v.min(0), lo) > .01).all():
            M = solid(v, f)
            if M is None: out[n] = "mesh not solid, check by eye"
            elif (M ^ sweep).volume() > .003: out[n] = round((M ^ sweep).volume(), 3)
    return out


def show(rows, limit, was={}):
    for x in rows[:limit]: print("  ", *x[:4], *([f"(was {was[x[4:]]} as drawn)"] if x[4:] in was else []))
    if len(rows) > limit: print(f"   ... and {len(rows) - limit} smaller")


def main(path, cfg, tol=.004):
    P = load(path); base, bad, known = overlaps(P, cfg.get("ignore", ()), tol); lo, hi = np.min([p[1].min(0) for p in P], 0), np.max([p[1].max(0) for p in P], 0)
    print(f"{len(P)} bodies, extent {lo.round(2).tolist()} to {hi.round(2).tolist()}"); print("AS DRAWN:", len(base), "overlaps"); show(base, 40)
    if known: print(f"EXPECTED BY NAME, check the large ones: {len(known)}"); show(known, 20)
    if bad: print("not checked (mesh is not a closed solid):", sorted(bad)[:12])
    drawn = {x[4:]: x[0] for x in base + known}; worse = lambda rows: [x for x in rows if x[0] > drawn.get(x[4:], 0) + tol]
    for name, steps in cfg.get("poses", {}).items():
        Q = move(P, steps); n = sum(any(selected(s, p[0], p[1]) for s in steps) for p in P); r, b2, k = overlaps(Q, cfg.get("ignore", ()), tol); r, k = worse(r), worse(k)
        a, b = np.min([p[1].min(0) for p in Q], 0), np.max([p[1].max(0) for p in Q], 0)
        print(f"POSE {name}: moved {n} parts, {len(r)} new or worse overlaps, extent {a.round(2).tolist()} to {b.round(2).tolist()}"); show(r, 20, drawn)
        if k: print(f"   expected by name, but new or worse in this pose: {len(k)}"); show(k, 20, drawn)
        if b2 - bad: print("   not checked (mesh is not a closed solid):", sorted(b2 - bad)[:12])
        if n == 0: print("   WARNING: nothing matched, so this pose proves nothing")
    for name, r in cfg.get("remove", {}).items(): print(f"REMOVE {name}: blocked by", blocked(P, r["part"], r["to_z"], r.get("without", "$^")) or "nothing")


if __name__ == "__main__":
    if sys.argv[1] == "export": export(*sys.argv[2:6])
    else: main(sys.argv[2], json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {})
