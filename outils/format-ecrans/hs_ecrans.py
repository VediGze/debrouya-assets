"""Écrans définitifs du hors-série (format écrans) : 2 GIF + 6 images, textes de Gemini."""
import asyncio, base64, os
from PIL import Image
from playwright.async_api import async_playwright

D = "/home/claude/hs/final"; O = f"{D}/out4"; os.makedirs(O, exist_ok=True); W = f"{D}/work4"; os.makedirs(W, exist_ok=True)
def b64(p): return "data:image/png;base64," + base64.b64encode(open(f"{D}/{p}", "rb").read()).decode()
TEAL, TEALD, OR, INK, CREAM, MINT, PEACH = "#136D68", "#0D524E", "#E57638", "#1E2A2F", "#FBF5EC", "#D9EDEC", "#FFD3AE"
CSS = f"""<style>
*{{box-sizing:border-box}} body{{margin:0;font-family:Inter,'Noto Color Emoji';color:{INK}}}
.cap{{background:#fff;border:7px solid {INK};border-radius:26px;box-shadow:12px 12px 0 {INK};padding:30px 38px;font-weight:800;font-size:56px;line-height:1.15}}
.stk{{display:inline-block;background:{OR};border:7px solid {INK};border-radius:999px;padding:14px 40px;font-weight:900;font-size:50px;transform:rotate(-4deg);box-shadow:8px 8px 0 {INK};white-space:nowrap}}
.h{{font-weight:900;line-height:1.08;letter-spacing:-1px}}
.ill{{display:block;width:100%;border:7px solid {INK};border-radius:30px}}
.kick{{font-weight:800;font-size:30px;letter-spacing:4px}}
</style>"""

# crops utiles
im = Image.open(f"{D}/src/05-bilan.png"); im.crop((0, 0, 1200, 826)).save(f"{W}/05-haut.png")
im = Image.open(f"{D}/src/06-pour-toi.png"); im.crop((0, 0, 1200, 1075)).save(f"{W}/06-haut.png")

# ---------- écran 1 : accroche animée ----------
MONTHS = ["JANV.", "FÉVR.", "MARS", "AVRIL", "MAI", "JUIN", "JUIL.", "AOÛT", "SEPT.", "OCT.", "NOV.", "DÉC."]
def hook(k):
    fin = k == 12
    return f"""<div id="c" style="width:1200px;background:{TEAL};padding:40px 50px 56px">
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:26px">LE JOURNAL DÉBROUYA · HORS-SÉRIE</div>
 <div class="h" style="font-size:88px;color:#fff;text-align:center">Même année.<br><span style="color:{PEACH}">Deux choix.</span></div>
 <div style="margin:40px 0 30px;background:{TEALD};border:6px solid {INK};border-radius:999px;height:72px;position:relative;overflow:hidden">
   <div style="position:absolute;left:0;top:0;bottom:0;width:{k / 12 * 100}%;background:{OR}"></div>
   <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:42px;color:#fff;letter-spacing:2px">{MONTHS[max(k, 1) - 1]} 2026</div></div>
 <div style="position:relative;display:flex;gap:26px">
  <div style="position:absolute;left:0;right:0;top:662px;text-align:center;font-weight:900;font-size:50px;color:#fff;letter-spacing:1px">Mois après mois en 2026&nbsp;↓</div>
  <div style="flex:1"><img class="ill" src="{b64('src2/01-toi.png')}" style="height:640px;object-fit:cover;object-position:center 15%">
   <div style="margin-top:96px;background:{CREAM};border:7px solid {INK};border-radius:26px;padding:20px;text-align:center">
    <div style="font-size:46px;font-weight:800">Toi, tu attends</div>
    <div style="font-size:150px;font-weight:900;line-height:1">0</div>
    <div style="font-size:42px;font-weight:800">loyer encaissé</div></div></div>
  <div style="flex:1"><img class="ill" src="{b64('src2/01-elle.png')}" style="height:640px;object-fit:cover;object-position:center 15%">
   <div style="margin-top:96px;background:{OR if fin else TEALD};border:7px solid {INK};border-radius:26px;padding:20px;text-align:center;color:#fff">
    <div style="font-size:46px;font-weight:800">Elle a déjà signé</div>
    <div style="font-size:150px;font-weight:900;line-height:1;color:{INK if fin else '#fff'}">{k}</div>
    <div style="font-size:42px;font-weight:800">{"loyers encaissés" if k > 1 else "loyer encaissé"}</div></div></div>
 </div>
 <div style="position:relative;top:-{0}px"></div>
 <div style="margin-top:44px;text-align:center;font-weight:900;font-size:58px;line-height:1.18;color:#fff;opacity:{1 if fin else 0}">Ne rien faire t’a coûté une année.<br><span style="color:{PEACH}">Et 2027&nbsp;? Ça se joue plus bas&nbsp;↓</span></div>
</div>"""

