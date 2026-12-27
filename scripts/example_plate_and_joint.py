"""Smallest complete example: a bearing plate, a shaft, one working joint. Offline by default.

  python example_plate_and_joint.py          dry run, no API calls
  python example_plate_and_joint.py --live   creates a new private document (about 20 calls)
"""
import json, os, sys
import onshape_client
from onshape_cad import ASSETS, Assembly, Doc, Sketch, Studio
from frc_math import hexagon

live = "--live" in sys.argv
if live:
    doc = Doc.create("FRC skill example")
else:
    n = [0]
    def fake(method, path, body):
        n[0] += 1; return {"featureState": {"featureStatus": "OK"}, "feature": {"featureId": f"F{n[0]}"}}
    onshape_client.DRY_RUN = fake; doc = Doc("d" * 24, "w" * 24, "p" * 24, "a" * 24)

shape = [(0, 0), (8, 0), (8, 5), (0, 5)]; shaft = (4, 2.5)
s = Studio(doc); sk = Sketch().poly(shape, .4).circle(*shaft, 1.125)
f = s.sketch("Front", sk, "Plate profile"); plate = s.yplate(f, 0, .25, "Plate", parts=[("Bearing plate 1/4", "6061", "metal")])
f = s.sketch("Front", Sketch().poly(hexagon(shaft)), "Shaft profile"); rod = s.yplate(f, -1, 3, "Shaft", parts=[("Shaft 1/2 hex", "7075", "metal")])
c = s.connectors("Front", shaft, [rod, plate], "SPIN", axis_y=True)
s.save_ids("example_feature_ids.json")
print("features", len(s.fid), "failed", s.bad, "parts planned", len(s.parts))
if live:
    s.finish(json.load(open(os.path.join(ASSETS, "materials.json"))), {"metal": (176, 184, 192, 255)})
    a = Assembly(doc); a.insert([a.own_studio()]); own = a.connector_owners()
    print(a.mate("REVOLUTE", "SPIN test", ([own[c[0]]], c[0]), ([own[c[1]]], c[1]), (0, 90)), "asked for 120, got", a.pose(SPIN=120))
