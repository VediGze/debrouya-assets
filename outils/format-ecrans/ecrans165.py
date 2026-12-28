"""#165 (mar. 19/01/2027) « Interdiction de parler d’argent à table » : format écrans (28/12).
Textes : Doc « 165 - format écrans - textes Gemini », corrigés par Claude (28/12). Images Gemini : Drive « 165 / 3 - Images Gemini ».
Témoignage et [NB] : en attente (écran témoignage = gabarit à trous, montage à reprendre dans ecrans160.py).
Usage : python3 ecrans165.py [noms d'écrans…]"""
import asyncio, shutil, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *

ed = Ed(165); b64 = ed.b64
C = lambda t, c=ORD: f"<span style='color:{c}'>{nb(t)}</span>"
_wrap = wrap
def wrap(bg, inner, pad="60px 46px 64px"):  # lignes équilibrées, mots composés jamais coupés
    for m in ("géomètres-experts", "géomètre-expert", "procès-verbal", "demande-lui", "Demande-lui"): inner = inner.replace(m, f"<span style='white-space:nowrap'>{m}</span>")
    return _wrap(bg, inner, pad, extra="text-wrap:balance;")
def bubble(x, y, w, t, fs=40, tail=None, tail_r=None, vpad=24, hpad=30):
    tl = tail_down(tail) if tail is not None else (tail_down_r(tail_r) if tail_r is not None else "")
    return f'<div class="cap" style="position:absolute;left:{P(x)}px;top:{P(y)}px;width:{P(w)}px;padding:{vpad}px {hpad}px;font-size:{fs}px;line-height:1.15;text-align:center">{nb(t)}{tl}</div>'
def over_bot(t, fs=42): return f'<div class="cap" style="position:relative;z-index:2;margin:-46px 34px 0 24px;font-size:{fs}px;line-height:1.2;text-wrap:pretty">{t}</div>'
def lead(t, fs=46, mb=34, c=INK): return f'<div class="h" style="font-size:{fs}px;line-height:1.2;margin-bottom:{mb}px;color:{c};text-wrap:pretty">{t}</div>'
def after(t, fs=48, mt=46, c=INK): return f'<div class="h" style="margin-top:{mt}px;text-align:center;font-size:{fs}px;line-height:1.2;color:{c}">{t}</div>'
def sky(x, y, w, t, fs=46, extra=""): return at(x, y, f'<div class="h" style="font-size:{fs}px;line-height:1.18;{extra}">{t}</div>', w=w)
def pic(src, inner=""): return f'<div class="fr"><img class="bg" src="{b64(src)}">{inner}</div>'
arr_s = lambda items, fs=36: "".join(f'<div style="display:flex;gap:14px;font-weight:700;font-size:{fs}px;line-height:1.18;margin:0 0 18px;text-align:left;text-wrap:pretty"><b style="color:{ORD};flex:none">→</b><span>{nb(t)}</span></div>' for t in items)
FICTIF = f'<div style="margin-top:26px;font-size:32px;font-weight:600;color:{GRIS};text-align:center">(Exemple fictif aux chiffres ronds.)</div>'

# ---------- 01 · accroche ----------
S01 = wrap(TEAL, f"""
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:24px">LE JOURNAL DÉBROUYA · #165</div>
 <div class="h" style="color:#fff;font-size:50px;text-align:center;margin-bottom:34px;line-height:1.18">{nb("Dimanche midi, chez ta mère.")}<br>{nb("Tu veux acheter un T2 pour")}<br>{nb("le mettre en location, et ta banque")}<br>{nb("vient de t’envoyer son offre de crédit.")}<br><span style="color:{PEACH}">{nb("Alors tu demandes conseil à ton oncle.")}</span></div>
 {pic('src/01-table.png', bubble(28, 180, 405, "« Et toi, tonton,<br>ton crédit,<br>tu l’avais négocié<br>comment ? »", fs=36, tail=P(150), hpad=14) + bubble(462, 300, 540, "« On ne parle pas d’argent à table. »", fs=42, tail=6))}
 <div class="h" style="margin-top:46px;text-align:center;font-size:76px;color:{PEACH}">Qu’est-ce que ta famille<br>{nb("ne te dit pas ?")}</div>""", pad="44px 46px 60px")

# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-165.png", "Salut la famille ! 👋", will_pose="salut", will_side="right")
ed.vignette("src/02-silence.png", (560, 340, 960, 740), "v1"); ed.vignette("src/06-trois.png", (380, 270, 830, 720), "v2")
ed.vignette("src/09-confidence.png", (310, 250, 890, 830), "v3"); ed.vignette("src/12-chute.png", (500, 330, 800, 630), "v4")
SB = programme(ed, ["Ce que ta famille ne te dit pas", "Ce que ce silence vous coûte",
                    "Ta méthode en 4 étapes pour parler d’argent en famille", "Ce que tu dois faire cette semaine"])

