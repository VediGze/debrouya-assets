exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_head.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_common.py")).read())
exec(open(os.path.join(HERE,"_dessins.py"),encoding="utf-8").read())
exec(open(os.path.join(HERE,"_calc.py"),encoding="utf-8").read())
out={}
P=json.loads(sys.argv[3]); ONLY=P.get("only")
out["00-will-salut"]=will_panel(P["accueil"],["Salut","la famille ! 🎄"],h=330)
out["06-will"]=will_panel(P["relance"],["Écoute","ce qu’il","ne dit pas."])
out["09-will-methode"]=will_panel(P["methode"],["Pas de forcing.","Que des faits."])
out["17-will-fin"]=will_panel(P["signature"],["C’était Will.","Ciao, et","bon Nwèl ! 🎄"],h=330)

def bulle(x,y,w,h,ls,tx,ty,size=21,col=INK,fill=WHITE,lh=27):
    """Bulle de parole (x,y coin haut gauche), queue vers (tx,ty)."""
    cx=x+w/2; bx=min(max(tx,x+30),x+w-30)
    g=(f'<path d="M{bx-14} {y+h-2} L{tx} {ty} L{bx+14} {y+h-2}" fill="{fill}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
       f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
       f'<rect x="{bx-12}" y="{y+h-6}" width="24" height="8" fill="{fill}"/>')
    top=y+h/2-(len(ls)-1)*lh/2+size*0.36
    return g+"".join(txt(cx,top+k*lh,l,size,col,800) for k,l in enumerate(ls))
def table(y,x1=60,x2=540):
    return f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="16" rx="5" fill="#B9845A" stroke="{INK}" stroke-width="3"/><rect x="{x1+30}" y="{y+16}" width="12" height="60" fill="#8B5E3C"/><rect x="{x2-42}" y="{y+16}" width="12" height="60" fill="#8B5E3C"/>'

# 01 COUVERTURE : le couple, l'un enthousiaste, l'autre fermé
ban=base64.b64encode(open(sys.argv[2],"rb").read()).decode()
ic=(perso(222,498,0.95,MANGO,skin="metis",cheveux="long",femme=True,humeur="joie",bras="tend")
    +document(300,470,0.42,titre="PROJET",lignes=3)
    +perso(380,498,0.95,TEAL_M,skin="noir",humeur="colere"))
out["01-hero"]=hero(ban,159,"Ton conjoint ne veut pas","investir ?",ic)

# 02 LA SCÈNE : tu montres le projet, la réponse tombe
g=f'<rect x="0" y="330" width="600" height="40" fill="{PEACH}"/>'+table(318)
g+=perso(150,318,1.05,MANGO,skin="metis",cheveux="long",femme=True,humeur="joie",bras="tend")+document(258,316,0.5,titre="T2 À LOUER",lignes=3)
g+=perso(450,318,1.05,TEAL_M,skin="noir",humeur="colere")
g+=bulle(250,26,318,96,["« Investir ? Ah non,","pas question ! »"],430,176)
out["02-scene"]=svg(600,370,g,MANGO_L)

# 03 CE QUE SON NON VEUT SOUVENT DIRE
def ic_banque(x,y): return banque(x,y+26,0.32)
def ic_epargne(x,y): return piece(x-10,y+8,15)+piece(x+10,y-6,15)+piece(x-4,y-20,13)
def ic_temps(x,y): return calendrier(x,y+28,0.55)
def ic_proche(x,y): return perso(x,y+40,0.42,GREY,skin="metis",humeur="triste")
rows=[("« J’ai peur de m’endetter","pour 25 ans. »",ic_banque),("« J’ai peur de perdre","nos économies. »",ic_epargne),
      ("« On n’aura jamais le temps","de gérer un locataire. »",ic_temps),("« Ça s’est mal passé pour","quelqu’un qu’on connaît. »",ic_proche)]
g=txt(300,48,"CE QUE SON « NON » VEUT SOUVENT DIRE",17,TEAL,800,ls=1)
for k,(a,b_,f) in enumerate(rows):
    y=72+k*92
    g+=f'<rect x="24" y="{y}" width="552" height="80" rx="14" fill="{WHITE}"/>'+f(70,y+40)+txt(124,y+34,a,21,INK,700,anchor="start",style="font-style:italic")+txt(124,y+62,b_,21,INK,700,anchor="start",style="font-style:italic")
