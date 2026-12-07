exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_head.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_common.py")).read())
exec(open(os.path.join(HERE,"_dessins.py"),encoding="utf-8").read())
exec(open(os.path.join(HERE,"_calc.py"),encoding="utf-8").read())
"""Illustrations du Journal Débrouya #155 (format du #154 : dessins, personnages variés, calculs en images)."""
out={}
P=json.loads(sys.argv[3]); ONLY=P.get("only")
out["00-will-salut"]=will_panel(P["accueil"],["Salut","la famille ! 🔥"],h=330)
out["09-will-methode"]=will_panel(P["methode"],["Il te faut","juste le","bon ordre."])
out["17-will-fin"]=will_panel(P["signature"],["C’était Will.","Ciao ! 🔥"],h=330)
# ---------- petits dessins propres à cette édition ----------
def telephone(x,y,s=1,annonce=True):
    i=(f'<rect x="-62" y="-230" width="124" height="230" rx="18" fill="{INK}"/>'
       f'<rect x="-54" y="-216" width="108" height="196" rx="8" fill="{WHITE}"/>')
    if annonce:
        i+=(f'<rect x="-46" y="-206" width="92" height="66" rx="6" fill="{TEAL_M}"/>'
            f'<polygon points="-30,-160 -2,-190 26,-160" fill="{ROOF}"/><rect x="-22" y="-160" width="40" height="18" fill="{WALL}"/>'
            f'<rect x="-46" y="-130" width="70" height="8" rx="4" fill="{GREY_L}"/><rect x="-46" y="-116" width="54" height="8" rx="4" fill="{GREY_L}"/>'
            f'<rect x="-48" y="-98" width="96" height="30" rx="8" fill="{MANGO}"/>'+txt(0,-77,"VENDU LOUÉ",13,WHITE,800)
            +f'<rect x="-46" y="-58" width="92" height="8" rx="4" fill="{GREY_L}"/><rect x="-46" y="-44" width="66" height="8" rx="4" fill="{GREY_L}"/>')
    return G(x,y,s,i)
def rouleau(x,y,s=1):
    return G(x,y,s,f'<rect x="-26" y="-58" width="52" height="20" rx="6" fill="{MANGO}" stroke="{INK}" stroke-width="3"/><path d="M26 -48 h10 v20 h-36 v12" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><rect x="-6" y="-16" width="12" height="16" rx="3" fill="{INK}"/>')
def etiquette(x,y,s=1,t="−"):
    return G(x,y,s,f'<path d="M-30 -48 h40 l22 22 l-22 22 h-40 z" fill="{MANGO}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><circle cx="14" cy="-26" r="5" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>'+txt(-12,-18,t,22,WHITE,800))
def panneau(x,y,s=1,t="À VENDRE"):
    return G(x,y,s,f'<rect x="-4" y="-70" width="8" height="70" fill="{INK}"/><rect x="-44" y="-96" width="88" height="40" rx="6" fill="{WHITE}" stroke="{MANGO}" stroke-width="4"/>'+txt(0,-70,t,13,MANGO_D,800))
def canape(x,y,s=1):
    return G(x,y,s,f'<rect x="-40" y="-40" width="80" height="26" rx="8" fill="{TEAL_M}" stroke="{INK}" stroke-width="3"/><rect x="-48" y="-30" width="16" height="26" rx="6" fill="{TEAL}" stroke="{INK}" stroke-width="3"/><rect x="32" y="-30" width="16" height="26" rx="6" fill="{TEAL}" stroke="{INK}" stroke-width="3"/><rect x="-34" y="-18" width="68" height="14" rx="4" fill="{TEAL}" stroke="{INK}" stroke-width="3"/><path d="M-40 -4 v6 M40 -4 v6" stroke="{INK}" stroke-width="4"/>')
def badge_ok(x,y): return check(x,y,TEAL,12)
def badge_warn(x,y): return f'<circle cx="{x}" cy="{y}" r="12" fill="{MANGO}"/>'+txt(x,y+6,"!",16,WHITE,800)

