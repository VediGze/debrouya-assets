exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_head.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_common.py")).read())
exec(open(os.path.join(HERE,"_dessins.py"),encoding="utf-8").read())
exec(open(os.path.join(HERE,"_calc.py"),encoding="utf-8").read())
out={}
P=json.loads(sys.argv[3]); ONLY=P.get("only")
out["00-will-salut"]=will_panel(P["accueil"],["Salut","la famille ! 🔥"],h=330)
out["06-will"]=will_panel(P["relance"],["Tu vois où","je veux en","venir ?"])
out["09-will-methode"]=will_panel(P["methode"],["On construit","ta deuxième","jambe ?"])
out["17-will-fin"]=will_panel(P["signature"],["C’était Will.","Ciao ! 🔥"],h=330)

# 01 COUVERTURE
ban=base64.b64encode(open(sys.argv[2],"rb").read()).decode()
ico=case_creole(250,500,0.42,WALL,PEACH)+piece(340,446,16)+piece(372,470,14)+piece(352,500,15)
out["01-hero"]=hero(ban,153,"Le revenu qui continue","même quand tu es malade.",ico)

def perso_bras_haut(x,y,s=1,shirt=MANGO):
    i=(f'<path d="M-24 -66 L-48 -150" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M-24 -66 L-48 -150" stroke="{SKIN}" stroke-width="8" stroke-linecap="round"/>'
       f'<path d="M24 -66 L48 -150" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M24 -66 L48 -150" stroke="{SKIN}" stroke-width="8" stroke-linecap="round"/>')
    return G(x,y,s,i)+perso(x,y,s,shirt)

# 02 UN SEUL PILIER
g=txt(300,44,"TON BUDGET AUJOURD’HUI",17,TEAL,800,ls=1)
g+=f'<rect x="60" y="116" width="480" height="60" rx="12" fill="{MANGO}" stroke="{INK}" stroke-width="3"/>'+txt(300,143,"Crédit ou loyer, courses, voiture,",18,WHITE,800)+txt(300,165,"assurances, factures…",18,WHITE,800)
g+=perso_bras_haut(300,330,1.0,TEAL)
g+=f'<rect x="80" y="330" width="440" height="10" rx="5" fill="{GREY}"/>'
g+=txt(300,384,"Tout repose sur un seul pilier, toi.",22,INK,800)
out["02-pilier"]=svg(600,410,g,TEAL_L)

# 03 L'ARRÊT MALADIE
g=txt(300,44,"SI TU ES EN ARRÊT MALADIE (SALARIÉ DU PRIVÉ)",16,MANGO_D,800,ls=0.5)
g+=f'<rect x="24" y="64" width="552" height="150" rx="16" fill="{WHITE}"/>'
for k in range(8):
    x=44+k*66; on=k>=3
    g+=f'<rect x="{x}" y="84" width="54" height="64" rx="8" fill="{TEAL_L if on else GREY_L}" stroke="{INK}" stroke-width="2.5"/>'+txt(x+27,102,f"J{k+1}",13,INK,800)
    if on: g+=f'<path d="M{x+27} {136} m-14 0 a14 14 0 0 1 28 0 z" fill="#F2C14E" stroke="{INK}" stroke-width="2"/>'
    else: g+=txt(x+27,138,"0 €",17,MANGO_D,800)
g+=f'<path d="M44 166 h186" stroke="{MANGO}" stroke-width="4"/>'+txt(137,190,"3 jours sans rien",17,MANGO_D,800)
g+=f'<path d="M242 166 h314" stroke="{TEAL}" stroke-width="4"/>'+txt(399,190,"puis la moitié du salaire",17,TEAL,800)
g+=lignes(300,250,["Au maximum 42,97 € brut par jour, avant","le complément éventuel de ton employeur."],19,INK,700,28)
out["03-ij"]=svg(600,306,g,MANGO_L)

