SPEC = {'d_ukbands': [('@', ['Asia','Japan','Texas','James','Cast','Squid','Shame','Rainbow','Wire','Magazine','Camel','Caravan','Thunder','Embrace','Athlete','Reef','Gomez'])]}
import json
_A = json.load(open('anchors.json'))
SPEC = {ds: [(_A[ds] if a.startswith('@') else a, l) for a, l in g] for ds, g in SPEC.items()}