def iconlist(rows, bg, head=None, rh=86):
    """rows = [(icone(cx,cy), titre, sous_titre)] ; une carte blanche par ligne, dessin à gauche."""
    g=""; y=24
    if head: g+=txt(300,48,head,17,TEAL,800,ls=1); y=70
    for ic,t,sub in rows:
        g+=f'<rect x="24" y="{y}" width="552" height="{rh-10}" rx="14" fill="{WHITE}"/>'+ic(78,y+(rh-10)/2)
        if sub:
            g+=txt(130,y+32,t,20,INK,800,anchor="start")+txt(130,y+58,sub,18,INK,600,anchor="start")
        else:
            g+=txt(130,y+(rh-10)/2+7,t,20,INK,800,anchor="start")
        y+=rh
    return svg(600,y+14,g,bg)

# ---------- dessins propres à cette édition ----------
BETON="#C9C4BA"; BETON_D="#A9A398"; TROU="#5E6468"
def maison_fers(x,y,s=1,rdc_fini=True,hl=None,mur="#F7D47A"):
    """Maison antillaise dont l'étage attend : fers à béton sur la dalle, étage en pointillés.
    rdc_fini=True : rez-de-chaussée peint, persiennes, habité (vue positive, règle du 07/12).
    rdc_fini=False : béton brut clair, volets en bois fermés (intérieur pas fini, sans air de ruine).
    hl : 'rdc', 'studio' ou 'etage' pour surligner la partie qui peut se louer en premier."""
    i=f'<rect x="-104" y="-236" width="208" height="104" fill="none" stroke="#7E8A8E" stroke-width="2.5" stroke-dasharray="8 7"/>'
    if hl=="etage": i+=f'<rect x="-104" y="-236" width="208" height="104" fill="{MANGO}" opacity="0.9" stroke="{INK}" stroke-width="3"/>'
    wall = mur if rdc_fini else "#DDD7CB"
    i+=f'<rect x="-110" y="-130" width="220" height="130" fill="{wall}" stroke="{INK}" stroke-width="3"/>'
    if hl=="rdc": i+=f'<rect x="-110" y="-130" width="220" height="130" fill="{MANGO}" opacity="0.9" stroke="{INK}" stroke-width="3"/>'
    if hl=="studio": i+=f'<rect x="20" y="-130" width="90" height="130" fill="{MANGO}" opacity="0.9" stroke="{INK}" stroke-width="3"/>'
    i+=f'<rect x="-120" y="-142" width="240" height="14" fill="#D9D3C7" stroke="{INK}" stroke-width="3"/>'
    for k in range(7):
        xx=-108+k*36
        i+=f'<path d="M{xx} -142 v-30 q0 -6 5 -8" stroke="#8A5A3C" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    for wx in (-86,40):
        if rdc_fini:
            i+=(f'<rect x="{wx}" y="-100" width="46" height="40" fill="#CFEAF4" stroke="{INK}" stroke-width="3"/><path d="M{wx+23} -100 v40" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{wx-14}" y="-100" width="14" height="40" fill="{TEAL}" stroke="{INK}" stroke-width="2.5"/><rect x="{wx+46}" y="-100" width="14" height="40" fill="{TEAL}" stroke="{INK}" stroke-width="2.5"/>')
        else:
            i+=f'<rect x="{wx}" y="-100" width="46" height="40" fill="#C9A27A" stroke="{INK}" stroke-width="3"/>'+"".join(f'<path d="M{wx+4} {-92+k*9} h38" stroke="#9C7652" stroke-width="2.5"/>' for k in range(4))
    door = TEAL if rdc_fini else "#B88A5E"
    i+=f'<rect x="-18" y="-80" width="36" height="80" fill="{door}" stroke="{INK}" stroke-width="3"/><circle cx="10" cy="-40" r="3" fill="{WHITE}"/>'
    return G(x,y,s,i)