# 04 LES COUPS DURS
def fermé(x,y,s=1):
    return immeuble(x,y,s,GREY_L)+f'<g transform="translate({x} {y-36*s}) rotate(-8)"><rect x="-38" y="-14" width="76" height="28" rx="5" fill="{MANGO}" stroke="{INK}" stroke-width="2.5"/>'+txt(0,6,"FERMÉ",15,WHITE,800)+'</g>'
def proche(x,y,s=1):
    return perso(x-24,y,s*0.85,TEAL)+perso(x+26,y,s*0.7,PEACH)+heart(x+2,y-128*s,1.6,MANGO)
def retraite(x,y,s=1):
    return palmier(x-40,y,0.55)+f'<path d="M{x-30} {y-48} q30 22 70 0" stroke="{MANGO}" stroke-width="7" fill="none"/>'+f'<line x1="{x+40}" y1="{y-48}" x2="{x+44}" y2="{y}" stroke="#8B5E3C" stroke-width="6"/>'
cards=[(lambda x,y: document(x,y,0.62,"CONTRAT",3,"FIN"),["Une fin","de contrat"]),(lambda x,y: fermé(x,y,0.48),["Ton entreprise","qui ferme"]),(lambda x,y: proche(x,y,0.8),["Un proche","à aider"]),(lambda x,y: retraite(x,y),["La retraite,","avec une","pension plus","basse"])]
g=txt(300,44,"LES AUTRES COUPS DURS",17,TEAL,800,ls=1)
for k,(f,lab) in enumerate(cards):
    x=24+k*140; g+=f'<rect x="{x}" y="64" width="128" height="280" rx="14" fill="{WHITE}"/>'+f(x+64,190)+lignes(x+64,226,lab,16,INK,800,21)
out["04-coups-durs"]=svg(600,368,g,TEAL_L)

# 05 QUI PAIE QUOI
def malade(x,y,s=1):
    i=(f'<rect x="-70" y="-30" width="140" height="22" rx="6" fill="{TEAL_M}" stroke="{INK}" stroke-width="3"/><rect x="-74" y="-8" width="8" height="18" fill="{INK}"/><rect x="66" y="-8" width="8" height="18" fill="{INK}"/>'
       f'<rect x="-30" y="-46" width="96" height="20" rx="8" fill="{WHITE}" stroke="{INK}" stroke-width="3"/><circle cx="-44" cy="-44" r="16" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
       f'<rect x="-62" y="-60" width="10" height="26" rx="5" fill="{WHITE}" stroke="{INK}" stroke-width="2" transform="rotate(30 -57 -47)"/>')
    return G(x,y,s,i)
def travail(x,y,s=1):
    return perso(x,y,s,TEAL)+f'<rect x="{x+18*s}" y="{y-42*s}" width="{36*s}" height="{26*s}" rx="4" fill="#8B5E3C" stroke="{INK}" stroke-width="2.5"/>'
def hamac(x,y,s=1):
    return retraite(x,y)
rows=[(lambda x,y: travail(x,y,0.55),"Tu travailles",("✓",TEAL),("✓",TEAL)),(lambda x,y: malade(x,y,0.6),"Tu es en arrêt",("Il baisse",MANGO),("✓",TEAL)),(lambda x,y: hamac(x,y),"Tu es à la retraite",("Il s’arrête",MANGO),("✓",TEAL))]
g=txt(300,44,"QUI PAIE QUOI ?",17,TEAL,800,ls=1)
g+=f'<rect x="300" y="64" width="130" height="54" rx="12" fill="{MANGO}"/>'+txt(365,88,"Ton salaire",17,WHITE,800)+txt(365,108,"dépend de toi",14,WHITE,600)
g+=f'<rect x="440" y="64" width="136" height="54" rx="12" fill="{TEAL}"/>'+txt(508,88,"Ton loyer",17,WHITE,800)+txt(508,108,"dépend du logement",13,WHITE,600)
for k,(f,lab,a,b2) in enumerate(rows):
    y=130+k*112
    g+=f'<rect x="24" y="{y}" width="552" height="100" rx="14" fill="{WHITE}"/>'+f(84,y+88)+txt(150,y+56,lab,18,INK,800,anchor="start")
    for cx,(t,c) in ((365,a),(508,b2)):
        if t=="✓": g+=check(cx,y+50,c,r=18)
        else: g+=f'<rect x="{cx-52}" y="{y+34}" width="104" height="32" rx="16" fill="{c}"/>'+txt(cx,y+56,t,15,WHITE,800)
