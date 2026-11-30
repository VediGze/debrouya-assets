# -*- coding: utf-8 -*-
"""Texte exact du mail (dans l'ordre de lecture) en HTML pour un Google Doc que Steny corrige au mot près.
Usage : python3 texte_mail.py NNN mail.html docNNN.json sortie.html "Objet"
Le texte vient du HTML du mail lui-même (donc identique au PDF et au code LearnyBox) ;
le texte écrit dans chaque image vient de docNNN.json (clé "images"), à défaut du texte alternatif."""
import sys, json, re, html as H
from bs4 import BeautifulSoup

num, src, dj, out = sys.argv[1:5]
OBJET = sys.argv[5] if len(sys.argv) > 5 else ""
IMG = json.load(open(dj, encoding="utf-8")).get("images", {})
soup = BeautifulSoup(open(src, encoding="utf-8").read(), "html.parser")
BLOCK = {"p", "h1", "h2", "h3", "h4", "li", "td", "div"}
SKIP = {"instagram", "youtube"}

def clean(t): return " ".join(t.replace("\u200c", " ").replace("\xa0", " ").split()).replace(" ,", ",").replace(" .", ".").replace(" )", ")").replace("’ ", "’")
def md(t):
    t = H.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<i>\1</i>", t)
    return t

items = []
for t in soup.body.find_all(True):
    if t.name == "img":
        name = re.sub(r"^.*/|\.(png|jpg)$", "", t.get("src", ""))
        if name in SKIP: continue
        items.append(("img", name, t.get("alt", "")))
        continue
    if t.name in BLOCK and not t.find(list(BLOCK | {"img"})):
        x = clean(t.get_text(" "))
        if not x: continue
        style = (t.get("style") or "").replace(" ", "")
        if "display:none" in style:
            items.append(("pre", x, "")); continue
        tag = "h" if t.name in ("h1", "h2", "h3") else "p"
        items.append((tag, x, ""))

# fusionne les puces et numéros posés dans une cellule à part (« → », « 1. ») avec le texte qui suit
merged = []
for it in items:
    if merged and merged[-1][0] == "p" and re.fullmatch(r"(→|\d+\.?)", merged[-1][1]) and it[0] == "p":
        merged[-1] = ("p", merged[-1][1] + " " + it[1], "")
    else:
        merged.append(it)

P = []
P.append(f"<h1>LE JOURNAL DÉBROUYA Newsletter #{num}</h1>")
if OBJET: P.append(f"<h2>OBJET : {H.escape(OBJET)}</h2>")
P.append("<p><i>Ce document reprend mot pour mot le texte du mail, du PDF et du code LearnyBox, dans l'ordre de lecture. "
         "Corrige directement ici, y compris le texte des images (encadrés orange). Dis-moi quand c'est fini : je reporte tout dans le mail, le PDF et le code LearnyBox.</i></p>")
for kind, a, b in merged:
    if kind == "pre":
        P.append(f"<p><b>Texte d'aperçu (affiché sous l'objet dans la boîte mail) :</b> {H.escape(a)}</p>")
    elif kind == "h":
        P.append(f"<h3>{H.escape(a)}</h3>")
    elif kind == "p":
        P.append(f"<p>{H.escape(a)}</p>")
    else:
        lines = IMG.get(a) or ([b] if b else [])
        body = "".join(f"<p>{md(l)}</p>" for l in lines)
        P.append('<table border="1" cellpadding="8" style="border-collapse:collapse;width:100%"><tr><td style="background:#FDEADB">'
                 f"<p><b>🖼️ IMAGE</b> (texte écrit dans l'image)</p>{body}</td></tr></table>")
open(out, "w", encoding="utf-8").write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"></head><body>' + "\n".join(P) + "</body></html>")
print(len(merged), "blocs")
