exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_head.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_common.py")).read())
exec(open(os.path.join(HERE,"_dessins.py"),encoding="utf-8").read())
exec(open(os.path.join(HERE,"_calc.py"),encoding="utf-8").read())
out={}
P=json.loads(sys.argv[3]); ONLY=P.get("only")

def bulle(x,y,w,h,ls,tx,ty,size=21,col=INK,fill=WHITE,lh=27):
    cx=x+w/2; bx=min(max(tx,x+30),x+w-30)
    g=(f'<path d="M{bx-14} {y+h-2} L{tx} {ty} L{bx+14} {y+h-2}" fill="{fill}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
       f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
       f'<rect x="{bx-12}" y="{y+h-6}" width="24" height="8" fill="{fill}"/>')
    top=y+h/2-(len(ls)-1)*lh/2+size*0.36
    return g+"".join(txt(cx,top+k*lh,l,size,col,800) for k,l in enumerate(ls))
def nuage(cx,cy,s=1,fill=WHITE):
    i=(f'<g fill="{fill}" stroke="{INK}" stroke-width="3">'
       '<circle cx="-60" cy="0" r="34"/><circle cx="-20" cy="-26" r="40"/><circle cx="30" cy="-24" r="38"/><circle cx="66" cy="4" r="32"/><circle cx="0" cy="18" r="40"/></g>'
       f'<g fill="{fill}"><circle cx="-60" cy="0" r="31"/><circle cx="-20" cy="-26" r="37"/><circle cx="30" cy="-24" r="35"/><circle cx="66" cy="4" r="29"/><circle cx="0" cy="18" r="37"/><rect x="-62" y="-20" width="128" height="40"/></g>')
    return G(cx,cy,s,i)
def tel(x,y,s=1,inner=""):
    """téléphone : x,y = coin haut gauche, 150x260 à l'échelle 1"""
    i=f'<rect x="0" y="0" width="150" height="260" rx="20" fill="{INK}"/><rect x="10" y="22" width="130" height="216" rx="8" fill="{WHITE}"/><rect x="58" y="9" width="34" height="6" rx="3" fill="{GREY}"/>'+inner
    return f'<g transform="translate({x} {y}) scale({s})">{i}</g>'
def annonce(loyer,tag,tagcol,ok):
    i=(f'<rect x="18" y="32" width="114" height="70" rx="6" fill="{TEAL_M}"/>'+immeuble(75,98,0.3,col=TEAL_L)
       +txt(75,138,"T2 vide",20,INK,700)+txt(75,170,loyer,26,TEAL,800)
       +f'<rect x="20" y="186" width="110" height="38" rx="19" fill="{tagcol}"/>'+txt(75,212,tag,19,WHITE,800))
    return i

# 01 COUVERTURE : le loyer rêvé, dans un nuage, au-dessus de l'immeuble
ban=base64.b64encode(open(sys.argv[2],"rb").read()).decode()
_hc=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","160","hero-scene.jpg")
_b=base64.b64encode(open(_hc,"rb").read()).decode()
ic=(f'<defs><clipPath id="hc"><rect x="176" y="382" width="248" height="122" rx="16"/></clipPath></defs>'
    f'<image href="data:image/jpeg;base64,{_b}" x="176" y="382" width="248" height="122" preserveAspectRatio="xMidYMid slice" clip-path="url(#hc)"/>'
    f'<rect x="176" y="382" width="248" height="122" rx="16" fill="none" stroke="{WHITE}" stroke-width="4"/>')
out["01-hero"]=hero(ban,160,"Ce loyer imaginaire","va te ruiner",ic)
if P.get("hero_only"):
    out={"01-hero":out["01-hero"]}