# ---------- écran 2 : la question + les 4 excuses ----------
EXC = [("i1", "« Avec la crise, c’est risqué. »", "Crise ou pas, tout le monde a besoin d’un&nbsp;toit."),
       ("i2", "« Les taux sont trop hauts. »", "Ce qui compte, c’est que le loyer paie le&nbsp;crédit."),
       ("i3", "« La banque va refuser. »", "Un dossier bien préparé change souvent la&nbsp;réponse."),
       ("i4", "« Je n’ai pas d’apport. »", "Plus difficile, mais pas impossible avec le bon&nbsp;montage.")]
nbq = lambda s: s.replace("« ", "«&nbsp;").replace(" »", "&nbsp;»")
cards = "".join(f"""<div style="background:#fff;border:6px solid {INK};border-radius:30px;padding:30px 24px 34px;display:flex;flex-direction:column;align-items:center;gap:18px;text-align:center">
 <img src="{b64(i + '.png')}" style="height:170px"><div style="font-weight:800;font-size:50px;line-height:1.15;color:#C65F25">{nbq(q)}</div>
 <div style="font-weight:700;font-size:44px;line-height:1.2;color:{TEALD}">{a}</div></div>""" for i, q, a in EXC)
S2 = f"""<div id="c" style="width:1200px;background:{PEACH};padding:64px 46px 60px">
 <div class="h" style="font-size:88px;text-align:center">Qu’est-ce qui t’a <span style="background:{OR};color:#fff;padding:0 14px;border-radius:14px">VRAIMENT</span> retenu cette année&nbsp;?</div>
 <div style="text-align:center;margin:36px 0 36px;font-size:50px;font-weight:700">L’une de ces quatre excuses&nbsp;?</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:28px">{cards}</div>
 <div class="cap" style="margin-top:50px;font-size:54px;text-align:center">Ces réponses, tu les connais déjà.<br><span style="color:{TEAL}">Tu les lis chaque semaine ici.</span></div>
</div>"""

# ---------- écran 3 : seul (animé) ----------
def seul(step):  # 1 = bulle du haut, 2 = + bulle du bas, 3 = SEUL surligné + phrase de fin
    seulw = f'<span style="background:{OR};color:#fff;padding:0 10px;border-radius:10px">SEUL</span>' if step == 3 else "SEUL"
    return f"""<div id="c" style="width:1200px;background:{INK};padding:60px 46px 70px">
 <div class="cap" style="position:relative;z-index:2;margin:0 60px -40px 0;font-size:60px">Ton vrai problème, ce n’est pas l’info.</div>
 <img class="ill" src="{b64('src/03b-seul.png')}" style="border-color:#fff">
 <div class="cap" style="position:relative;z-index:2;margin:-50px 0 0 70px;font-size:56px;opacity:{1 if step >= 2 else 0}">C’est que le soir venu, tu es {seulw} devant tes chiffres et tes doutes.</div>
 <div style="margin-top:56px;text-align:center;color:#fff;font-weight:900;font-size:62px;line-height:1.15;opacity:{1 if step == 3 else 0}">Et c’est là que les projets<br>finissent dans un tiroir.</div>
</div>"""

