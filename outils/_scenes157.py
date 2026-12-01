exec(open(os.path.join(HERE,"_dessins.py"),encoding="utf-8").read())
def badge(x,y,n): return f'<circle cx="{x}" cy="{y}" r="17" fill="{MANGO}" stroke="{WHITE}" stroke-width="3"/>'+txt(x,y+7,str(n),19,WHITE,800)

# 03 LE PIÈGE (BD en 3 cases)
g=txt(300,44,"SI TA MAISON PASSE EN PREMIER",17,TEAL,800,ls=1)
for k in range(3):
    x=24+k*188; g+=f'<rect x="{x}" y="64" width="176" height="300" rx="16" fill="{WHITE}"/>'+badge(x+24,88,k+1)
g+=case_creole(112,236,0.72)+f'<g transform="translate(160 200) rotate(-6)"><rect x="-4" y="0" width="7" height="40" fill="{INK}"/><rect x="-30" y="-24" width="60" height="26" rx="4" fill="{MANGO}" stroke="{INK}" stroke-width="2.5"/>'+txt(0,-5,"VENDU",14,WHITE,800)+'</g>'
g+=lignes(112,288,["Tu achètes","ta maison."],19,INK,800)
# case 2 : jauge verticale presque pleine
gx,gy,gw,gh=272,108,56,150
g+=f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="14" fill="{WHITE}" stroke="{INK}" stroke-width="3"/><rect x="{gx+4}" y="{gy+12}" width="{gw-8}" height="{gh-16}" rx="10" fill="{MANGO}"/>'
g+=house(gx+gw/2,gy+gh/2+20,0.42,WHITE,MANGO)
g+=txt(gx+gw+12,gy+16,"35 %",17,INK,800,anchor="start")+f'<line x1="{gx+gw}" y1="{gy+10}" x2="{gx+gw+10}" y2="{gy+10}" stroke="{INK}" stroke-width="3"/>'
g+=lignes(300,288,["Son crédit prend","presque tout."],19,INK,800)
g+=tiroir(488,250,0.82)
g+=lignes(488,288,["Ton projet reste","dans le tiroir."],19,INK,800)
g+=txt(300,346,"",1)
out["03-piege"]=svg(600,384,g,MANGO_L)

# 04 COMMENT LA BANQUE COMPTE
g=txt(300,44,"COMMENT LA BANQUE COMPTE",17,TEAL,800,ls=1)
g+=f'<rect x="24" y="64" width="270" height="356" rx="16" fill="{WHITE}"/><rect x="306" y="64" width="270" height="356" rx="16" fill="{TEAL}"/>'
g+=case_creole(159,226,0.78)
g+=lignes(159,264,["Ta maison"],22,INK,800)
g+=txt(44,302,"Ton plafond de 35 %",16,GREY,800,anchor="start")+jauge(44,312,230,30,0.96,MANGO)
g+=lignes(159,370,["Toute la mensualité","pèse sur ton plafond."],18,INK,700)
g+=immeuble(400,226,0.72)+perso(512,226,0.92,MANGO,bras="tend",skin="blanc",cheveux="long",chev="chatain",femme=True)+piece(474,150,14)+piece(452,168,12)
g+=lignes(441,264,["Ton logement loué"],22,WHITE,800)
g+=txt(326,302,"Ton plafond de 35 %",16,TEAL_M,800,anchor="start")+jauge(326,312,230,30,0.55,PEACH,WHITE)
g+=lignes(441,370,["70 % du loyer s’ajoute","à tes revenus."],18,WHITE,700)
out["04-banque"]=svg(600,444,g,TEAL_L)