def zzz(x,y,s=1,col=TEAL_D):
    return txt(x,y,"z",22*s,col,800)+txt(x+16*s,y-18*s,"z",28*s,col,800)+txt(x+36*s,y-42*s,"z",34*s,col,800)
def casque(x,y,s=1):
    return G(x,y,s,f'<path d="M-28 -122 q0 -30 28 -30 q28 0 28 30 z" fill="#F2C14E" stroke="{INK}" stroke-width="3"/><rect x="-34" y="-126" width="68" height="8" rx="4" fill="#F2C14E" stroke="{INK}" stroke-width="3"/>')
def nuage(x,y,s=1):
    return G(x,y,s,f'<path d="M-30 0 q-20 0 -18 -18 q2 -16 20 -14 q6 -20 28 -16 q18 4 18 22 q18 -2 18 14 q0 12 -14 12 z" fill="{WHITE}" stroke="{INK}" stroke-width="2.5"/>'
                    +"".join(f'<path d="M{a} 10 l-5 12" stroke="{SEA}" stroke-width="3.5" stroke-linecap="round"/>' for a in (-16,0,16)))
TU=lambda x,y,s,h,**k: perso(x,y,s,MANGO,skin="noir",cheveux="afro",femme=True,humeur=h,**k)
RODRIGUE=lambda x,y,s,h: perso(x,y,s,TEAL_M,skin="metis",humeur=h)

# 01 COUVERTURE
ban=base64.b64encode(open(sys.argv[2],"rb").read()).decode()
_hc=os.path.join(os.path.dirname(sys.argv[2]),"..","155","hero-scene.jpg")
if os.path.exists(_hc):
    _b=base64.b64encode(open(_hc,"rb").read()).decode()
    ico=(f'<defs><clipPath id="hc"><rect x="176" y="382" width="248" height="122" rx="16"/></clipPath></defs>'
         f'<image href="data:image/jpeg;base64,{_b}" x="176" y="382" width="248" height="122" preserveAspectRatio="xMidYMid slice" clip-path="url(#hc)"/>'
         f'<rect x="176" y="382" width="248" height="122" rx="16" fill="none" stroke="{WHITE}" stroke-width="4"/>')
else:
    ico=palmier_vert(196,520,0.62)+maison_fers(300,520,0.55,mur="#F5A9B8")+buisson_fleuri(238,520,0.6)+piece(392,478,15)+piece(414,462,13)+zzz(430,448,0.8,PEACH)
out["01-hero"]=hero(ban,155,P.get("t1","L’argent qui dort"),P.get("t2","dans les fers à béton"),ico)

# 01b LA ROUTE : ces maisons qu'on voit partout, sous le soleil des Antilles
g=decor(600,370,262,soleil_x=540)
g+=f'<rect x="0" y="286" width="600" height="64" fill="#8D9397"/><path d="M0 318 H600" stroke="{WHITE}" stroke-width="5" stroke-dasharray="30 22"/><rect x="0" y="350" width="600" height="20" fill="{GRASS}"/>'
g+=palmier_vert(28,272,0.85)+maison_fers(150,272,0.6,mur="#F7D47A")+bananier(256,272,0.85)+buisson_fleuri(234,276,0.7)
g+=maison_fers(388,272,0.68,mur="#9ED9CF")+buisson_fleuri(470,278,0.65,HIBISCUS)+palmier_vert(500,272,0.9)+maison_fers(590,272,0.5,mur="#F5A9B8")
out["01b-route"]=svg(600,370,g)

# 02 CE QUE FAIT TON ARGENT PENDANT CE TEMPS
out["02-dort"]=iconlist([
  (lambda cx,cy: piece(cx-12,cy+12,17)+piece(cx+10,cy-2,15)+zzz(cx+14,cy-14,0.55),"Ton argent ne te rapporte","aucun loyer."),
  (lambda cx,cy: maison_fers(cx,cy+30,0.22,rdc_fini=False),"Il ne t’apporte","ni confort, ni toit."),
  (lambda cx,cy: soleil(cx-14,cy-14,12)+nuage(cx+8,cy+6,0.6),"Il vieillit avec le chantier, au soleil,","sous la pluie et dans l’air marin."),
],MANGO_L)