g+=txt(300,486,"Le loyer du mois est dû, quoi qu’il t’arrive.",19,INK,800)
out["05-qui-paie"]=svg(600,512,g,TEAL_L)

# 11 LE MATELAS AVANT LE BIEN
def matelas(x,y,s=1):
    i=(f'<rect x="-90" y="-40" width="180" height="40" rx="14" fill="{TEAL_L}" stroke="{INK}" stroke-width="3"/>'
       + "".join(f'<line x1="{xx}" y1="-34" x2="{xx}" y2="-6" stroke="{TEAL_M}" stroke-width="3"/>' for xx in (-50,0,50)))
    return G(x,y,s,i)+"".join(piece(x-40+k*26,y-58*s-(k%2)*6,14) for k in range(4))
g=f'<rect x="24" y="24" width="252" height="270" rx="16" fill="{WHITE}"/><rect x="324" y="24" width="252" height="270" rx="16" fill="{TEAL}"/>'

g+=f'<circle cx="56" cy="56" r="18" fill="{MANGO}"/>'+txt(56,63,"1",19,WHITE,800)+f'<circle cx="356" cy="56" r="18" fill="{PEACH}"/>'+txt(356,63,"2",19,TEAL,800)
g+=matelas(150,170)+lignes(150,222,["D’abord le matelas,","il protège ta vie."],19,INK,800,26)
g+=case_creole(450,176,0.62)+lignes(450,222,["Ensuite le bien,","il construit ton avenir."],19,WHITE,800,26)
g+=fleche(282,160,318,160,MANGO,5)
out["11-matelas"]=svg(600,318,g,MANGO_L)

# 12 LE TEST AVANT CHAQUE OFFRE
out["12-test"]=calc_image([("AVANT CHAQUE OFFRE",[("","Le loyer réaliste","…… €"),("−","ta mensualité, assurance comprise","…… €"),("−","tes charges et ta taxe foncière","…… €"),("=","ce qui reste chaque mois","…… €")],WHITE,INK,"Négatif ? Renégocie, ou passe au bien suivant.")],TEAL_L)

# 13 TES TROIS PROTECTIONS
def bouclier(x,y,s=1,label=""):
    i=f'<path d="M0 -110 l46 16 v40 q0 40 -46 54 q-46 -14 -46 -54 v-40 z" fill="{TEAL}" stroke="{INK}" stroke-width="3"/>'+txt(0,-46,"€",30,PEACH,800)
    return G(x,y,s,i)
prot=[(lambda x,y: sac(x,y,0.8,"RÉSERVE"),["Une réserve","pour le bien","(un mois vide,","une réparation)"]),
      (lambda x,y: bouclier(x,y,1.0),["Une garantie","contre les","loyers impayés,","comme Visale"]),
      (lambda x,y: parapluie(x,y-6,0.9)+case_creole(x,y,0.3),["Ton assurance","emprunteur,","qui peut payer","ton crédit"])]
g=txt(300,44,"TES TROIS PROTECTIONS",17,TEAL,800,ls=1)
for k,(f,lab) in enumerate(prot):
    x=24+k*188; g+=f'<rect x="{x}" y="64" width="176" height="300" rx="16" fill="{WHITE}"/>'+f(x+88,196)+lignes(x+88,236,lab,17,INK,800,24)
out["13-protections"]=svg(600,388,g,TEAL_L)