else:
    out["00-will-salut"]=will_panel(P["accueil"],["Joyeux Nwèl,","la famille ! 🎄"],h=330)
    out["06-will"]=will_panel(P["relance"],["Le marché","a toujours","le dernier mot."])
    out["09-will-methode"]=will_panel(P["methode"],["Quelques","soirées de","recherche, et","ton calcul tient."])
    out["17-will-fin"]=will_panel(P["signature"],["C’était Will.","Ciao, et","joyeux Nwèl ! 🎄"],h=330)

    # 04 L'AGENT À LA FIN DE LA VISITE
    g=f'<rect x="0" y="330" width="600" height="40" fill="{PEACH}"/>'
    g+=perso(150,330,1.05,TEAL_D,skin="blanc",chev="chatain",humeur="joie",bras="tend")+f'<polygon points="150,-80 144,-60 150,-40 156,-60" transform="translate(0 330)" fill="{MANGO}"/>'
    g+=perso(420,330,1.05,MANGO,skin="noir",cheveux="afro",femme=True,humeur="joie")+calculette(500,330,0.75).replace(">35 %<","><")
    g+=bulle(40,26,330,96,["« Celui-là, il se loue","780 € sans problème ! »"],170,188)
    out["04-agent"]=svg(600,370,g,MANGO_L)

    # 05 DEUX LOYERS, DEUX PERSONNES
    g=""
    cards=[(24,WHITE,INK,"Le loyer promis",["C’est ce que","l’agent","t’annonce."],"agent",False),
           (306,TEAL,WHITE,"Le loyer signé",["C’est ce que","le locataire accepte","de payer."],"locataire",True)]
    for x,fill,col,t1,note,sk,fem in cards:
        cx=x+135
        g+=f'<rect x="{x}" y="20" width="270" height="380" rx="18" fill="{fill}"/>'
        g+=txt(cx,64,t1,21,col,800)
        g+=(perso(cx,236,0.95,TEAL_D,skin="blanc",chev="chatain",humeur="joie")+f'<polygon points="0,-80 -6,-60 0,-40 6,-60" transform="translate({cx} 236) scale(0.95)" fill="{MANGO}"/>') if sk=="agent" else perso(cx,236,0.95,PEACH,skin="brun",humeur="neutre")
        g+=lignes(cx,298,note,20,col,700,27)
    out["05-deux-loyers"]=svg(600,420,g,TEAL_L)

    # 10 CE QU'IL FAUT NOTER POUR CHAQUE ANNONCE
    items=[("La commune et le quartier.",""),("Le nombre de pièces et la surface.",""),("Vide ou meublé.",""),("Le loyer, et s’il comprend les charges.",""),("La date de mise en ligne.","")]
    g=txt(300,48,"POUR CHAQUE ANNONCE, NOTE…",17,TEAL,800,ls=1)
    for k,(t,_) in enumerate(items):
        y=70+k*70
        g+=f'<rect x="24" y="{y}" width="552" height="58" rx="14" fill="{WHITE}"/>'+f'<rect x="44" y="{y+15}" width="28" height="28" rx="6" fill="{WHITE}" stroke="{TEAL}" stroke-width="3"/>'+f'<path d="M50 {y+29} l6 7 l12 -14" stroke="{MANGO}" stroke-width="4" fill="none" stroke-linecap="round"/>'+txt(92,y+37,t,21,INK,700,anchor="start")
    out["10-grille"]=svg(600,70+5*70+12,g,MANGO_L)

    # 11 TROIS SEMAINES PLUS TARD
    g=calendrier(300,150,0.9)+txt(300,186,"Trois semaines plus tard…",21,TEAL,800)
    g+=tel(64,210,0.95,annonce("680 €","LOUÉ","#2E8B57",True))+tel(392,210,0.95,annonce("790 €","EN LIGNE",MANGO,False))
    g+=txt(135,488,"Partie vite.",20,INK,800)+txt(465,488,"Toujours là.",20,INK,800)
    out["11-semaines"]=svg(600,512,g,TEAL_L)

    # 12 L'APPEL AUX AGENCES
    g=f'<rect x="0" y="360" width="600" height="40" fill="{PEACH}"/>'
    g+=perso(130,360,1.05,MANGO,skin="noir",cheveux="afro",femme=True,humeur="neutre")+f'<rect x="146" y="234" width="20" height="40" rx="5" fill="{INK}" transform="rotate(18 156 254)"/>'
    g+=bulle(250,24,326,84,["« À quel loyer","le mettre en location ? »"],190,226,size=21)
    g+=bulle(250,140,326,84,["« Et en combien de temps","il trouve preneur ? »"],190,240,size=21)
    g+=f'<rect x="316" y="250" width="200" height="110" rx="8" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'+txt(416,290,"AGENCE",20,TEAL,800,ls=2)+txt(416,324,"gestion locative",20,INK,700)
    out["12-appel"]=svg(600,400,g,MANGO_L)

    # 13 LE CALCUL SUR UNE ANNÉE
    out["13-calc"]=calc_image([
        ("AVEC LE LOYER DE L’AGENT",[("","780 € × 12 mois","9 360 €"),("−","ce que coûte le bien sur l’année","8 400 €"),("=","ce qui reste sur l’année","+ 960 €")],WHITE,INK,None),
        ("AVEC LE VRAI LOYER, ET UN MOIS VIDE",[("","680 € × 11 mois","7 480 €"),("−","ce que coûte le bien sur l’année","8 400 €"),("=","ce qui reste sur l’année","− 920 €")],WHITE,INK,None)],TEAL_L)

    # 14 PRIX AFFICHÉ / PRIX RENÉGOCIÉ, MÊME PERSONNE
    g=""
    cards=[(24,GREY_L,INK,"Au prix affiché","− 920 €",["par an, payés par ton","salaire. Sur 20 ans de","crédit, 18 400 €."],True),
           (306,TEAL,WHITE,"Au prix renégocié","+ 280 €",["par an, avec un crédit","à 480 € par mois, mois","sans locataire compris."],False)]
    for x,fill,col,t1,amt,note,bad in cards:
        cx=x+135
        g+=f'<rect x="{x}" y="20" width="270" height="420" rx="18" fill="{fill}"/>'
        g+=perso(cx,200,0.9,MANGO,skin="noir",cheveux="afro",femme=True,humeur=("triste" if bad else "joie"))
        g+=txt(cx,250,t1,21,col,800)
        g+=txt(cx,318,amt,42,(MANGO_D if bad else "#FFD9B8"),800)
        g+=lignes(cx,360,note,18,col,600,24)
    out["14-exemple"]=svg(600,460,g,MANGO_L)

if ONLY: out={k:v for k,v in out.items() if k in ONLY}
exec(open(os.path.join(HERE,"_tail.py")).read())