# 03 QUAND LE PERMIS N'EST PLUS VALABLE (le cas du lecteur, chantier commencé, en premier)
g=""; y=24
for ic,t,ls_ in [(lambda cx,cy: maison_fers(cx,cy+46,0.36,rdc_fini=False)+f'<circle cx="{cx+34}" cy="{cy-44}" r="15" fill="{MANGO}"/><rect x="{cx+27}" y="{cy-52}" width="5" height="16" fill="{WHITE}"/><rect x="{cx+36}" y="{cy-52}" width="5" height="16" fill="{WHITE}"/>',
                  "Ton chantier a déjà commencé ?",["Après les 3 premières années du permis,","s’il s’arrête plus d’un an d’affilée,","ton permis n’est plus valable."]),
                 (lambda cx,cy: calendrier(cx,cy+40,0.62),
                  "Ton chantier n’a pas encore commencé ?",["S’il ne démarre pas dans les 3 ans","qui suivent l’obtention du permis,","ton permis n’est plus valable."])]:
    g+=f'<rect x="24" y="{y}" width="552" height="150" rx="14" fill="{WHITE}"/>'+ic(96,y+72)
    g+=txt(176,y+40,t,19,MANGO_D,800,anchor="start")+lignes(176,y+72,ls_,18,INK,600,25,anchor="start")
    y+=162
out["03-permis"]=svg(600,y+12,g,MANGO_L)

# 04 À L'ABRI OU À L'ARRÊT : même personne, deux réalités
g=""
for x,fill,col,t1,t2,bad in [(24,WHITE,INK,"Ce qu’on croit","Ton argent est à l’abri.",False),(306,GREY_L,INK,"En réalité","Ton argent est à l’arrêt.",True)]:
    cx=x+135
    g+=f'<rect x="{x}" y="20" width="270" height="330" rx="18" fill="{fill}"/>'
    if not bad:
        g+=G(cx+46,206,1,f'<rect x="-40" y="-70" width="80" height="70" rx="8" fill="{TEAL}" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="-35" r="14" fill="{TEAL_M}" stroke="{INK}" stroke-width="3"/><path d="M0 -35 l8 -6" stroke="{INK}" stroke-width="3"/>')+piece(cx+30,120,13)+piece(cx+58,112,13)
        g+=TU(cx-46,206,0.95,"joie")
    else:
        g+=G(cx+52,206,1,f'<rect x="-44" y="-96" width="88" height="96" fill="{BETON}" stroke="{INK}" stroke-width="3"/>'+"".join(f'<path d="M{a} -96 v-26" stroke="#7A4E2D" stroke-width="4" stroke-linecap="round"/>' for a in (-30,-10,10,30)))+piece(cx+40,170,12)+piece(cx+64,150,12)+piece(cx+50,130,12)
        g+=f'<circle cx="{cx+52}" cy="{84}" r="15" fill="{MANGO}"/><rect x="{cx+45}" y="76" width="5" height="16" fill="{WHITE}"/><rect x="{cx+54}" y="76" width="5" height="16" fill="{WHITE}"/>'
        g+=TU(cx-46,206,0.95,"triste")
    g+=f'<rect x="{x}" y="206" width="270" height="4" fill="{PEACH}"/>'
    g+=txt(cx,256,t1.upper(),16,(MANGO_D if bad else GREY),800,ls=1.5)+txt(cx,292,t2,20,INK,800)
out["04-abri"]=svg(600,370,g,TEAL_L)

