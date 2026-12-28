#!/usr/bin/env python3
"""Builds data.js for Gillion: datasets, prompts with points, and round schedules."""
import json, math, random, re, unicodedata, sys
import geonamescache

random.seed(1225)

def norm(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn')
    s = s.lower().replace('&', ' and ')
    s = re.sub(r"['’.`]", '', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s).strip()
    s = re.sub(r'^the ', '', s)
    s = re.sub(r'\bsaint\b', 'st', s)
    return re.sub(r'\s+', ' ', s).strip()

DS = {}          # dataset id -> list of {d, k}
PROMPTS = []     # all prompts

def add_ds(name, ents):
    """ents: list of (display, [aliases]) in fame order (most obvious first)."""
    assert name not in DS, 'dataset name used twice: ' + name
    out = []
    for d, al in ents:
        keys = []
        for a in [d] + list(al):
            n = norm(a)
            if n and n not in keys:
                keys.append(n)
        out.append({'d': d, 'k': keys})
    DS[name] = out
    return out

def parse(text):
    """'Display|alias|alias' per line -> list of (display,[aliases])."""
    res = []
    for line in text.strip().split('\n'):
        line = line.strip()
        if not line:
            continue
        parts = [p.strip() for p in line.split('|')]
        res.append((parts[0], parts[1:]))
    return res

# Rare points by how deep in the list an answer sits (0 = the most obvious, 1 = the rarest). Thirteen steps, so going
# deeper keeps paying more; only the rarest 6% or so are worth the full 100.
TIERS_13 = [(0.10, 10), (0.18, 15), (0.26, 20), (0.34, 25), (0.42, 30), (0.50, 40), (0.58, 50), (0.66, 60), (0.74, 70), (0.81, 80), (0.88, 90), (0.94, 95), (9, 100)]
# 26 Dec, later: nineteen steps, one every 5 points, so each step deeper in a list pays a little more.
TIERS = [(0.07, 10), (0.13, 15), (0.19, 20), (0.25, 25), (0.31, 30), (0.37, 35), (0.43, 40), (0.49, 45), (0.55, 50), (0.60, 55), (0.65, 60), (0.70, 65),
         (0.75, 70), (0.80, 75), (0.84, 80), (0.88, 85), (0.92, 90), (0.96, 95), (9, 100)]
# The 26 Dec Daily Challenge went live on the 13-step scale; its five Rare lists keep it so everyone on that day's board is scored alike.
KEEP_13 = {'oscaractor', 'salad', 'sleuth', 'wrestlemove', 'warmovie'}

def rare(q, cat, kind, ds, valid_idx, minimum=4, soft=()):
    valid = sorted(set(valid_idx))
    n = len(valid)
    if n < minimum:
        return False
    N = len(DS[ds])
    ans = []
    for pos, ei in enumerate(valid):
        s = 0.5 * ((pos + 0.5) / n) + 0.5 * (ei / max(1, N - 1))
        pts = next(p for th, p in (TIERS_13 if ds in KEEP_13 else TIERS) if s < th)
        ans.append([ei, pts])
    hard = [a for a in ans if a[0] not in soft]
    if len(hard) < minimum:
        return False
    for a in ans:
        if a[0] in soft: a[1] = min(a[1], 85)
    hard[0][1] = 10
    hard[-1][1] = 100
    PROMPTS.append({'m': 'r', 'q': q, 'c': cat, 'kind': kind, 'ds': ds, 'a': ans})
    return True

_DAILY_FROZEN_C = {'celebheight', 'cooktime', 'rings', 'lifespan', 'timeofday', 'vehlen', 'oscarwins', 'volts', 'deep', 'screensize'}
def closest(q, cat, kind, ds, target, tstr, values, fmt, mode, scale):
    """values: {ei: [numbers]}; mode 'ratio' (scale = factor at which score hits 0) or 'abs'."""
    ans = []
    for ei, vals in values.items():
        best = None
        for v in vals:
            if mode == 'ratio':
                err = abs(math.log(v / target)) / math.log(scale)
            else:
                err = abs(v - target) / scale
            if best is None or err < best[0]:
                best = (err, v)
        pts = max(5, min(99, round(100 * (1 - best[0]))))
        # 27 Dec audit: far answers no longer all collapse to 5. Past 0.8 of the scale the score eases from 20 down to 5 at twice the scale,
        # so a miss by a little more than the scale still beats a wild miss. The two Daily sets already played keep the old curve.
        if best[0] > 0.8 and ds not in _DAILY_FROZEN_C:
            pts = max(5, round(20 - (best[0] - 0.8) / 1.2 * 15))
        ans.append([ei, pts, fmt(best[1]), best[0]])
    ans.sort(key=lambda a: a[3])
    top = ans[0][3]
    for a in ans:
        if a[3] <= top + 1e-9:
            a[1] = 100
    ans = [[a[0], a[1], a[2]] for a in ans]
    PROMPTS.append({'m': 'c', 'q': q, 'c': cat, 'kind': kind, 'ds': ds, 't': tstr, 'a': ans})

# ───────────────────────── COUNTRIES ─────────────────────────
# ISO | names used for letter rules (first = display) ; extra aliases after '#'. Fame order.
COUNTRY_TXT = """
US|United States#usa|united states of america|america|us|u s a|the states
CA|Canada
MX|Mexico
CN|China
JP|Japan
FR|France
DE|Germany
GB|United Kingdom#uk|great britain|britain|england|u k
IT|Italy
ES|Spain
RU|Russia
IN|India
BR|Brazil
AU|Australia
EG|Egypt
IE|Ireland
GR|Greece
KR|South Korea#korea|s korea|republic of korea
AR|Argentina
ZA|South Africa
IL|Israel
UA|Ukraine
TR|Turkey#turkiye
IR|Iran
IQ|Iraq
SA|Saudi Arabia#saudi
CU|Cuba
JM|Jamaica
VN|Vietnam#viet nam
TH|Thailand
PH|Philippines#phillipines|philipines
KP|North Korea#n korea|dprk
AF|Afghanistan
PK|Pakistan
SE|Sweden
NO|Norway
CH|Switzerland
NL|Netherlands#holland|the netherlands
PL|Poland
PT|Portugal
CO|Colombia#columbia
PE|Peru
CL|Chile
VE|Venezuela
NG|Nigeria
KE|Kenya
NZ|New Zealand
BE|Belgium
DK|Denmark
AT|Austria
FI|Finland
IS|Iceland
ID|Indonesia
SG|Singapore
SY|Syria
MA|Morocco
ET|Ethiopia
HT|Haiti
DO|Dominican Republic#dr|dominican
CR|Costa Rica
PA|Panama
EC|Ecuador
BO|Bolivia
UY|Uruguay
PY|Paraguay
GT|Guatemala
HN|Honduras
SV|El Salvador#salvador
NI|Nicaragua
BS|Bahamas
CZ|Czech Republic|Czechia
HU|Hungary
RO|Romania
HR|Croatia
TW|Taiwan
MY|Malaysia
NP|Nepal
BD|Bangladesh
LK|Sri Lanka
MN|Mongolia
KZ|Kazakhstan
AE|United Arab Emirates#uae|emirates|u a e
QA|Qatar
KW|Kuwait
LB|Lebanon
JO|Jordan
YE|Yemen
LY|Libya
DZ|Algeria
TN|Tunisia
SD|Sudan
SO|Somalia
GH|Ghana
UG|Uganda
TZ|Tanzania
RW|Rwanda
ZW|Zimbabwe
MG|Madagascar
CD|DR Congo|Democratic Republic of the Congo|Congo#drc|dr congo|democratic republic of congo|congo kinshasa|zaire
SN|Senegal
CM|Cameroon
CI|Ivory Coast|Cote d'Ivoire#cote divoire
AO|Angola
MZ|Mozambique
ZM|Zambia
BW|Botswana
NA|Namibia
ML|Mali
NE|Niger
TD|Chad
LR|Liberia
SL|Sierra Leone
FJ|Fiji
RS|Serbia
BG|Bulgaria
SK|Slovakia
SI|Slovenia
BA|Bosnia and Herzegovina#bosnia|bosnia herzegovina
AL|Albania
LT|Lithuania
LV|Latvia
EE|Estonia
BY|Belarus
GE|Georgia
AM|Armenia
AZ|Azerbaijan
LU|Luxembourg
MC|Monaco
VA|Vatican City|Holy See#vatican|the vatican
MT|Malta
CY|Cyprus
ME|Montenegro
MK|North Macedonia|Macedonia
MD|Moldova
XK|Kosovo
LI|Liechtenstein#lichtenstein
AD|Andorra
SM|San Marino
KH|Cambodia
LA|Laos
MM|Myanmar|Burma
UZ|Uzbekistan
TM|Turkmenistan
TJ|Tajikistan
KG|Kyrgyzstan#kirghizstan|kyrgystan
OM|Oman
BH|Bahrain
BT|Bhutan
MV|Maldives
BN|Brunei
TL|East Timor|Timor-Leste#timor leste|timor
PS|Palestine
BZ|Belize
GY|Guyana
SR|Suriname
TT|Trinidad and Tobago#trinidad|trinidad tobago
BB|Barbados
GD|Grenada
LC|Saint Lucia#st lucia
DM|Dominica
AG|Antigua and Barbuda#antigua
KN|Saint Kitts and Nevis#st kitts|st kitts and nevis|saint kitts
VC|Saint Vincent and the Grenadines#st vincent|saint vincent|st vincent and the grenadines
PG|Papua New Guinea#png
WS|Samoa
TO|Tonga
VU|Vanuatu
SB|Solomon Islands#solomons
FM|Micronesia#federated states of micronesia
PW|Palau
MH|Marshall Islands
KI|Kiribati
NR|Nauru
TV|Tuvalu
MW|Malawi
GA|Gabon
CG|Republic of the Congo|Congo-Brazzaville#congo brazzaville|congo republic
TG|Togo
BJ|Benin
BF|Burkina Faso#burkina
GN|Guinea
GW|Guinea-Bissau#guinea bissau
GQ|Equatorial Guinea
GM|Gambia#the gambia
MR|Mauritania
MU|Mauritius
SC|Seychelles
KM|Comoros
CV|Cape Verde|Cabo Verde
ST|Sao Tome and Principe#sao tome
DJ|Djibouti
ER|Eritrea
SS|South Sudan
CF|Central African Republic#car
BI|Burundi
LS|Lesotho
SZ|Eswatini|Swaziland
"""
gc = geonamescache.GeonamesCache().get_countries()
LANDLOCKED = set("AF AD AM AT AZ BY BT BO BW BF BI CF TD CZ SZ ET HU KZ XK KG LA LS LI LU MW ML MD MN NP NE MK PY RW SM RS SK SS CH TJ TM UG UZ VA ZM ZW".split())
ISLAND = set("JP GB IE IS CU JM HT DO BS PH ID SG LK TW MG NZ AU FJ MT CY BH MV TL TT BB GD LC DM AG KN VC PG WS TO VU SB FM PW MH KI NR TV MU SC KM CV ST".split())
CONT_OVERRIDE = {'RU': ['EU', 'AS'], 'TR': ['AS', 'EU'], 'GE': ['AS', 'EU'], 'AM': ['AS', 'EU'], 'AZ': ['AS', 'EU'],
                 'CY': ['EU', 'AS'], 'KZ': ['AS', 'EU'], 'EG': ['AF', 'AS'], 'TL': ['AS'], 'XK': ['EU']}
CAP_OVERRIDE = {
    'BO': ['La Paz', 'Sucre'], 'ZA': ['Pretoria', 'Cape Town', 'Bloemfontein'],
    'LK': ['Colombo', 'Sri Jayawardenepura Kotte', 'Kotte'], 'KZ': ['Astana', 'Nur-Sultan'],
    'BI': ['Gitega', 'Bujumbura'], 'MM': ['Naypyidaw', 'Nay Pyi Taw', 'Naypyitaw'], 'UA': ['Kyiv', 'Kiev'],
    'TZ': ['Dodoma', 'Dar es Salaam'], 'CI': ['Yamoussoukro', 'Abidjan'], 'NL': ['Amsterdam', 'The Hague'],
    'MY': ['Kuala Lumpur', 'Putrajaya'], 'BJ': ['Porto-Novo', 'Cotonou'], 'SZ': ['Mbabane', 'Lobamba'],
    'PW': ['Ngerulmud', 'Melekeok'], 'IL': ['Jerusalem', 'Tel Aviv'], 'PS': ['Ramallah', 'East Jerusalem'],
    'US': ['Washington, D.C.', 'Washington', 'Washington DC', 'DC'], 'VA': ['Vatican City'], 'SG': ['Singapore'],
    'MC': ['Monaco'], 'NR': ['Yaren'], 'CH': ['Bern', 'Berne'], 'IN': ['New Delhi', 'Delhi'],
    'XK': ['Pristina', 'Prishtina'], 'KI': ['Tarawa', 'South Tarawa'], 'TV': ['Funafuti'], 'MH': ['Majuro'],
    'FM': ['Palikir'], 'TO': ["Nuku'alofa", 'Nukualofa'], 'TD': ["N'Djamena", 'Ndjamena'], 'LU': ['Luxembourg', 'Luxembourg City'],
    'KW': ['Kuwait City', 'Kuwait'], 'GT': ['Guatemala City', 'Guatemala'], 'PA': ['Panama City', 'Panama'],
    'MX': ['Mexico City'], 'DJ': ['Djibouti', 'Djibouti City'], 'SM': ['San Marino'], 'ST': ['Sao Tome'],
    'CR': ['San Jose'], 'CO': ['Bogota'], 'BR': ['Brasilia'], 'PY': ['Asuncion'], 'CM': ['Yaounde'], 'TG': ['Lome'],
    'IS': ['Reykjavik'], 'MD': ['Chisinau'], 'MV': ['Male'], 'DZ': ['Algiers'], 'EC': ['Quito'], 'AD': ['Andorra la Vella', 'Andorra'],
    'TN': ['Tunis'], 'KG': ['Bishkek'], 'ET': ['Addis Ababa'], 'MN': ['Ulaanbaatar', 'Ulan Bator'], 'CN': ['Beijing', 'Peking'],
    'AG': ["St. John's", 'Saint Johns'], 'GD': ["St. George's", 'Saint Georges'], 'DM': ['Roseau'], 'KN': ['Basseterre'],
    'LC': ['Castries'], 'VC': ['Kingstown'], 'CV': ['Praia'], 'GQ': ['Malabo'], 'SS': ['Juba'], 'BN': ['Bandar Seri Begawan'],
    'RO': ['Bucharest'], 'PL': ['Warsaw'], 'CZ': ['Prague'], 'AT': ['Vienna'], 'IT': ['Rome'], 'GR': ['Athens'],
    'PT': ['Lisbon'], 'DK': ['Copenhagen'], 'RS': ['Belgrade'], 'RU': ['Moscow'], 'BE': ['Brussels'], 'EG': ['Cairo'],
    'CU': ['Havana'], 'SY': ['Damascus'], 'SA': ['Riyadh'], 'IR': ['Tehran'], 'IQ': ['Baghdad'], 'KP': ['Pyongyang'],
    'KR': ['Seoul'], 'JP': ['Tokyo'], 'TW': ['Taipei'], 'AF': ['Kabul'], 'QA': ['Doha'], 'YE': ['Sanaa', "Sana'a"],
    'LY': ['Tripoli'], 'SO': ['Mogadishu'], 'ER': ['Asmara'], 'MR': ['Nouakchott'], 'SD': ['Khartoum'], 'NP': ['Kathmandu'],
    'BT': ['Thimphu'], 'BD': ['Dhaka'], 'UZ': ['Tashkent'], 'TM': ['Ashgabat'], 'TJ': ['Dushanbe'], 'AZ': ['Baku'],
    'AM': ['Yerevan'], 'GE': ['Tbilisi'], 'BF': ['Ouagadougou'], 'MG': ['Antananarivo'], 'SC': ['Victoria'], 'KM': ['Moroni'],
    'MU': ['Port Louis'], 'HT': ['Port-au-Prince', 'Port au Prince'], 'TT': ['Port of Spain'], 'PG': ['Port Moresby'], 'VU': ['Port Vila'],
    'ES': ['Madrid'], 'GB': ['London'], 'FR': ['Paris'], 'DE': ['Berlin'], 'CA': ['Ottawa'], 'AU': ['Canberra'], 'NZ': ['Wellington'],
    'TR': ['Ankara'], 'PK': ['Islamabad'], 'NG': ['Abuja'], 'KE': ['Nairobi'], 'VN': ['Hanoi'], 'TH': ['Bangkok'], 'PH': ['Manila'],
    'ID': ['Jakarta'], 'PE': ['Lima'], 'CL': ['Santiago'], 'AR': ['Buenos Aires'], 'VE': ['Caracas'], 'UY': ['Montevideo'],
    'SE': ['Stockholm'], 'NO': ['Oslo'], 'FI': ['Helsinki'], 'IE': ['Dublin'], 'HU': ['Budapest'], 'HR': ['Zagreb'], 'BG': ['Sofia'],
    'SK': ['Bratislava'], 'SI': ['Ljubljana'], 'BA': ['Sarajevo'], 'AL': ['Tirana'], 'LT': ['Vilnius'], 'LV': ['Riga'], 'EE': ['Tallinn'],
    'BY': ['Minsk'], 'MT': ['Valletta'], 'CY': ['Nicosia'], 'ME': ['Podgorica'], 'MK': ['Skopje'], 'LI': ['Vaduz'],
    'KH': ['Phnom Penh'], 'LA': ['Vientiane'], 'OM': ['Muscat'], 'BH': ['Manama'], 'TL': ['Dili'], 'BZ': ['Belmopan'],
    'GY': ['Georgetown'], 'SR': ['Paramaribo'], 'BB': ['Bridgetown'], 'WS': ['Apia'], 'SB': ['Honiara'], 'FJ': ['Suva'],
    'MW': ['Lilongwe'], 'GA': ['Libreville'], 'CG': ['Brazzaville'], 'CD': ['Kinshasa'], 'GN': ['Conakry'], 'GW': ['Bissau'],
    'GM': ['Banjul'], 'CF': ['Bangui'], 'LS': ['Maseru'], 'SN': ['Dakar'], 'AO': ['Luanda'], 'MZ': ['Maputo'], 'ZM': ['Lusaka'],
    'BW': ['Gaborone'], 'NA': ['Windhoek'], 'ML': ['Bamako'], 'NE': ['Niamey'], 'LR': ['Monrovia'], 'SL': ['Freetown'],
    'GH': ['Accra'], 'UG': ['Kampala'], 'RW': ['Kigali'], 'ZW': ['Harare'], 'MA': ['Rabat'], 'JO': ['Amman'], 'LB': ['Beirut'],
    'AE': ['Abu Dhabi'], 'DO': ['Santo Domingo'], 'HN': ['Tegucigalpa'], 'SV': ['San Salvador'], 'NI': ['Managua'], 'BS': ['Nassau'],
    'JM': ['Kingston'], 'MY2': [], 'UA2': [],
}
countries = []
missing = []
for line in COUNTRY_TXT.strip().split('\n'):
    left, _, extra = line.partition('#')
    parts = left.split('|')
    iso, names = parts[0], parts[1:]
    aliases = [a for a in extra.split('|') if a]
    g = gc.get(iso)
    if not g:
        missing.append(iso); continue
    caps = CAP_OVERRIDE.get(iso)
    if not caps:
        missing.append('cap:' + iso + ':' + g['capital']); caps = [g['capital']]
    countries.append({'iso': iso, 'names': names, 'aliases': aliases, 'caps': caps,
                      'cont': CONT_OVERRIDE.get(iso, [g['continentcode']]),
                      'area': g['areakm2'], 'pop': g['population'], 'nb': g['neighbours'].split(',') if g['neighbours'] else []})
if missing:
    print('MISSING', missing, file=sys.stderr)
ISO_IDX = {c['iso']: i for i, c in enumerate(countries)}
add_ds('country', [(c['names'][0], c['names'][1:] + c['aliases']) for c in countries])
add_ds('capital', [(c['caps'][0], c['caps'][1:]) for c in countries])

def letters_only(s):
    return re.sub(r'[^a-z]', '', norm(s))

GEO, CAPS = 'Countries', 'Capitals'
for L in 'ABCDEFGHIJKLMNOPRSTUV':
    v = [i for i, c in enumerate(countries) if any(norm(n).startswith(L.lower()) for n in c['names'])]
    rare(f'Name a country that starts with {L}', GEO, 'c-start', 'country', v, soft={i for i in v if not norm(countries[i]['names'][0]).startswith(L.lower())})
for L in 'ZKWYJQVX':
    v = [i for i, c in enumerate(countries) if any(L.lower() in norm(n) for n in c['names'])]
    rare(f'Name a country with the letter {L} anywhere in its name', GEO, 'c-has', 'country', v, soft={i for i in v if L.lower() not in norm(countries[i]['names'][0])})
for suf, label in [('ia', '-IA'), ('land', '-LAND'), ('stan', '-STAN'), ('y', 'the letter Y'), ('o', 'the letter O'), ('n', 'the letter N')]:
    v = [i for i, c in enumerate(countries) if any(norm(n).endswith(suf) for n in c['names'])]
    rare(f'Name a country that ends in {label}', GEO, 'c-end', 'country', v, soft={i for i in v if not norm(countries[i]['names'][0]).endswith(suf)})
for code, label in [('AF', 'in Africa'), ('AS', 'in Asia'), ('EU', 'in Europe'), ('SA', 'in South America'),
                    ('NA', 'in North America (Central America and the Caribbean count)'), ('OC', 'in Oceania')]:
    v = [i for i, c in enumerate(countries) if code in c['cont']]
    rare(f'Name a country {label}', GEO, 'c-cont', 'country', v)
rare('Name a landlocked country', GEO, 'c-prop', 'country', [i for i, c in enumerate(countries) if c['iso'] in LANDLOCKED])
rare('Name an island nation', GEO, 'c-prop', 'country', [i for i, c in enumerate(countries) if c['iso'] in ISLAND])
rare('Name a country with exactly 4 letters in its name', GEO, 'c-prop', 'country',
     [i for i, c in enumerate(countries) if len(letters_only(c['names'][0])) == 4 and ' ' not in c['names'][0]])
rare('Name a country with a name of two or more words', GEO, 'c-prop', 'country',
     [i for i, c in enumerate(countries) if ' ' in c['names'][0] or '-' in c['names'][0]])
for iso in ['CN', 'RU', 'BR', 'DE', 'FR', 'TR', 'SA', 'PL', 'IN', 'AT']:
    c = countries[ISO_IDX[iso]]
    v = [ISO_IDX[n] for n in c['nb'] if n in ISO_IDX]
    rare(f"Name a country that borders {c['names'][0]}", GEO, 'c-border', 'country', v)
for code, label in [('EU', 'Europe'), ('AS', 'Asia'), ('AF', 'Africa'), ('SA', 'South America')]:
    v = [i for i, c in enumerate(countries) if code in c['cont']]
    rare(f'Name a national capital city in {label}', CAPS, 'cap-cont', 'capital', v)
for L in 'ABCDKLMPST':
    v = [i for i, c in enumerate(countries) if norm(c['caps'][0]).startswith(L.lower())]
    rare(f'Name a national capital city that starts with {L}', CAPS, 'cap-start', 'capital', v)

def fmt_pop(v):
    m = v / 1e6
    if m >= 100: return f'{m:.0f}M'
    if m >= 1: return f'{m:.1f}M'
    return f'{v/1e3:.0f}K'
def fmt_km(v):
    return f'{v:,.0f} km²'
pv = {i: [c['pop']] for i, c in enumerate(countries) if c['pop'] > 0}
for t, s in [(1e6, '1 million'), (2e6, '2 million'), (3e6, '3 million'), (5e6, '5 million'), (7e6, '7 million'), (10e6, '10 million'),
             (15e6, '15 million'), (20e6, '20 million'), (30e6, '30 million'), (40e6, '40 million'), (50e6, '50 million'),
             (70e6, '70 million'), (100e6, '100 million'), (150e6, '150 million'), (250e6, '250 million')]:
    closest(f'Name a country with a population closest to {s}', GEO, 'k-cpop', 'country', t, s, pv, fmt_pop, 'ratio', 4)
av = {i: [c['area']] for i, c in enumerate(countries) if c['area'] and c['area'] > 0}
for t, s in [(1e4, '10,000 km² (a bit smaller than Connecticut)'), (5e4, '50,000 km² (a bit smaller than West Virginia)'), (1e5, '100,000 km² (about Virginia)'),
             (2.5e5, '250,000 km² (about Oregon)'), (5e5, '500,000 km² (about California plus Maine)'), (1e6, '1 million km²'),
             (2e6, '2 million km²'), (5e6, '5 million km²')]:
    closest(f'Name a country with an area closest to {s}', GEO, 'k-carea', 'country', t, s.split(' (')[0], av, fmt_km, 'ratio', 4)

# ───────────────────────── US STATES ─────────────────────────
# name|capital|pop 2020 (M)|area (k sq mi)|statehood|electoral votes
STATE_TXT = """
Alabama|Montgomery|5.02|52.4|1819|9
Alaska|Juneau|0.73|665.4|1959|3
Arizona|Phoenix|7.15|114.0|1912|11
Arkansas|Little Rock|3.01|53.2|1836|6
California|Sacramento|39.54|163.7|1850|54
Colorado|Denver|5.77|104.1|1876|10
Connecticut|Hartford|3.61|5.5|1788|7
Delaware|Dover|0.99|2.5|1787|3
Florida|Tallahassee|21.54|65.8|1845|30
Georgia|Atlanta|10.71|59.4|1788|16
Hawaii|Honolulu|1.46|10.9|1959|4
Idaho|Boise|1.84|83.6|1890|4
Illinois|Springfield|12.81|57.9|1818|19
Indiana|Indianapolis|6.79|36.4|1816|11
Iowa|Des Moines|3.19|56.3|1846|6
Kansas|Topeka|2.94|82.3|1861|6
Kentucky|Frankfort|4.51|40.4|1792|8
Louisiana|Baton Rouge|4.66|52.4|1812|8
Maine|Augusta|1.36|35.4|1820|4
Maryland|Annapolis|6.18|12.4|1788|10
Massachusetts|Boston|7.03|10.6|1788|11
Michigan|Lansing|10.08|96.7|1837|15
Minnesota|St. Paul|5.71|86.9|1858|10
Mississippi|Jackson|2.96|48.4|1817|6
Missouri|Jefferson City|6.15|69.7|1821|10
Montana|Helena|1.08|147.0|1889|4
Nebraska|Lincoln|1.96|77.3|1867|5
Nevada|Carson City|3.10|110.6|1864|6
New Hampshire|Concord|1.38|9.3|1788|4
New Jersey|Trenton|9.29|8.7|1787|14
New Mexico|Santa Fe|2.12|121.6|1912|5
New York|Albany|20.20|54.6|1788|28
North Carolina|Raleigh|10.44|53.8|1789|16
North Dakota|Bismarck|0.78|70.7|1889|3
Ohio|Columbus|11.80|44.8|1803|17
Oklahoma|Oklahoma City|3.96|69.9|1907|7
Oregon|Salem|4.24|98.4|1859|8
Pennsylvania|Harrisburg|13.00|46.1|1787|19
Rhode Island|Providence|1.10|1.5|1790|4
South Carolina|Columbia|5.12|32.0|1788|9
South Dakota|Pierre|0.89|77.1|1889|3
Tennessee|Nashville|6.91|42.1|1796|11
Texas|Austin|29.15|268.6|1845|40
Utah|Salt Lake City|3.27|84.9|1896|6
Vermont|Montpelier|0.64|9.6|1791|3
Virginia|Richmond|8.63|42.8|1788|13
Washington|Olympia|7.71|71.4|1889|12
West Virginia|Charleston|1.79|24.2|1863|4
Wisconsin|Madison|5.89|65.5|1848|10
Wyoming|Cheyenne|0.58|97.8|1890|3
"""
STATE_FAME = """California, Texas, Florida, New York, Hawaii, Alaska, Virginia, Washington, Colorado, Arizona, Nevada, Georgia,
Illinois, Ohio, Michigan, Pennsylvania, Massachusetts, New Jersey, North Carolina, Oregon, Tennessee, Louisiana, Utah, Montana,
Maine, Kentucky, Alabama, Mississippi, Minnesota, Wisconsin, Indiana, Missouri, South Carolina, Maryland, Kansas, Oklahoma,
Idaho, Iowa, Vermont, Connecticut, New Mexico, Wyoming, West Virginia, Arkansas, Nebraska, New Hampshire, North Dakota,
South Dakota, Delaware, Rhode Island"""
CAP_FAME = """Boston, Atlanta, Phoenix, Denver, Honolulu, Nashville, Austin, Sacramento, Salt Lake City, Richmond, Oklahoma City,
Indianapolis, Columbus, Raleigh, Baton Rouge, Little Rock, Albany, Tallahassee, Boise, Des Moines, Santa Fe, Juneau, Madison,
Hartford, Providence, Charleston, Montgomery, Jackson, Lansing, Springfield, St. Paul, Annapolis, Trenton, Harrisburg, Columbia,
Topeka, Lincoln, Cheyenne, Salem, Olympia, Helena, Bismarck, Dover, Carson City, Jefferson City, Frankfort, Concord, Augusta,
Montpelier, Pierre"""
srows = {}
for line in STATE_TXT.strip().split('\n'):
    n, cap, pop, area, yr, ev = line.split('|')
    srows[n] = dict(name=n, cap=cap, pop=float(pop), area=float(area), yr=int(yr), ev=int(ev))
sfame = [x.strip() for x in STATE_FAME.replace('\n', ' ').split(',')]
cfame = [x.strip() for x in CAP_FAME.replace('\n', ' ').split(',')]
assert sorted(sfame) == sorted(srows), set(sfame) ^ set(srows)
assert sorted(cfame) == sorted(r['cap'] for r in srows.values()), set(cfame) ^ set(r['cap'] for r in srows.values())
states = [srows[n] for n in sfame]
assert sum(s_['ev'] for s_ in states) == 535
ABBR = dict(zip("Alabama Alaska Arizona Arkansas California Colorado Connecticut Delaware Florida Georgia Hawaii Idaho Illinois Indiana Iowa Kansas Kentucky Louisiana Maine Maryland Massachusetts Michigan Minnesota Mississippi Missouri Montana Nebraska Nevada NewHampshire NewJersey NewMexico NewYork NorthCarolina NorthDakota Ohio Oklahoma Oregon Pennsylvania RhodeIsland SouthCarolina SouthDakota Tennessee Texas Utah Vermont Virginia Washington WestVirginia Wisconsin Wyoming".split(),
                "AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()))
add_ds('state', [(s['name'], []) for s in states])
SI = {s['name']: i for i, s in enumerate(states)}
cap_state = {r['cap']: r['name'] for r in srows.values()}
add_ds('statecap', [(c, ['Saint Paul'] if c == 'St. Paul' else []) for c in cfame])
CI = {c: i for i, c in enumerate(cfame)}
ST, SC_ = 'US States', 'Capitals'
def sset(names):
    return [SI[n.strip()] for n in names.split(',')]
rare('Name a US state', ST, 's-any', 'state', range(50))
for L in 'MNAIW':
    rare(f'Name a US state that starts with {L}', ST, 's-start', 'state', [i for i, s in enumerate(states) if s['name'].startswith(L)])
for L in 'KWYVGD':
    rare(f'Name a US state with the letter {L} anywhere in its name', ST, 's-has', 'state', [i for i, s in enumerate(states) if L.lower() in s['name'].lower()])
rare('Name a US state that ends in the letter A', ST, 's-end', 'state', [i for i, s in enumerate(states) if s['name'].endswith('a')])
rare('Name a US state with a two-word name', ST, 's-prop', 'state', [i for i, s in enumerate(states) if ' ' in s['name']])
rare('Name a US state with 5 or fewer letters in its name', ST, 's-prop', 'state', [i for i, s in enumerate(states) if len(s['name']) <= 5])
rare('Name a US state that borders Canada (water borders count)', ST, 's-border', 'state',
     sset('Alaska,Washington,Idaho,Montana,North Dakota,Minnesota,Michigan,New York,Vermont,New Hampshire,Maine,Ohio,Pennsylvania'))
rare('Name one of the original 13 colonies', ST, 's-hist', 'state',
     sset('Virginia,Massachusetts,New York,Pennsylvania,Georgia,New Jersey,North Carolina,South Carolina,Maryland,Connecticut,Delaware,New Hampshire,Rhode Island'))
rare('Name a US state that touches the Pacific Ocean', ST, 's-coast', 'state', sset('California,Oregon,Washington,Alaska,Hawaii'))
rare('Name a US state that touches the Atlantic Ocean', ST, 's-coast', 'state',
     sset('Maine,New Hampshire,Massachusetts,Rhode Island,Connecticut,New York,New Jersey,Delaware,Maryland,Virginia,North Carolina,South Carolina,Georgia,Florida'))
rare('Name a US state on the Gulf Coast', ST, 's-coast', 'state', sset('Texas,Louisiana,Mississippi,Alabama,Florida'))
rare('Name a US state that borders Virginia', ST, 's-border', 'state', sset('Maryland,West Virginia,Kentucky,Tennessee,North Carolina'))
rare('Name a US state that borders Tennessee', ST, 's-border', 'state', sset('Kentucky,Virginia,North Carolina,Georgia,Alabama,Mississippi,Arkansas,Missouri'))
rare('Name a US state that borders Missouri', ST, 's-border', 'state', sset('Iowa,Illinois,Kentucky,Tennessee,Arkansas,Oklahoma,Kansas,Nebraska'))
rare('Name a US state with more than 10 million people', ST, 's-size', 'state', [i for i, s in enumerate(states) if s['pop'] > 10])
rare('Name a US state with fewer than 1.5 million people', ST, 's-size', 'state', [i for i, s in enumerate(states) if s['pop'] < 1.5])
rare('Name a US state that joined the Union after 1880', ST, 's-hist', 'state', [i for i, s in enumerate(states) if s['yr'] > 1880])
rare('Name a US state capital', SC_, 'sc-any', 'statecap', range(50))
for L in 'SCB':
    rare(f'Name a US state capital that starts with {L}', SC_, 'sc-start', 'statecap', [i for i, c in enumerate(cfame) if c.startswith(L)])
rare('Name a US state capital with a two-word name (or longer)', SC_, 'sc-prop', 'statecap', [i for i, c in enumerate(cfame) if ' ' in c])
rare("Name a US state capital that is also its state's biggest city", SC_, 'sc-prop', 'statecap',
     [CI[c.strip()] for c in 'Phoenix,Little Rock,Denver,Atlanta,Honolulu,Boise,Indianapolis,Des Moines,Boston,Jackson,Columbus,Oklahoma City,Providence,Nashville,Salt Lake City,Charleston,Cheyenne'.split(',')])

def fmt_m(v): return f'{v:.1f}M' if v >= 1 else f'{v*1000:.0f}K'
def fmt_sqmi(v): return f'{v*1000:,.0f} sq mi'
def fmt_yr(v): return str(int(v))
def fmt_ev(v): return f'{int(v)} votes'
for t, s in [(1, '1 million'), (2, '2 million'), (3, '3 million'), (4.5, '4.5 million'), (6, '6 million'), (8, '8 million'), (10, '10 million'), (13, '13 million'), (20, '20 million')]:
    closest(f'Name a US state with a population closest to {s}', ST, 'k-spop', 'state', t, s, {i: [x['pop']] for i, x in enumerate(states)}, fmt_m, 'ratio', 3)
for t in [10, 25, 40, 55, 70, 85, 100, 150]:
    s = f'{t},000 square miles'
    closest(f'Name a US state with an area closest to {s}', ST, 'k-sarea', 'state', t, s, {i: [x['area']] for i, x in enumerate(states)}, fmt_sqmi, 'ratio', 3)
for t in [1790, 1800, 1815, 1830, 1850, 1865, 1880, 1900, 1950]:
    closest(f'Name a US state that joined the Union closest to {t}', ST, 'k-syear', 'state', t, str(t), {i: [x['yr']] for i, x in enumerate(states)}, fmt_yr, 'abs', 60)
for t in [5, 8, 10, 12, 15, 20, 30]:
    closest(f'Name a US state with electoral votes closest to {t}', ST, 'k-sev', 'state', t, f'{t} votes', {i: [x['ev']] for i, x in enumerate(states)}, fmt_ev, 'ratio', 2.5)

# ───────────────────────── PRESIDENTS ─────────────────────────
# display|aliases...|#numbers|inauguration years|birth year  (fame order)
PRES_TXT = """
George Washington|washington;1;1789;1732
Abraham Lincoln|lincoln|abe lincoln;16;1861;1809
Donald Trump|trump;45,47;2017,2025;1946
Barack Obama|obama;44;2009;1961
Joe Biden|biden|joseph biden;46;2021;1942
John F. Kennedy|kennedy|jfk|john kennedy;35;1961;1917
Thomas Jefferson|jefferson;3;1801;1743
Franklin D. Roosevelt|fdr|franklin roosevelt|franklin delano roosevelt|roosevelt;32;1933;1882
Bill Clinton|clinton|william clinton;42;1993;1946
George W. Bush|bush|george bush|w bush|bush jr|george w bush|dubya;43;2001;1946
Ronald Reagan|reagan;40;1981;1911
Richard Nixon|nixon;37;1969;1913
Theodore Roosevelt|teddy roosevelt|teddy|theodore roosevelt|t roosevelt;26;1901;1858
George H.W. Bush|hw bush|george hw bush|bush sr|george h w bush|h w bush|bush senior;41;1989;1924
Jimmy Carter|carter|james carter;39;1977;1924
John Adams|adams;2;1797;1735
Andrew Jackson|jackson;7;1829;1767
Dwight D. Eisenhower|eisenhower|ike|dwight eisenhower;34;1953;1890
Ulysses S. Grant|grant|ulysses grant;18;1869;1822
Harry S. Truman|truman|harry truman;33;1945;1884
James Madison|madison;4;1809;1751
Lyndon B. Johnson|lbj|lyndon johnson|johnson;36;1963;1908
Woodrow Wilson|wilson;28;1913;1856
Gerald Ford|ford;38;1974;1913
James Monroe|monroe;5;1817;1758
Herbert Hoover|hoover;31;1929;1874
John Quincy Adams|jqa|quincy adams|john q adams;6;1825;1767
William Howard Taft|taft|william taft;27;1909;1857
Andrew Johnson;17;1865;1808
Calvin Coolidge|coolidge;30;1923;1872
William McKinley|mckinley;25;1897;1843
Grover Cleveland|cleveland;22,24;1885,1893;1837
James K. Polk|polk|james polk;11;1845;1795
James A. Garfield|garfield|james garfield;20;1881;1831
Warren G. Harding|harding|warren harding;29;1921;1865
Martin Van Buren|van buren|vanburen;8;1837;1782
John Tyler|tyler;10;1841;1790
Zachary Taylor|taylor;12;1849;1784
William Henry Harrison|harrison|william harrison|wh harrison;9;1841;1773
James Buchanan|buchanan;15;1857;1791
Rutherford B. Hayes|hayes|rutherford hayes;19;1877;1822
Franklin Pierce|pierce;14;1853;1804
Millard Fillmore|fillmore;13;1850;1800
Benjamin Harrison|ben harrison|b harrison;23;1889;1833
Chester A. Arthur|arthur|chester arthur;21;1881;1829
"""
pres = []
for line in PRES_TXT.strip().split('\n'):
    names, nums, yrs, born = line.split(';')
    np_ = names.split('|')
    pres.append(dict(d=np_[0], al=np_[1:], nums=[int(x) for x in nums.split(',')], yrs=[int(x) for x in yrs.split(',')], born=int(born)))
assert len(pres) == 45 and sorted(n for p in pres for n in p['nums']) == list(range(1, 48))
add_ds('pres', [(p['d'], p['al']) for p in pres])
PI = {p['d']: i for i, p in enumerate(pres)}
PR = 'Presidents'
def last(p):
    n = p['d']
    return 'Van Buren' if 'Van Buren' in n else n.split()[-1]
rare('Name a US president', PR, 'p-any', 'pres', range(45))
rare('Name a US president who took office before 1850', PR, 'p-era', 'pres', [i for i, p in enumerate(pres) if min(p['yrs']) < 1850])
rare('Name a US president who took office between 1850 and 1950', PR, 'p-era', 'pres', [i for i, p in enumerate(pres) if any(1850 <= y <= 1950 for y in p['yrs'])])
rare('Name a US president who took office after 1950', PR, 'p-era', 'pres', [i for i, p in enumerate(pres) if max(p['yrs']) > 1950])
for L in 'HTJCMBW':
    rare(f'Name a US president whose last name starts with {L}', PR, 'p-start', 'pres', [i for i, p in enumerate(pres) if last(p).startswith(L)])
rare('Name a US president who died in office', PR, 'p-fact', 'pres',
     [PI[n] for n in ['Abraham Lincoln', 'John F. Kennedy', 'Franklin D. Roosevelt', 'William McKinley', 'James A. Garfield', 'Warren G. Harding', 'Zachary Taylor', 'William Henry Harrison']])
rare('Name a US president who was born in Virginia', PR, 'p-fact', 'pres',
     [PI[n] for n in ['George Washington', 'Thomas Jefferson', 'James Madison', 'James Monroe', 'Woodrow Wilson', 'John Tyler', 'Zachary Taylor', 'William Henry Harrison']])
rare('Name a US president with a last name of 4 or fewer letters', PR, 'p-fact', 'pres', [i for i, p in enumerate(pres) if len(last(p)) <= 4])
def fmt_no(v): return f'No. {int(v)}'
for t in [5, 10, 15, 20, 25, 30, 35, 40]:
    closest(f'Name the US president closest to number {t} in order (Washington is 1)', PR, 'k-pnum', 'pres', t, f'No. {t}', {i: p['nums'] for i, p in enumerate(pres)}, fmt_no, 'abs', 12)
for t in [1800, 1830, 1850, 1870, 1900, 1925, 1950, 1975]:
    closest(f'Name a US president who took office closest to {t}', PR, 'k-pyear', 'pres', t, str(t), {i: p['yrs'] for i, p in enumerate(pres)}, fmt_yr, 'abs', 40)
for t in [1750, 1800, 1850, 1900, 1930]:
    closest(f'Name a US president born closest to {t}', PR, 'k-pborn', 'pres', t, str(t), {i: [p['born']] for i, p in enumerate(pres)}, fmt_yr, 'abs', 50)

# ───────────────────────── ELEMENTS ─────────────────────────
import periodictable
ELEM_FAME = """Oxygen, Hydrogen, Gold, Carbon, Helium, Iron, Silver, Nitrogen, Sodium, Calcium, Copper, Neon, Aluminum, Uranium, Lead,
Mercury, Zinc, Potassium, Chlorine, Silicon, Lithium, Titanium, Platinum, Magnesium, Sulfur, Plutonium, Tin, Nickel, Fluorine, Iodine,
Phosphorus, Argon, Radium, Krypton, Tungsten, Cobalt, Chromium, Arsenic, Boron, Xenon, Radon, Barium, Manganese, Beryllium, Bromine,
Cesium, Bismuth, Palladium, Zirconium, Selenium, Strontium, Gallium, Germanium, Cadmium, Francium, Einsteinium, Polonium, Americium,
Californium, Iridium, Osmium, Vanadium, Scandium, Rubidium, Antimony, Tellurium, Thorium, Molybdenum, Niobium, Indium, Thallium,
Rhodium, Ruthenium, Technetium, Hafnium, Tantalum, Rhenium, Astatine, Yttrium, Lanthanum, Cerium, Neodymium, Europium, Curium,
Berkelium, Fermium, Nobelium, Mendelevium, Neptunium, Actinium, Protactinium, Lawrencium, Rutherfordium, Dubnium, Seaborgium,
Bohrium, Hassium, Meitnerium, Darmstadtium, Roentgenium, Copernicium, Nihonium, Flerovium, Moscovium, Livermorium, Tennessine,
Oganesson, Praseodymium, Promethium, Samarium, Gadolinium, Terbium, Dysprosium, Holmium, Erbium, Thulium, Ytterbium, Lutetium"""
efame = [x.strip() for x in ELEM_FAME.replace('\n', ' ').split(',')]
pt = {}
for e in periodictable.elements:
    if e.number > 0:
        nm = e.name.capitalize()
        nm = {'Aluminium': 'Aluminum', 'Caesium': 'Cesium', 'Sulphur': 'Sulfur'}.get(nm, nm)
        pt[nm] = (e.number, e.symbol)
assert sorted(efame) == sorted(pt), (set(efame) ^ set(pt))
EAL = {'Aluminum': ['aluminium'], 'Cesium': ['caesium'], 'Sulfur': ['sulphur'], 'Tungsten': ['wolfram'], 'Mercury': ['quicksilver']}
add_ds('elem', [(e, EAL.get(e, [])) for e in efame])
EI = {e: i for i, e in enumerate(efame)}
SCI = 'Science'
rare('Name a chemical element', SCI, 'e-any', 'elem', range(118))
for L in 'CSBNTRPAM':
    rare(f'Name a chemical element that starts with {L}', SCI, 'e-start', 'elem', [i for i, e in enumerate(efame) if e.startswith(L)])
rare('Name a noble gas', SCI, 'e-fact', 'elem', [EI[e] for e in ['Helium', 'Neon', 'Argon', 'Krypton', 'Xenon', 'Radon', 'Oganesson']])
rare('Name a chemical element with a one-letter symbol', SCI, 'e-fact', 'elem', [i for i, e in enumerate(efame) if len(pt[e][1]) == 1])
rare('Name a chemical element named after a person', SCI, 'e-fact', 'elem',
     [EI[e] for e in ['Einsteinium', 'Curium', 'Fermium', 'Mendelevium', 'Nobelium', 'Lawrencium', 'Rutherfordium', 'Seaborgium', 'Bohrium',
                      'Meitnerium', 'Roentgenium', 'Copernicium', 'Flerovium', 'Oganesson', 'Gadolinium', 'Samarium']])
rare('Name a chemical element that does NOT end in -IUM', SCI, 'e-fact', 'elem', [i for i, e in enumerate(efame) if not e.endswith('ium')])
def fmt_at(v): return f'No. {int(v)}'
for t in [6, 12, 20, 26, 33, 40, 47, 55, 62, 70, 79, 86, 92, 100, 110]:
    closest(f'Name the chemical element with an atomic number closest to {t}', SCI, 'k-atom', 'elem', t, f'No. {t}', {i: [pt[e][0]] for i, e in enumerate(efame)}, fmt_at, 'abs', 20)

# ───────────────────────── SPORTS ─────────────────────────
SP = 'Sports'
def teams(ds, txt):
    """City|Nickname|flags|extra aliases"""
    rows = []
    for line in txt.strip().split('\n'):
        p = [x.strip() for x in line.split('|')]
        city, nick, flags = p[0], p[1], p[2]
        rows.append(dict(d=f'{city} {nick}'.strip(), al=[a for a in [nick, city] + p[3:] if a], f=flags, nick=nick))
    add_ds(ds, [(r['d'], r['al']) for r in rows])
    return rows
NFL = teams('nfl', """
Dallas|Cowboys|N
New England|Patriots|A|pats
Kansas City|Chiefs|A|kc
Green Bay|Packers|N
Philadelphia|Eagles|Nx|philly
Pittsburgh|Steelers|A
San Francisco|49ers|N|niners|forty niners|sf
New York|Giants|N|ny giants
Washington|Commanders|N|redskins
Chicago|Bears|Nx
Las Vegas|Raiders|A|oakland raiders|vegas
Baltimore|Ravens|Ax
Denver|Broncos|Ax
Seattle|Seahawks|Nx
Miami|Dolphins|Ax
Buffalo|Bills|A0
New York|Jets|A|ny jets
Los Angeles|Rams|Nx|la rams
New Orleans|Saints|N
Detroit|Lions|N0x
Minnesota|Vikings|N0
Cleveland|Browns|A0
Cincinnati|Bengals|A0x
Tampa Bay|Buccaneers|N|bucs|tampa
Atlanta|Falcons|N0x
Carolina|Panthers|N0x
Los Angeles|Chargers|A0|la chargers|san diego chargers
Arizona|Cardinals|N0x
Indianapolis|Colts|Ax|indy
Houston|Texans|A0
Tennessee|Titans|A0
Jacksonville|Jaguars|A0x|jags
""")
rare('Name an NFL team', SP, 'nfl', 'nfl', range(32))
rare('Name an NFL team in the AFC', SP, 'nfl', 'nfl', [i for i, t in enumerate(NFL) if 'A' in t['f']])
rare('Name an NFL team in the NFC', SP, 'nfl', 'nfl', [i for i, t in enumerate(NFL) if 'N' in t['f']])
rare('Name an NFL team that has never won a Super Bowl', SP, 'nfl', 'nfl', [i for i, t in enumerate(NFL) if '0' in t['f']])
rare('Name an NFL team named after an animal', SP, 'nfl', 'nfl', [i for i, t in enumerate(NFL) if 'x' in t['f']])
NBA = teams('nba', """
Los Angeles|Lakers|W|la lakers
Golden State|Warriors|W|dubs
Boston|Celtics|E
Chicago|Bulls|E
New York|Knicks|E
Miami|Heat|E
Brooklyn|Nets|E
Dallas|Mavericks|W|mavs
San Antonio|Spurs|W
Philadelphia|76ers|E|sixers|philly
Milwaukee|Bucks|E
Phoenix|Suns|W
Los Angeles|Clippers|W|la clippers
Denver|Nuggets|W
Oklahoma City|Thunder|W|okc
Cleveland|Cavaliers|E|cavs
Houston|Rockets|W
Toronto|Raptors|E
Washington|Wizards|E
Portland|Trail Blazers|W|blazers|trailblazers
Atlanta|Hawks|E
Orlando|Magic|E
Detroit|Pistons|E
Utah|Jazz|W
Minnesota|Timberwolves|W|wolves|twolves
Sacramento|Kings|W
New Orleans|Pelicans|W|pels
Memphis|Grizzlies|W|grizz
Charlotte|Hornets|E
Indiana|Pacers|E
""")
rare('Name an NBA team', SP, 'nba', 'nba', range(30))
rare('Name an NBA team in the Western Conference', SP, 'nba', 'nba', [i for i, t in enumerate(NBA) if t['f'] == 'W'])
rare('Name an NBA team in the Eastern Conference', SP, 'nba', 'nba', [i for i, t in enumerate(NBA) if t['f'] == 'E'])
MLB = teams('mlb', """
New York|Yankees|A|yanks
Los Angeles|Dodgers|N|la dodgers
Boston|Red Sox|A|redsox
Chicago|Cubs|N
Atlanta|Braves|N
New York|Mets|N
Houston|Astros|A
San Francisco|Giants|N|sf giants
St. Louis|Cardinals|N|cards
Philadelphia|Phillies|N|philly
Washington|Nationals|N|nats
Baltimore|Orioles|A|os
Toronto|Blue Jays|A|jays|bluejays
Chicago|White Sox|A|whitesox
Detroit|Tigers|A
San Diego|Padres|N
Seattle|Mariners|A
Texas|Rangers|A
Los Angeles|Angels|A|anaheim angels|la angels
|Athletics|A|as|oakland athletics|oakland|sacramento athletics|sacramento|las vegas athletics
Minnesota|Twins|A
Cleveland|Guardians|A|indians
Kansas City|Royals|A
Pittsburgh|Pirates|N
Cincinnati|Reds|N
Milwaukee|Brewers|N
Tampa Bay|Rays|A|tampa
Miami|Marlins|N
Colorado|Rockies|N
Arizona|Diamondbacks|N|dbacks|d backs
""")
rare('Name an MLB team', SP, 'mlb', 'mlb', range(30))
rare('Name an MLB team in the American League', SP, 'mlb', 'mlb', [i for i, t in enumerate(MLB) if t['f'] == 'A'])
rare('Name an MLB team in the National League', SP, 'mlb', 'mlb', [i for i, t in enumerate(MLB) if t['f'] == 'N'])
NHL = teams('nhl', """
Toronto|Maple Leafs||leafs
Boston|Bruins|
New York|Rangers|
Chicago|Blackhawks|
Detroit|Red Wings||wings
Montreal|Canadiens||habs
Pittsburgh|Penguins||pens
Washington|Capitals||caps
Edmonton|Oilers|
Philadelphia|Flyers|
Vegas|Golden Knights||las vegas|knights
Tampa Bay|Lightning||bolts|tampa
Colorado|Avalanche||avs
Los Angeles|Kings||la kings
San Jose|Sharks|
New Jersey|Devils|
New York|Islanders||isles
Dallas|Stars|
St. Louis|Blues|
Vancouver|Canucks|
Calgary|Flames|
Florida|Panthers|
Carolina|Hurricanes||canes
Seattle|Kraken|
Minnesota|Wild|
Nashville|Predators||preds
Buffalo|Sabres|
Ottawa|Senators||sens
Winnipeg|Jets|
Anaheim|Ducks||mighty ducks
Columbus|Blue Jackets||jackets
Utah|Mammoth||utah hockey club
""")
rare('Name an NHL team', SP, 'nhl', 'nhl', range(32))
OLY = parse("""
Paris
London
Los Angeles|la
Tokyo
Athens
Beijing|peking
Rio de Janeiro|rio
Sydney
Atlanta
Barcelona
Rome
Berlin
Moscow
Seoul
Munich
Mexico City
Montreal
Amsterdam
Stockholm
Helsinki
Melbourne
St. Louis
Antwerp
""")
OLYY = {'Paris': [1900, 1924, 2024], 'London': [1908, 1948, 2012], 'Los Angeles': [1932, 1984], 'Tokyo': [1964, 2020], 'Athens': [1896, 2004],
        'Beijing': [2008], 'Rio de Janeiro': [2016], 'Sydney': [2000], 'Atlanta': [1996], 'Barcelona': [1992], 'Rome': [1960], 'Berlin': [1936],
        'Moscow': [1980], 'Seoul': [1988], 'Munich': [1972], 'Mexico City': [1968], 'Montreal': [1976], 'Amsterdam': [1928],
        'Stockholm': [1912], 'Helsinki': [1952], 'Melbourne': [1956], 'St. Louis': [1904], 'Antwerp': [1920]}
add_ds('oly', OLY)
rare('Name a city that has hosted the Summer Olympics', SP, 'oly', 'oly', range(len(OLY)))
for t in [1900, 1915, 1930, 1950, 1970, 1990, 2010]:
    closest(f'Name a city that hosted a Summer Olympics closest to {t}', SP, 'k-oly', 'oly', t, str(t), {i: OLYY[d] for i, (d, _) in enumerate(OLY)}, fmt_yr, 'abs', 40)

# ───────────────────────── SIMPLE LISTS ─────────────────────────
def simple(ds, text, prompts, cat, letters='', noun=None, kind=None):
    ents = parse(text)
    add_ds(ds, ents)
    for q in prompts:
        rare(q, cat, kind or ds, ds, range(len(ents)))
    for L in letters:
        rare(f'Name {noun} that starts with {L}', cat, (kind or ds) + '-start', ds, [i for i, (d, _) in enumerate(ents) if norm(d).startswith(L.lower())], minimum=5)
    return ents

POP, FOOD, MIX = 'Pop Culture', 'Food', 'Mixed Bag'
simple('reindeer', "Rudolph\nComet\nCupid\nDasher\nDancer\nPrancer\nVixen\nBlitzen|blitzen|blixem\nDonner|donder|dunder", ["Name one of Santa's reindeer"], MIX)
simple('days12', """
Five golden rings|golden rings|gold rings|rings|five gold rings|5 golden rings
A partridge in a pear tree|partridge|partridge in a pear tree|pear tree
Two turtle doves|turtle doves|doves|2 turtle doves
Three French hens|french hens|hens|3 french hens
Four calling birds|calling birds|colly birds|4 calling birds|birds
Twelve drummers drumming|drummers|drummers drumming|12 drummers drumming
Eleven pipers piping|pipers|pipers piping|11 pipers piping
Ten lords a-leaping|lords|lords a leaping|lords leaping|10 lords a leaping
Nine ladies dancing|ladies|ladies dancing|9 ladies dancing
Eight maids a-milking|maids|maids a milking|maids milking|8 maids a milking
Seven swans a-swimming|swans|swans a swimming|swans swimming|7 swans a swimming
Six geese a-laying|geese|geese a laying|geese laying|6 geese a laying
""", ['Name a gift from "The Twelve Days of Christmas"'], MIX)
simple('planet', "Earth\nMars\nJupiter\nSaturn\nVenus\nMercury\nNeptune\nUranus", ['Name a planet in our solar system'], SCI)
simple('zodiac', "Leo\nScorpio\nGemini\nAries\nTaurus\nVirgo\nCancer\nLibra\nPisces\nCapricorn\nAquarius\nSagittarius|sagitarius", ['Name a sign of the zodiac'], MIX)
simple('ivy', "Harvard\nYale\nPrinceton\nColumbia\nBrown\nCornell\nDartmouth\nPenn|upenn|university of pennsylvania|pennsylvania", ['Name an Ivy League school'], MIX)
simple('city30', """
New York|nyc|new york city
Los Angeles|la
Chicago
Houston
Philadelphia|philly
Dallas
Phoenix
San Francisco|sf
Boston
Seattle
San Diego
Las Vegas|vegas
Denver
Detroit
Washington, D.C.|washington|dc|washington dc
Austin
San Antonio
Nashville
Baltimore
Portland
Charlotte
San Jose
Memphis
Indianapolis|indy
Columbus
Jacksonville
Louisville
Oklahoma City|okc
Fort Worth|ft worth
El Paso
""", ['Name one of the 30 most populous cities in the US'], MIX)
simple('monopoly', """
Boardwalk
Park Place
Baltic Avenue|baltic
Mediterranean Avenue|mediterranean
Marvin Gardens
Pennsylvania Avenue|pennsylvania
Reading Railroad|reading
B&O Railroad|b and o|b o railroad|bo railroad|b and o railroad
Short Line|short line railroad|shortline
Pennsylvania Railroad
Illinois Avenue|illinois
Kentucky Avenue|kentucky
Indiana Avenue|indiana
New York Avenue|new york
Tennessee Avenue|tennessee
St. James Place|st james
Atlantic Avenue|atlantic
Ventnor Avenue|ventnor
Pacific Avenue|pacific
North Carolina Avenue|north carolina
St. Charles Place|st charles
States Avenue|states
Virginia Avenue|virginia
Oriental Avenue|oriental
Vermont Avenue|vermont
Connecticut Avenue|connecticut
Electric Company|electric
Water Works|waterworks
""", ['Name a property on a classic Monopoly board (railroads and utilities count)'], POP)
MONO_PRICE = {'Boardwalk': 400, 'Park Place': 350, 'Baltic Avenue': 60, 'Mediterranean Avenue': 60, 'Marvin Gardens': 280, 'Pennsylvania Avenue': 320,
              'Reading Railroad': 200, 'B&O Railroad': 200, 'Short Line': 200, 'Pennsylvania Railroad': 200, 'Illinois Avenue': 240, 'Kentucky Avenue': 220,
              'Indiana Avenue': 220, 'New York Avenue': 200, 'Tennessee Avenue': 180, 'St. James Place': 180, 'Atlantic Avenue': 260, 'Ventnor Avenue': 260,
              'Pacific Avenue': 300, 'North Carolina Avenue': 300, 'St. Charles Place': 140, 'States Avenue': 140, 'Virginia Avenue': 160,
              'Oriental Avenue': 100, 'Vermont Avenue': 100, 'Connecticut Avenue': 120, 'Electric Company': 150, 'Water Works': 150}
mono = DS['monopoly']
assert all(e['d'] in MONO_PRICE for e in mono)
for t in [75, 130, 170, 230, 275, 340]:
    closest(f'Name a classic Monopoly property with a price closest to ${t}', POP, 'k-mono', 'monopoly', t, f'${t}',
            {i: [MONO_PRICE[e['d']]] for i, e in enumerate(mono)}, lambda v: f'${int(v)}', 'abs', 150)
SCR = dict(A=1, B=3, C=3, D=2, E=1, F=4, G=2, H=4, I=1, J=8, K=5, L=1, M=3, N=1, O=1, P=3, Q=10, R=1, S=1, T=1, U=1, V=4, W=4, X=8, Y=4, Z=10)
add_ds('letter', [(L, []) for L in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'])
for t in [2, 5, 7, 9]:
    closest(f'Name a letter whose Scrabble tile is worth closest to {t} points', POP, 'k-scr', 'letter', t, f'{t} pts',
            {i: [SCR[L]] for i, L in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ')}, lambda v: f'{int(v)} pts', 'abs', 6)

simple('shakes', """
Romeo and Juliet|romeo juliet|romeo
Hamlet
Macbeth
A Midsummer Night's Dream|midsummer nights dream|midsummer|midsummer night dream
Othello
Julius Caesar|caesar
King Lear|lear
The Tempest|tempest
Much Ado About Nothing|much ado
Twelfth Night|12th night
The Merchant of Venice|merchant of venice
The Taming of the Shrew|taming of the shrew
As You Like It
Richard III|richard 3|richard the third
Henry V|henry 5|henry the fifth
Antony and Cleopatra|anthony and cleopatra|antony cleopatra
The Winter's Tale|winters tale
Measure for Measure
The Comedy of Errors|comedy of errors
Love's Labour's Lost|loves labours lost|loves labors lost
Coriolanus
Titus Andronicus|titus
Richard II|richard 2|richard the second
Henry IV|henry 4|henry iv part 1|henry iv part 2|henry the fourth
Henry VI|henry 6|henry the sixth
Henry VIII|henry 8|henry the eighth
King John
Cymbeline
Pericles
Timon of Athens|timon
Troilus and Cressida|troilus
All's Well That Ends Well|alls well
The Merry Wives of Windsor|merry wives of windsor|merry wives
The Two Gentlemen of Verona|two gentlemen of verona
The Two Noble Kinsmen|two noble kinsmen
""", ['Name a play by Shakespeare'], POP)
simple('greek', """
Zeus
Poseidon
Hades
Athena
Apollo
Aphrodite
Ares
Hermes
Hera
Artemis
Dionysus|dionysos|bacchus
Hephaestus|hephaistos
Demeter
Persephone
Eros
Nike
Hestia
Pan
Helios
Hecate
Hercules|heracles
Kratos
Nyx
Uranus|ouranos
Chaos|khaos
Oceanus
Hyperion
Circe
Psyche
The Fates|fates|moirai
The Muses|muses|calliope
Charon
Leto
Themis
Phoebe
Nemesis
Hypnos
Thanatos
Iris
Morpheus
Gaia
Cronus|kronos|cronos
Rhea
Prometheus
Atlas
Selene
Eos
Asclepius
Tyche
Eris
Hebe
Pontus
Tartarus
Erebus
Tethys
Theia
Coeus
Mnemosyne
Iapetus
Epimetheus
Metis
Dione
Triton
Proteus
Amphitrite
Thetis
Aeolus
Boreas
Zephyrus|zephyr
Notus
Eurus
Ananke
The Graces|graces|charites
The Furies|furies|erinyes
Eileithyia
Enyo
Deimos
Phobos
Harmonia
Himeros
Anteros
Hymen|hymenaios
Plutus
Priapus
Silenus
Aristaeus
Hygieia
Panacea
Dike
Eirene
Eunomia
Bia
Zelus
Momus
Geras
Lyssa
Ate
Pheme
Styx
Lethe
Asteria
Astraea
Pallas
Crius
Maia
Aether
Hemera
Chronos
Phanes
Nereus
Galatea
Calypso
Astraeus
Perses
Menoetius
Clymene
Eurybia
Thaumas
Electra
Hesperus
Phosphorus|eosphorus
The Horae|horae|hours
Comus
Oizys
Moros
Apate
Dolos
Philotes
Ker|keres
Limos
Ponos
Algos|algea
Horkos
Hybris|hubris
Peitho
Pothos
Hedone
Elpis
Eleos
Aidos
Soter
Soteria
Homonoia
Arete
Sophrosyne
Techne
Paean|paeon
Iaso
Aceso
Aegle
Telesphorus
Epione
Melinoe
Macaria
Zagreus
Triptolemus
Iacchus
Despoina
Britomartis|dictynna
Leucothea|ino
Palaemon|melicertes
Glaucus
Phorcys
Ceto
Eurynome
Doris
Nerites
Achelous
Alpheus
Scamander
Peneus
Inachus
Asopus
Cephissus
Eridanos
Enyalius
Alala
Polemos
Phobetor
Phantasos
Oneiroi|oneiros
Pasithea
Aura
Chloris
Carpo
Thallo
Auxo
Antheia
Hegemone
Pandia
Ersa|herse
Nephele
Perse|perseis
Phoebus|phoebus apollo
Kore
Pluto
Hermaphroditus
Adrasteia|adrastea
Amalthea
Kairos|caerus
Aion
Horme
Penia
Poros
Eupheme
Euthenia
Philophrosyne
Eucleia|eukleia
Hesychia
Dysnomia
Mania|maniae
Achlys
Makhai
""", ['Name a Greek god or goddess (Titans count)'], POP)
simple('norse', "Thor\nOdin|woden|wotan\nLoki\nFreya|freyja\nHel|hela\nBaldur|balder|baldr\nHeimdall\nFrigg|frigga\nTyr\nFreyr|frey\nSif\nHodr|hod|hoder\nVali\nMagni\nModi\nAegir\nSigyn\nEir\nSol|sunna\nNjord\nBragi\nIdun|idunn\nVidar\nSkadi\nUllr\nMimir\nForseti\nVe\nVili\nBor\nBuri\nRan\nGefjon|gefion\nNanna\nFulla\nSaga\nSjofn\nLofn\nVar\nVor\nSyn\nHlin\nGna\nMani\nDagr\nNott\nJord\nRindr\nThrud\nKvasir\nHoenir\nLodur\nOd|odr\nGullveig\nNerthus\nDelling\nHermod|hermóðr\nBestla\nYmir\nSurtr|surt\nFenrir|fenris\nJormungandr|jörmungandr|midgard serpent\nSleipnir\nSnotra\nRind\nGerd|gerðr|gerdr\nNarfi|nari\nHnoss\nGersemi\nMeili\nOstara|eostre|ēostre\nTuisto\nIng|yngvi\nNehalennia\nBaduhenna\nTanfana\nIrpa\nThorgerd|þorgerðr hölgabrúðr|thorgerdr holgabrudr\nBeyla\nByggvir\nThjalfi|þjálfi\nRoskva|röskva\nNorns|the norns|urd|verdandi|skuld|urðr\nValkyries|valkyrie|brunhild|brynhildr\nDisir|dísir\nAngrboda|angrboða\nVanir|the vanir\nAesir|æsir|the aesir\nElli\nNjörun\nHlodyn|hlóðyn\nSinthgunt", ['Name a Norse god or goddess'], POP)
simple('princess', """
Cinderella
Ariel|the little mermaid
Belle
Snow White
Jasmine
Elsa
Rapunzel
Moana
Anna
Mulan
Pocahontas
Tiana
Aurora|sleeping beauty
Merida
Raya
""", ['Name a Disney princess (Elsa and Anna count)'], POP)
simple('dwarf', "Dopey\nGrumpy\nSleepy\nHappy\nSneezy\nBashful\nDoc", ['Name one of the Seven Dwarfs'], POP)
simple('pixar', """
Toy Story
Finding Nemo|nemo
The Incredibles|incredibles
Cars
Up
Monsters, Inc.|monsters inc|monsters incorporated
Inside Out
Coco
Ratatouille|ratatoullie
WALL-E|wall e|walle
Toy Story 2
Toy Story 3
Finding Dory|dory
A Bug's Life|bugs life
Toy Story 4
Incredibles 2|the incredibles 2
Inside Out 2
Monsters University
Brave
Soul
Luca
Cars 2
Cars 3
Turning Red
Onward
Elemental
Lightyear
The Good Dinosaur|good dinosaur
Elio
Toy Story 5
Hoppers
""", ['Name a Pixar movie'], POP)
simple('swift', """
1989
Red
Fearless
Reputation|rep
Folklore
Lover
Midnights
Speak Now
Evermore
The Tortured Poets Department|tortured poets department|ttpd|tortured poets
The Life of a Showgirl|life of a showgirl|showgirl
Taylor Swift|debut|self titled
""", ['Name a Taylor Swift studio album'], POP)
simple('office', """
Michael Scott|michael
Dwight Schrute|dwight
Jim Halpert|jim
Pam Beesly|pam|pam halpert|beesly
Kevin Malone|kevin
Angela Martin|angela|martin
Andy Bernard|andy
Stanley Hudson|stanley|hudson
Creed Bratton|creed
Oscar Martinez|oscar|martinez
Toby Flenderson|toby|flenderson
Kelly Kapoor|kelly
Ryan Howard|ryan
Phyllis Vance|phyllis
Meredith Palmer|meredith|palmer
Darryl Philbin|darryl|daryl
Erin Hannon|erin|hannon
Jan Levinson|jan
Holly Flax|holly
Gabe Lewis|gabe
Karen Filippelli|karen
Roy Anderson|roy|anderson
Jo Bennett|jo
Charles Miner|charles
Deangelo Vickers|deangelo
Prison Mike
Date Mike
Michael Scarn
Recyclops
Hank the security guard|hank|hank tate
Carol Stills|carol
Cece Halpert|cece
The Scranton Strangler|scranton strangler
Senator Robert Lipton|the senator|senator|robert lipton
Nate Nickerson|nate
Val Johnson|val
Cathy Simms|cathy
Josh Porter|josh
Katy the purse girl|katy|purse girl|katy moore
Helene Beesly|helene|pams mom
Sprinkles
Bandit
Goldenface|lloyd gross|cherokee jack
David Wallace|david
Todd Packer|packer
Robert California|robert
Nellie Bertram|nellie
Mose Schrute|mose
Bob Vance|bob vance vance refrigeration
Pete Miller|pete|plop
Clark Green|clark
Danny Cordray|danny
Jordan Garfield|jordan
Donna Newton|donna
Hide|hidetoshi|hidetoshi hasagawa
Madge
Lonny
Glenn
Nick the IT guy
Sadiq
Ed Truck
Hunter
Devon|devon white
Tony Gardner
Martin Nash
Hannah Smoterich-Barr|hannah
Isabel Poreba|isabel
Penny Beesly
Philip Halpert
Astrid|astrid levinson
Luke Cooper
Sasha Flenderson|sasha
Jada
Esther Bruegger|esther
Zeke Schrute|zeke
Rolf Ahl|rolf
Trevor
Gil
Brian the boom guy|boom guy
Michael Klump
Blind Guy McSqueezy
Samuel L. Chang
Billy Merchant
Elizabeth the stripper
Vikram
Troy Underbridge
Kendall
Kenny Anderson
Mr. Brown
David Brent
Robert Dunder|dunder
Robert Mifflin
Princess Lady
Jake Palmer
Melissa Hudson
Cynthia
Brenda Matlowe|brenda
Fred Henry
Merv Bronte
Aunt Shirley
Jessica
Garbage
Ravi
A.J.|aj
Walter Bernard Sr.
Walter Bernard Jr.|walter jr
Ellen Bernard
Justine
Pete Halpert
Tom Halpert
Betsy Halpert
Gerald Halpert
William Beesly
Meemaw|mee-maw
Teri Hudson
Casey Dean
Matt|matt the warehouse guy
Irene
Angelo Grotti|grotti
Deborah Shoshlefski|ben nugent
Christian
Julius Erving|dr. j
W.B. Jones
Harry Jannerone
Rachel Wallace
Teddy Wallace
Broccoli Rob
Lefevre|mr. lefevre
Erik Ward
Alan Brand
Dan Gore
Stu
Ronni
Chet Montgomery
Concierge Marie|marie
Tom Peets
""", ['Name a character from The Office (US)'], POP)
simple('fruit', """
Apple
Banana
Orange
Strawberry
Grape|grapes
Watermelon
Pineapple
Mango
Peach
Pear
Cherry|cherries
Blueberry|blueberries
Lemon
Lime
Raspberry|raspberries
Kiwi|kiwifruit
Grapefruit
Coconut
Pomegranate
Plum
Cantaloupe|cantelope|cantaloup
Melon
Blackberry|blackberries
Apricot
Avocado
Tomato
Papaya
Fig
Cranberry|cranberries
Honeydew|honeydew melon
Tangerine
Clementine
Nectarine
Guava
Passion fruit|passionfruit
Dragon fruit|dragonfruit|pitaya
Lychee|litchi
Date|dates
Persimmon
Kumquat
Raisin|raisins
Prune|prunes
Key lime
Navel orange
Concord grape
Muscadine|scuppernong
Star fruit|starfruit|carambola
Jackfruit
Durian
Plantain
Mulberry
Elderberry
Gooseberry
Boysenberry
Currant|blackcurrant|black currant|red currant
Quince
Tamarind
Olive
Pomelo
Mandarin|mandarin orange
Blood orange
Huckleberry
Acai|acai berry
Goji berry|goji
Breadfruit
Soursop
Rambutan
Mangosteen
Longan
Loquat
Cherimoya
Ugli fruit|ugli
Yuzu
Prickly pear|cactus pear
Lingonberry
Cloudberry
Jujube
Pawpaw|paw paw
Feijoa
Tangelo
Crabapple|crab apple
Bergamot
Citron
Marionberry
Loganberry
Dewberry
Salmonberry
Serviceberry|juneberry|saskatoon
Chokeberry|aronia
Bilberry
Redcurrant
Sea buckthorn
Medlar
Sapodilla
Sapote|mamey
Jabuticaba
Pitanga|surinam cherry
Acerola
Camu camu
Cupuacu
Noni
Salak|snake fruit
Langsat
Ackee
Miracle fruit|miracle berry
Kiwano|horned melon
Pepino melon|pepino
Tamarillo
Ground cherry|physalis|cape gooseberry|golden berry
Buddha's hand|buddhas hand
Calamansi|calamondin
Meyer lemon
Satsuma
Cara Cara orange|cara cara
Valencia orange
Finger lime
Makrut lime|kaffir lime
Sudachi
Pluot
Aprium
Plumcot
Damson
Greengage
Mirabelle
Sloe
Rose hip
Juniper berry
Mayhaw
Cotton candy grape
Casaba
Crenshaw melon
Galia melon
Canary melon
Bitter melon
Hog plum
Wax apple|rose apple
Custard apple|sugar apple|atemoya
Granadilla
Nance
Granny Smith
Honeycrisp
Fuji
Gala
Red Delicious
Golden Delicious
McIntosh
Pink Lady
Asian pear|nashi
Bartlett pear|bartlett
Bosc
Anjou
Bing cherry|bing
Rainier cherry|rainier
Maraschino cherry|maraschino
Sour cherry|tart cherry|morello
Cotton candy grapes
Sultana
Crenshaw
Galia
Muskmelon
Korean Melon
Santol
Cashew apple
Marula
Baobab
Thimbleberry
Olallieberry
Tayberry
Wineberry
Barberry
Hawthorn|haw
Red Banana
Baby Banana
Ataulfo mango|champagne mango|honey mango
Alphonso mango|alphonso
Seville orange|bitter orange
Sumo orange|sumo citrus|dekopon
Donut Peach|saturn peach
Seedless Watermelon
Golden kiwi
Black Raspberry
Pineberry
Green apple
Green Grapes
Medjool date|medjool
Black mission fig|mission fig
Naranjilla|lulo
Guarana
Maqui|maqui berry
Lucuma|lúcuma
Pequi
Genip|genipap
Mamoncillo|spanish lime|quenepa
Canistel|eggfruit
Black sapote|chocolate pudding fruit
Star Apple|caimito
Java plum|jamun
Bael|wood apple
Amla|indian gooseberry
Kokum
Ber
Monstera|monstera deliciosa
Ice cream bean
Quandong
Davidson Plum
Kakadu plum
Lilly Pilly
Kiwi Berry|hardy kiwi
""", ['Name a fruit'], FOOD, 'PBCMG', 'a fruit')
simple('cheese', """
Cheddar
Mozzarella|mozzerella
Swiss
Parmesan|parmigiano|parmigiano reggiano
American
Provolone
Brie
Feta
Gouda
Blue cheese|bleu cheese|blue|bleu
Pepper jack
Monterey Jack|jack
Colby
Goat cheese|chevre
Cream cheese
String cheese
Nacho cheese|cheese sauce|cheese whiz|cheez whiz
Kraft Singles|singles|kraft
Babybel|mini babybel
Pimento cheese
Shredded Mexican blend|mexican blend|shredded cheese|taco cheese
Laughing Cow
Spray cheese|easy cheese|cheese spread
Queso
Velveeta
Cheese curds|curds
Ricotta
Gruyere
Havarti
Muenster|munster
Cottage cheese
Camembert
Gorgonzola
Asiago
Manchego
Halloumi
Mascarpone
Pecorino|pecorino romano|romano
Burrata
Queso fresco
Cotija
Paneer
Emmental|emmentaler
Roquefort
Stilton
Limburger
Fontina
Edam
Jarlsberg
Comté|comte
Grana Padano
Beer cheese
Farmer cheese|farmers cheese
Queso blanco
Panela
Chihuahua cheese|queso chihuahua|chihuahua
Provel
Brick cheese|brick
Government cheese
Boursin
Taleggio
Raclette
Oaxaca|queso oaxaca
Colby Jack|colby-jack|cojack
Neufchatel
Wensleydale
Red Leicester
Double Gloucester|gloucester
Cheshire
Caerphilly
Lancashire
Port Salut
Butterkäse|butterkase
Tilsit
Gjetost|brunost|brown cheese
Bread cheese|juustoleipa
Kasseri
Labneh
Quark
Tomme
Reblochon
Époisses|epoisses
Morbier
Mimolette
Saint-André|saint andre|triple cream
Humboldt Fog
Cambozola
Danish blue|danablu
Maytag blue
Cabrales
Idiazabal
Mahón|mahon
Scamorza
Caciocavallo
Stracchino|crescenza
Robiola
Bel Paese
Piave
Asadero
Hoop cheese
Dubliner
Longhorn
Cantal
Saint-Nectaire|saint nectaire
Pont-l'évêque|pont l'eveque
Livarot
Brillat-Savarin|brillat savarin
Bleu d'Auvergne|bleu d'auvergne
Fourme d'Ambert
Ossau-Iraty|ossau iraty
Beaufort
Appenzeller
Tête de Moine|tete de moine
Vacherin|vacherin mont d'or
Sbrinz
Leerdammer
Maasdam
Leyden|leiden
Old Amsterdam
Esrom
Västerbotten|vasterbotten
Stracciatella
Montasio
Ricotta salata
Pecorino Toscano
Pecorino Sardo
Caciotta
Tetilla
Zamorano
Roncal
Murcia Al Vino|drunken goat
Serra da Estrela
São Jorge|sao jorge
Kefalotyri
Graviera
Mizithra|myzithra
Manouri
Kashkaval
Sirene
Akkawi|ackawi
Nabulsi
Shanklish
Chhena|chenna
Derby|sage derby
Cornish Yarg|yarg
Shropshire Blue
Stinking Bishop
Dunlop
Cashel Blue
White Stilton
Cotswold
Smoked gouda
Smoked cheddar
Sharp cheddar
White cheddar
Mild Cheddar
Baby Swiss
Lacey Swiss|lacy swiss
Marble cheese|marble cheddar|marble
Pub cheese
Port wine cheese|port wine
Fromage Blanc
Cup Cheese
Liederkranz
Teleme
Dry Jack
Point Reyes Blue|point reyes
Rogue River Blue
Cougar Gold
Pinconning
Bocconcini
Fior di latte
Buffalo mozzarella|mozzarella di bufala
Smoked mozzarella
Fresh mozzarella
Quesillo
Requesón|requeson
Queso añejo|queso anejo|anejo
Queso de bola
Kesong puti
Yak Cheese|chhurpi
Bryndza
Oscypek
Liptauer
Tvorog
Suluguni
Beyaz Peynir
Kaşar|kasar
Herve
Maroilles
Chimay
Passendale
Aged Gouda
Goat gouda
Saga Blue|saga
Fontal
Fontinella
Alpine Cheese
""", ['Name a type of cheese'], FOOD)
simple('pasta', """
Spaghetti
Penne
Macaroni|elbow|elbows|elbow macaroni
Fettuccine|fettucine|fettuccini
Lasagna|lasagne
Ravioli
Linguine|linguini
Rigatoni
Angel hair|capellini
Bow tie|bowtie|farfalle|bow ties
Rotini
Ziti
Tortellini
Shells|conchiglie|shell
Orzo
Egg noodles|egg noodle
Wagon wheels|rotelle|ruote
Thin spaghetti|spaghettini
Mostaccioli
Gnocchi
Tortiglioni
Pennette
Jumbo shells|conchiglioni|stuffed shells
Fusilli
Orecchiette
Pappardelle
Tagliatelle
Bucatini
Cavatappi
Manicotti
Cannelloni
Ditalini
Alphabet pasta|alphabets|alphabet
Couscous|pearl couscous
Acini di pepe
Fideo
Spaetzle|spatzle
Anelli|anelletti|rings
Vermicelli
Gemelli
Campanelle
Radiatore|radiatori
Cavatelli
Mafaldine|mafalda
Paccheri
Casarecce
Stelline|stars
Pastina
Trofie
Strozzapreti
Tortelloni
Agnolotti
Garganelli
Tagliolini|taglierini
Cappelletti
Mezzelune|mezzaluna
Sacchetti
Calamarata
Fregola
Pici
Bigoli
Trenette
Maltagliati
Gigli
Creste di gallo|creste
Lumache
Chitarra|spaghetti alla chitarra
Caramelle
Lasagnette
Fiori
Torchio
Mezze penne
Mezzi rigatoni
Elicoidali
Fusilli col buco|fusilli bucati
Fusilloni
Conchigliette
Cencioni
Busiate
Malloreddus
Culurgiones
Pizzoccheri
Passatelli
Testaroli
Corzetti|croxetti
Farfalline
Quadretti
Tubetti|tubettini|ditali
Zitoni
Candele
Bavette
Scialatielli
Spaghettoni
Filini
Raviolini
Pansotti
Casoncelli
Anolini
Fagottini
Gnudi
Gnocchetti
Penne rigate
Penne Lisce
Ramen
Udon
Soba
Rice noodles
Glass noodles|cellophane noodles
Tonnarelli
Strangozzi
Fileja
Lagane
Farfalloni
Fusilli lunghi|long fusilli
Maccheroni|maccheroncelli
Sedani|sedanini
Mezze maniche
Lumaconi
Pipe rigate|pipette
Chifferi
Gomiti
Riccioli
Trottole
Vesuvio
Foglie d'ulivo|foglie d'ulivo
Tortelli
Plin|agnolotti del plin
Whole wheat pasta|whole wheat
Chickpea Pasta
Tri-color rotini|tricolor rotini
Squid ink pasta|nero di seppia
Egg Pasta|pasta all'uovo
Grattini
Risoni
Semi di melone
Puntalette
Ditaloni
Strascinati
Capunti
Cicatelli
Ziti Rigati
Perciatelli
Kluski
Somen
Mei Fun|rice vermicelli
Ho Fun|chow fun
""", ['Name a type of pasta'], FOOD)
simple('spice', """
Pepper|black pepper
Salt
Cinnamon
Garlic|garlic powder
Oregano
Basil
Paprika
Cumin
Ginger
Thyme
Rosemary
Parsley
Nutmeg
Turmeric
Chili powder|chili
Italian seasoning
Taco seasoning
Old Bay
Seasoned salt|seasoning salt|lawrys
Cajun seasoning|creole seasoning|tonys
Lemon pepper
Everything bagel seasoning
Pumpkin pie spice|pumpkin spice
Steak seasoning|montreal steak seasoning
Adobo
Sazón|sazon
MSG|accent
Cayenne|cayenne pepper
Sage
Cilantro
Dill
Mint
Vanilla
Bay leaf|bay leaves
Cloves|clove
Saffron
Cardamom
Coriander
Curry powder|curry
Allspice
Onion powder
Red pepper flakes|crushed red pepper
Fennel|fennel seed
Mustard seed|mustard
Tarragon
Marjoram
Chives
Star anise
Anise
Sesame|sesame seed
Poppy seed
Sumac
Za'atar|zaatar
Caraway
Fenugreek
Lemongrass
Mace
Juniper|juniper berries
White pepper
Celery seed
Lavender
Savory
Chervil
Chipotle|chipotle powder
Garam masala
Five-spice powder|chinese five spice|five spice
Herbes de Provence|herbs de provence
Jerk seasoning|jerk
Tajín|tajin
Wasabi
Horseradish
Celery salt
Ancho|ancho chili
Aleppo pepper|aleppo
Gochugaru
Furikake
Togarashi|shichimi|shichimi togarashi
Sichuan peppercorn|szechuan peppercorn
Pink peppercorn
Ras el hanout
Berbere
Baharat
Dukkah
Hawaij
Annatto|achiote
Epazote
Makrut lime leaves|kaffir lime leaves|lime leaves
Curry leaves
Galangal
Asafoetida|hing
Nigella|black cumin|kalonji|nigella seeds
Amchur|mango powder
Filé powder|file powder|sassafras
Licorice root|licorice
Lovage
Borage
Hyssop
Lemon balm
Lemon verbena
Sorrel
Chamomile
Grains of paradise
Long pepper
Mahlab
Poultry seasoning
Garlic salt
Smoked paprika|pimentón|pimenton
Ajwain|carom seeds
Thai basil
Holy basil|tulsi
Mexican oregano
Guajillo
Tonka Bean
Peppermint
Spearmint
Harissa
Tandoori Masala|tandoori
Chaat masala
Panch phoron|panch phoran
Quatre épices|quatre epices
Mixed spice
Apple pie spice
Mulling spices
Pickling spice
Blackening Seasoning|blackened seasoning
Fajita seasoning
Chile De Árbol|chile de arbol
Black Cardamom
Black Salt|kala namak
Sea salt
Kosher salt
Himalayan pink salt|pink salt|himalayan salt
Fleur de sel
Smoked salt
Truffle salt
Dried Onion|minced onion
Dill seed
Fennel Pollen
Angelica
Rue
Shiso|perilla
Culantro|recao
Vietnamese coriander|rau ram
Pandan
Safflower
Cassia
Cinnamon Stick|cinnamon sticks
Vanilla bean
Garlic pepper
Peppercorn|peppercorns
Bouquet garni
Fines herbes
Mrs. Dash|mrs dash|dash
Tony Chachere's|tony chachere's
Slap Ya Mama
Rubbed Sage
Winter savory
""", ['Name an herb or spice'], FOOD)
simple('dog', """
Labrador|lab|labrador retriever
Golden Retriever|golden
German Shepherd|german shepard
Poodle
Terrier
Retriever
Bulldog|english bulldog
Spaniel
Setter
Beagle
Chihuahua|chiwawa|chihuaha|chiuaua
Pug
Husky|siberian husky
Dachshund|wiener dog|weiner dog|dachsund
Rottweiler|rottie
Great Dane
Boxer
Pit Bull|pitbull|pit
Corgi|welsh corgi
Dalmatian|dalmation
Doberman|doberman pinscher
Yorkie|yorkshire terrier
Shih Tzu|shitzu
French Bulldog|frenchie
Border Collie
Australian Shepherd|aussie
Greyhound
Saint Bernard
Pomeranian
Cocker Spaniel
Maltese
Boston Terrier
Jack Russell|jack russell terrier
Bernese Mountain Dog|bernese
Shiba Inu|shiba
Akita
Mastiff
Newfoundland|newfie
Bloodhound
Basset Hound|basset
Chow Chow|chow
Collie
Mutt|mixed breed|mixed|rescue dog|rescue
Sheltie|shetland sheepdog
Miniature Pinscher|min pin
Staffordshire Terrier|staffy|amstaff|staffordshire bull terrier
Italian Greyhound
Cairn Terrier|toto
American Bully|bully
Bernedoodle
Aussiedoodle
Cavapoo
Maltipoo
Puggle
Pomsky
Sheepadoodle
American Foxhound|foxhound
Sheepdog|old english sheepdog
Schnauzer
Bichon Frise|bichon
Havanese
Cavalier King Charles Spaniel|cavalier|king charles spaniel
Great Pyrenees|pyrenees
Weimaraner
Vizsla
Whippet
Samoyed
Malamute|alaskan malamute
Irish Setter
Pointer|german shorthaired pointer
Springer Spaniel|english springer spaniel
Papillon
Pekingese
Lhasa Apso
Rhodesian Ridgeback|ridgeback
Shar Pei|sharpei
Scottish Terrier|scottie
Westie|west highland terrier|west highland white terrier
Airedale|airedale terrier
Bull Terrier
Cane Corso
Belgian Malinois|malinois
Irish Wolfhound|wolfhound
Afghan Hound|afghan
Saluki
Borzoi
Basenji
Bullmastiff
Chesapeake Bay Retriever|chessie
Goldendoodle
Labradoodle
Cockapoo
Blue Heeler|australian cattle dog|heeler
Brittany|brittany spaniel
Coonhound
Wheaten Terrier|wheaten
Portuguese Water Dog
Keeshond
Leonberger
Komondor
Xoloitzcuintli|xolo
Chiweenie
Yorkipoo|yorkie poo
Schnoodle
Morkie
Shih-poo|shihpoo
Rat Terrier
Fox Terrier
Norfolk Terrier
Norwich Terrier
Border Terrier
Welsh Terrier
Kerry Blue Terrier
Bedlington Terrier
Chinese Crested
Japanese Chin
Brussels Griffon
Affenpinscher
Coton de Tulear|coton
Lagotto Romagnolo|lagotto
English Setter
Gordon Setter
Flat-Coated Retriever|flat coated retriever
Nova Scotia Duck Tolling Retriever|toller|duck toller
Boykin Spaniel
Clumber Spaniel
English Foxhound
Plott Hound
Treeing Walker Coonhound|walker hound
Redbone Coonhound|redbone
Bluetick Coonhound|bluetick
Otterhound
Scottish Deerhound|deerhound
Pharaoh Hound
Ibizan Hound
Norwegian Elkhound|elkhound
American Eskimo Dog|eskie|american eskimo
Alaskan Klee Kai|klee kai
Kuvasz
Anatolian Shepherd
Kangal
Tibetan Mastiff
Neapolitan Mastiff
Dogue de Bordeaux|french mastiff
Boerboel
Presa Canario
Dogo Argentino
Giant Schnauzer
Bouvier des Flandres|bouvier
Briard
Bearded Collie
Puli
Belgian Tervuren|tervuren
Dutch Shepherd
Kelpie
Catahoula Leopard Dog|catahoula
Carolina Dog
Mountain Cur|cur
Tibetan Terrier
Schipperke
Cardigan Welsh Corgi|cardigan corgi
Greater Swiss Mountain Dog|swissy
Thai Ridgeback
Jindo
Tosa
""", ['Name a dog breed'], MIX, 'BSPC', 'a dog breed')
simple('car', """
Toyota
Ford
Honda
Chevrolet|chevy
Tesla
BMW
Mercedes|mercedes benz|mercedes-benz|benz
Nissan
Jeep
Audi
Kia
Hyundai
Subaru
Volkswagen|vw
Dodge
Lexus
Ferrari
Porsche
Lamborghini|lambo
Mazda
GMC
Cadillac
Volvo
Ram
Buick
Chrysler
Acura
Infiniti
Lincoln
Land Rover|range rover
Jaguar
Mini|mini cooper
Mitsubishi
Fiat
Bentley
Rolls-Royce|rolls royce|rolls
Maserati
Aston Martin
McLaren
Bugatti
Alfa Romeo
Genesis
Rivian
Lucid
Polestar
Suzuki
Peugeot
Renault
Citroen
Saab
Pontiac
Saturn
Hummer
Oldsmobile
Mercury
Plymouth
Scion
Lotus
Koenigsegg
Pagani
Skoda
Opel
Isuzu
BYD
Smart
Maybach
DeLorean
Datsun
Studebaker
Geo
Daewoo
Vauxhall
Seat
Tata
AMC|american motors
Eagle
Shelby
Fisker
MG
Packard
Nash
Hudson
DeSoto
Edsel
Tucker
Duesenberg
Pierce-Arrow|pierce arrow
Willys
Kaiser
Checker
Karma
VinFast
Nio
Xpeng
Geely
Chery
Great Wall
Xiaomi
Triumph
Austin-Healey|austin healey
Morgan
TVR
Rover
Lancia
Dacia
Lada
Yugo
Trabant
Holden
Mahindra
Proton
SsangYong
Daihatsu
Cupra
Alpine
Rimac
Pininfarina
Spyker
Hennessey
SSC
Saleen
Panoz
Ineos
Scout
Canoo
Lordstown
Nikola
Faraday Future
Bollinger
Rambler
Cord
Auburn
Stutz
International Harvester|international
Moskvitch
Maruti|maruti suzuki
Li Auto
Zeekr
Austin
Morris
Jensen
Reliant
Sunbeam
Hillman
Wolseley
Caterham
Ariel
Perodua
Aptera
DS|ds automobiles
Abarth
De Tomaso|detomaso
Bizzarrini
Hispano-Suiza|hispano suiza
Delahaye
Talbot
Simca
Panhard
Facel Vega
Borgward
NSU
DKW
Horch
Auto Union
Goggomobil
Messerschmitt
Donkervoort
DAF
Tatra
Zastava
GAZ|volga
UAZ
ZIL
Hongqi
Wuling
Roewe
Lynk & Co|lynk and co
Ora
Leapmotor
Togg
Vector
Mosler
Bricklin
Avanti
Excalibur
Zimmer
Crosley
Hupmobile
Franklin
Marmon
Maxwell
Oakland
LaSalle|lasalle
Imperial
Continental
Prince
Hino
Mitsuoka
AMG|mercedes-amg
Brabus
Alpina
RUF|ruf
Apollo
Wiesmann
Zenvo
W Motors|lykan
Singer
Radical
Ginetta
Lister
Marcos
AC|ac cars
Allard
Lagonda
Daimler
Humber
""", ['Name a car brand'], MIX, 'MSPL', 'a car brand')
simple('instr', """
Guitar|electric guitar|acoustic guitar
Piano
Drums|drum|drum set|snare drum|bass drum
Violin|fiddle
Trumpet
Flute
Saxophone|sax
Bass|bass guitar
Cello
Clarinet
Trombone
Harp
Ukulele|uke
Banjo
Tuba
Harmonica
Keyboard
Viola
Oboe
Accordion
Xylophone
Tambourine
French horn|horn
Organ
Mandolin
Bagpipes|bagpipe
Triangle
Bassoon
Piccolo
Cymbals|cymbal
Gong
Congas|conga
Bongos|bongo
Maracas
Recorder
Synthesizer|synth
Sitar
Kazoo
Cowbell
Harpsichord
Didgeridoo
Timpani
Glockenspiel
Marimba
Double bass|upright bass
Lute
Lyre
Zither
Dulcimer
Theremin
Ocarina
Pan flute|panflute|pan pipes
Steel drum|steel drums|steelpan
Djembe
Castanets
Bugle
Cornet
Euphonium
Sousaphone
Vibraphone
Tabla
Koto
Erhu
Balalaika
Kalimba
Melodica
""", ['Name a musical instrument'], MIX, 'BCST', 'a musical instrument')

PIX_YR = {'Toy Story': 1995, "A Bug's Life": 1998, 'Toy Story 2': 1999, 'Monsters, Inc.': 2001, 'Finding Nemo': 2003, 'The Incredibles': 2004,
          'Cars': 2006, 'Ratatouille': 2007, 'WALL-E': 2008, 'Up': 2009, 'Toy Story 3': 2010, 'Cars 2': 2011, 'Brave': 2012,
          'Monsters University': 2013, 'Inside Out': 2015, 'The Good Dinosaur': 2015, 'Finding Dory': 2016, 'Cars 3': 2017, 'Coco': 2017,
          'Incredibles 2': 2018, 'Toy Story 4': 2019, 'Onward': 2020, 'Soul': 2020, 'Luca': 2021, 'Turning Red': 2022, 'Lightyear': 2022,
          'Elemental': 2023, 'Inside Out 2': 2024, 'Elio': 2025, 'Hoppers': 2026, 'Toy Story 5': 2026}
assert sorted(PIX_YR) == sorted(e['d'] for e in DS['pixar'])
for t in [1997, 2002, 2005, 2008, 2012, 2016, 2021]:
    closest(f'Name a Pixar movie released closest to {t}', POP, 'k-pixar', 'pixar', t, str(t), {i: [PIX_YR[e['d']]] for i, e in enumerate(DS['pixar'])}, fmt_yr, 'abs', 12)
SW_YR = {'Taylor Swift': 2006, 'Fearless': 2008, 'Speak Now': 2010, 'Red': 2012, '1989': 2014, 'Reputation': 2017, 'Lover': 2019,
         'Folklore': 2020, 'Evermore': 2020, 'Midnights': 2022, 'The Tortured Poets Department': 2024, 'The Life of a Showgirl': 2025}
assert sorted(SW_YR) == sorted(e['d'] for e in DS['swift'])
for t in [2007, 2011, 2015, 2018, 2023]:
    closest(f'Name a Taylor Swift studio album first released closest to {t}', POP, 'k-swift', 'swift', t, str(t), {i: [SW_YR[e['d']]] for i, e in enumerate(DS['swift'])}, fmt_yr, 'abs', 8)

# ───────────────────────── ROUNDS ─────────────────────────
def build_rounds(mode, per_round=8):
    idx = [i for i, p in enumerate(PROMPTS) if p['m'] == mode]
    rng = random.Random(7 if mode == 'r' else 11)
    by_kind = {}
    for i in idx:
        by_kind.setdefault(PROMPTS[i]['kind'], []).append(i)
    for k in by_kind:
        rng.shuffle(by_kind[k])
    is_letter = lambda k: k.endswith(('-start', '-has', '-end'))
    rounds = []
    while True:
        kinds = [k for k in by_kind if by_kind[k]]
        kinds.sort(key=lambda k: -(rng.random() ** (1.0 / len(by_kind[k]))))
        picked, cat_count, letters = [], {}, 0
        for cap, lcap in ((1, 2), (2, 3), (3, 3)):
            for k in kinds:
                if len(picked) >= per_round: break
                if any(k == x[0] for x in picked): continue
                c = PROMPTS[by_kind[k][0]]['c']
                if cat_count.get(c, 0) >= cap: continue
                if is_letter(k) and letters >= lcap: continue
                picked.append((k, by_kind[k][0])); cat_count[c] = cat_count.get(c, 0) + 1
                letters += is_letter(k)
            if len(picked) >= per_round: break
        if len(picked) < per_round or len(cat_count) < 5:
            break
        for k, i in picked:
            by_kind[k].remove(i)
        r = [i for _, i in picked]
        rng.shuffle(r)
        rounds.append(r)
    return rounds

exec(open('extra_topics.py').read())
exec(open('extra_topics2.py').read())
exec(open('extra_topics3.py').read())
exec(open('extra_topics4.py').read())
# Batches 6 to 8 go through a tidy-up: a later line that repeats an earlier name is dropped, and well-known names that
# were typed near the end of a list (where the rarest answers live) are moved up so they do not score as rare.
PROMOTE = {
 'comedian': (0.35, ['Lucille Ball', 'Bill Cosby', 'Billy Crystal', 'Chevy Chase', "Conan O'Brien", 'Stephen Colbert', 'John Candy', 'Jerry Lewis', 'Bob Saget', 'Jeff Dunham', 'Redd Foxx']),
 'snl': (0.6, ['Sarah Silverman', 'Damon Wayans', 'Janeane Garofalo', 'Al Franken']),
 'scientist': (0.4, ['Dr. Fauci']),
 'author': (0.5, ['Dante', 'Henry David Thoreau', 'Ralph Waldo Emerson', 'Sylvia Plath', 'Langston Hughes', 'Ayn Rand', 'Chaucer', 'John Green', 'Nora Roberts', 'Lois Lowry']),
 'fighter': (0.6, ['Jake LaMotta', 'Butterbean']),
 'director': (0.6, ['The Wachowskis', 'George Romero', 'Steven Soderbergh', 'Harold Ramis', 'Ivan Reitman', 'John Woo', 'Michael Mann']),
 'playground': (0.5, ['Charades', 'Truth or dare', 'Scavenger hunt', 'Wiffle ball']),
 'partygame': (0.5, ['White elephant', 'Codenames', 'Scattergories', 'Jackbox', 'Giant Jenga', 'Password']),
 'carnival': (0.6, ['Tunnel of Love', 'Shooting gallery', 'Mirror maze']),
 'golfterm': (0.6, ['Tap-in', 'Lie', 'Loft', 'Break', 'Drop']),
 'kidsbook': (0.45, ['Thomas the Tank Engine', 'Babar']),
 'schoolnovel': (0.5, ['A Christmas Carol', 'Oliver Twist', 'Treasure Island', "Gulliver's Travels", 'Robinson Crusoe', 'The Metamorphosis', 'Because of Winn-Dixie', 'Shiloh']),
 'kidsong': (0.55, ["I've Been Working on the Railroad", "He's Got the Whole World in His Hands", 'This Little Light of Mine', 'A-Tisket, A-Tasket', 'Dem Bones']),
 'toddlertv': (0.5, ['Veggie Tales', 'The Magic School Bus', 'Lazy Town', 'Cyberchase', 'Martha Speaks']),
 'sportsmovie': (0.5, ['Rocky IV', 'Creed II', 'Cars', 'Nacho Libre', 'Bloodsport', 'Kingpin', 'The Wrestler']),
 'beer': (0.45, ['Michelob', "O'Doul's"]),
 'sneaker': (0.5, ['Everlast', 'New Era']),
 'makeup': (0.35, ['Gillette', 'Old Spice', 'Axe', 'Head & Shoulders', 'Suave', 'Secret', 'Degree', 'Herbal Essences', 'TRESemme', 'Schick', 'Jergens', 'Aquaphor']),
 'cleaning': (0.6, ['Goo Gone', 'Honest', "Dr. Bronner's"]),
 'luxury': (0.45, ['Porsche', 'Bentley', 'Rolls-Royce', 'Maserati', 'Aston Martin', 'Bugatti', 'Dom Perignon']),
 'insurance': (0.5, ['Berkshire Hathaway', 'Asurion']),
 'currency': (0.5, ['Ethereum', 'Dogecoin']),
 'tvchannel': (0.6, ['Adult Swim', 'Nick at Nite', 'HSN', 'CMT']),
 'talkhost': (0.6, ['Katie Couric', 'Carson Daly', 'Meredith Vieira']),
 'landform': (0.5, ['Rainforest']),
 'sitcom': (0.45, ['Futurama', 'American Dad!', 'Rick and Morty', 'Hannah Montana', "That's So Raven", 'Lizzie McGuire', 'The Suite Life of Zack & Cody', 'Wizards of Waverly Place', 'Even Stevens', 'Only Murders in the Building', 'Girls', 'Atlanta', 'Insecure', 'Broad City', 'The Cleveland Show']),
 'otc': (0.5, ['Preparation H', 'Gold Bond', 'Maalox', 'Mylanta', 'Aquaphor']),
 'stadium': (0.5, ['RFK Stadium']),
 'netflix': (0.5, ['The Watcher', 'Beckham', 'Harry & Meghan', 'Queen Charlotte', 'Purple Hearts', 'The Social Dilemma']),
 'disneysong': (0.5, ['Hawaiian Roller Coaster Ride', 'I2I', 'Stand Out', 'Life Is a Highway', 'Try Everything']),
 'animated': (0.45, ['KPop Demon Hunters', 'Paw Patrol: The Movie', 'Curious George']),
}
DROP = {'royal': ['King Arthur'], 'cleaning': ['Tide Pods']}
_simple_raw = simple
def simple(ds, text, prompts, cat, *a, **k):
    seen, out = set(), []
    for line in text.strip().split('\n'):
        parts = [x.strip() for x in line.split('|') if x.strip()]
        if not parts: continue
        keys = [norm(x) for x in parts]
        if not keys[0] or keys[0] in seen: continue
        keep = [parts[0]]
        for x, kk in zip(parts[1:], keys[1:]):
            if kk and kk not in seen and kk != keys[0] and kk not in [norm(y) for y in keep]: keep.append(x)
        seen.update(norm(y) for y in keep)
        out.append('|'.join(keep))
    for nm in DROP.get(ds, []):
        hit = [l for l in out if l.split('|')[0] == nm]; assert hit, (ds, nm); out.remove(hit[0])
    if ds in PROMOTE:
        frac, names = PROMOTE[ds]
        moved = []
        for nm in names:
            hit = [l for l in out if l.split('|')[0] == nm]; assert hit, (ds, nm); out.remove(hit[0]); moved.append(hit[0])
        at = int(len(out) * frac); out[at:at] = moved
    return _simple_raw(ds, '\n'.join(out), prompts, cat, *a, **k)
exec(open('extra_topics6.py').read())
exec(open('extra_topics7.py').read())
exec(open('extra_topics8.py').read())
for _f in 'abcd':
    exec(open('extra_topics10%s.py' % _f).read())
exec(open('extra_topics15.py').read())
exec(open('extra_topics16.py').read())
exec(open('extra_topics17.py').read())
exec(open('extra_topics19.py').read())
exec(open('extra_topics20.py').read())
exec(open('extra_topics23.py').read())
exec(open('extra_topics24.py').read())
exec(open('extra_topics26.py').read())
exec(open('extra_topics27.py').read())
exec(open('extra_topics29.py').read())
exec(open('extra_topics30.py').read())
exec(open('extra_topics32.py').read())
exec(open('extra_topics33.py').read())
exec(open('extra_topics35.py').read())
exec(open('extra_topics36.py').read())
exec(open('extra_topics38.py').read())
exec(open('extra_topics39.py').read())
exec(open('extra_topics77.py').read())
exec(open('extra_topics78.py').read())
exec(open('extra_topics79.py').read())
exec(open('extra_topics80.py').read())
exec(open('extra_topics81.py').read())
exec(open('extra_topics82.py').read())
exec(open('extra_topics83.py').read())
exec(open('extra_topics84.py').read())
simple = _simple_raw
exec(open('extra_topics9.py').read())
exec(open('extra_topics11.py').read())
exec(open('extra_topics12.py').read())
exec(open('extra_topics13.py').read())
exec(open('extra_topics14.py').read())
exec(open('extra_topics18.py').read())
exec(open('extra_topics21.py').read())
exec(open('extra_topics22.py').read())
exec(open('extra_topics25.py').read())
exec(open('extra_topics28.py').read())
exec(open('extra_topics31.py').read())
exec(open('extra_topics34.py').read())
exec(open('extra_topics37.py').read())
exec(open('extra_topics40.py').read())
exec(open('extra_topics41.py').read())
exec(open('extra_topics42.py').read())
exec(open('extra_topics43.py').read())
exec(open('extra_topics44.py').read())
exec(open('extra_topics45.py').read())
exec(open('extra_topics46.py').read())
exec(open('extra_topics47.py').read())
exec(open('extra_topics48.py').read())
exec(open('extra_topics49.py').read())
exec(open('extra_topics50.py').read())
exec(open('extra_topics51.py').read())
exec(open('extra_topics52.py').read())
exec(open('extra_topics53.py').read())
exec(open('extra_topics54.py').read())
exec(open('extra_topics55.py').read())
exec(open('extra_topics56.py').read())
exec(open('extra_topics57.py').read())
exec(open('extra_topics58.py').read())
exec(open('extra_topics59.py').read())
exec(open('extra_topics60.py').read())
exec(open('extra_topics61.py').read())
exec(open('extra_topics62.py').read())
exec(open('extra_topics63.py').read())
exec(open('extra_topics64.py').read())
exec(open('extra_topics65.py').read())
exec(open('extra_topics66.py').read())
exec(open('extra_topics67.py').read())
exec(open('extra_topics68.py').read())
exec(open('extra_topics69.py').read())
exec(open('extra_topics70.py').read())
exec(open('extra_topics71.py').read())
exec(open('extra_topics72.py').read())
exec(open('extra_topics73.py').read())
exec(open('extra_topics74.py').read())
exec(open('extra_topics75.py').read())
exec(open('extra_topics76.py').read())
exec(open('extra_topics5.py').read())
# ── Daily Challenge: one set of 8 Rare + 8 Closest questions per day, the same for everyone. A day's set is either brand-new
# questions written for it (DAILY_FRESH) or one question from each lane of the bank. Sets for today and tomorrow are frozen in
# daily_frozen.json the first time they are built, so adding rounds during the day never changes a challenge people are playing.
import datetime, random
try: _zi = __import__('zoneinfo').ZoneInfo('America/New_York'); _now = datetime.datetime.now(_zi)
except Exception: _now = datetime.datetime.utcnow() - datetime.timedelta(hours=5)
_today = max(0, ((_now - datetime.timedelta(hours=4)).date() - datetime.date(2026, 12, 26)).days)
try: _frozen = json.load(open('daily_frozen.json'))
except Exception: _frozen = {}
# 27 Dec, Gil: the Daily sets are what most people play, so upcoming days are picked by rule from the strongest questions
# (daily_curate.js -> daily_curated.json). A curated day is used as written, like a frozen one.
try: _curated = json.load(open('daily_curated.json', encoding='utf-8'))
except Exception: _curated = {}
DAILY_DAYS, DAILY_N = 120, 5
def _daily_pool(m, li, d):
    rows = LANES[m][li]
    enc = ENCORE.get(m)
    pool = [sl for i, sl in enumerate(rows) if not (enc and enc[0] <= i < enc[1])]
    for lane, item, first in DAILY_ONLY[m]:              # subjects written for the challenge join its pool from their first free day
        if lane == li and first <= d: pool.append(slot(m, item))
    return pool
DAILY = {'r': [], 'c': []}
_orders, _prevds, _count = {}, {'r': set(), 'c': set()}, {}
for _d in range(DAILY_DAYS):
    _fz = _frozen.get(str(_d))
    for _m in 'rc':
        if _fz and _d <= _today + 1 and len(_fz[_m]) == DAILY_N and all((_m, q) in QI for q in _fz[_m]):
            qs_ = _fz[_m]
        elif str(_d) in _curated and len(_curated[str(_d)][_m]) == DAILY_N and all((_m, q) in QI for q in _curated[str(_d)][_m]):
            qs_ = _curated[str(_d)][_m]
        elif str(_d) in _curated: raise AssertionError(('curated day not usable', _d, _m, [q for q in _curated[str(_d)][_m] if (_m, q) not in QI]))
        elif _d in DAILY_FRESH:
            qs_ = [q if isinstance(q, str) else q[0] for q in DAILY_FRESH[_d][_m]]
        else:
            qs_ = []
            for _li in sorted(random.Random(f'dailylanes|{_m}|{_d}').sample(range(8), DAILY_N)):
                pool = _daily_pool(_m, _li, _d)
                n = _count.get((_m, _li), 0); _count[(_m, _li)] = n + 1
                cyc, k = divmod(n, len(pool))
                key = (_m, _li, cyc, len(pool))
                if key not in _orders:
                    _orders[key] = list(range(len(pool))); random.Random(f'daily|{_m}|{_li}|{cyc}|{len(pool)}').shuffle(_orders[key])
                order = _orders[key]
                if PROMPTS[pool[order[k]][0]]['ds'] in _prevds[_m] and k + 1 < len(order):      # never the same subject two days running
                    order[k], order[k + 1] = order[k + 1], order[k]
                sl = pool[order[k]]
                qs_.append(PROMPTS[sl[(_d + 1 + len(sl) // 2) % len(sl)]]['q'])
            random.Random(f'dailyorder|{_m}|{_d}').shuffle(qs_)
        assert len(qs_) == DAILY_N and len({PROMPTS[QI[(_m, q)]]['ds'] for q in qs_}) == DAILY_N, (_d, _m, qs_)
        DAILY[_m].append([QI[(_m, q)] for q in qs_])
        _prevds[_m] = {PROMPTS[QI[(_m, q)]]['ds'] for q in qs_}
        if _d <= _today + 1: _frozen.setdefault(str(_d), {})[_m] = qs_
json.dump({k: v for k, v in _frozen.items() if int(k) <= _today + 1}, open('daily_frozen.json', 'w'), ensure_ascii=False, indent=0)
# Keep only what the bank uses, then renumber.
_used = sorted({pi for m in 'rc' for lane in LANES[m] for sl in lane for pi in sl} | {pi for m in 'rc' for row in DAILY[m] for pi in row})
_map = {old: new for new, old in enumerate(_used)}
PROMPTS = [PROMPTS[i] for i in _used]
LANES = {m: [[[_map[pi] for pi in sl] for sl in lane] for lane in LANES[m]] for m in 'rc'}
DAILY = {m: [[_map[pi] for pi in row] for row in DAILY[m]] for m in 'rc'}
DS = {k: v for k, v in DS.items() if k in {p['ds'] for p in PROMPTS}}
LANE_NAMES = {'r': ['Characters', 'Food & Drink', 'Places', 'People', 'Sports & Games', 'Titles', 'Brands', 'Everyday'],
              'c': ['Geography', 'Sports', 'What Year', 'Science', 'Pop Culture', 'Dates & Life', 'Everyday Numbers', 'Mixed Bag']}
for m in 'rc':
    for li, lane in enumerate(LANES[m]):
        for sl in lane:
            for pi in sl: PROMPTS[pi]['c'] = LANE_NAMES[m][li]
# A subject placed in a lane it does not belong to by name keeps its own label.
for _p in PROMPTS: _p['c'] = CAT_OVERRIDE.get(_p['ds'], _p['c'])
ROUNDS = {m: [[LANES[m][l][i][0] for l in range(8)] for i in range(len(LANES[m][0]))] for m in 'rc'}
json.dump({m: [[PROMPTS[i]['q'] for i in r] for r in ROUNDS[m]] for m in 'rc'}, open('rounds_built.json', 'w'))
for p in PROMPTS:
    del p['kind']
# The example inside a question must not be a good answer to it (a player's feedback, 27 Dec: "generation closest to 1940 ... like the Baby Boomers" gave the answer away).
# These are the questions players are dealt (the locked number); each gets an example that is far from its number. exscan.js checks every dealt question for this.
REWORD = {
 'Name a generation (like the Baby Boomers) whose first birth year is closest to 1940': 'Name a generation (like Gen Z) whose first birth year is closest to 1940',
 'Name a lake that covers closest to 500 square miles (Lake Tahoe is about 190)': 'Name a lake that covers closest to 500 square miles (Lake Superior is about 31,700)',
 'Name something with a well-known minimum age in the US (like voting or driving), closest to age 19': 'Name something with a well-known minimum age in the US (like collecting Social Security), closest to age 19',
 'Name a compass direction closest to 120 degrees (north is 0, east is 90)': 'Name a compass direction closest to 120 degrees (north is 0, west is 270)',
 'Name an island with an area closest to 30 square miles (Manhattan is about 23)': 'Name an island with an area closest to 30 square miles (Maui is about 730)',
 'Name a common liquid with a typical pH closest to 4 (pure water is 7)': 'Name a common liquid with a typical pH closest to 4 (the scale runs from 0 to 14)',
 'Name the NATO phonetic alphabet word (like "Bravo" for B) whose letter comes closest to 8th in the alphabet': 'Name the NATO phonetic alphabet word (like "Zulu" for Z) whose letter comes closest to 8th in the alphabet',
 'Name a gem, metal, mineral or other material with a hardness closest to 3 on the Mohs scale (talc is 1, diamond is 10)': 'Name a gem, metal, mineral or other material with a hardness closest to 3 on the Mohs scale (diamond is a 10)',
 'Name a famous address, real or fictional (like 221B Baker Street), with a number closest to 100': 'Name a famous address, real or fictional (like 1600 Pennsylvania Avenue), with a number closest to 100',
 'Name something famous that comes with a set number (like the 7 deadly sins or 101 Dalmatians), closest to 100': 'Name something famous that comes with a set number (like the 7 deadly sins or the 3 Musketeers), closest to 100',
 'Name something the adult human body has an exact number of (like 10 fingers), closest to 8': 'Name something the adult human body has an exact number of (like 206 bones), closest to 8',
 'Name what a constitutional amendment did (like "women\'s right to vote"), closest to the 15th Amendment': 'Name what a constitutional amendment did (like "ended Prohibition"), closest to the 15th Amendment',
 'Name something sold or packed in a standard count (like a dozen eggs) with closest to 18 in it': 'Name something sold or packed in a standard count (like a pair of socks) with closest to 18 in it',
 'Name a major sporting event or championship (like the World Series)': 'Name a major sporting event or championship (any sport, any country)',
}
for _old, _new in REWORD.items():
    _hit = [p_ for p_ in PROMPTS if p_['q'] == _old]
    assert len(_hit) == 1, 'reword target not found once: ' + _old
    assert not any(p_['q'] == _new for p_ in PROMPTS), 'reworded text already exists: ' + _new
    _hit[0]['q'] = _new
out = {'ds': DS, 'prompts': PROMPTS, 'lanes': LANES, 'perDay': PER_DAY, 'epoch': '2026-12-26'}
BLOCKS = {}
for m in 'rc':
    n, at, sz = len(LANES[m][0]), 0, []
    while at < n:
        s_ = (SIZES.get(m, []) + [0] * 99)[len(sz)] or PER_DAY[m]
        assert at + s_ <= n, ('block sizes do not add up', m, at, s_, n)
        sz.append(s_); at += s_
    BLOCKS[m] = sz
    assert all(x < y for x, y in zip(BORN.get(m, []), BORN.get(m, [])[1:])) and len(BORN.get(m, [])) <= len(sz), ('bad BORN', m)
out['daily'] = DAILY
if SIZES: out['sizes'] = SIZES
if ENCORE: out['encore'] = ENCORE
if BORN: out['born'] = BORN
if globals().get('GREW'): out['grew'] = GREW
if globals().get('LOCK') is not None: out['lock'] = LOCK
print('blocks (rounds per block):', BLOCKS, file=sys.stderr)
js = 'window.GILLION_DATA = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c') + ';\n'
open(sys.argv[1] if len(sys.argv) > 1 else 'data.js', 'w').write(js)
nr = sum(1 for p in PROMPTS if p['m'] == 'r'); nc = len(PROMPTS) - nr
print(f'prompts rare={nr} closest={nc} lanes rare=8x{len(LANES["r"][0])} closest=8x{len(LANES["c"][0])} bytes={len(js)}')
