exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_head.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_common.py")).read())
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
out["01-hero"]=hero(ban,158,"Tes voisins ont voté,","c’est toi qui paies.",building(262,462)+bill(372,452,0.9))

# 02 LA RÈGLE QUI SURPREND
def ic2(cx,cy,k,h):
    if k==0: return f'<circle cx="{cx}" cy="{cy}" r="20" fill="{GREY}"/>'+txt(cx,cy+7,"1",20,WHITE,800)
    if k==1: return f'<circle cx="{cx}" cy="{cy}" r="20" fill="{GREY}"/>'+txt(cx,cy+7,"2",20,WHITE,800)
    return f'<circle cx="{cx}" cy="{cy}" r="20" fill="{WHITE}"/>'+txt(cx,cy+8,"€",22,TEAL,800)
rows=[("En mars, l’assemblée vote",["des travaux sur le toit."]),
      ("Quelques mois plus tard,",["tu achètes l’appartement."]),
      ("L’année suivante, l’argent est demandé.",["C’est toi qui paies ta part,","puisque c’est toi le propriétaire."])]
out["02-regle"]=rowcards(rows,TEAL_L,icon_fn=ic2,accent=2,size_t=21,size_l=20,head="QUI PAIE LES TRAVAUX DÉJÀ VOTÉS ?")

# 10 LES MOTS QUI COÛTENT CHER
words=[("Toiture, étanchéité","le toit à refaire ou à rendre étanche."),("Façade, ravalement","les murs extérieurs à remettre à neuf."),("Ascenseur","à réparer ou à remplacer."),("Mise aux normes","des travaux imposés par la loi.")]
g=txt(300,48,"CES MOTS ANNONCENT DE GROS TRAVAUX",17,TEAL,800,ls=1)
for k,(w,d) in enumerate(words):
    y=72+k*86
    g+=f'<rect x="24" y="{y}" width="552" height="74" rx="14" fill="{WHITE}"/>'+f'<circle cx="58" cy="{y+37}" r="15" fill="{MANGO}"/>'+txt(58,y+44,"!",20,WHITE,800)+txt(90,y+31,w,21,INK,800,anchor="start")+txt(90,y+59,d,19,INK,600,anchor="start")
out["10-mots"]=svg(600,72+4*86+12,g,MANGO_L)

# 14 L'EXEMPLE
rows=[("Sans lire les procès-verbaux","126 000 € au total",["les 120 000 € du prix, plus 6 000 € de","travaux demandés après ta signature."],GREY_L,INK),
      ("En les lisant avant ton offre","120 000 € au total",["si tu obtiens que le vendeur paie ces travaux,","ou qu’il baisse son prix d’autant."],TEAL,WHITE)]
out["14-exemple"]=bigcards(rows,MANGO_L)

exec(open(os.path.join(HERE,"_calc.py"),encoding="utf-8").read())
out["03-milliemes"]=calc_image([("AVEC 30 MILLIÈMES",[("","La copropriété dépense","1 000 €"),("×","ta part, 30 millièmes","30/1 000"),("=","ce que tu paies","30 €")],WHITE,INK,None)],TEAL_L)
out["13-part"]=calc_image([("TA PART DES TRAVAUX DU TOIT",[("","Les travaux votés en mars","200 000 €"),("×","ta part, 30 millièmes","30/1 000"),("=","ce que le syndic te réclamera","6 000 €")],WHITE,INK,"Soit 10 mois de ton loyer de 600 €.")],MANGO_L)
if ONLY: out={k:v for k,v in out.items() if k in ONLY}
exec(open(os.path.join(HERE,"_tail.py")).read())
