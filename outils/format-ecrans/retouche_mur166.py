# Retouche de 02-cadastre.png : le mur du récit vient d'être terminé, on efface fissures et enduit abîmé.
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
im=Image.open('nl166/src/02-cadastre.png').convert('RGB'); a=np.asarray(im).astype(int).copy(); o=a.copy()
S=lambda pts:[(x/1.5,y/1.5+470) for x,y in pts]
r,g,b=o[...,0],o[...,1],o[...,2]
green=((g>r+6)&(g>b+12))|((r>g+75)&(r>150))     # feuillage, fleurs
gm=Image.fromarray((green*255).astype('uint8')).filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.MaxFilter(7))
keep=np.asarray(gm)>0
rng=np.random.default_rng(1)
def fill(poly,ref,joints=True):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(S(poly),fill=255); m=(np.asarray(m)>0)&~keep
    ys,xs=np.where(m); y0,y1=ys.min(),ys.max()
    t=((ys-y0)/(y1-y0))[:,None]; col=np.array(ref)*(1-.05*t)+rng.normal(0,1.6,(len(ys),1))
    a[ys,xs]=np.clip(col,0,255)
fill([(0,131),(316,131),(316,396),(280,402),(170,420),(120,395),(60,370),(0,350)],(228,216,196))
fill([(336,90),(417,90),(417,392),(340,404),(336,400)],(233,222,203))
fill([(424,130),(672,130),(658,190),(655,362),(560,378),(470,388),(424,394)],(228,216,196))
fill([(1230,131),(1798,131),(1798,170),(1700,190),(1600,240),(1480,235),(1380,250),(1345,312),(1232,296)],(196,184,170))
Image.fromarray(a.astype('uint8')).save('nl166/src/02-cadastre-mur-neuf.png')
Image.fromarray(a.astype('uint8')).crop((0,470,1200,900)).resize((1800,645)).save('w.png')
