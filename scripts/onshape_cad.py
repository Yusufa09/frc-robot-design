"""Build real, editable Onshape features through the REST API. Inches throughout.

Plane coordinates (sketch x, sketch y, extrude direction):
  Top   = world x, y, +Z      Front = world x, z, -Y      Right = world y, z, +X
Model every part in robot coordinates; then whole studios drop into assemblies at the origin.
"""
import base64, copy, json, math, os, urllib.parse as U
from onshape_client import api

IN = 0.0254
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
IDENT = [1., 0, 0, 0, 0, 1., 0, 0, 0, 0, 1., 0, 0, 0, 0, 1.]


# ---------- parameter builders
def query(s): return {"btType": "BTMIndividualQuery-138", "queryString": s}
def by_id(*ids): return {"btType": "BTMIndividualQuery-138", "deterministicIds": list(ids)}
def bodies_of(fid): return query(f'query=qCreatedBy(makeId("{fid}"), EntityType.BODY);')
def qlist(pid, qs): return {"btType": "BTMParameterQueryList-148", "queries": qs, "parameterId": pid}
def enum(pid, name, v): return {"btType": "BTMParameterEnum-145", "namespace": "", "enumName": name, "value": v, "parameterId": pid}
def boolean(pid, v): return {"btType": "BTMParameterBoolean-144", "value": bool(v), "parameterId": pid}
def qty(pid, v): return {"btType": "BTMParameterQuantity-147", "expression": v if isinstance(v, str) else f"{v:.5f} in", "parameterId": pid}


class Sketch:
    """Collects exact geometry. Regions that share an edge merge into ONE body when extruded."""
    def __init__(self): self.e, self.n = [], 0
    def _id(self): self.n += 1; return f"e{self.n}"

    def line(self, a, b):
        i, L = self._id(), math.dist(a, b)
        self.e.append({"btType": "BTMSketchCurveSegment-155", "entityId": i, "startPointId": i + ".start", "endPointId": i + ".end", "startParam": 0.0, "endParam": L * IN,
                       "geometry": {"btType": "BTCurveGeometryLine-117", "pntX": a[0] * IN, "pntY": a[1] * IN, "dirX": (b[0] - a[0]) / L, "dirY": (b[1] - a[1]) / L}}); return self

    def arc(self, c, r, a0, a1):   # counter-clockwise, radians
        while a1 <= a0: a1 += 2 * math.pi
        i = self._id()
        self.e.append({"btType": "BTMSketchCurveSegment-155", "entityId": i, "startPointId": i + ".start", "endPointId": i + ".end", "centerId": i + ".center", "startParam": a0, "endParam": a1,
                       "geometry": {"btType": "BTCurveGeometryCircle-115", "radius": r * IN, "xCenter": c[0] * IN, "yCenter": c[1] * IN, "xDir": 1.0, "yDir": 0.0, "clockwise": False}}); return self

    def circle(self, x, y, dia):
        i = self._id()
        self.e.append({"btType": "BTMSketchCurve-4", "entityId": i, "centerId": i + ".center",
                       "geometry": {"btType": "BTCurveGeometryCircle-115", "radius": dia / 2 * IN, "xCenter": x * IN, "yCenter": y * IN, "xDir": 1.0, "yDir": 0.0, "clockwise": False}}); return self

    def holes(self, pts, dia):
        for p in pts: self.circle(p[0], p[1], dia)
        return self

    def point(self, x, y):
        self.e.append({"btType": "BTMSketchPoint-158", "entityId": self._id(), "isUserPoint": True, "x": x * IN, "y": y * IN}); return self

    def rect(self, x0, y0, x1, y1, r=0): return self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], r)

    def poly(self, pts, r=0):
        """Closed polygon with every corner filleted to r (shrunk where an edge is too short)."""
        P = []
        for p in pts:
            if not P or math.dist(P[-1], p[:2]) > 1e-4: P.append(tuple(p[:2]))
        if math.dist(P[0], P[-1]) < 1e-4: P.pop()
        n, seg = len(P), []
        for i in range(n):
            a, b, c = P[i - 1], P[i], P[(i + 1) % n]
            v1, v2 = (a[0] - b[0], a[1] - b[1]), (c[0] - b[0], c[1] - b[1]); l1, l2 = math.hypot(*v1), math.hypot(*v2)
            th = math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / (l1 * l2))))
            if r <= 0 or abs(math.pi - th) < .03: seg.append((b, b, None)); continue
            t = min(r / math.tan(th / 2), .48 * min(l1, l2)); rr = t * math.tan(th / 2)
            p1, p2 = (b[0] + v1[0] / l1 * t, b[1] + v1[1] / l1 * t), (b[0] + v2[0] / l2 * t, b[1] + v2[1] / l2 * t)
            bis = (v1[0] / l1 + v2[0] / l2, v1[1] / l1 + v2[1] / l2); bl, d = math.hypot(*bis), rr / math.sin(th / 2)
            seg.append((p1, p2, ((b[0] + bis[0] / bl * d, b[1] + bis[1] / bl * d), rr)))
        for i in range(n):
            p1, p2, A = seg[i]
            if A:
                c, rr = A; t1, t2 = (math.atan2(q[1] - c[1], q[0] - c[0]) for q in (p1, p2))
                self.arc(c, rr, t1, t2) if (t2 - t1) % (2 * math.pi) < math.pi else self.arc(c, rr, t2, t1)
            q = seg[(i + 1) % n][0]
            if math.dist(p2, q) > 1e-5: self.line(p2, q)
        return self

    def loop(self, a, ra, b, rb):
        """Exact outline of a belt or chain around two circles. Draw an outer and an inner loop for thickness."""
        th, be = math.atan2(b[1] - a[1], b[0] - a[0]), math.acos((ra - rb) / math.dist(a, b))
        for s in (1, -1):
            an = th + s * be
            self.line((a[0] + ra * math.cos(an), a[1] + ra * math.sin(an)), (b[0] + rb * math.cos(an), b[1] + rb * math.sin(an)))
        return self.arc(a, ra, th + be, th - be + 2 * math.pi).arc(b, rb, th - be, th + be)