# ---------- 06 · partie 1 ----------
S06 = wrap(CREAM, f"""{kicker("PARTIE 1")}{title("Ce que ta famille ne te dit pas", fs=66, mb=34)}
 {pic('src/02-silence.png', bubble(35, 34, 1118, "À table, si tu dis que tu gagnes bien ta vie,<br>on croit que tu te vantes.<br>Et si tu dis que c’est dur, on croit que tu te plains.", fs=39, hpad=16))}
 {after(nb("Alors chacun finit par se taire."), fs=58, c=ORD)}""", pad="46px 46px 60px")

# ---------- 07 · 63 personnes sur 100 ----------
def perso(c): return f'<svg viewBox="0 0 40 52" width="74" height="96" style="display:block"><circle cx="20" cy="13" r="10" fill="{c}" stroke="{INK}" stroke-width="3"/><path d="M4 50 V42 Q4 27 20 27 Q36 27 36 42 V50 Z" fill="{c}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></svg>'
FOULE = "".join(perso(OR if i < 63 else "#fff") for i in range(100))
S07 = wrap(MINT, f"""
 {lead(nb("Et ta famille est loin d’être la seule. ") + C("Enfant, à Pointe-à-Pitre ou à Fort-de-France, tu savais combien gagnaient tes parents ?"), fs=50)}
 <div class="fr" style="background:{SKY};padding:34px 40px"><div style="display:grid;grid-template-columns:repeat(20,1fr);justify-items:center;row-gap:20px">{FOULE.replace('width="74" height="96"', 'width="46" height="60"')}</div>
  <div style="display:flex;justify-content:center;gap:60px;margin-top:34px;font-weight:800;font-size:36px"><span style="display:flex;align-items:center;gap:14px"><i style="width:34px;height:34px;border-radius:50%;background:{OR};border:4px solid {INK}"></i>Ne savaient pas</span><span style="display:flex;align-items:center;gap:14px"><i style="width:34px;height:34px;border-radius:50%;background:#fff;border:4px solid {INK}"></i>Les autres</span></div></div>
 {after(nb("Si c’est non, tu es comme 63 % des gens interrogés."), fs=54)}
 <div style="margin-top:22px;font-size:32px;font-weight:600;color:{GRIS};text-align:center">(Enquête nationale Flashs pour Ymanci, 2025.)</div>""", pad="56px 46px 50px")

# ---------- 08 · la terrasse ----------
S08 = wrap(CREAM, f"""
 {lead(nb("Mais après le repas, ton oncle te rejoint sur la terrasse. ") + C("Et là, loin des autres, il se confie."), fs=52)}
 {pic('src/03-terrasse.png', bubble(345, 12, 825, "« Moi, j’ai signé la première offre de ma banque, sans comparer. Je l’ai regretté. »", fs=39, tail=10, vpad=12))}""", pad="56px 46px 60px")

# ---------- 09 · la cousine ----------
S09 = wrap(TEALD, f"""
 {lead(nb("Il n’en avait jamais parlé à personne, parce qu’il avait honte."), fs=52, c="#fff")}
 {pic('src/04-cousine.png', bubble(28, 16, 1132, nb("L’an dernier, ta cousine Mélissa est donc tombée") + "<br>" + nb("dans le même piège. ") + C("Et toi, tu allais les imiter."), fs=39, vpad=14, hpad=16))}
 {after(nb("Ce que ta famille te cache, c’est rarement une fortune."), fs=50, c="#fff")}
 {after(nb("C’est souvent une erreur."), fs=68, mt=16, c=PEACH)}""", pad="56px 46px 64px")

# ---------- 10 · partie 2 ----------
S10 = wrap(CREAM, f"""{kicker("PARTIE 2")}{title("Ce que ce silence vous coûte", fs=68, mb=34)}
 {lead(nb("Reprenons ton T2. Pour l’acheter, tu dois emprunter 120 000 € sur 20 ans."), fs=48)}
 {pic('src/05-t2.png', at(640, 34, ticket("Chaque mois, assurance comprise", [("L’offre de ta banque", "730 €"), ("Une autre banque", "700 €")], ("L’écart", "30 €"), good=False, fs=34), w=525))}
 {after(nb("30 € par mois, ça paraît petit. ") + C("Mais sur 20 ans, ça fait 7 200 €."), fs=52)}
 <div style="margin-top:26px;font-size:32px;font-weight:600;color:{GRIS};text-align:center">(Exemple fictif aux chiffres ronds.)</div>""")

# ---------- 11 · la même erreur, trois fois ----------
S11 = wrap(MINT, f"""
 {pic('src/06-trois.png', sky(40, 36, 1120, nb("Et pour faire simple, disons que ton oncle et ta cousine ont emprunté la même somme que toi, avec le même écart."), fs=44, extra="text-align:center"))}
 <div style="margin:-60px 40px 0 30px;position:relative;z-index:2">{ticket("La même erreur, trois fois", [("Ton oncle Raymond", "7 200 €"), ("Ta cousine Mélissa", "7 200 €"), ("Toi, si personne ne te prévient", "7 200 €")], ("Perdus pour la famille", "21 600 €"), good=False, fs=42)}</div>""", pad="46px 46px 64px")