# 14 LES DEUX COLLÈGUES
g=f'<rect x="24" y="24" width="270" height="356" rx="16" fill="{GREY_L}"/><rect x="306" y="24" width="270" height="356" rx="16" fill="{TEAL}"/>'
g+=perso(92,196,0.9,MANGO)+immeuble(200,196,0.62)+txt(159,232,"Thierry",24,INK,800)
g+=lignes(159,264,["a acheté vite.","Crédit et charges, 800 €","pour 650 € de loyer."],17,INK,600,23)
g+=txt(159,352,"− 150 € par mois",24,MANGO_D,800)
g+=perso(374,196,0.9,PEACH,skin=SKIN_D)+immeuble(482,196,0.62)+txt(441,232,"Maryse",24,WHITE,800)
g+=lignes(441,264,["a négocié et chiffré.","Crédit et charges, 600 €","pour 650 € de loyer."],17,WHITE,600,23)
g+=txt(441,352,"+ 50 € par mois",24,PEACH,800)
out["14-collegues"]=svg(600,404,g,MANGO_L)

# 15 TROIS MOIS D'ARRÊT
out["15-exemple"]=calc_image([
  ("THIERRY, PENDANT 3 MOIS D’ARRÊT",[("","Les loyers encaissés","1 950 €"),("−","son crédit et ses charges","2 400 €"),("=","sortis de sa poche","− 450 €")],GREY_L,INK,None),
  ("MARYSE, PENDANT 3 MOIS D’ARRÊT",[("","Les loyers encaissés","1 950 €"),("−","son crédit et ses charges","1 800 €"),("=","qui lui restent","+ 150 €")],TEAL,WHITE,None)],MANGO_L)

# 01b-01c MISSION DE COACH
def coeur(x,y,s=1): return G(x,y,s,f'<path d="M0 0 C-30 -22 -40 -44 -22 -56 C-10 -64 0 -54 0 -46 C0 -54 10 -64 22 -56 C40 -44 30 -22 0 0 Z" fill="{MANGO}" stroke="{INK}" stroke-width="3"/>')
g=soleil(520,62,22)
g+=f'<rect x="0" y="232" width="600" height="28" fill="{PEACH}"/>'
g+=case_creole(118,232,0.62)
g+=perso(270,232,1.05,TEAL,bras="tend")
g+=f'<path d="M346 232 h70 v-26 h60 v-26 h60 v-26 h64" fill="none" stroke="{MANGO_D}" stroke-width="6" stroke-linejoin="round"/>'
g+=perso(352,232,0.86,MANGO,skin=SKIN_D)
out["01b-coach"]=svg(600,260,g,MANGO_L)
tiles=[(lambda cx,cy: perso(cx-52,cy,0.5,MANGO)+perso(cx,cy,0.58,PEACH,skin=SKIN_D)+perso(cx+52,cy,0.5,TEAL_M),["Les clients","à accompagner"]),
       (lambda cx,cy: document(cx-34,cy,0.62,titre="MÉTHODE",lignes=4)+calculette(cx+46,cy,0.78),["Sa méthode","et ses outils"]),
       (lambda cx,cy: ecole(cx,cy,0.74),["De la formation","continue"]),
       (lambda cx,cy: perso(cx-34,cy,0.58,TEAL)+perso(cx+34,cy,0.58,MANGO,skin=SKIN_D)+coeur(cx,cy-92,0.5),["L’appui","de l’équipe"])]
g=txt(300,46,"CE QU’OUTSIDER SCHOOL T’APPORTE",19,MANGO_D,800,ls=1)
for k,(f,lab) in enumerate(tiles):
    x=24+(k%2)*282; y=70+(k//2)*222
    g+=f'<rect x="{x}" y="{y}" width="270" height="210" rx="16" fill="{WHITE}"/>'+f(x+135,y+124)+lignes(x+135,y+160,lab,23,INK,800,29)
out["01c-apports"]=svg(600,516,g,MANGO_L)

if ONLY: out={k:v for k,v in out.items() if k in ONLY}
dest=sys.argv[1]; os.makedirs(dest,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=b.new_page(device_scale_factor=2)
    for name,s in out.items():
        pg.set_content(f'<html><body style="margin:0;background:transparent">{s}</body></html>'); pg.wait_for_timeout(150)
        pg.locator("svg").screenshot(path=f"{dest}/{name}.png", omit_background=True)
    b.close()
print(len(out),"images")