def pockets(outline, keep_circles=(), keep_boxes=(), rib=.24, edge=.42, cell=2.8, min_area=.75):
    """Triangular lightening pockets inside an outline. keep_circles=[(x, y, radius)]. Needs shapely.

    Use only when a weighed robot is over the limit, and never first on intakes or arms: vents cost strength.
    """
    from shapely.geometry import Point, Polygon, box
    P = Polygon([p[:2] for p in outline]).buffer(-edge)
    for x, y, r in keep_circles: P = P.difference(Point(x, y).buffer(r))
    for b in keep_boxes: P = P.difference(box(*b))
    h = cell * math.sqrt(3) / 2; x0, y0, x1, y1 = P.bounds; out = []
    parts = lambda g: list(g.geoms) if hasattr(g, "geoms") else [g]
    span = int(max(x1 - x0, y1 - y0) / cell) + 4
    for j in range(-span, span):
        for i in range(-2 * span, 2 * span):
            for T in ([(i, j), (i + 1, j), (i, j + 1)], [(i + 1, j), (i + 1, j + 1), (i, j + 1)]):
                tri = Polygon([((a + b / 2) * cell + (x0 + x1) / 2, b * h + (y0 + y1) / 2) for a, b in T])
                for q in parts(tri.buffer(-rib / 2, join_style=2).intersection(P)):
                    if q.geom_type != "Polygon" or q.area < min_area: continue
                    for w in parts(q.buffer(-.12, join_style=2).buffer(.12, join_style=2).simplify(.045)):
                        if w.geom_type == "Polygon" and w.area >= min_area and not w.interiors: out.append(list(w.exterior.coords)[:-1])
    return out


class Doc:
    """Ids of one document: did, wid, and element ids for a Part Studio (ps) and an Assembly (asm)."""
    def __init__(self, did, wid, ps=None, asm=None): self.did, self.wid, self.ps, self.asm = did, wid, ps, asm
    @property
    def dw(self): return f"/d/{self.did}/w/{self.wid}"

    @classmethod
    def create(cls, name, folder_id=None):
        d = api("POST", "/documents", {"name": name, "isPublic": False, **({"parentId": folder_id} if folder_id else {})})
        doc = cls(d["id"], d["defaultWorkspace"]["id"])
        for e in api("GET", f"/documents{doc.dw}/elements"):
            if e["elementType"] == "PARTSTUDIO": doc.ps = e["id"]
            if e["elementType"] == "ASSEMBLY": doc.asm = e["id"]
        return doc

    def version(self, name):   # other documents can only insert from a version
        return api("POST", f"/documents/d/{self.did}/versions", {"name": name, "documentId": self.did, "workspaceId": self.wid})["id"]

    def rename_tab(self, eid, name):
        p = f"/metadata{self.dw}/e/{eid}"
        pid = next(x["propertyId"] for x in api("GET", p)["properties"] if x["name"] == "Name")
        api("POST", p, {"properties": [{"propertyId": pid, "value": name}]})


