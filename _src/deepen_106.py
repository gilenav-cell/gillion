SPEC = {'d_90ssitcom': [('@', "Cheers;Sex and the City;Mr. Belvedere;ALF;The Cosby Show|cosby show;Growing Pains;Who's the Boss?|whos the boss;Perfect Strangers;Head of the Class;Charles in Charge;227;Amen;Newhart;Night Court;The Golden Girls|golden girls;Designing Women;The Wonder Years|wonder years;Doogie Howser, M.D.|doogie howser;Out of This World;My Two Dads;Just the Ten of Us;The Hogan Family|hogan family;Dear John;Anything but Love;A Different World|different world;Empty Nest;Dream On;Action;Weird Science;Harry and the Hendersons".split(';'))]}
import json
_A = json.load(open('anchors.json'))
SPEC = {ds: [(_A[ds] if a.startswith('@') else a, l) for a, l in g] for ds, g in SPEC.items()}
