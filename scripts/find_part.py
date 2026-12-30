"""Search FRCDesignLib (the library that replaced MKCad) and get parts ready to insert. Uses no Onshape API calls.

  python find_part.py mk5n                      search by name, vendor or part number
  python find_part.py --options "SDS MK5n"      what can be chosen, with the defaults
  from find_part import part; assembly.insert([part("SDS MK5n", side="B", at=(10, 10, 0))])

The index is FRCDesignApp's public one. It is downloaded once and again only when the library changes: do not loop over
it to copy the library. Check where a part's origin is and which way it faces before relying on its position.
"""
import json, os, re, sys, urllib.parse, urllib.request
SITE, LIB = "https://app.frcdesign.org/api", "frc-design-lib"
CACHE = os.path.expanduser(os.environ.get("FRC_PARTS_CACHE", "~/.cache/frc-robot-design"))

def _get(path):
    return json.load(urllib.request.urlopen(urllib.request.Request(SITE + path, headers={"User-Agent": "frc-robot-design"}), timeout=60))

def _cached(name, path):
    f = os.path.join(CACHE, re.sub(r"[^\w.-]", "_", name))
    if not os.path.exists(f):
        os.makedirs(CACHE, exist_ok=True); data = _get(path); json.dump(data, open(f + ".tmp", "w")); os.replace(f + ".tmp", f)
    return json.load(open(f))

def library():
    """[{name, group, vendors, records, ids...}] for every visible part."""
    try: v = _get("/versions")["libraries"][LIB]; os.makedirs(CACHE, exist_ok=True); open(os.path.join(CACHE, "latest"), "w").write(str(v))
    except OSError: v = open(os.path.join(CACHE, "latest")).read()   # offline: the last one downloaded
    lib = _cached(f"library-{v}.json", f"/library-data/library/{LIB}?v={v}")["insertables"]; s = _cached(f"search-{v}.json", f"/search-db/library/{LIB}?v={v}")
    more = {x["id"]: x for x in s["storedFields"].values()}
    return [{**x, "group": more.get(i, {}).get("groupName", ""), "records": more.get(i, {}).get("records", [])} for i, x in lib.items() if x["isVisible"]]

def find(words, limit=15):
    """Parts matching every word. A part number returns the exact size, with its options in 'values'."""
    W = [w.lower() for w in words.split()]; hits = []
    for x in library():
        head = f"{x['name']} {x['group']} {' '.join(x['vendors'])}".lower()
        for r in x["records"]:
            if any(w == (r.get("partNumber") or "").lower() for w in W): hits.append((0, x, r))
        if all(w in head for w in W): hits.append((1 + (W[0] not in x["name"].lower()) + len(x["name"]) / 1000, x, None))
        else:
            r = next((r for r in x["records"] if all(w in f"{head} {r.get('name', '')}".lower() for w in W)), None)
            if r: hits.append((3, x, r))
    return [(x, r) for _, x, r in sorted(hits, key=lambda h: h[0])[:limit]]

def _one(name):
    m = [x for x in library() if x["name"].lower() == name.lower()]
    if len(m) != 1: raise ValueError(f"{len(m)} parts are named {name!r}; close ones: {[x['name'] for x, _ in find(name, 8)]}")
    return m[0]

def options(x):
    return _cached(f"options-{x['id']}-{x['microversionId']}.json", f"/configuration/insertable/{x['id']}?v={x['microversionId']}").get("parameters", []) if x["isConfigurable"] else []

def part(name, at=(0, 0, 0), transform=None, values=None, **choices):
    """(instance, transform) for Assembly.insert. Choices use the words --options prints: side="B", drive_motor="NEO Vortex"."""
    x = _one(name); P = options(x); key = lambda s: re.sub(r"\W+", "_", s).strip("_").lower(); chosen = dict(values or {})
    for k, v in choices.items():
        p = next((p for p in P if key(p["name"]) == k.lower()), None)
        if not p: raise ValueError(f"{name} has no option {k!r}; it has {[key(p['name']) for p in P]}")
        if p["type"] == "enum":
            o = next((o for o in p["options"] if o["name"].lower() == str(v).lower()), None)
            if not o: raise ValueError(f"{name} {k}: {v!r} is not one of {[o['name'] for o in p['options']]}")
            v = o["id"]
        chosen[p["id"]] = str(v).lower() if isinstance(v, bool) else str(v)
    whole = {**{p["id"]: str(p["default"]) for p in P}, **chosen}   # send every option, so a later library default cannot change the part
    conf = ";".join(f"{k}={urllib.parse.quote(v, safe='')}" for k, v in whole.items()); asm = x["elementType"] == "ASSEMBLY"
    inst = {"documentId": x["documentId"], "versionId": x["versionId"], "elementId": x["elementId"], "configuration": conf, "isAssembly": asm, "isWholePartStudio": not asm}
    if not asm: inst["includePartTypes"] = ["PARTS"]
    return inst, transform or [1., 0, 0, at[0] * .0254, 0, 1., 0, at[1] * .0254, 0, 0, 1., at[2] * .0254, 0, 0, 0, 1.]

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--options":
        for p in options(_one(sys.argv[2])): print(f"{p['name']}: {[o['name'] for o in p['options']] if p['type'] == 'enum' else p['type']} default {next((o['name'] for o in p.get('options', []) if o['id'] == p['default']), p['default'])}")
    elif len(sys.argv) > 1:
        for x, r in find(" ".join(sys.argv[1:])): print(f"{x['name']}  [{x['group']}; {'/'.join(x['vendors']) or 'no vendor'}]" + (f"  -> {r.get('partNumber') or ''} {r['name']}  values={r['values']}" if r else ""))
    else: print(__doc__)
