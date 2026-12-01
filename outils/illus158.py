exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_head.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_common.py")).read())
exec(open(os.path.join(HERE,"_dessins.py"),encoding="utf-8").read())
out={}
P=json.loads(sys.argv[3]); ONLY=P.get("only")
out["00-will-salut"]=will_panel(P["accueil"],["Salut","la famille ! 🎄"],h=330)
out["06-will"]=will_panel(P["relance"],["Des travaux ?","Je n’ai","rien voté !"])
out["09-will-methode"]=will_panel(P["methode"],["Une heure","de lecture","peut t’éviter","la facture."])
out["17-will-fin"]=will_panel(P["signature"],["C’était Will.","Ciao, et","bon Nwèl ! 🎄"],h=330)

def bill(cx,cy,s=1):
    g=(f'<rect x="{cx-48}" y="{cy-64}" width="96" height="124" rx="8" fill="{WHITE}"/>'
       f'<path d="M{cx-48} {cy+60} l12 -10 l12 10 l12 -10 l12 10 l12 -10 l12 10 l12 -10 l12 10 v-10 h-96 z" fill="{WHITE}"/>'
       + "".join(f'<rect x="{cx-34}" y="{cy-46+k*20}" width="{[68,52,60][k]}" height="8" rx="4" fill="{GREY_L}"/>' for k in range(3))
       + txt(cx,cy+40,"€",34,MANGO,800))
    return f'<g transform="translate({cx} {cy}) scale({s}) translate({-cx} {-cy})">{g}</g>'
def building(cx,cy,col=WHITE):
    g=f'<rect x="{cx-44}" y="{cy-70}" width="88" height="122" rx="6" fill="{col}"/>'
    for r in range(4):
        for c in range(3):
            g+=f'<rect x="{cx-32+c*24}" y="{cy-58+r*26}" width="16" height="16" rx="3" fill="{TEAL}"/>'
    return g

# 01 COUVERTURE
ban=base64.b64encode(open(sys.argv[2],"rb").read()).decode()
out["01-hero"]=hero(ban,158,"Tes voisins font des travaux,","et c’est toi qui paies.",building(262,462)+bill(372,452,0.9))


def ic_toit(x,y): return f'<polygon points="{x-26},{y+2} {x},{y-20} {x+26},{y+2}" fill="{ROOF}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><rect x="{x-18}" y="{y+2}" width="36" height="18" fill="{WALL}" stroke="{INK}" stroke-width="2.5"/>'
def ic_facade(x,y): return immeuble(x,y+22,0.22)
def ic_asc(x,y): return f'<rect x="{x-17}" y="{y-22}" width="34" height="44" rx="4" fill="{WHITE}" stroke="{INK}" stroke-width="2.5"/><line x1="{x}" y1="{y-22}" x2="{x}" y2="{y+22}" stroke="{INK}" stroke-width="2"/><polygon points="{x-9},{y-4} {x-4},{y-12} {x+1},{y-4}" fill="{MANGO}" transform="translate(-1 0)"/><polygon points="{x+3},{y+4} {x+8},{y+12} {x+13},{y+4}" fill="{TEAL}" transform="translate(-1 0)"/>'
def ic_normes(x,y): return document(x,y+24,0.32,titre="",lignes=4,tampon="")+f'<circle cx="{x+12}" cy="{y+12}" r="10" fill="{MANGO}" stroke="{INK}" stroke-width="2"/>'+txt(x+12,y+17,"!",14,WHITE,800)
ICONS=[ic_toit,ic_facade,ic_asc,ic_normes]

# 10 LES MOTS QUI COÛTENT CHER
words=[("Toiture, étanchéité","le toit à refaire ou à rendre étanche."),("Façade, ravalement","les murs extérieurs à remettre à neuf."),("Ascenseur","à réparer ou à remplacer."),("Mise aux normes","des travaux imposés par la loi.")]
g=txt(300,48,"CES MOTS ANNONCENT DE GROS TRAVAUX",17,TEAL,800,ls=1)
for k,(w,d) in enumerate(words):
    y=72+k*86
    g+=f'<rect x="24" y="{y}" width="552" height="74" rx="14" fill="{WHITE}"/>'+ICONS[k](64,y+37)+txt(106,y+31,w,21,INK,800,anchor="start")+txt(106,y+59,d,19,INK,600,anchor="start")
out["10-mots"]=svg(600,72+4*86+12,g,MANGO_L)

# 14 L'EXEMPLE, DESSINÉ
g=""
cards=[(24,GREY_L,INK,"Sans lire","les procès-verbaux","126 000 €",["120 000 € de prix,","plus 6 000 € de travaux","réclamés après la signature."],True),
       (306,TEAL,WHITE,"En les lisant","avant ton offre","120 000 €",["si le vendeur paie","les travaux, ou s’il baisse","son prix d’autant."],False)]
