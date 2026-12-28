"""Infographies 1200 × 1500 (réseaux), montées avec les images Gemini. Usage : python3 infographies.py 165 166"""
import asyncio, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *
from PIL import Image

def panneau(img, montant, coul, titre, detail):
    d = "<br>".join(nb(x) for x in detail)
    return (f'<div style="flex:1;border:6px solid {INK};border-radius:30px;overflow:hidden;background:#fff;display:flex;flex-direction:column">'
            f'<div style="height:304px;padding:18px 10px 0;text-align:center;border-bottom:6px solid {INK};display:flex;flex-direction:column;justify-content:flex-start">'
            f'<div style="font-weight:900;font-size:76px;line-height:1.05;color:{coul};white-space:nowrap">{nb(montant)}</div>'
            f'<div style="font-weight:900;font-size:33px;line-height:1.2;margin:4px 0 10px;white-space:nowrap">{nb(titre)}</div>'
            f'<div style="font-weight:600;font-size:27px;line-height:1.32">{d}</div></div>'
            f'<img src="{img}" style="display:block;width:100%;flex:1;min-height:0;object-fit:cover;object-position:50% 100%"></div>')
def info(ed, titre, sous, g, d, phrase):
    return f"""<div id="c" style="width:1200px;height:1500px;background:{CREAM};padding:54px 40px 36px;display:flex;flex-direction:column;text-align:center">
 <div style="font-weight:900;font-size:84px;line-height:1.05;letter-spacing:-2px;color:{TEAL}">{nb(titre)}</div>
 <div style="font-weight:600;font-size:36px;line-height:1.35;margin:22px 0 30px">{sous}</div>
 <div style="flex:1;min-height:0;display:flex;gap:24px">{g}{d}</div>
 <div style="margin-top:28px;background:{PEACH};border:6px solid {INK};border-radius:24px;padding:16px;font-weight:900;font-size:42px;line-height:1.22">{phrase}</div>
 <div style="margin:18px 0;font-weight:600;font-size:27px;color:{GRIS}">Exemple fictif aux chiffres ronds.</div>
 <div style="background:{TEAL};color:#fff;border-radius:22px;padding:20px;font-weight:800;font-size:30px;white-space:nowrap">{nb("Besoin d’aide ? Contacte-nous en privé et on t’aidera du mieux possible.")}</div>
 <div style="margin-top:20px;font-weight:800;font-size:30px;color:{TEAL}">Le Journal Débrouya · Will</div></div>"""
def crop(ed, src, box, out): Image.open(f"{ed.D}/src/{src}").convert("RGB").crop(box).save(f"{ed.W}/{out}.png"); return ed.b64(f"{ed.W}/{out}.png")

def i165():
    ed = Ed(165)
    # trois personnes dans un panneau presque carré : on garde toute la largeur, le fond se prolonge vers le haut
    def haut(src, out, w=1200, x0=0):
        im = Image.open(f"{ed.D}/src/{src}").convert("RGB").crop((x0, 0, x0 + w, 900)); H = round(w * 1.12)
        e = Image.new("RGB", (w, max(H, 900)), im.getpixel((w // 2, 3))); e.paste(im.crop((0, 0, w, 1)).resize((12, 1)).resize((w, e.height - 900 + 1)), (0, 0)); e.paste(im, (0, e.height - 900)); e.save(f"{ed.W}/{out}.png"); return ed.b64(f"{ed.W}/{out}.png")
    return ed, info(ed, "La même erreur, trois fois", "Un crédit de 120&nbsp;000&nbsp;€ sur 20 ans.<br>730&nbsp;€ par mois sans comparer, 700&nbsp;€ en comparant.",
        panneau(haut("06-trois.png", "i-g"), "21 600 €", ORD, "perdus si personne n’en parle", ["7 200 € pour ton oncle,", "7 200 € pour ta cousine", "et 7 200 € pour toi"]),
        panneau(haut("07-phrase.png", "i-d"), "14 400 €", TEAL, "gardés si ton oncle le raconte", ["7 200 € pour ta cousine", "et 7 200 € pour toi"]),
        "Une erreur qu’on cache, toute la famille la paie.<br>Une erreur qu’on raconte, toute la famille y gagne.")
def i166():
    ed = Ed(166)
    return ed, info(ed, "20 centimètres à 8 000 €", "Un mur de clôture à 6&nbsp;000&nbsp;€.<br>Un bornage à 1&nbsp;200&nbsp;€, partagé entre deux voisins.",
        panneau(crop(ed, "06-deux-chemins.png", (0, 140, 594, 682), "i-g"), "6 600 €", TEAL, "Tu fais borner d’abord", ["600 € pour ta part du bornage", "+ 6 000 € pour le mur"]),
        panneau(crop(ed, "06-deux-chemins.png", (606, 140, 1200, 682), "i-d"), "14 600 €", ORD, "Tu construis d’abord", ["6 000 € pour le mur", "+ 600 € pour ta part du bornage", "+ 2 000 € pour la démolition", "+ 6 000 € pour refaire le mur"]),
        "Le cadastre te donne une idée.<br>Le bornage te donne une limite.")
for n in sys.argv[1:]:
    ed, h = {"165": i165, "166": i166}[n]()
    asyncio.run(render(ed, [("infographie", h)]))
    im = Image.open(f"{ed.W}/infographie.png").convert("RGB"); print(n, im.size); im.save(f"{ed.O}/../infographie-{n}.png")
