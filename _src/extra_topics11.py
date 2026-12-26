# Batch 11 (26 Dec, same day): two new Closest subjects and two more shape targets, for the extra Closest rounds.
import math as _m
def _dc_miles(lat, lon):
    p1, p2, dl = _m.radians(38.9072), _m.radians(lat), _m.radians(lon + 77.0369)
    a = _m.sin((p2 - p1) / 2) ** 2 + _m.cos(p1) * _m.cos(p2) * _m.sin(dl / 2) ** 2
    return round(3958.8 * 2 * _m.asin(_m.sqrt(a)) / 10) * 10
_WCITY = """
London;51.507;-0.128
Paris;48.857;2.352
Tokyo;35.676;139.650
Rome;41.903;12.496
Mexico City;19.433;-99.133
Toronto;43.653;-79.383
Sydney;-33.869;151.209
Dubai;25.205;55.271
Beijing|peking;39.904;116.407
Moscow;55.756;37.617
Madrid;40.417;-3.704
Berlin;52.520;13.405
Dublin;53.350;-6.260
Amsterdam;52.370;4.895
Cancún|cancun;21.161;-86.851
Hong Kong;22.320;114.170
Rio de Janeiro|rio;-22.907;-43.173
Cairo;30.044;31.236
Athens;37.984;23.728
Barcelona;41.385;2.173
Montreal;45.502;-73.567
Vancouver;49.283;-123.121
Havana;23.114;-82.367
Jerusalem;31.778;35.235
Tel Aviv;32.085;34.782
Istanbul;41.008;28.978
Mumbai|bombay;19.076;72.878
Delhi|new delhi;28.614;77.209
Bangkok;13.756;100.502
Singapore;1.352;103.820
Shanghai;31.230;121.474
Seoul;37.567;126.978
Buenos Aires;-34.604;-58.382
São Paulo|sao paulo;-23.551;-46.633
Lima;-12.046;-77.043
Bogotá|bogota;4.711;-74.072
Reykjavik;64.147;-21.943
Lisbon;38.722;-9.139
Vienna;48.208;16.374
Prague;50.076;14.438
Venice;45.440;12.316
Florence;43.770;11.256
Milan;45.464;9.190
Munich;48.135;11.582
Zurich;47.377;8.542
Brussels;50.850;4.352
Edinburgh;55.953;-3.188
Stockholm;59.329;18.069
Oslo;59.914;10.752
Copenhagen;55.676;12.568
Budapest;47.498;19.040
Warsaw;52.230;21.012
Kyiv|kiev;50.450;30.523
Melbourne;-37.814;144.963
Auckland;-36.848;174.763
Johannesburg;-26.204;28.047
Cape Town;-33.925;18.424
Nairobi;-1.292;36.822
Lagos;6.524;3.379
Casablanca;33.573;-7.590
Marrakech|marrakesh;31.630;-7.981
Baghdad;33.315;44.366
Tehran;35.689;51.389
Riyadh;24.713;46.675
Doha;25.285;51.531
Kabul;34.555;69.208
Manila;14.600;120.984
Jakarta;-6.209;106.846
Bali|denpasar;-8.650;115.217
Hanoi;21.028;105.834
Ho Chi Minh City|saigon;10.823;106.630
Taipei;25.033;121.565
Kathmandu;27.717;85.324
Nassau;25.047;-77.355
Kingston;17.971;-76.793
Montego Bay;18.476;-77.894
Punta Cana;18.582;-68.405
Panama City;8.983;-79.520
San José|san jose;9.928;-84.091
Quito;-0.180;-78.468
Santiago;-33.449;-70.669
Caracas;10.481;-66.904
Cabo San Lucas|cabo;22.890;-109.917
Quebec City|quebec;46.813;-71.208
Calgary;51.045;-114.072
Bermuda|hamilton;32.295;-64.783
"""
WCY = numlist('worldcity', '\n'.join('%s;%d' % (l.split(';')[0], _dc_miles(float(l.split(';')[1]), float(l.split(';')[2]))) for l in _WCITY.strip().split('\n')), MIX)
for _t, _s in [(4000, '4,000'), (7000, '7,000'), (2000, '2,000'), (5000, '5,000')]:
    closest(f'Name a famous city outside the US about {_s} miles from Washington, DC, in a straight line (closest wins)', MIX, 'k-worldcity', 'worldcity', _t, f'{_s} miles', WCY,
            lambda v: f'about {v:,.0f} miles', 'ratio', 2.5)
HUR = numlist('hurricane', """
Katrina|hurricane katrina;2005
Sandy|superstorm sandy|hurricane sandy;2012
Andrew|hurricane andrew;1992
Harvey|hurricane harvey;2017
Irma|hurricane irma;2017
Maria|hurricane maria;2017
Ian|hurricane ian;2022
Helene|hurricane helene;2024
Milton|hurricane milton;2024
Michael|hurricane michael;2018
Florence|hurricane florence;2018
Hugo|hurricane hugo;1989
Isabel|hurricane isabel;2003
Ike|hurricane ike;2008
Rita|hurricane rita;2005
Wilma|hurricane wilma;2005
Irene|hurricane irene;2011
Matthew|hurricane matthew;2016
Dorian|hurricane dorian;2019
Ida|hurricane ida;2021
Laura|hurricane laura;2020
Camille|hurricane camille;1969
Charley|hurricane charley;2004
Ivan|hurricane ivan;2004
Frances|hurricane frances;2004
Jeanne|hurricane jeanne;2004
Gaston|hurricane gaston;2004
Floyd|hurricane floyd;1999
Fran|hurricane fran;1996
Gloria|hurricane gloria;1985
Agnes|hurricane agnes;1972
Hazel|hurricane hazel;1954
Gustav|hurricane gustav;2008
Dennis|hurricane dennis;2005
Opal|hurricane opal;1995
Bob|hurricane bob;1991
Beryl|hurricane beryl;2024
Mitch|hurricane mitch;1998
Georges|hurricane georges;1998
Gilbert|hurricane gilbert;1988
Betsy|hurricane betsy;1965
Donna|hurricane donna;1960
Fiona|hurricane fiona;2022
Joaquin|hurricane joaquin;2015
Allison|tropical storm allison;2001
Alicia|hurricane alicia;1983
Elena|hurricane elena;1985
Iniki|hurricane iniki;1992
Carol|hurricane carol;1954
Audrey|hurricane audrey;1957
Melissa|hurricane melissa;2025
Galveston hurricane|galveston|great galveston hurricane;1900
""", MIX)
for _t in (2000, 2015, 1990):
    closest(f'Name a famous hurricane or tropical storm that struck closest to {_t}', MIX, 'k-hurricane', 'hurricane', _t, str(_t), HUR, lambda v: f'{int(v)}', 'abs', 30)
for _t in (10, 5):
    closest(f'Name a flat shape with closest to {_t} sides', SCI, 'k-sides', 'sides', _t, f'{_t} sides', SD, lambda v: f'{int(v)} sides', 'abs', 8)
