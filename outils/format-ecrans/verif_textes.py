"""Vérifie qu'aucun texte posé directement sur une illustration (sans fond propre) n'est caché
par un doigt, une main ou un objet : sous chaque ligne de texte, l'image source doit être unie.
Usage : python3 verif_textes.py 158   (importe ecransNNN.SCREENS)"""
import asyncio, sys, importlib, io, base64
from PIL import Image
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import CSS
from playwright.async_api import async_playwright
mod = importlib.import_module(f"ecrans{sys.argv[1]}")
JS = """() => {
 const out=[]; const c=document.querySelector('#c');
 const w=document.createTreeWalker(c, NodeFilter.SHOW_TEXT);
 while(w.nextNode()){ const n=w.currentNode; if(!n.textContent.trim()) continue;
  // texte sans fond propre ? on remonte jusqu'au cadre .fr
  let e=n.parentElement, own=false, fr=null;
  while(e && e!==c){ const cs=getComputedStyle(e);
    if(e.classList.contains('fr')){fr=e;break;}
    if(cs.backgroundColor!=='rgba(0, 0, 0, 0)' || e.classList.contains('cap')) own=true; e=e.parentElement; }
  if(!fr || own) continue;
  const img=fr.querySelector('img.bg'); if(!img) continue; const ir=img.getBoundingClientRect();
  const r=document.createRange(); r.selectNodeContents(n);
  for(const b of r.getClientRects()) out.push({t:n.textContent.trim().slice(0,40), src:img.src.slice(0,60), k:img.naturalWidth/ir.width,
     x:b.left-ir.left, y:b.top-ir.top, w:b.width, h:b.height, iw:ir.width, rx:b.left-c.getBoundingClientRect().left, ry:b.top-c.getBoundingClientRect().top});
 } return out; }"""
CROPS = []
async def main():
    bad = 0
    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = await br.new_page(viewport={"width": 1200, "height": 900})
        for name, h in mod.SCREENS:
            await pg.set_content(f"<html><head><meta charset='utf-8'>{CSS}</head><body>{h}</body></html>", wait_until="load")
            boxes = await pg.evaluate(JS)
            if not boxes: continue
            srcs = await pg.evaluate("() => [...document.querySelectorAll('.fr img.bg')].map(i=>i.src)")
            ims = {s[:60]: Image.open(io.BytesIO(base64.b64decode(s.split(',',1)[1]))).convert('L') for s in srcs}
            for b in boxes:
                im = ims[b['src']]; k = b['k']; pad = 3
                box = (int((b['x']-pad)*k), int((b['y']-pad)*k), int((b['x']+b['w']+pad)*k), int((b['y']+b['h']+pad)*k))
                box = (max(0, box[0]), max(0, box[1]), min(im.width, box[2]), min(im.height, box[3]))
                px = list(im.crop(box).get_flattened_data()) if hasattr(im,'get_flattened_data') else list(im.crop(box).getdata())
                if not px: continue
                med = sorted(px)[len(px)//2]
                odd = sum(1 for p in px if abs(p-med) > 45) / len(px)
                flag = odd > 0.01
                bad += flag
                if flag: CROPS.append((name, (int(b['rx'])-30, int(b['ry'])-30, int(b['rx']+b['w'])+30, int(b['ry']+b['h'])+30)))
                print(("⚠️ " if flag else "ok "), name, f"{odd*100:4.1f}%", "|", b['t'])
        await br.close()
    print("PROBLÈMES :", bad)
    if CROPS and len(sys.argv) > 2:  # planche des zones signalées, tirée des rendus work/
        cs = [Image.open(f"/home/claude/nl{sys.argv[1]}/work/{n}.png").crop(b) for n, b in CROPS]
        W = 900; y = 0; sheet = Image.new("RGB", (W, sum(c.height + 8 for c in cs)), "gray")
        for c in cs: sheet.paste(c.crop((0, 0, min(W, c.width), c.height)), (0, y)); y += c.height + 8
        sheet.save(sys.argv[2])
asyncio.run(main())