out["03-raisons"]=svg(600,72+4*92+12,g,TEAL_L)

# 10 VOS RÈGLES DU JEU, ÉCRITES À DEUX
g=f'<rect x="0" y="420" width="600" height="30" fill="{PEACH}"/>'
g+=f'<rect x="110" y="28" width="380" height="380" rx="10" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'+txt(300,74,"NOS RÈGLES DU JEU",22,TEAL,800,ls=1)
regles=[["Le bien se paie à 100 %","tout seul, sinon c’est non."],["Notre épargne de sécurité,","on n’y touche pas."],["Avant chaque offre,","on décide à deux."]]
for k,r in enumerate(regles):
    y=112+k*92
    g+=f'<circle cx="152" cy="{y+22}" r="20" fill="{MANGO}"/>'+txt(152,y+30,str(k+1),22,WHITE,800)+lignes(186,y+16,r,20,INK,700,27,anchor="start")
g+=f'<path d="M330 384 q20 -18 40 0 t40 0" stroke="{TEAL}" stroke-width="3" fill="none"/><path d="M190 384 q16 -16 32 -2 t36 -4" stroke="{MANGO}" stroke-width="3" fill="none"/>'
g+=perso(56,420,0.8,TEAL_M,skin="noir",humeur="joie")+perso(546,420,0.8,MANGO,skin="metis",cheveux="long",femme=True,humeur="joie")
out["10-regles"]=svg(600,450,g,MANGO_L)

# 11 LE PREMIER PAS ENSEMBLE : rendez-vous à deux
g=f'<rect x="0" y="330" width="600" height="40" fill="{PEACH}"/>'+banque(130,330,1.05)
g+=perso(330,330,1.0,MANGO,skin="metis",cheveux="long",femme=True,humeur="joie")+perso(440,330,1.0,TEAL_M,skin="noir",humeur="joie")
g+=bulle(300,30,270,90,["« Et nous, combien","pourrait-on emprunter ? »"],420,188,size=20)
out["11-ensemble"]=svg(600,370,g,TEAL_L)

# 13 LE CALCUL DU T2
out["13-calc"]=calc_image([("LE T2 DE STÉPHANIE ET DIDIER, CHAQUE MOIS",[("","Le loyer","700 €"),("−","le crédit","490 €"),("−","charges, taxe foncière, assurance","110 €"),("=","ce qui reste","+ 100 €")],WHITE,INK,"Même avec un mois vide par an, il reste positif.")],TEAL_L)

def STEPH(x,y,sc,h): return perso(x,y,sc,MANGO,skin="blanc",cheveux="long",chev="chatain",femme=True,humeur=h)
def DIDIER(x,y,sc,h): return perso(x,y,sc,TEAL_M,skin="metis",humeur=h)
# 14 AVANT / APRÈS, MÊME COUPLE
g=""
cards=[(24,GREY_L,INK,"Deux ans à insister","0 €",["par mois, aucun bien","acheté, et des disputes","à chaque annonce."],True),
       (306,TEAL,WHITE,"Avec leurs règles écrites","+ 100 €",["par mois, avec un T2","qui se paie","tout seul."],False)]
for x,fill,col,t1,amt,note,bad in cards:
    cx=x+135
    g+=f'<rect x="{x}" y="20" width="270" height="420" rx="18" fill="{fill}"/>'
    g+=STEPH(cx-40,200,0.8,("triste" if bad else "joie"))
    g+=DIDIER(cx+42,200,0.8,("colere" if bad else "joie"))
    g+=txt(cx,250,t1,20,col,800)
    g+=txt(cx,318,amt,42,(MANGO_D if bad else "#FFD9B8"),800)
    g+=lignes(cx,360,note,18,col,600,24)
out["14-exemple"]=svg(600,460,g,MANGO_L)

