"""In-plane stress check of a flat plate from its real Sketch. Inches, pounds, psi.

  from onshape_cad import Sketch; from plate_fea import outline, check
  check("side plate", outline(my_sketch), thickness=.25, E=1e7, nu=.33, yield_psi=35000,
        fixed=[(x, y, hole_radius), ...], loads=[(x, y, hole_radius, Fx, Fy), ...])

Covers in-plane loads only: not side hits, buckling, joints or fatigue. Hand-check one part first.
Typical inputs: 6061-T6 E 1.0e7, nu .33, yield 35000; 7075-T6 E 1.04e7, yield 66000; polycarbonate E 3.4e5, nu .37, yield 9000.
Yields are the Onshape library values in assets/materials.json. Use the supplier's certificate if you have one.
Needs numpy, scipy, shapely, gmsh.
"""
import math
import numpy as np

I = .0254


def outline(sk):
    from shapely import set_precision
    from shapely.geometry import LineString, Point, Polygon
    from shapely.ops import polygonize, unary_union
    L, C = [], []
    for e in sk.e:
        g = e.get("geometry")
        if not g: continue
        if e["btType"] == "BTMSketchCurve-4": C.append(Point(g["xCenter"] / I, g["yCenter"] / I).buffer(g["radius"] / I, 12))
        elif "Line" in g["btType"]: L.append(LineString([(g["pntX"] / I, g["pntY"] / I), ((g["pntX"] + g["dirX"] * e["endParam"]) / I, (g["pntY"] + g["dirY"] * e["endParam"]) / I)]))
        else:
            a = np.linspace(e["startParam"], e["endParam"], max(4, int((e["endParam"] - e["startParam"]) * g["radius"] / I / .08) + 3))
            L.append(LineString([((g["xCenter"] + g["radius"] * math.cos(q)) / I, (g["yCenter"] + g["radius"] * math.sin(q)) / I) for q in a]))
    P = sorted(list(polygonize(unary_union([set_precision(l, .001) for l in L]))) + C, key=lambda p: -p.area); o = Polygon(P[0].exterior)
    for p in P[1:]:
        if o.buffer(.01).contains(p): o = o.difference(Polygon(p.exterior))
    return o if o.geom_type == "Polygon" else max(o.geoms, key=lambda g: g.area)


def mesh(poly, h):
    import gmsh
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); g = gmsh.model.geo; poly = poly.simplify(.004)
    def loop(c):
        c = list(c)[:-1]; p = [g.addPoint(x, y, 0, h) for x, y in c]; return g.addCurveLoop([g.addLine(p[i], p[(i + 1) % len(p)]) for i in range(len(p))])
    g.addPlaneSurface([loop(poly.exterior.coords)] + [loop(i.coords) for i in poly.interiors]); g.synchronize(); gmsh.model.mesh.generate(2); gmsh.model.mesh.setOrder(2)
    n, X, _ = gmsh.model.mesh.getNodes(); idx = {int(a): i for i, a in enumerate(n)}; T = np.vectorize(idx.get)(gmsh.model.mesh.getElementsByType(9)[1].reshape(-1, 6)); X = X.reshape(-1, 3)[:, :2]; gmsh.finalize(); return X, T


def check(name, poly, thickness, E, nu, yield_psi, fixed, loads, h=.18):
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    X, T = mesh(poly, h); N = len(X); D = E / (1 - nu * nu) * np.array([[1, nu, 0], [nu, 1, 0], [0, 0, (1 - nu) / 2]]); Bs = []
    for a, b in ((1/6, 1/6), (2/3, 1/6), (1/6, 2/3)):
        c = 1 - a - b; dN = np.array([[1-4*c, 1-4*c], [4*a-1, 0], [0, 4*b-1], [4*(c-a), -4*a], [4*b, 4*a], [-4*b, 4*(c-b)]]); J = np.einsum("eni,nj->eij", X[T], dN)
        G = np.einsum("nj,eji->eni", dN, np.linalg.inv(J)); B = np.zeros((len(T), 3, 12)); B[:, 0, 0::2] = G[:, :, 0]; B[:, 1, 1::2] = G[:, :, 1]; B[:, 2, 0::2] = G[:, :, 1]; B[:, 2, 1::2] = G[:, :, 0]; Bs.append((B, np.abs(np.linalg.det(J))))
    K = sum(np.einsum("eki,kl,elj,e->eij", B, D, B, d * thickness / 6) for B, d in Bs); dof = np.stack([2 * T, 2 * T + 1], 2).reshape(len(T), 12)
    A = sp.csr_matrix((K.ravel(), (np.repeat(dof, 12, 1).ravel(), np.tile(dof, (1, 12)).ravel())), (2 * N, 2 * N)); F = np.zeros(2 * N); held = set()
    edge = lambda x, y, r: np.where(np.abs(np.hypot(X[:, 0] - x, X[:, 1] - y) - r) < .02)[0]
    for x, y, r in fixed:
        i = edge(x, y, r); assert len(i), f"no hole of radius {r} at {x},{y}"; held |= set(2 * i) | set(2 * i + 1)
    for x, y, r, fx, fy in loads:
        i = edge(x, y, r); assert len(i), f"no hole of radius {r} at {x},{y}"; w = np.maximum((X[i] - [x, y]) @ [fx, fy], 0); w = w / w.sum(); F[2 * i] += w * fx; F[2 * i + 1] += w * fy
    fr = np.setdiff1d(np.arange(2 * N), list(held)); u = np.zeros(2 * N); u[fr] = sl.spsolve(A[fr][:, fr].tocsc(), F[fr])
    S = np.mean([np.einsum("kl,elj,ej->ek", D, B, u[dof]) for B, _ in Bs], 0); vm = np.sqrt(S[:, 0]**2 - S[:, 0]*S[:, 1] + S[:, 1]**2 + 3*S[:, 2]**2); k = vm.argmax(); at = X[T[k, :3]].mean(0).round(2).tolist()
    print(f"{name}: peak {vm[k]/1000:.1f} ksi, safety factor {yield_psi/vm[k]:.1f}, deflection {np.abs(u).max():.3f} in, worst at {at}"); return yield_psi / vm[k]