# ---------- écran 4 : ils l'ont fait ----------
S4 = f"""<div id="c" style="width:1200px;background:{MINT};padding:64px 40px 40px">
 <div class="h" style="font-size:78px;text-align:center">Ils avaient les mêmes peurs.<br><span style="color:{TEAL}">En 2026, ils ont bougé.</span></div>
 <img src="{b64('tmp_04a-reussites.png')}" style="display:block;width:100%;margin-top:24px">
</div>"""

# ---------- écran 5 : l'offre ----------
STEPS = ["On fait le point sur ta situation, tes revenus, ton épargne et ton&nbsp;projet.", "On trouve ce qui te bloque vraiment.", "Tu repars avec ta prochaine étape pour&nbsp;2027."]
steps = "".join(f"""<div style="display:flex;align-items:center;gap:30px;background:#fff;border:6px solid {INK};border-radius:30px;padding:28px 32px;margin-top:24px">
 <div style="flex:none;width:96px;height:96px;border-radius:50%;background:{OR};border:5px solid {INK};color:#fff;font:900 54px Inter;display:flex;align-items:center;justify-content:center">{n}</div>
 <div style="font-weight:800;font-size:50px;line-height:1.2">{t}</div></div>""" for n, t in enumerate(STEPS, 1))
S5 = f"""<div id="c" style="width:1200px;background:{TEAL};padding:64px 46px 60px">
 <div class="h" style="font-size:84px;color:#fff;text-align:center">Cette fois, quelqu’un regarde <span style="color:{PEACH}">TA</span> situation avec toi.</div>
 <div style="text-align:center;margin:44px 0 -46px;position:relative;z-index:2"><span class="stk">BILAN OFFERT · 45&nbsp;MIN</span></div>
 <img class="ill" src="{b64('work4/05-haut.png')}">
 {steps}
 <div style="margin-top:44px;text-align:center;color:#fff;font-size:52px;font-weight:700;line-height:1.25">Avec un conseiller Outsider,<br>l’équipe derrière le Journal.</div>
</div>"""

# ---------- écran 6 : pour qui ----------
S6 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:64px 46px 60px">
 <div class="h" style="font-size:80px;text-align:center"><span style="color:#C65F25">Mais attention,</span><br>ce bilan n’est pas<br>pour tout le monde.</div>
 <div style="position:relative;margin-top:50px;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('work4/06-haut.png')}" style="display:block;width:100%">
  <div style="display:flex">
   <div style="flex:1;background:{TEAL};color:#fff;padding:34px 30px 40px;font-weight:800;font-size:48px;line-height:1.2;text-align:center">Tu as des revenus réguliers, un peu d’épargne et l’envie d’acheter en&nbsp;2027.</div>
   <div style="width:7px;background:{INK}"></div>
   <div style="flex:1;background:#FAF2E9;padding:34px 30px 40px;font-weight:800;font-size:48px;line-height:1.2;text-align:center">Tu finis le mois à zéro sans épargne, ou tu veux juste te renseigner.</div>
  </div>
 </div>
 <div style="display:flex;justify-content:space-between;margin:-1px 20px 0;position:relative;top:-0px"></div>
 <div style="position:relative;height:0">
  <div style="position:absolute;top:-{0}px"></div></div>
 <div style="display:flex;flex-direction:column;gap:30px;margin-top:50px">
  <div class="cap" style="display:flex;align-items:center;gap:26px;font-size:50px;padding:20px 30px"><img src="{b64('src2/icone-a-deux.png')}" style="width:200px;height:200px;border-radius:20px">Vous investissez à deux&nbsp;? Venez tous les deux.</div>
  <div class="cap" style="display:flex;align-items:center;gap:26px;font-size:50px;padding:20px 30px"><img src="{b64('src2/icone-3min.png')}" style="width:200px;height:200px;border-radius:20px">Pour valider ton créneau, 3&nbsp;min de questions (revenus, épargne, projet).</div>
 </div>
