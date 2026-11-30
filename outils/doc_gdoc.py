# -*- coding: utf-8 -*-
"""Google Doc d'une édition (HTML importé dans Drive) à partir de articleNNN.md.
Usage : python3 doc_gdoc.py NNN "Objet" sortie.html [encart.json]"""
import sys, re, json
num, objet, out = sys.argv[1], sys.argv[2], sys.argv[3]
X = json.load(open(sys.argv[4], encoding="utf-8")) if len(sys.argv) > 4 else {}
SP = "<p>&nbsp;</p>"
H = []
def md(t):
    t = t.replace("&nbsp;", " ")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<i>\1</i>", t)
    t = re.sub(r"(«[^»]+»)", lambda m: m.group(1) if "<i>" in m.group(1) else f"<i>{m.group(1)}</i>", t)
    return t
def para(t): H.append(f"<p>{t}</p>"); H.append(SP)
def hr():
    if H and H[-1] == SP: H.pop()
    H.append("<hr>"); H.append(SP)
def h3(t): H.append(f"<h3>{t}</h3>")
def h4(t): H.append(f"<h4>{t}</h4>")

H.append(f"<h1>LE JOURNAL DÉBROUYA Newsletter #{num}</h1>")
H.append(f"<h2>OBJET : {objet}</h2>")
if X.get("encart"):
    hr(); h3(X["encart"]["titre"])
    for t in X["encart"]["paras"]: para(md(t))
hr(); h3("🔥 Salut la famille !")
para("Bienvenue aux <b>[NB ABONNÉS]</b> nouveaux abonnés qui nous ont rejoints depuis la dernière édition.")
H.append("<p>On est très heureux de te compter parmi les membres de la communauté des Debrouya. Si le contenu te plaît, tu peux inviter tes amis à s’abonner ici. Partager le journal Debrouya, c’est la plus belle façon de nous soutenir. Tu veux accéder à nos derniers contenus avant tout le monde ? Rejoins-nous sur Instagram et Youtube.</p>")

ART = [l.rstrip() for l in open(f"article{num}.md", encoding="utf-8").read().split("\n") if l.strip()]
IMG = X.get("images", {})
for l in ART:
    if l.startswith("[PROGRAMME]"):
        hr(); h3("Au programme aujourd'hui")
        for t in l[len("[PROGRAMME]"):].split("|"): para("→ " + md(t.strip()))
        hr(); h3("Le témoignage de la semaine")
        para("Merci à <b>[Prénom]</b> pour son témoignage, c'est un plaisir de t'avoir avec nous et de te partager nos meilleures ressources chaque semaine :")
        para("<b>[TÉMOIGNAGE À AJOUTER - Prénom + texte]</b>")
        H.append("<p><i>(Tu veux toi aussi apparaître dans Le Journal Debrouya ? Envoie-nous ton témoignage en réponse à ce mail. Chaque semaine, on en sélectionne un que l’on partage avec la communauté ❤)</i></p>")
    elif l.startswith("## "): hr(); h3(md(l[3:]))
    elif l.startswith("### "): h4(md(l[4:]))
    elif l.startswith("§"): para(md(l[1:].strip()))
    elif l.startswith("→"): para("→ " + md(l[1:].strip()))
    elif l.startswith("!!"): para("<b>" + md(l[2:].strip()) + "</b>")
    elif l.startswith("[IMAGE"):
        name = re.match(r"\[IMAGE ([^\]\s]+)", l).group(1)
        for t in IMG.get(name, []): para(md(t))
hr(); h3("Tu veux être accompagné ?")
for t in ["Je te propose un programme de mentorat personnalisé, en trois temps.", "→ On regarde ta situation.", "→ On définit ta stratégie.", "→ On met en place un plan d'action sur mesure.",
          "<b>Et surtout, on avance ensemble.</b>", "Intéressé ? Réponds simplement à ce mail avec le mot <b>MENTORAT</b>, et je te recontacterai pour en discuter.",
          "<i>Aucun engagement. Juste une conversation.</i>", "C'était Will 🔥", "Ciao, et bon Nwèl ! 🎄"]:
    para(t)
if X.get("ps"): para(md(X["ps"]))
hr()
H.append("<p>Qu'as-tu pensé de cette édition ? Si tu apprécies le Journal Debrouya, pense à le partager autour de toi. Dis-nous ce que tu en penses en répondant à ce mail. (On lit tous les mails ❤)</p>")
html = '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"></head><body>' + "\n".join(H) + "</body></html>"
html = html.replace("'", "’")
open(out, "w", encoding="utf-8").write(html)
print(len(re.sub(r"<[^>]+>|&nbsp;", " ", html).split()), "mots")