# ---------- 12 · une phrase ----------
S12 = wrap(CREAM, f"""
 {lead(nb("Pourtant, il suffisait d’une phrase de ton oncle."), fs=54)}
 {pic('src/07-phrase.png', bubble(400, 26, 700, "« J’ai signé sans comparer. Ne fais pas comme moi. »", fs=44, tail=14))}
 {after(nb("Dite à temps à ta cousine, puis à toi, elle vous évitait de perdre"), fs=48)}
 <div style="text-align:center;margin-top:26px"><span class="stk" style="font-size:72px;padding:14px 50px;transform:rotate(-2deg)">{nb("14 400 €")}</span></div>
 {after(nb("Et des phrases comme celle-là, tu peux en obtenir sans gêner personne."), fs=42, mt=50, c=TEALD)}""", pad="56px 46px 60px")

# ---------- 13 · étape 1 ----------
S13 = wrap(MINT, f"""{kicker("PARTIE 3", TEALD)}{title("Ta méthode en 4 étapes pour parler d’argent en famille", fs=58, mb=34)}
 {step(1, "Choisis un moment à deux", fs=56)}
 {lead(nb("Car devant toute la famille, personne n’a envie d’avouer une erreur."), fs=46)}
 {pic('src/08-moment.png')}
 {over_bot(nb("Ta mère a donc un peu raison, laisse la table tranquille. ") + C("Profite plutôt de la vaisselle, ou d’un trajet en voiture."))}""")

# ---------- 14 · étape 2 ----------
S14 = wrap(CREAM, f"""{step(2, "Raconte d’abord ton histoire", fs=56)}
 {lead(nb("Car quand tu te confies en premier, l’autre a moins peur d’être jugé."), fs=46)}
 {pic('src/09-confidence.png', bubble(250, 22, 900, "« Moi, j’ai failli signer la première offre de ma banque. Et toi, ça s’est passé comment ? »", fs=40, tail=P(470)))}""", pad="56px 46px 60px")

# ---------- 15 · étape 3 ----------
S15 = wrap(MINT, f"""{step(3, "Demande une leçon, pas un montant", fs=56)}
 {lead(nb("Combien ton oncle gagne, ça ne regarde que lui. ") + C("Mais ce qu’il a appris peut te servir."), fs=46)}
 {pic('src/10-lecon.png', at(762, 24, f'<div class="cap" style="padding:20px 14px 6px 20px;margin-right:0"><div class="h" style="font-size:35px;line-height:1.15;margin-bottom:22px">Trois questions à lui poser&nbsp;:</div>' + arr_s(["Si c’était<br>à refaire, tu<br>changerais quoi ?", "Qu’est-ce que<br>personne ne<br>t’avait expliqué ?", "Qu’est-ce que<br>tu aurais dû<br>demander à<br>la banque ?"], fs=33) + "</div>", w=418))}""", pad="56px 46px 60px")

# ---------- 16 · étape 4 ----------
S16 = wrap(CREAM, f"""{step(4, "Vérifie le conseil, puis transmets-le", fs=56)}
 {pic('src/11-transmettre.png', bubble(35, 26, 1118, nb("Car les taux et les règles changent. Même donné avec le cœur, un conseil peut être dépassé. ") + C("Contrôle-le sur un site officiel ou auprès d’un professionnel."), fs=39, vpad=18, hpad=16))}
 {over_bot(nb("Et s’il est toujours bon, passe-le à ton tour à un petit frère, à une nièce ou à tes enfants."))}""", pad="56px 46px 60px")

# ---------- 17 · conclusion ----------
S17 = wrap(TEALD, f"""{kicker("PARTIE 4", PEACH)}{title("Ce que tu dois faire cette semaine", c="#fff", fs=62, mb=34)}
 {pic('src/12-chute.png', bubble(35, 28, 1118, "Appelle quelqu’un de ta famille qui a déjà acheté<br>un bien. Raconte-lui ton projet, puis demande-lui<br>ce qu’il ferait autrement aujourd’hui.", fs=40, vpad=20, hpad=16))}
 {after("Une erreur qu’on cache,<br>toute la famille la paie.", fs=54, c="#fff", mt=50)}
 {after("Une erreur qu’on raconte,<br>toute la famille y gagne.", fs=62, mt=24, c=PEACH)}""", pad="46px 46px 64px")

# ---------- 18 · MENTORAT ----------
S18 = mentorat(ed, "src/14-mentorat-165.png", "pouce", "Ciao !", ext_top=820, sky=Image.open(f"{ed.D}/src/14-mentorat-165.png").convert("RGB").getpixel((600, 4)))

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB),
           ("06-silence", S06), ("07-france", S07), ("08-terrasse", S08), ("09-cousine", S09), ("10-t2", S10), ("11-trois-fois", S11), ("12-phrase", S12),
           ("13-etape1", S13), ("14-etape2", S14), ("15-etape3", S15), ("16-etape4", S16), ("17-chute", S17), ("18-mentorat", S18)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
    shutil.copy("/home/claude/debrouya-assets/commun/00c-temoignage-gabarit.jpg", f"{ed.O}/00c-temoignage.jpg")