# 10 CHOISIR AVEC LE CŒUR / LA CALCULETTE
g=f'<rect x="24" y="24" width="270" height="390" rx="16" fill="{WHITE}"/><rect x="306" y="24" width="270" height="390" rx="16" fill="{TEAL}"/>'
g+=soleil(250,74,16)+vagues(36,226,246)+palmier(70,232,0.75)+case_creole(176,232,0.62)+heart(76,74,2.6,MANGO)
g+=lignes(159,282,["Ta maison,","avec ton cœur"],22,INK,800,28)
g+=lignes(159,350,["la vue, ton quartier,","la place pour les enfants."],18,INK,600,26)
g+=immeuble(388,232,0.6)+ecole(504,232,0.7)+bus(480,248,0.55)+calculette(352,120,0.8)
g+=lignes(441,282,["Ton investissement,","avec une calculette"],22,WHITE,800,28)
g+=lignes(441,350,["là où vivent les locataires,","près de l’emploi et des écoles."],18,WHITE,600,26)
out["10-choisir"]=svg(600,438,g,MANGO_L)

# 11 CE QUE LE LOYER DOIT COUVRIR
g=txt(300,44,"CE QUE LE LOYER DOIT COUVRIR",17,TEAL,800,ls=1)
g+=perso(196,196,0.9,PEACH,bras="tend",skin="metis")+sac(300,196,0.95)+txt(100,150,"ton locataire",16,GREY,800)
items=[lambda x,y: banque(x,y,0.34),lambda x,y: immeuble(x,y,0.28),lambda x,y: document(x,y,0.42,"TAXE",3),lambda x,y: parapluie(x,y,0.6),lambda x,y: calendrier(x,y,0.62)]
labels=[["Le crédit"],["Les charges"],["La taxe","foncière"],["L’assurance"],["Une marge","pour les mois","sans locataire"]]
for k,f in enumerate(items):
    cx=72+k*114
    g+=fleche(300,206,cx+(300-cx)*0.08,258,MANGO,3)
    g+=f'<rect x="{cx-52}" y="266" width="104" height="180" rx="14" fill="{WHITE}"/>'+f(cx,360)+lignes(cx,388,labels[k],15,INK,800,19)
    g+=check(cx+38,278,TEAL,r=12)
out["11-couvrir"]=svg(600,470,g,TEAL_L)

# 12 LE DOSSIER POUR LA BANQUE
g=txt(300,44,"CE QUE TA BANQUE VOUDRA VOIR",17,TEAL,800,ls=1)
g+=document(120,250,1.05,"QUITTANCE",4,"PAYÉ")+document(270,250,1.05,"RELEVÉ",4,"",WHITE,"+ 800 €")
g+=fleche(352,170,420,170,MANGO)+banque(498,250,0.82)
g+=lignes(120,284,["Une copie","de chaque quittance"],17,INK,800,22)+lignes(270,284,["Tes relevés","de compte"],17,INK,800,22)+lignes(498,284,["Ton dossier pour","le deuxième achat"],17,INK,800,22)
out["12-dossier"]=svg(600,328,g,MANGO_L)

# 12b LE PRÊT À TAUX ZÉRO
g=txt(300,44,"LE PRÊT À TAUX ZÉRO RESTE POSSIBLE",17,TEAL,800,ls=1)
g+=f'<rect x="24" y="64" width="270" height="336" rx="16" fill="{WHITE}"/><rect x="306" y="64" width="270" height="336" rx="16" fill="{TEAL}"/>'
g+=case_creole(159,226,0.7)+perso(232,226,0.6,MANGO,skin="noir",cheveux="chignon",femme=True)
g+=lignes(159,262,["Ta résidence principale,","là où tu vis"],18,INK,800,24)
g+=lignes(159,322,["Pour ce prêt, tu ne dois","pas en avoir été","propriétaire depuis 2 ans."],16,MANGO_D,800,21)
g+=immeuble(400,226,0.62)+perso(500,226,0.6,MANGO,skin="blanc",chev="chatain")
g+=lignes(441,262,["Ton logement loué,","c’est ton locataire qui y vit"],18,WHITE,800,24)
g+=lignes(441,322,["Il ne compte pas","pour cette condition."],16,PEACH,800,21)
g+=cle(300,120,0.75,"0 %")
out["12b-ptz"]=svg(600,424,g,TEAL_L)
