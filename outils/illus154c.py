exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_head.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_common.py")).read())
exec(open(os.path.join(HERE,"_dessins.py"),encoding="utf-8").read())
exec(open(os.path.join(HERE,"_calc.py"),encoding="utf-8").read())
"""Illustrations du Journal Débrouya #154 (format du #157-#158 : dessins, calculs en images, personnages variés)."""
out={}
P=json.loads(sys.argv[3]); ONLY=P.get("only")
out["00-will-salut"]=will_panel(P["accueil"],["Salut","la famille ! 🔥"],h=330)
out["06-will"]=will_panel(P["relance"],["On achète","loué pour le","garder loué."])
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

# 01 COUVERTURE
ban=base64.b64encode(open(sys.argv[2],"rb").read()).decode()
ico=immeuble(300,520,0.5)+perso(372,520,0.5,MANGO,skin="metis")
out["01-hero"]=hero(ban,154,P.get("t1","Acheter un appart"),P.get("t2","avec un locataire dedans"),ico)

# 01b-01c MISSION DE COACH (dessin propre au #154, 01c repris du #153)
g=f'<rect x="0" y="232" width="600" height="28" fill="{PEACH}"/>'
g+=f'<rect x="150" y="150" width="300" height="16" rx="6" fill="{TEAL}"/><rect x="170" y="166" width="12" height="66" fill="{TEAL_D}"/><rect x="418" y="166" width="12" height="66" fill="{TEAL_D}"/>'
g+=document(300,148,0.62,titre="BAIL",lignes=4)
g+=perso(118,232,1.05,TEAL,skin="noir",bras="tend")+perso(484,232,1.0,MANGO,skin="blanc",chev="chatain",cheveux="long",femme=True)
out["01b-coach"]=svg(600,260,g,MANGO_L)

# 02a L'ANNONCE « VENDU LOUÉ »
g=f'<rect x="0" y="300" width="600" height="30" fill="{PEACH}"/>'+telephone(380,280,1.0)
g+=perso(220,300,1.15,TEAL,skin="metis",humeur="surpris")+txt(226,128,"?",40,MANGO_D,800)
out["02a-annonce"]=svg(600,330,g,MANGO_L)

# 02 LES PREMIERS MOIS D'UN BIEN LIBRE
tiles=[(lambda cx,cy: rouleau(cx,cy+10,1.3),["Tu fais les","petits travaux"]),
       (lambda cx,cy: telephone(cx,cy+6,0.42,True),["Tu publies","l’annonce"]),
       (lambda cx,cy: perso(cx-26,cy+10,0.55,MANGO,skin="blanc",chev="chatain")+perso(cx+26,cy+10,0.55,TEAL_M,skin="noir",cheveux="afro",femme=True),["Tu fais","les visites"]),
       (lambda cx,cy: document(cx,cy+10,0.55,titre="",lignes=3)+badge_ok(cx+30,cy-60),["Tu choisis","ton locataire"])]