# 11 PROLONGER LE PERMIS
g=""
g+=f'<rect x="24" y="40" width="230" height="56" rx="12" fill="{TEAL}"/>'+txt(139,76,"Ton permis, 3 ans",20,WHITE,800)
for k in range(2):
    x=266+k*160
    g+=f'<rect x="{x}" y="40" width="148" height="56" rx="12" fill="{WHITE}" stroke="{MANGO}" stroke-width="3" stroke-dasharray="9 6"/>'+txt(x+74,76,"+ 1 an",21,MANGO_D,800)
g+=lignes(170,178,["Ta demande, au moins","2 mois avant la fin."],19,MANGO_D,800,25)
g+=fleche(222,150,244,104,MANGO,5,gap=6)
g+=lignes(300,262,["Tu peux le prolonger d’un an, jusqu’à 2 fois,","si les règles de construction de ta commune","n’ont pas changé."],19,INK,600,26)
out["11-prolonger"]=svg(600,330,g,TEAL_L)

# 11b LE JOUR OÙ LE MAÇON ARRIVE
g=decor(600,370,320,soleil_x=60,nuages=((200,50),(420,70)))+palmier_vert(590,320,0.8)+maison_fers(512,320,0.5,mur="#9ED9CF")
g+=perso(372,320,1.0,TEAL,skin="blanc",chev="blond",humeur="surpris")+casque(372,320,1.0)
g+=G(416,252,0.55,f'<rect x="-40" y="-36" width="80" height="36" rx="5" fill="{MANGO_D}" stroke="{INK}" stroke-width="3"/><path d="M-18 -36 v-10 h36 v10" fill="none" stroke="{INK}" stroke-width="4"/>')
g+=TU(112,320,1.0,"triste",bras="tend")+document(214,300,0.72,lignes=4)+f'<g transform="translate(216 236) rotate(-14)"><rect x="-50" y="-17" width="100" height="34" rx="5" fill="{WHITE}" stroke="{MANGO}" stroke-width="3.5"/>'+txt(0,8,"PÉRIMÉ",20,MANGO_D,800,ls=1)+"</g>"
out["11b-macon"]=svg(600,370,g)

# 12 CE QUI PEUT SE LOUER EN PREMIER
out["12-parties"]=iconlist([
  (lambda cx,cy: maison_fers(cx,cy+40,0.25,hl="rdc"),"Un rez-de-chaussée","dont les murs et la dalle sont faits."),
  (lambda cx,cy: maison_fers(cx,cy+40,0.25,hl="studio"),"Un studio","avec sa propre entrée."),
  (lambda cx,cy: maison_fers(cx,cy+40,0.25,hl="etage"),"Un étage entier,","pendant que l’autre étage attend."),
],TEAL_L,head="CE QUI PEUT SE LOUER EN PREMIER",rh=106)

# 13 LES DEVIS SERVENT AUSSI À LA BANQUE
g=decor(600,370,320,mer=False,soleil_x=548)+palmier_vert(310,320,0.75)+buisson_fleuri(570,324,0.7)+banque(450,320,1.0)
g+=TU(170,320,1.05,"joie",bras="tend")+document(258,276,0.4,titre="DEVIS",lignes=3)+document(282,290,0.4,titre="DEVIS",lignes=3)
out["13-banque"]=svg(600,370,g)

# 14 RODRIGUE, DEUX FAÇONS DE CONSTRUIRE
g=""
for y,fill,col,t,amt,ls_,bad in [(20,GREY_L,INK,"S’il continue comme avant","0 €",["de loyers sur les","3 prochaines années."],True),
                                 (262,TEAL,WHITE,"S’il met le rez-de-chaussée au travail","18 000 €",["de loyers sur 3 ans, soit 30 mois","à 600 €, après 6 mois de travaux."],False)]:
    g+=f'<rect x="24" y="{y}" width="552" height="230" rx="18" fill="{fill}"/>'
    g+=f'<ellipse cx="150" cy="{y+206}" rx="122" ry="12" fill="{GRASS}"/>'
    g+=maison_fers(208,y+206,0.5,rdc_fini=not bad,mur="#F7D47A")+RODRIGUE(82,y+206,0.82,"triste" if bad else "joie")
    g+=lignes(420,y+56,[t] if len(t)<26 else ["S’il met le rez-de-chaussée","au travail"],19,col,800,25)
    g+=txt(420,y+134,amt,40,(MANGO_D if bad else PEACH),800)+lignes(420,y+170,ls_,17,col,600,23)
