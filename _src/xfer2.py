# Gender-by-first-name carry into d_ singer / comedian lists. Only unambiguous first names are used; everything else is left out.
import json, subprocess, sys, re, unicodedata
D = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('./data.js');const D=window.GILLION_DATA;const acc={};for(const p of D.prompts){if(p.m==='r'&&!acc[p.ds])acc[p.ds]=p.a.length}console.log(JSON.stringify({ds:D.ds,acc}))"], text=True))
ds, acc = D['ds'], D['acc']
def plain(s): return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
F = set("""adele alanis alicia alison alessia amy ana anastacia andra angela angelica anita ann anna anne annie april aretha ariana ashanti ashlee ashley avril barbara barbra becky belinda bebe bette betty beverly bonnie brandy brenda britney brooke camila carla carly carole caroline carrie cassadee cassie celine chaka chappell charlotte chely cher cheryl christina christine ciara cindy colbie connie crystal cyndi dana danielle debbie deborah debby demi deana diana diane dido dinah dionne dolly donna doja dua dusty ella elle ellie emily emmylou erykah estelle etta eva eve faith fantasia fergie fiona florence frances gabby gladys gloria grace gretchen gwen hailee halle halsey hannah heather helen hilary idina india ingrid irene jamie janet janelle janis jann jazmine jennifer jennie jessica jessie jewel jill jo joan joanna jody jojo joni joss joy judy julia julie juliana juice k.d. kacey karen kate katharine katy kehlani keke kelis kelly kelsea kesha keyshia kim kylie lady laura lauren lauryn lea leann leona lesley lily linda lisa liz lizzo loretta lorrie lucinda lucy lulu lynn mabel macy madison madonna maggie mandy mara mariah marie marilyn martina mary maren maya megan meghan melanie melissa mickey mila miley millie mindy minnie miranda missy monica mya nancy natalie natasha nelly nicki nicole nina noah norah olivia pam pat patsy patti patty paula pauline peggy phoebe pink priscilla rachel raye reba regina rihanna rita roberta rosalia rosanne rosemary roxette ruth sabrina sade sam samantha sandy sara sarah selena shakira shania shannon sharon sheena sheryl shirley sia sinead solange stacey stephanie stevie summer susan suzanne suzy sza tammy tanya tate taylor teena tems terri tiffany tina tinashe toni tori tracy trisha tyla vanessa vicki victoria wanda wendy whitney wynonna yoko zara zendaya ali amber aisha anjelah bridget carol catherine chelsea chelsey ellen fortune hannah iliza janeane joan kathleen kathy kristen leslie lily margaret maria michelle molly nikki ophira phyllis rachel retta rhea rosie roseanne sandra sherri sheryl taylor tig tiffany wanda whitney whoopi ilana abbi aidy amy ana aubrey awkwafina betty cecily cheri ego heidi jane jenny jessica julia kate kristin laraine lucille maya melissa mo'nique natasha nora rachel sasheer vanessa victoria vicki
""".split()) - {'sam', 'taylor', 'jamie', 'noah', 'stevie', 'jo', 'pat', 'mickey', 'jody', 'kim', 'ali', 'dana', 'leslie', 'lynn', 'tracy', 'ashley', 'kelly', 'shannon', 'juice', 'nelly', 'terri', 'madison', 'jessie', 'joy', 'summer', 'tate', 'charlie'}
M = set("""aaron adam al alan albert alex alejandro andrew andy anthony art arthur barry ben benny bill billy bing blake bob bobby brad brandon brian bruce bruno bryan buddy calvin carl charles charley chet chris chuck clay clint cody conway craig daniel darius darryl dave david dean dennis derek dierks don donny doug drake dustin dwight earl ed eddie eddy edwin elton elvis enrique eric ernest frank frankie fred gary gene george glen glenn gordon greg hank harry howard hunter jack jackson jake james jason jeff jelly jerry jim jimmie jimmy joe joey john johnny jon jonathan jordan josh juan julio justin keith ken kenny kevin kris lee leon leonard lionel lou louis luke luther marc mark marty marvin matt michael mick mike morgan neil nick otis parker pat paul perry pete peter phil prince randy ray rick ricky rob robbie robert robin rod rodney roger ron ronnie roy rufus russell ryan sam scott scotty sean shawn smokey stephen steve steven tim thomas toby tom tommy tony trace travis trey ty tyler van vern vince walker waylon wayne will william willie zach zac bailey brantley brett brooks chase cole colt dan dylan easton eli garth granger hardy jamey jelly joe josh kane kip lefty lyle mel merle mitchell porter riley tex thomas tracy webb
""".split()) - {'jordan', 'morgan', 'robin', 'pat', 'tracy', 'riley', 'bailey', 'parker', 'lee', 'sam', 'jackie', 'hunter', 'jelly', 'prince', 'brooks', 'hardy', 'walker', 'ty', 'chase', 'van'}
GROUPY = re.compile(r' and | & |the |band|brothers|sisters|boys|girls|\bfeat', re.I)
def first(e): return re.sub(r'[^a-z.\']', '', plain(e['d']).split(' ')[0])
def cands(srcs, names):
    return [e for s in srcs if s in ds and s in acc for e in ds[s][:acc[s]] if len(e['d'].split()) in (2, 3) and not GROUPY.search(e['d']) and first(e) in names]
spec = {}
def take(target, cs):
    have = {k for e in ds[target] for k in e['k']} | {plain(e['d']) for e in ds[target]}
    out = []
    for e in cs:
        if '(' in e['d'] or '"' in e['d']: continue
        if any(k in have for k in e['k']) or plain(e['d']) in have: continue
        have.update(e['k']); have.add(plain(e['d']))
        out.append('|'.join([e['d']] + [k for k in e['k'] if k != plain(e['d'])]))
    if out: spec[target] = out
take('d_womensingers', cands(['popstar', 'rnbsinger', 'countrysinger'], F))
take('d_mensingers', cands(['popstar', 'rnbsinger', 'countrysinger'], M))
take('d_countrymen', cands(['countrysinger'], M))
take('d_funnywomen', cands(['comedian'], F))
A = json.load(open('anchors.json'))
open(sys.argv[1], 'w').write('SPEC = ' + json.dumps({t: [[A[t], l]] for t, l in spec.items()}, ensure_ascii=False, indent=0) + '\n')
for t, l in spec.items(): print(t, len(l), '|| '.join(x.split('|')[0] for x in l))