# ---- dessins ajoutés (règle 56 : une illustration toutes les 2 à 3 phrases) ----
NUIT="#24364A"
# 02b LE PROJET RANGÉ DANS UN TIROIR
g=f'<rect x="0" y="330" width="600" height="40" fill="{PEACH}"/>'
g+=tiroir(330,330,1.45)
g+=perso(120,330,1.05,MANGO,skin="metis",cheveux="long",femme=True,humeur="triste")
out["02b-tiroir"]=svg(600,370,g,MANGO_L)

# 07 UN SOIR CALME, IL PARLE, TU ÉCOUTES ET TU NOTES
g=f'<rect x="0" y="318" width="600" height="52" fill="{PEACH}"/>'
g+=f'<rect x="46" y="34" width="120" height="96" rx="6" fill="{NUIT}" stroke="{INK}" stroke-width="3"/><path d="M106 34 v96 M46 82 h120" stroke="{INK}" stroke-width="3"/>'
g+=f'<circle cx="138" cy="58" r="13" fill="#F2E6B8"/><circle cx="144" cy="54" r="11" fill="{NUIT}"/>'+"".join(f'<circle cx="{a}" cy="{b}" r="2" fill="#F2E6B8"/>' for a,b in ((66,52),(84,108),(124,104),(70,76)))
g+=f'<rect x="150" y="172" width="320" height="80" rx="16" fill="{TEAL}" stroke="{INK}" stroke-width="3"/>'
g+=perso(236,262,1.0,MANGO,skin="metis",cheveux="long",femme=True,humeur="neutre")
g+=perso(384,262,1.0,TEAL_M,skin="noir",humeur="neutre")
g+=f'<rect x="130" y="240" width="360" height="54" rx="14" fill="{TEAL_M}" stroke="{INK}" stroke-width="3"/><rect x="118" y="214" width="34" height="84" rx="12" fill="{TEAL}" stroke="{INK}" stroke-width="3"/><rect x="468" y="214" width="34" height="84" rx="12" fill="{TEAL}" stroke="{INK}" stroke-width="3"/><path d="M146 298 v18 M474 298 v18" stroke="{INK}" stroke-width="5"/>'
g+=f'<g transform="translate(270 222) rotate(-6)"><rect x="-20" y="-26" width="40" height="48" rx="4" fill="{WHITE}" stroke="{INK}" stroke-width="2.5"/><path d="M-12 -13 h24 M-12 -3 h24 M-12 7 h16" stroke="{GREY}" stroke-width="2.5" stroke-linecap="round"/></g>'
g+=bulle(420,30,140,70,["…"],400,128,size=40)
out["07-calme"]=svg(600,370,g,TEAL_L)

# 08 UN CALCUL POSÉ SUR LA TABLE
g=f'<rect x="0" y="330" width="600" height="40" fill="{PEACH}"/>'+table(318)
g+=perso(140,318,1.05,MANGO,skin="metis",cheveux="long",femme=True,humeur="joie",bras="tend")
g+=perso(460,318,1.05,TEAL_M,skin="noir",humeur="surpris")
g+=document(270,316,0.62,lignes=4)
g+=(f'<g transform="translate(350 316)"><rect x="-30" y="-84" width="60" height="84" rx="9" fill="{INK}"/><rect x="-21" y="-75" width="42" height="18" rx="4" fill="{TEAL_L}"/>'
    +"".join(f'<rect x="{-21+c*15}" y="{-49+r*15}" width="11" height="10" rx="3" fill="{MANGO if (r,c)==(2,2) else GREY_L}"/>' for r in range(3) for c in range(3))+'</g>')
out["08-calcul"]=svg(600,370,g,MANGO_L)

# 12 LE FRÈRE DE DIDIER PAIE CHAQUE MOIS CE QUE LE LOYER NE COUVRE PAS
g=f'<rect x="0" y="330" width="600" height="40" fill="{PEACH}"/>'
g+=immeuble(462,330,1.0)
g+=perso(126,330,1.05,GREY,skin="metis",cheveux="afro",chev="noir",humeur="triste")
g+=fleche(166,214,392,214,MANGO,6,gap=8)
g+=piece(222,178,17)+piece(268,166,17)+piece(314,178,17)
out["12-frere"]=svg(600,370,g,TEAL_L)

if ONLY: out={k:v for k,v in out.items() if k in ONLY}
exec(open(os.path.join(HERE,"_tail.py")).read())
