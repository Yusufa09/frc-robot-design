"""FRCDesign's FeatureScripts (by Alex Kempen) as editable features in a Part Studio. Inches throughout.

  from frc_features import custom, sketch_entity, near, Q
  sk = Sketch().line((0, 0), (18.625, 0)); edge = sk.e[-1]["entityId"]; layout = studio.sketch("Top", sk, "Layout")
  studio.add(custom("robotFrame", "Front rail", edge=sketch_entity(layout, "EDGE", edge), holeDiameter=.196, holeStart=.3125,
                    frcFrame={"vendor": "WCP", "profile": "Tube", "size": "2x1", "pattern": "Full", "wall": "1/8 in."}))

Onshape treats a setting left out of an API call as missing, not as its default, and the feature fails. custom() sends
every setting, with the defaults in assets/frcdesign_features.json, and refuses names and options that do not exist.
A feature's dialog logic does NOT run through the API either: hole sizes, hole starts and hidden switches (flanged,
hasClearance...) are not worked out for you, so set them to match the part you choose.
Values: float = inches, int = count, bool, str = option name or raw expression ("30 deg"), Q(...) = selection, dict = catalog
row, list of dicts = repeated group (options inside one need E("EnumName", "VALUE")). See references/onshape-api.md.
  python frc_features.py robotGear     lists a feature's settings, options and defaults
"""
import json, os
ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "frcdesign_features.json")
E = lambda name, value: ("enum", name, value)
Q = lambda *queries: ("query", queries)
def _load(): return json.load(open(ASSET))

def near(feature_id, point, kind, inner=None):
    """The FACE, EDGE, VERTEX or BODY made by a feature that passes through a point (inches, world)."""
    x, y, z = point; made = inner or f'qCreatedBy(makeId("{feature_id}"), EntityType.{kind})'
    return f"query=qContainsPoint({made}, vector({x}, {y}, {z}) * inch);"

def sketch_entity(sketch_id, kind, entity_id):
    """A sketch's own VERTEX or EDGE. Read the id from sketch.e[-1]["entityId"] right after drawing it."""
    return Q(f'query=sketchEntityQuery(makeId("{sketch_id}"), EntityType.{kind}, "{entity_id}");')

def _param(pid, v, ns):
    if isinstance(v, bool): return {"btType": "BTMParameterBoolean-144", "parameterId": pid, "value": v}
    if isinstance(v, int): return {"btType": "BTMParameterQuantity-147", "parameterId": pid, "isInteger": True, "value": v, "expression": str(v)}
    if isinstance(v, float): return {"btType": "BTMParameterQuantity-147", "parameterId": pid, "isInteger": False, "expression": f"{v:.6g} in"}
    if isinstance(v, str): return {"btType": "BTMParameterQuantity-147", "parameterId": pid, "isInteger": False, "expression": v}
    if isinstance(v, dict): return {"btType": "BTMParameterLookupTablePath-1419", "parameterId": pid, "value": v}
    if isinstance(v, list): return {"btType": "BTMParameterArray-2025", "parameterId": pid, "items": [{"btType": "BTMArrayParameterItem-1843", "parameters": [_param(k, x, ns) for k, x in i.items()]} for i in v]}
    if v[0] == "enum": return {"btType": "BTMParameterEnum-145", "parameterId": pid, "namespace": ns, "enumName": v[1], "value": v[2]}
    if v[0] == "query": return {"btType": "BTMParameterQueryList-148", "parameterId": pid, "queries": [{"btType": "BTMIndividualQuery-138", "queryString": q} for q in v[1]]}
    raise TypeError(f"{pid}: {v!r}")

def _default(pid, spec, ns):
    if "enum" in spec: return _param(pid, E(spec["enum"], spec["default"]), ns)
    if spec.get("type") == "query": return _param(pid, Q(), ns)
    if spec.get("type") == "button": return {"btType": "BTMParameterButton-5169", "parameterId": pid}
    return _param(pid, spec["default"], ns)

def custom(feature_type, name, **params):
    a = _load()
    if feature_type not in a["features"]: raise ValueError(f"no feature {feature_type!r}; tested ones: {sorted(a['features'])}")
    f = a["features"][feature_type]; ns = f"d{a['document']}::v{a['version']}::e{f['e']}::m{f['m']}"; known = f["parameters"]
    for k, v in params.items():
        if k not in known: raise ValueError(f"{feature_type} has no setting {k!r}; it has {sorted(known)}")
        if "enum" in known[k]:
            if isinstance(v, str): v = params[k] = E(known[k]["enum"], v)
            if v[2] not in known[k]["options"]: raise ValueError(f"{feature_type}.{k}: {v[2]!r} is not one of {known[k]['options']}")
    return {"btType": "BTMFeature-134", "featureType": feature_type, "name": name, "namespace": ns,
            "parameters": [_param(k, params[k], ns) if k in params else _default(k, d, ns) for k, d in known.items()]}

if __name__ == "__main__":
    import sys
    a = _load()["features"]
    for t in sys.argv[1:] or [None]:
        if t is None: print("\n".join(f"{k}: {v['name']}" for k, v in a.items()))
        else: print("\n".join(f"{k}: {'/'.join(d['options']) if 'enum' in d else d.get('type', type(d['default']).__name__)}  default {d.get('default')}" for k, d in a[t]["parameters"].items()))
