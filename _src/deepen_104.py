SPEC = {'d_usbands': [('@', ['Live','Chicago','Boston','Kansas','America','X','Cake','Train','Heart','Poison','Bread','Survivor','Hole','Television','Garbage'])],
 'd_threestars': [('@', ['Glory','Philadelphia','Much Ado About Nothing'])],
 'd_twotoms': [('@', ['The Outsiders|outsiders','Taps','Magnolia','Tropic Thunder','Rock of Ages','Elvis','Asteroid City','Pinocchio'])]}
import json
_A = json.load(open('anchors.json'))
SPEC = {ds: [(_A[ds] if a.startswith('@') else a, l) for a, l in g] for ds, g in SPEC.items()}