class Studio:
    def __init__(self, doc):
        self.doc, self.base = doc, f"/partstudios{doc.dw}/e/{doc.ps}"
        self.parts, self.fid, self.bad = [], {}, []   # planned parts, feature ids by name, failed features

    def add(self, feature):
        r = api("POST", self.base + "/features", {"btType": "BTFeatureDefinitionCall-1406", "feature": feature})
        fid, st = r["feature"]["featureId"], r["featureState"]["featureStatus"]
        self.fid[feature["name"]] = fid
        if st != "OK": self.bad.append((feature["name"], st)); print("  !!", feature["name"], st, flush=True)
        return fid

    def save_ids(self, path):   # reading the feature list back is tightly rate limited, so keep these
        json.dump(self.fid, open(path, "w"), indent=1)

    def update(self, fid, feature):
        r = api("POST", f"{self.base}/features/featureid/{U.quote(fid, safe='')}", {"btType": "BTFeatureDefinitionCall-1406", "feature": {**feature, "featureId": fid}})
        return r["featureState"]["featureStatus"]

    @staticmethod
    def sketch_feature(plane, sk, name):
        return {"btType": "BTMSketch-151", "featureType": "newSketch", "name": name, "constraints": [], "entities": sk.e,
                "parameters": [qlist("sketchPlane", [query(f'query=qCreatedBy(makeId("{plane}"), EntityType.FACE);')]), boolean("disableImprinting", False)]}

    def sketch(self, plane, sk, name): return self.add(self.sketch_feature(plane, sk, name))

    def extrude(self, sketch_id, n0, n1, name, parts=(), op="NEW", scope=()):
        """Extrude every region from n0 to n1 along the plane normal.
        parts: [(part name, material key, color key)] in creation order, one per body.
        op="REMOVE" or "ADD" needs scope: feature ids, or part ids prefixed with '#'."""
        P = [enum("domain", "OperationDomain", "MODEL"), enum("bodyType", "ExtendedToolBodyType", "SOLID"), enum("operationType", "NewBodyOperationType", op),
             qlist("entities", [{"btType": "BTMIndividualSketchRegionQuery-140", "featureId": sketch_id, "filterInnerLoops": True}]),
             enum("endBound", "BoundingType", "BLIND"), boolean("oppositeDirection", False), qty("depth", n1 - n0)]
        if abs(n0) > 1e-9:
            P += [boolean("startOffset", True), enum("startOffsetBound", "StartOffsetType", "BLIND"), qty("startOffsetDistance", abs(n0)), boolean("startOffsetOppositeDirection", n0 < 0)]
        if op != "NEW":
            P += [boolean("defaultScope", not scope), qlist("booleanScope", [by_id(s[1:]) if s[0] == "#" else bodies_of(s) for s in scope])]
        fid = self.add({"btType": "BTMFeature-134", "featureType": "extrude", "name": name, "parameters": P})
        if op == "NEW": self.parts += list(parts) or [(name, None, None)]
        return fid

    def yplate(self, sketch_id, y0, y1, name, **k):
        """A Front-plane (x-z) sketch extruded between world y0 < y1. The Front normal is -Y."""
        return self.extrude(sketch_id, -y1, -y0, name, **k)

    def punched_tube(self, feature_ids, wall, name="Tube Converter"):
        """Turn solid 1x1 / 2x1 bars into punched tube with Julia Schatz's Tube Converter FeatureScript."""
        f = json.load(open(os.path.join(ASSETS, "tube_converter.json"))); f["name"] = name
        for p in f["parameters"]:
            if p["parameterId"] == "body": p["queries"] = [bodies_of(x) for x in feature_ids]
            if p["parameterId"] == "wall": p["expression"] = f"{wall} in"
        return self.add(f)

    def connectors(self, plane, pt, owners, name, axis_y=False):
        """Coincident mate connectors at one point, one per owner ('#partId' or feature id).
        A connector on a sketch point has its z axis along WORLD Z whatever the plane.
        Set axis_y=True for shafts along Y, or the joint will swing about a vertical axis."""
        pf = self.sketch(plane, Sketch().point(*pt), name + " point"); out = []
        for i, o in enumerate(owners):
            own = by_id(o[1:]) if o[0] == "#" else query(f'query=qNthElement(qCreatedBy(makeId("{o}"), EntityType.BODY), 0);')
            out.append(self.add({"btType": "BTMFeature-134", "featureType": "mateConnector", "name": f"{name} {i + 1}", "parameters": [
                enum("originType", "OriginCreationType", "ON_ENTITY"), qlist("originQuery", [query(f'query=qNthElement(qCreatedBy(makeId("{pf}"), EntityType.VERTEX), 0);')]),
                enum("entityInferenceType", "EntityInferenceType", "POINT"), boolean("transform", True), qty("translationX", 0.), qty("translationY", 0.), qty("translationZ", 0.),
                enum("rotationType", "RotationType", "ABOUT_X"), qty("rotation", "90 deg" if axis_y else "0 deg"), boolean("requireOwnerPart", True), qlist("ownerPart", [own])]}))
        return out

    def list_parts(self): return api("GET", f"/parts{self.doc.dw}/e/{self.doc.ps}")

    def finish(self, materials=None, colors=None):
        """Name, color and assign material to every part in one call. The part list comes back in creation order."""
        L = self.list_parts()
        if len(L) != len(self.parts): raise RuntimeError(f"{len(L)} parts exist but {len(self.parts)} were planned (touching regions merge)")
        m = f"/metadata{self.doc.dw}/e/{self.doc.ps}/p"
        ids = {x["name"]: x["propertyId"] for x in api("GET", f"{m}/{U.quote(L[0]['partId'], safe='')}")["properties"]}; items = []
        for p, (n, mat, col) in zip(L, self.parts):
            pr = [{"propertyId": ids["Name"], "value": n}]
            if mat and materials and mat in materials: pr.append({"propertyId": ids["Material"], "value": materials[mat]})
            if col and colors and col in colors:
                r, g, b, op = colors[col]; pr.append({"propertyId": ids["Appearance"], "value": {"color": {"red": r, "green": g, "blue": b}, "opacity": op, "isGenerated": False}})
            items.append({"href": f"https://cad.onshape.com/api/v9{m}/{U.quote(p['partId'], safe='')}", "properties": pr})
        st = api("POST", m, {"items": items}).get("status")
        if st != "SUCCEEDED": raise RuntimeError("metadata batch failed as a whole; usually one material Onshape does not accept")
        return L