out["14-rodrigue"]=svg(600,512,g,MANGO_L)

# ---- ajouts du 07/12 (Steny : pas assez d'images) ----
def sac_ciment(x,y,s=1):
    return G(x,y,s,f'<path d="M-40 0 l6 -78 q34 -10 68 0 l6 78 z" fill="#D8D2C4" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M-30 -78 q30 -12 60 0" fill="none" stroke="{INK}" stroke-width="3"/><rect x="-24" y="-52" width="48" height="22" rx="4" fill="{MANGO}"/>')
def fenetre(x,y,s=1):
    return G(x,y,s,f'<rect x="-40" y="-96" width="80" height="96" rx="4" fill="{TEAL}" stroke="{INK}" stroke-width="3"/><rect x="-30" y="-86" width="27" height="76" fill="#CFE8F2"/><rect x="3" y="-86" width="27" height="76" fill="#CFE8F2"/>')
# 02a PETIT À PETIT : un sac, une dalle, des fenêtres
g=decor(600,270,236,soleil_x=None,nuages=((90,40),(520,34)))
g+=sac_ciment(100,236,1.0)+piece(150,216,14)
g+=maison_fers(300,236,0.48,rdc_fini=False)
g+=maison_fers(500,236,0.48,rdc_fini=False)+fenetre(460,214,0.42)+fenetre(540,214,0.42)
g+=fleche(160,150,214,150,MANGO,5,gap=6)+fleche(372,150,426,150,MANGO,5,gap=6)
out["02a-petit"]=svg(600,270,g)

# 12b DEUX FAÇONS DE FINANCER : même personne, deux rythmes
g=""
for x,fill,col,t,res,bad in [(24,GREY_L,INK,["Au rythme","de ton épargne"],"dans des années",True),
                             (306,TEAL,WHITE,["D’un coup,","avec un prêt travaux"],"dans quelques mois",False)]:
    cx=x+135
    g+=f'<rect x="{x}" y="20" width="270" height="330" rx="18" fill="{fill}"/>'
    if bad:
        g+=calendrier(cx+52,190,0.62)+TU(cx-46,206,0.92,"triste")
    else:
        g+=banque(cx+56,206,0.48)+cle(cx+10,104,0.4)+TU(cx-50,206,0.92,"joie")
    g+=f'<rect x="{x}" y="206" width="270" height="4" fill="{PEACH if bad else TEAL_M}"/>'
    g+=lignes(cx,252,t,19,col,800,25)
    g+=lignes(cx,312,["Premier loyer",res],18,(MANGO_D if bad else PEACH),800,24)
out["12b-chemins"]=svg(600,370,g,MANGO_L)

# 13c LE CALCUL DE RODRIGUE
out["13c-calcul"]=calc_image([("LE CHANTIER DE RODRIGUE",[("","Les travaux qui restent","45 000 €"),("÷","ce qu’il met de côté par an","8 000 €"),("=","le temps qu’il lui faut","5 ou 6 ans")],WHITE,INK,None)],TEAL_L)

# 13d PENDANT CE TEMPS, RODRIGUE PAIE SON LOYER
g=decor(600,370,320,soleil_x=300,nuages=((140,60),(470,40)))+bananier(40,320,0.7)
g+=maison_fers(130,320,0.5,rdc_fini=False)+RODRIGUE(270,320,1.0,"triste")+immeuble(492,320,0.9)
g+=fleche(310,214,418,214,MANGO,6,gap=8)+piece(344,180,15)+piece(384,180,15)
out["13d-loyer"]=svg(600,370,g)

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
