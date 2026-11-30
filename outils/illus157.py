exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_head.py")).read())
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"_common.py")).read())
out={}
P=json.loads(sys.argv[3]); ONLY=P.get("only")
out["00-will-salut"]=will_panel(P["accueil"],["Salut","la famille ! 🎄"],h=330)
out["06-will"]=will_panel(P["relance"],["« Alors,","ta maison,","c’est pour","quand ? »"])
out["09-will-methode"]=will_panel(P["methode"],["D’abord,","le bien que","le loyer aide","à payer."])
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
rows=[("Ta maison",["Chaque mois, c’est ton salaire","qui rembourse le crédit."]),
      ("Le logement que tu mets en location",["Le loyer de ton locataire","en rembourse une bonne partie."])]
out["02-qui-paie"]=rowcards(rows,MANGO_L,icon_fn=ic2,accent=1,head="QUI PAIE LE CRÉDIT, CHAQUE MOIS ?")

# 14 L'EXEMPLE
rows=[("S’il achète d’abord sa maison","30 € par mois",["restent pour un nouveau crédit, soit les 980 €","acceptés moins les 950 € de sa maison."],GREY_L,INK),
      ("S’il met d’abord un T2 en location","539 € par mois",["restent pour un nouveau crédit, soit les 1 139 €","acceptés moins les 600 € du T2."],TEAL,WHITE)]
out["14-exemple"]=bigcards(rows,MANGO_L)

if ONLY: out={k:v for k,v in out.items() if k in ONLY}
exec(open(os.path.join(HERE,"_tail.py")).read())