class Assembly:
    def __init__(self, doc): self.doc, self.base = doc, f"/assemblies{doc.dw}/e/{doc.asm}"

    def insert(self, items):
        """items=[(instance dict, 4x4 row-major transform in meters)]; many per call."""
        for k in range(0, len(items), 40):
            api("POST", self.base + "/transformedinstances", {"transformGroups": [{"instances": [i], "transform": list(map(float, t))} for i, t in items[k:k + 40]]})

    def own_studio(self): return {"documentId": self.doc.did, "elementId": self.doc.ps, "isAssembly": False, "isWholePartStudio": True, "includePartTypes": ["PARTS"]}, IDENT

    @staticmethod
    def sub(doc, version_id): return {"documentId": doc.did, "versionId": version_id, "elementId": doc.asm, "isAssembly": True, "isWholePartStudio": False}, IDENT

    @staticmethod
    def cots(ref, transform, configuration=None):
        """ref comes from assets/cots_parts.json"""
        c = configuration if configuration is not None else ref["c"]
        return {"documentId": ref["d"], "versionId": ref["v"], "elementId": ref["e"], "partId": ref["p"], "configuration": "" if c == "default" else c,
                "isAssembly": False, "isWholePartStudio": False, "includePartTypes": ["PARTS"]}, transform

    def definition(self):   # without includeNonSolids, composite parts (many COTS motors) are silently missing
        return api("GET", self.base + "?includeNonSolids=true&includeMateConnectors=true&includeMateFeatures=true")

    def _feature(self, f):
        r = api("POST", self.base + "/features", {"btType": "BTFeatureDefinitionCall-1406", "feature": f})
        return r["featureState"]["featureStatus"], r["feature"]["featureId"]

    def group(self, instance_ids, name):
        """Lock top-level instances together. Cannot reach inside subassemblies: use mate("FASTENED", ...) there."""
        return self._feature({"btType": "BTMMateGroup-65", "featureType": "mateGroup", "name": name, "parameters": [{"btType": "BTMParameterQueryWithOccurrenceList-67", "parameterId": "occurrencesQuery",
                              "queries": [{"btType": "BTMIndividualOccurrenceQuery-626", "path": [i]} for i in instance_ids]}]})

    def connector_owners(self):
        """mate connector feature id -> instance id. Part ids repeat across documents, so match the document too."""
        A = self.definition(); byp = {}
        for i in A["rootAssembly"]["instances"]:
            if i["documentId"] == self.doc.did: byp.setdefault(i.get("partId"), i["id"])
        return {c["featureId"]: byp[p["partId"]] for p in A["parts"] if p["documentId"] == self.doc.did for c in p.get("mateConnectors") or [] if p["partId"] in byp}

    def mate(self, kind, name, a, b, limits=None):
        """kind: FASTENED, REVOLUTE, SLIDER. a, b = (instance path list, connector feature id); a is the moving side.
        limits: (min, max) in degrees or inches."""
        P = [enum("mateType", "Mate type", kind), {"btType": "BTMParameterQueryWithOccurrenceList-67", "parameterId": "mateConnectorsQuery",
             "queries": [{"btType": "BTMPartStudioMateConnectorQuery-1324", "path": list(p), "featureId": m} for p, m in (a, b)]}]
        if limits:
            ang = kind == "REVOLUTE"; key = "limitAxialZ" if ang else "limitZ"
            P.append(boolean("limitsEnabled", True))
            for m, v in zip(("Min", "Max"), limits):   # 'value' (SI) must accompany 'expression' or the limit becomes 0
                P.append({"btType": "BTMParameterNullableQuantity-807", "parameterId": key + m, "expression": f"{v} {'deg' if ang else 'in'}",
                          "value": math.radians(v) if ang else v * IN, "units": "radian" if ang else "meter", "isNull": False, "isInteger": False})
        return self._feature({"btType": "BTMMate-64", "featureType": "mate", "name": name, "parameters": P})

    def ground(self, path, connector_id):
        """Fasten one connector to the assembly origin so the robot cannot float."""
        q = "BTMParameterQueryWithOccurrenceList-67"
        st, mc = self._feature({"btType": "BTMMateConnector-66", "featureType": "mateConnector", "name": "Origin", "parameters": [enum("originType", "Origin type", "ON_ENTITY"),
                                {"btType": q, "parameterId": "originQuery", "queries": [{"btType": "BTMFeatureQueryWithOccurrence-157", "path": [], "queryData": "ORIGIN_Z", "featureId": "Origin"}]}]})
        return self._feature({"btType": "BTMMate-64", "featureType": "mate", "name": "Fasten to origin", "parameters": [enum("mateType", "Mate type", "FASTENED"),
                              {"btType": q, "parameterId": "mateConnectorsQuery", "queries": [{"btType": "BTMPartStudioMateConnectorQuery-1324", "path": list(path), "featureId": connector_id},
                               {"btType": "BTMFeatureQueryWithOccurrence-157", "path": [], "queryData": "", "featureId": mc}]}]})

    def pose(self, **by_name_prefix):
        """Drive joints: pose(INTAKE=45, CLIMB=8). Degrees or inches. Returns what Onshape actually allowed."""
        out = []
        for m in api("GET", self.base + "/matevalues")["mateValues"]:
            for k, v in by_name_prefix.items():
                if m["mateName"].startswith(k): m["rotationZ" if "rotationZ" in m else "translationZ"] = math.radians(v) if "rotationZ" in m else v * IN; out.append(m)
        r = api("POST", self.base + "/matevalues", {"mateValues": out})["mateValues"]
        return {m["mateName"]: round(math.degrees(m["rotationZ"]) if "rotationZ" in m else m["translationZ"] / IN, 2) for m in r}


VIEWS = {"front": "1,0,0,0,0,0,1,0,0,-1,0,0", "top": "1,0,0,0,0,1,0,0,0,0,1,0", "right": "0,1,0,0,0,0,1,0,1,0,0,0",
         "iso_front": "-0.5736,0.8192,0,0,-0.3356,-0.2350,0.9123,0,0.7473,0.5233,0.4096,0", "iso_rear": "0.5736,-0.8192,0,0,0.3356,0.2350,0.9123,0,-0.7473,-0.5233,0.4096,0"}


def picture(base, path, view="iso_front", w=1200, h=850):
    """Shaded PNG of a studio or assembly (base = Studio.base or Assembly.base). Background is transparent."""
    j = api("GET", f"{base}/shadedviews?viewMatrix={U.quote(VIEWS[view])}&outputHeight={h}&outputWidth={w}&pixelSize=0&edges=show&useAntiAliasing=true")
    open(path, "wb").write(base64.b64decode(j["images"][0])); return path
