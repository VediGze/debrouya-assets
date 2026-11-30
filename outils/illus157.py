exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_head.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_common.py")).read())
out={}
P=json.loads(sys.argv[3]); ONLY=P.get("only")
out["00-will-salut"]=will_panel(P["accueil"],["Salut","la famille ! 🎄"],h=330)
out["06-will"]=will_panel(P["relance"],["« Alors,","ta maison,","c’est pour","quand ? »"])
out["09-will-methode"]=will_panel(P["methode"],["D’abord,","le bien que","le loyer paie","entièrement."])
out["17-will-fin"]=will_panel(P["signature"],["C’était Will.","Ciao, et","bon Nwèl ! 🎄"],h=330)

def key(cx,cy,s=1,col=PEACH):
    g=(f'<circle cx="{cx-34}" cy="{cy}" r="26" fill="none" stroke="{col}" stroke-width="12"/>'
       f'<rect x="{cx-10}" y="{cy-7}" width="78" height="14" rx="5" fill="{col}"/>'
       f'<rect x="{cx+40}" y="{cy+5}" width="10" height="20" rx="3" fill="{col}"/><rect x="{cx+56}" y="{cy+5}" width="10" height="14" rx="3" fill="{col}"/>')
    return f'<g transform="translate({cx} {cy}) scale({s}) translate({-cx} {-cy})">{g}</g>'

# 01 COUVERTURE
ban=base64.b64encode(open(sys.argv[2],"rb").read()).decode()
out["01-hero"]=hero(ban,157,"Le bien à acheter","avant ta maison.",house(250,462,1.0,WHITE,door=TEAL)+key(372,456,1.0))

# 02 QUI PAIE LA MENSUALITÉ
def ic2(cx,cy,k,h):
    if k==0: return house(cx,cy+6,0.42,MANGO,door=WHITE)
    return house(cx,cy+6,0.42,WHITE if h else TEAL,door=TEAL if h else WHITE)
rows=[("Pour ta maison",["C’est ton salaire","qui rembourse le crédit."]),
      ("Le logement que tu mets en location",["C’est le loyer de ton locataire","qui le rembourse."])]
out["02-qui-paie"]=rowcards(rows,MANGO_L,icon_fn=ic2,accent=1,head="QUI PAIE LE CRÉDIT, CHAQUE MOIS ?")

# 14 L'EXEMPLE
exec(open(os.path.join(HERE,"_calc.py"),encoding="utf-8").read())
out["07-calcul-max"]=calc_image([("TON MAXIMUM CHEZ LA BANQUE",[("","Tes revenus nets du mois","…… €"),("×","la règle des 35 %","35 %"),("=","ta mensualité maximale","…… €")],WHITE,INK,None)],TEAL_L)
out["08-calcul-ordres"]=calc_image([
  ("SI TA MAISON PASSE EN PREMIER",[("","Ta mensualité maximale","…… €"),("−","la mensualité de ta maison","…… €"),("=","ce qui reste pour la suite","…… €")],WHITE,INK,None),
  ("SI LA LOCATION PASSE EN PREMIER",[("","Tes revenus nets du mois","…… €"),("+","70 % du loyer prévu","…… €"),("×","la règle des 35 %","35 %"),("−","la mensualité du logement","…… €"),("=","ce qui reste pour la suite","…… €")],WHITE,INK,None)],TEAL_L)
out["13-t3"]=calc_image([("LE T3 DE JOHAN, CHAQUE MOIS",[("","Le loyer qu’il touche","800 €"),("−","son crédit","600 €"),("−","charges, taxe foncière, assurance","150 €"),("=","ce qui lui reste","+ 50 €")],WHITE,INK,"De quoi tenir les mois sans locataire.")],MANGO_L)
out["14-exemple"]=calc_image([
  ("S’IL ACHÈTE D’ABORD SA MAISON",[("","Ses revenus nets du mois","2 800 €"),("×","35 %, son maximum","980 €"),("−","la mensualité de sa maison","950 €"),("=","reste pour un nouveau crédit","30 €")],GREY_L,INK,None),
  ("S’IL MET D’ABORD UN T3 EN LOCATION",[("","Ses revenus nets du mois","2 800 €"),("+","70 % du loyer de 800 €","560 €"),("×","35 % de 3 360 €, son maximum","1 176 €"),("−","la mensualité du T3","600 €"),("=","reste pour un nouveau crédit","576 €")],TEAL,WHITE,None)],MANGO_L)

exec(open(os.path.join(HERE,"_scenes157.py"),encoding="utf-8").read())

if ONLY: out={k:v for k,v in out.items() if k in ONLY}
exec(open(os.path.join(HERE,"_tail.py")).read())