g=""
for k,(f,lab) in enumerate(tiles):
    x=24+(k%2)*282; y=24+(k//2)*226
    g+=f'<rect x="{x}" y="{y}" width="270" height="214" rx="16" fill="{WHITE}"/>'+f'<circle cx="{x+30}" cy="{y+30}" r="16" fill="{MANGO}"/>'+txt(x+30,y+37,str(k+1),18,WHITE,800)+f(x+135,y+110)+lignes(x+135,y+164,lab,21,INK,800,27)
out["02-vide"]=svg(600,480,g,MANGO_L)

# 03 LES ATOUTS DU BIEN LOUÉ
out["03-atouts"]=iconlist([
  (lambda cx,cy: piece(cx-10,cy+6,18)+piece(cx+12,cy-8,16),"Un loyer encaissé","dès le premier mois."),
  (lambda cx,cy: document(cx,cy+28,0.42,titre="",lignes=4)+badge_ok(cx+18,cy-18),"Un locataire dont tu connais","les paiements depuis des mois."),
  (lambda cx,cy: etiquette(cx+4,cy+26,0.9,"−"),"Un prix souvent","plus bas."),
],TEAL_L)

# 04 LA DÉCOTE
g=txt(300,46,"DE COMBIEN LE PRIX BAISSE, EN GÉNÉRAL",17,TEAL,800,ls=1)
rows=[(lambda cx,cy: immeuble(cx,cy+34,0.3),"La plupart des logements loués vides",0.72,"10 à 15 %"),
      (lambda cx,cy: G(cx,cy+30,0.7,f'<rect x="-30" y="-60" width="60" height="60" fill="{WALL}" stroke="{INK}" stroke-width="3"/><rect x="-10" y="-34" width="20" height="34" fill="{TEAL}"/>'),"Un studio ou une petite surface",0.45,"5 à 10 %")]
y=76
for ic,lab,pct,val in rows:
    g+=f'<rect x="24" y="{y}" width="552" height="112" rx="14" fill="{WHITE}"/>'+ic(74,y+56)
    g+=txt(124,y+38,lab,19,INK,800,anchor="start")
    g+=f'<rect x="124" y="{y+56}" width="300" height="34" rx="10" fill="{GREY_L}"/><rect x="124" y="{y+56}" width="{300*pct:.0f}" height="34" rx="10" fill="{MANGO}"/>'+txt(436,y+81,val,21,INK,800,anchor="start")
    y+=124
g+=lignes(300,y+20,["Ce sont des repères nationaux,","pas des chiffres antillais."],18,INK,600,24)
out["04-decote"]=svg(600,y+66,g,TEAL_L)

# 05 CE QUI SE PASSE À LA SIGNATURE
out["05-loi"]=iconlist([
  (lambda cx,cy: document(cx,cy+30,0.44,titre="",lignes=3)+badge_ok(cx+22,cy-20),"Le bail continue avec toi, donc","même loyer, même durée, mêmes clauses."),
  (lambda cx,cy: perso(cx,cy+34,0.42,TEAL_M,skin="noir",cheveux="chignon",femme=True)+badge_ok(cx+22,cy-20),"Le garant du locataire reste","en principe engagé, sauf clause contraire."),
  (lambda cx,cy: parapluie(cx,cy+30,0.5)+badge_warn(cx+22,cy-20),"L’assurance impayés du vendeur ne te","suivra pas forcément. Donc demande le contrat."),
  (lambda cx,cy: sac(cx,cy+30,0.42,label="")+badge_warn(cx+22,cy-20),"Le dépôt de garantie, c’est toi","qui le rendras, même sans l’avoir reçu."),
],TEAL_L,rh=92)

# 07 LES DÉLAIS POUR REPRENDRE UN BIEN LOUÉ VIDE
g=""; y=24
for ic,t,ls_ in [(lambda cx,cy: panneau(cx,cy+48,1.0),"Tu veux le vendre libre ?",["Si le bail se termine moins de 3 ans","après ton achat, tu attends la fin","du bail suivant."]),
                 (lambda cx,cy: case_creole(cx,cy+44,0.34)+perso(cx+40,cy+48,0.34,MANGO,skin="metis",cheveux="long",femme=True),"Tu veux y habiter, ou y loger un proche ?",["Si le bail se termine moins de 2 ans","après ton achat, tu dois attendre","2 ans à compter de l’achat."])]:
    g+=f'<rect x="24" y="{y}" width="552" height="150" rx="14" fill="{WHITE}"/>'+ic(86,y+70)
    g+=txt(156,y+40,t,19,MANGO_D,800,anchor="start")+lignes(156,y+70,ls_,18,INK,600,25,anchor="start")
    y+=162
g+=f'<rect x="24" y="{y}" width="552" height="84" rx="14" fill="{TEAL}"/>'+calendrier(84,y+70,0.5)+lignes(146,y+36,["Et dans tous les cas, préviens ton locataire","au moins 6 mois avant la fin du bail."],18,WHITE,800,26,anchor="start")
out["07-delais"]=svg(600,y+108,g,MANGO_L)

# 10 LE DOSSIER LOCATIF
out["10-dossier"]=iconlist([
  (lambda cx,cy: document(cx,cy+28,0.42,titre="",lignes=3),"Le bail signé","et ses éventuels avenants."),
  (lambda cx,cy: document(cx,cy+28,0.42,titre="",lignes=3),"L’état des lieux d’entrée","signé à l’arrivée du locataire."),
  (lambda cx,cy: document(cx,cy+28,0.42,titre="",lignes=3),"Les paiements des 12 derniers mois,","avec les quittances ou les relevés."),
  (lambda cx,cy: sac(cx,cy+28,0.4,label=""),"Le montant du dépôt de garantie","versé par le locataire à son entrée."),
  (lambda cx,cy: document(cx,cy+28,0.42,titre="",lignes=3),"L’acte de caution du garant,","s’il y en a un."),
],MANGO_L)

# 11 LES TROIS CHOSES À REGARDER DANS LE BAIL
out["11-bail"]=iconlist([
  (lambda cx,cy: calendrier(cx,cy+28,0.42),"La date de fin du bail,","pour savoir où tu en es."),
  (lambda cx,cy: canape(cx,cy+20,0.8),"Le type de location, vide ou meublée,","car les règles ne sont pas les mêmes."),
  (lambda cx,cy: piece(cx-8,cy+4,17)+piece(cx+14,cy-10,15),"Le loyer,","comparé à ceux du quartier."),
],MANGO_L,head="REGARDE CES TROIS CHOSES SUR LE BAIL")

# 12 UNE RELATION QUI COMMENCE
g=f'<rect x="0" y="232" width="600" height="28" fill="{PEACH}"/>'+immeuble(130,232,0.62)
g+=perso(300,232,1.05,MANGO,skin="noir",cheveux="afro",femme=True,bras="tend")+perso(414,232,1.05,TEAL,skin="blanc",chev="blond")
g+=soleil(530,62,22)
out["12-relation"]=svg(600,260,g,TEAL_L)

# 13 L'EXEMPLE CHIFFRÉ
out["13-exemple"]=calc_image([
  ("LE T3 ACHETÉ LIBRE",[("","Le prix d’achat","120 000 €"),("+","2 mois sans loyer (2 × 700 €)","1 400 €"),("=","ton coût réel","121 400 €")],WHITE,INK,None),
  ("LE MÊME T3 ACHETÉ LOUÉ",[("","Le prix d’achat (10 % de décote)","108 000 €"),("+","mois sans loyer","0 €"),("=","ton coût réel","108 000 €")],TEAL,WHITE,None),
],TEAL_L)
out["13b-renta"]=calc_image([
  ("LA RENTABILITÉ BRUTE",[("","Le loyer du mois","700 €"),("×","12 mois","12"),("=","les loyers de l’année","8 400 €")],WHITE,INK,None),
  ("DIVISÉE PAR LE PRIX",[("","Loué : 8 400 € ÷ 108 000 €","7,8 %"),("−","Libre : 8 400 € ÷ 120 000 €","7 %"),("=","ce que tu gagnes en plus","≈ 0,8 point")],WHITE,INK,None),
],MANGO_L)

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