</div>"""
# étiquettes posées en haut de chaque case de l'illustration
S6 = S6.replace(f'<img src="{b64("work4/06-haut.png")}" style="display:block;width:100%">',
    f'<img src="{b64("work4/06-haut.png")}" style="display:block;width:100%">'
    f'<div style="position:absolute;top:34px;left:0;width:50%;text-align:center"><span class="stk" style="background:{PEACH};font-size:52px">✅ POUR TOI</span></div>'
    f'<div style="position:absolute;top:34px;right:0;width:50%;text-align:center"><span class="stk" style="background:#fff;font-size:52px;transform:rotate(4deg)">❌ PAS POUR TOI</span></div>', 1)

# ---------- écran 7 : décembre 2027 ----------
S7 = f"""<div id="c" style="width:1200px;position:relative">
 <img src="{b64('src2/07-2027.png')}" style="display:block;width:100%">
 <div style="position:absolute;top:70px;left:60px;right:60px;text-align:center">
  <div class="h" style="font-size:96px;color:{INK}">Décembre 2027.<br><span style="color:#C65F25">Les clés en poche&nbsp;?</span></div>
  <div class="cap" style="display:inline-block;margin-top:34px;font-size:46px;font-weight:700;padding:24px 34px">C’est tout ce que j’espère pour toi quand tu reliras ce mail dans un&nbsp;an.</div>
 </div>
 <img src="{b64('will_cut.png')}" style="position:absolute;right:-70px;bottom:0;height:640px">
 <div class="cap" style="position:absolute;right:40px;bottom:650px;padding:22px 34px;font-size:56px;line-height:1.1;white-space:nowrap">C’était Will.<br><span style="color:{TEAL}">Ciao&nbsp;! 🔥</span>
  <div style="position:absolute;left:150px;bottom:-46px;width:0;height:0;border-left:26px solid transparent;border-right:26px solid transparent;border-top:40px solid {INK}"></div></div>
</div>"""

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 1200, "height": 900})
        async def shot(html, path):
            await pg.set_content(f"<html><head><meta charset='utf-8'>{CSS}</head><body>{html}</body></html>", wait_until="load")
            await pg.locator("#c").screenshot(path=path)
        for k in range(13): await shot(hook(k), f"{W}/hook_{k:02d}.png")
        for s in (1, 2, 3): await shot(seul(s), f"{W}/seul_{s}.png")
        for n, h in (("02-question", S2), ("04-preuve", S4), ("05-offre", S5), ("06-pour-qui", S6), ("07-2027", S7)):
            await shot(h, f"{W}/{n}.png")
        await br.close()
asyncio.run(main())

def gif(paths, durs, out, colors=160):
    fr = [Image.open(p).convert("RGB") for p in paths]
    fr = [f.resize((600, round(f.height * 600 / f.width)), Image.LANCZOS) for f in fr]
    pal = fr[-1].quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in fr]
    q[0].save(out, save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=True, disposal=1)
    fr[0].save(out.replace(".gif", "-fixe.png"))
    print(os.path.basename(out), os.path.getsize(out) // 1024, "Ko", fr[0].size)

# 1re image = état final (c'est ce que montre Outlook, qui n'anime pas les GIF)
gif([f"{W}/hook_12.png"] + [f"{W}/hook_{k:02d}.png" for k in range(13)], [1200, 500] + [260] * 11 + [4500], f"{O}/01-accroche.gif")
gif([f"{W}/seul_3.png", f"{W}/seul_1.png", f"{W}/seul_2.png", f"{W}/seul_3.png"], [1200, 1100, 1300, 4500], f"{O}/03-seul.gif")
for n in ("02-question", "04-preuve", "05-offre", "06-pour-qui", "07-2027"):
    im = Image.open(f"{W}/{n}.png").convert("RGB"); im.save(f"{O}/{n}.jpg", quality=82, optimize=True, progressive=True)
    print(n, im.size, os.path.getsize(f"{O}/{n}.jpg") // 1024, "Ko")
Image.open(f"{D}/tmp_07-will.png").convert("RGB").save(f"{O}/08-will.jpg", quality=84, optimize=True, progressive=True)