for x,fill,col,t1,t2,amt,note,bad in cards:
    cx=x+135
    g+=f'<rect x="{x}" y="20" width="270" height="436" rx="18" fill="{fill}"/>'
    g+=perso(cx-46,204,0.86,MANGO,skin="noir",humeur=("triste" if bad else "joie"))
    g+=document(cx+50,204,0.62,titre=("SYNDIC" if bad else "PV"),lignes=3,tampon="")
    if bad: g+=f'<circle cx="{cx+50}" cy="178" r="15" fill="{MANGO}" stroke="{INK}" stroke-width="2.5"/>'+txt(cx+50,185,"€",19,WHITE,800)
    if not bad: g+=f'<circle cx="{cx+76}" cy="{192}" r="18" fill="{MANGO}" stroke="{INK}" stroke-width="2.5"/><path d="M{cx+67} {192} l6 7 l12 -13" stroke="{WHITE}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    g+=lignes(cx,252,[t1,t2],20,col,800,26)
    g+=txt(cx,338,amt,40,(MANGO_D if bad else "#FFD9B8"),800)
    g+=lignes(cx,382,note,17,col,600,23)
out["14-exemple"]=svg(600,476,g,MANGO_L)


# 12 LA CLAUSE DANS L'ACTE
g=f'<rect x="0" y="392" width="600" height="28" fill="{PEACH}"/>'
g+=perso(80,392,1.0,TEAL,skin="noir",cheveux="afro",femme=True)+perso(520,392,1.0,MANGO,skin="blanc",chev="chatain")
g+=f'<rect x="150" y="34" width="300" height="358" rx="10" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'+txt(300,76,"ACTE DE VENTE",20,TEAL,800,ls=1)
for k in range(3): g+=f'<rect x="182" y="{100+k*22}" width="{236 if k%2==0 else 180}" height="8" rx="4" fill="{GREY_L}"/>'
g+=f'<rect x="170" y="172" width="260" height="128" rx="10" fill="#FFE7C2"/>'+lignes(300,206,["Les travaux votés","avant la vente restent","à la charge","du vendeur."],21,INK,800,26)
for k in range(2): g+=f'<rect x="182" y="{318+k*22}" width="{236 if k%2==0 else 160}" height="8" rx="4" fill="{GREY_L}"/>'
out["12-clause"]=svg(600,420,g,TEAL_L)

# 04 LA LETTRE DU SYNDIC
g=f'<rect x="0" y="300" width="600" height="30" fill="{PEACH}"/>'+immeuble(150,300,1.2)
g+=perso(372,300,1.1,TEAL,bras="tend",skin="metis",cheveux="long",femme=True,humeur="colere")+document(468,262,0.72,titre="SYNDIC",lignes=3,tampon="")+f'<circle cx="468" cy="232" r="16" fill="{MANGO}" stroke="{INK}" stroke-width="2.5"/>'+txt(468,240,"€",20,WHITE,800)
g+=txt(372,150,"?!",34,MANGO_D,800)
out["04-lettre"]=svg(600,330,g,MANGO_L)

# 05 LES PARTIES COMMUNES
g=f'<rect x="0" y="372" width="600" height="28" fill="{PEACH}"/>'+immeuble(300,372,1.45)
g+=f'<path d="M402 372 l0 -34 h24 v-34 h24 v-34 h24" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
for cx in (110,190):
    g+=f'<rect x="{cx-34}" y="338" width="68" height="26" rx="8" fill="{MANGO}" stroke="{INK}" stroke-width="3"/><rect x="{cx-20}" y="322" width="40" height="20" rx="6" fill="{WHITE}" stroke="{INK}" stroke-width="3"/><circle cx="{cx-18}" cy="366" r="8" fill="{INK}"/><circle cx="{cx+18}" cy="366" r="8" fill="{INK}"/>'
lab=lambda x,y,t,a="start": f'<rect x="{x-(0 if a=="start" else 176)}" y="{y-30}" width="176" height="44" rx="22" fill="{WHITE}" stroke="{TEAL}" stroke-width="3"/>'+txt(x+(88 if a=="start" else -88),y+0,t,24,TEAL,800)
g+=lab(24,44,"Le toit")+fleche(200,36,250,66,TEAL,6,gap=7)
g+=lab(584,116,"La façade","end")+fleche(432,130,402,162,TEAL,6,gap=7)
g+=lab(584,222,"L’escalier","end")+fleche(498,236,468,268,TEAL,6,gap=7)
g+=lab(16,274,"Le parking")+fleche(110,288,110,322,TEAL,6,gap=7)
out["05-communes"]=svg(600,400,g,MANGO_L)

exec(open(os.path.join(HERE,"_calc.py"),encoding="utf-8").read())
out["03-milliemes"]=calc_image([("AVEC 30 MILLIÈMES",[("","La copropriété dépense","1 000 €"),("×","ta part, 30 millièmes","30/1 000"),("=","ce que tu paies","30 €")],WHITE,INK,None)],TEAL_L)
out["13-part"]=calc_image([("TA PART DES TRAVAUX DU TOIT",[("","Les travaux votés en mars","200 000 €"),("×","ta part, 30 millièmes","30/1 000"),("=","ce que le syndic te réclamera","6 000 €")],WHITE,INK,"Soit 10 mois de ton loyer de 600 €.")],MANGO_L)
if ONLY: out={k:v for k,v in out.items() if k in ONLY}
exec(open(os.path.join(HERE,"_tail.py")).read())
