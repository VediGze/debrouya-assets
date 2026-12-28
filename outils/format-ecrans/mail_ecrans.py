"""Format écrans (depuis #161) : code LearnyBox + aperçu PDF + aperçu web, pour une édition.
Usage : python3 mail_ecrans.py 161            → aperçu local (images en base64) : PDF + captures
        python3 mail_ecrans.py 161 <BASE_URL>  → code LearnyBox avec images épinglées (jsDelivr @SHA)"""
import asyncio, base64, sys, os, re
from playwright.async_api import async_playwright

NUM = sys.argv[1]; BASE = sys.argv[2] if len(sys.argv) > 2 else None
D = f"/home/claude/nl{NUM}"; O = f"{D}/out"
BG, INK, TEAL, ORANGE, PEACH = "#FBF5EC", "#1E2A2F", "#136D68", "#E57638", "#FFD3AE"
F = "font-family:Arial,Helvetica,sans-serif;"
LINK_SUB = "https://www.mouvementlyannaj.com/lm-journal-debrouya-v2/"
LINK_IG = "https://www.instagram.com/william.synesius?igsh=MXBzM2V3eWV2MHppOQ=="
LINK_YT = "https://youtube.com/@williamsynesius?si=BuRt8bjDLE6m0Dnf"
ICONS = "https://cdn.jsdelivr.net/gh/VediGze/debrouya-assets@a5b24fd10a10ad41c316fe2413e345aa7d7ad7d4/commun/"
FIXE_BIENV = "Et bienvenue aux nouveaux abonnés qui nous ont rejoints depuis la dernière édition ! Et si le contenu te plaît, partage-le, c’est comme ça que la communauté grandit."
FIXE_RES = "Et pour voir nos contenus avant tout le monde, rejoins-nous sur Instagram et YouTube."
FIXE_TEM = "Le témoignage de la semaine. Merci pour ton témoignage ! C’est un plaisir de t’avoir avec nous. Toi aussi, envoie-nous ton témoignage en réponse à ce mail. Chaque semaine, on en partage un."
FIXE_MENT = "Tu veux être accompagné ? 1, on regarde ta situation. 2, on définit ta stratégie. 3, on crée ton plan d’action sur mesure. Et surtout, on avance ensemble. Intéressé ? Réponds simplement à ce mail avec ce mot, MENTORAT. Et je te recontacterai pour en discuter. Aucun engagement. Juste une conversation. C’était Will. "

ED = {
 "160": dict(
  titre="Journal Débrouya #160",
  pre="L’agent annonce 780 €, le bail est signé à 680 €. Voici comment trouver le vrai loyer avant ton offre.",
  ordre=["01-accroche", "00-bienvenue", "BTN_SUB", "00a-reseaux", "BTN_RES", "00b-programme", "00c-temoignage", "03-chute", "04-promis-signe", "05-compare",
         "06-etape1", "07-etape2", "08-etape3", "09-etape4", "10-robert", "11-calcul", "12-negociation", "13-mentorat"],
  alt={
   "01-accroche": "L’agent te dit « Celui-là, il se loue 780 € sans problème ! ». 3 mois après ton achat, bail signé à 680 € par mois. Ce loyer-là n’a jamais existé. Voici comment trouver le vrai.",
   "00-bienvenue": "Will te dit « Joyeux Nwèl, la famille ! ». Et bienvenue aux 107 nouveaux abonnés qui nous ont rejoints depuis la dernière édition ! Et si le contenu te plaît, partage-le, c’est comme ça que la communauté grandit.",
   "00a-reseaux": FIXE_RES,
   "00b-programme": "Au programme aujourd’hui. 1, ce que te coûte un loyer gonflé. 2, le loyer, c’est ton locataire qui le fixe. 3, ta méthode en 4 étapes pour trouver ton vrai loyer. 4, l’exemple chiffré, pour que ce soit clair.",
   "00c-temoignage": "Le témoignage de la semaine. Merci Frantz pour ton témoignage ! C’est un plaisir de t’avoir avec nous. « Bonjour à la communauté ! En août, j’ai signé pour un immeuble en Martinique, avec un prêt de 405 000 €. Les travaux sont en cours, avec un prêt à 1 % de 81 000 €. Et en mars, j’avais déjà signé pour un appartement dans l’Hexagone, avec un prêt de 50 000 €. Là, les travaux sont terminés. » Toi aussi, envoie-nous ton témoignage en réponse à ce mail. Chaque semaine, on en partage un.",
   "03-chute": "Partie 1. Ce que te coûte un loyer gonflé. 1, trois mois sans locataire, à 650 € de crédit et de charges, 1 950 € sortis de ta poche. 2, puis un loyer 100 € plus bas que prévu, 1 200 € de moins chaque année. 3, et c’est ton salaire qui comble le trou. Le problème ne vient pas de ton bien. Il vient du loyer que tu as cru.",
   "04-promis-signe": "Partie 2. Le loyer, c’est ton locataire qui le fixe. Le loyer promis, c’est ce que l’agent t’annonce. Le loyer signé, c’est ce que le locataire accepte de payer.",
   "05-compare": "Ton locataire ne connaît pas ton crédit. Il compare ton logement aux autres annonces du même coin, au même moment : des T2 à 680 €, 720 €, 750 € et 790 €. Donc la vraie question, c’est combien un locataire paiera ici et maintenant. Et ça se vérifie avant ton offre.",
   "06-etape1": "Partie 3. Ta méthode en 4 étapes pour trouver ton vrai loyer. Étape 1, relève 5 à 10 annonces vraiment comparables. Pour chaque annonce, note la commune et le quartier, le nombre de pièces et la surface, vide ou meublé, le loyer avec ou sans charges, la date de mise en ligne. Sinon, tu compares ton T2 vide à un T2 meublé, et tu peux te tromper de 100 € par mois.",
   "07-etape2": "Étape 2, regarde lesquelles restent en ligne. Trois semaines plus tard, l’annonce du T2 vide à 680 € est partie en 1 semaine. Celle du T2 vide à 790 € est toujours en ligne. Une annonce qui part vite est sans doute au bon prix. Celle qui reste est sans doute trop chère.",
   "08-etape3": "Étape 3, vérifie avec la carte officielle et deux agences. Le ministère du Logement publie chaque année avec l’ANIL une carte des loyers par commune, Guadeloupe et Martinique comprises. C’est un repère tiré des annonces, charges comprises, pas un loyer signé. Pour confirmer, appelle deux agences de location du quartier. « À quel loyer je peux louer ce T2 ? Et en combien de temps il sera loué ? » Car leur métier, c’est de trouver des locataires, pas de vendre des appartements.",
   "09-etape4": "Étape 4, refais ton calcul avec le loyer prudent. Les annonces parties vite vont de 680 € à 720 €. Tu gardes le plus bas par prudence, 680 €. Compte 11 mois loués sur 12, pour prévoir un mois vide entre deux locataires. Puis compare ces 11 loyers à ce que le bien te coûte sur l’année.",
   "10-robert": "Partie 4. L’exemple chiffré, pour que ce soit clair. Ton T2 est au Robert, en Martinique. Il te coûte 650 € par mois (500 € de crédit et 150 € de charges, taxe foncière, assurance), soit 7 800 € par an. Exemple fictif aux chiffres ronds, pas des prix de marché.",
   "11-calcul": "Avec le loyer de l’agent, 780 € fois 12 mois, 9 360 €, moins ce que coûte le bien, 7 800 €. Il reste 1 560 € sur l’année. Avec le vrai loyer et 1 mois vide, 680 € fois 11 mois, 7 480 €, moins 7 800 €. Il manque 320 € sur l’année.",
   "12-negociation": "Mais si tu fais ce calcul avant ton offre, tu peux négocier le prix. Au prix affiché, moins 320 € par an, payés par ton salaire. Sur 20 ans de crédit, 6 400 €. Au prix négocié, prix baissé de 8 %, le crédit passe de 500 € à 460 € (610 € tout compris), soit plus 160 € par an, mois vide compris. Et si le vendeur refuse, tu passes au bien suivant. Bref, le loyer promis fait rêver. Le loyer du quartier, lui, te dit si tu peux acheter.",
   "13-mentorat": FIXE_MENT + "Ciao, et joyeux Nwèl !",
  }),
 "158": dict(
  titre="Journal Débrouya #158",
  pre="Des travaux votés avant ton achat ? C’est toi qui recevras la facture. Voici où regarder avant ton offre.",
  ordre=["01-accroche", "00-bienvenue", "BTN_SUB", "00a-reseaux", "BTN_RES", "00b-programme", "00c-temoignage", "06-immeuble", "07-milliemes", "08-cles", "09-syndic", "10-t2",
         "11-calcul", "12-etape1", "13-moment", "14-etape2", "15-etape3", "16-etape4", "17-deux-chemins", "18-chute", "19-mentorat"],
  alt={
   "01-accroche": "Trois mois après l’achat de ton T2, tu ouvres cette lettre du syndic : travaux d’étanchéité du toit, ta part 6 000 €, payable en deux fois. « Des travaux ? Je n’ai rien voté ! » Ces travaux ont été votés avant ton achat. Alors pourquoi c’est toi qui paies ?",
   "00-bienvenue": "Will te dit « Joyeux Nwèl, la famille ! ». Et bienvenue aux 21 nouveaux abonnés qui nous ont rejoints depuis la dernière édition ! Et si le contenu te plaît, partage-le, c’est comme ça que la communauté grandit.",
   "00a-reseaux": FIXE_RES,
   "00b-programme": "Au programme aujourd’hui. 1, pourquoi c’est toi qui paies. 2, combien ça te coûte. 3, ta méthode en 4 étapes, avant ton offre.",
   "00c-temoignage": "Le témoignage de la semaine. Merci Bernard pour ton témoignage ! C’est un plaisir de t’avoir avec nous. « J’ai reçu mon offre de prêt et je l’ai transmise au notaire. Il rédige l’acte de vente définitif. Si tout va bien, nous devrions signer chez le notaire avant la fin de l’année. » Toi aussi, envoie-nous ton témoignage en réponse à ce mail. Chaque semaine, on en partage un.",
   "06-immeuble": "Partie 1. Pourquoi c’est toi qui paies. Ton T2 est dans une copropriété : un immeuble partagé entre plusieurs propriétaires. Le toit, la façade, l’escalier et le parking appartiennent à tous. Ce sont les parties communes. Donc quand le toit fuit, c’est à tous les propriétaires de payer.",
   "07-milliemes": "Mais pas à parts égales. Chacun paie selon la taille de son logement. Ta part, 30 millièmes. L’immeuble est découpé en 1 000 parts, les millièmes. Ton T2 en a 30. Sur 1 000 € de travaux, tu paies donc 30 €.",
   "08-cles": "Revenons à ton toit. Il fuyait déjà avant que tu achètes. « Voilà les clés, bonne installation ! » Accrochée aux clés : travaux du toit votés en mars, tes clés : juin. En mars, les propriétaires ont voté la réparation. Le vendeur était encore propriétaire. Toi, tu as eu les clés en juin.",
   "09-syndic": "Alors pourquoi la lettre arrive chez toi, et pas chez le vendeur ? « Le syndic ? C’est qui, celui-là ? » Le syndic, c’est la société qui gère l’immeuble et qui encaisse l’argent des travaux. Il ne demande pas l’argent le jour du vote, mais souvent des mois plus tard. Et il l’envoie à celui qui est propriétaire à ce moment-là. Ce propriétaire, c’est toi.",
   "10-t2": "Partie 2. Combien ça te coûte. Ton T2, acheté 120 000 €. Le toit : 200 000 €. Le toit coûte 200 000 € à tout l’immeuble. Ton T2 a 30 millièmes. Tu comptais le louer 750 € par mois. Exemple fictif aux chiffres ronds, pas des prix de marché.",
   "11-calcul": "Ta part des travaux du toit : 200 000 € de travaux votés, × ta part, 30/1 000, le syndic te réclamera 6 000 €. 6 000 €, c’est 8 mois de loyer. Pourtant, ces travaux étaient écrits noir sur blanc avant ton achat. Il suffisait de savoir où regarder.",
   "12-etape1": "Partie 3. Ta méthode en 4 étapes, avant ton offre. Pour ne pas revivre l’histoire du toit, voici comment repérer les travaux avant d’acheter. Étape 1, demande les documents avant ton offre. « Avant mon offre, je peux voir les papiers de l’immeuble ? » Les PV des 3 dernières assemblées, la fiche synthétique, les charges payées. Les PV, ou procès-verbaux, ce sont les comptes rendus des réunions des propriétaires. Celui de mars parlait déjà de ton toit.",
   "13-moment": "La loi oblige le vendeur à te les donner au plus tard à la promesse de vente. Étape 1, ton offre : lis-les ici. Étape 2, la promesse de vente : ils arrivent au plus tard ici. Étape 3, la signature chez le notaire. La promesse de vente, c’est le contrat que tu signes avec le vendeur avant la vente finale chez le notaire. Le prix y est déjà fixé : trop tard pour négocier. Alors demande ces documents dès ton offre. Et si le vendeur traîne, méfie-toi.",
   "14-etape2": "Étape 2, cherche les travaux votés et ceux qui arrivent. Dans le compte rendu : toiture, ravalement reporté à l’an prochain, ascenseur, mise aux normes. C’est ici que tu aurais vu ton toit. Note si les travaux sont votés, et quand l’argent sera demandé. Un chantier « reporté » finira aussi par arriver.",
   "15-etape3": "Étape 3, regarde si l’immeuble a de l’argent de côté. Le fonds de travaux, une pile d’impayés, des relances. Le fonds de travaux, c’est la tirelire de l’immeuble pour les gros chantiers. Plus elle est pleine, moins on te demande d’argent d’un coup. Et si des voisins ne paient pas, les travaux traînent et coûtent plus cher.",
   "16-etape4": "Étape 4, négocie, et fais-le écrire dans l’acte. La notaire : « Je garde 6 000 € sur le prix de vente, le temps de payer le syndic. » Acte de vente : les travaux votés avant la vente restent à la charge du vendeur. Tu as trouvé des travaux votés ? Pas besoin de fuir. Soit le vendeur les paie, comme dans cet acte. Soit il baisse son prix du montant de ta part.",
   "17-deux-chemins": "En copropriété, lis les PV avant ton offre. Le même T2 ne te coûtera pas le même prix. Sans lire les PV, 126 000 € : 120 000 € de prix + 6 000 € de travaux. PV lus avant ton offre, 120 000 € : le vendeur paie les travaux ou baisse son prix d’autant.",
   "18-chute": "L’agent te fait visiter l’appartement. Les procès-verbaux te font visiter l’immeuble.",
   "19-mentorat": FIXE_MENT + "Ciao, et bon Nwèl !",
  }),
 "157": dict(
  titre="Journal Débrouya #157",
  pre="Nwèl approche, et avec lui la fameuse question sur ta maison. Et si tu commençais par l’autre bout ?",
  ordre=["01-accroche", "00-bienvenue", "BTN_SUB", "00a-reseaux", "BTN_RES", "00b-programme", "00c-temoignage", "06-tiroir", "07-qui-paie", "08-banque", "09-ordre",
         "10-etape1", "11-etape2", "12-etape3", "13-etape4", "14-johan", "15-t3", "16-deux-chemins", "17-chute", "18-mentorat", "19-coach", "BTN_COACH"],
  alt={
   "01-accroche": "Au repas de Nwèl, la même question finit toujours par tomber : « Alors, ta maison, c’est pour quand ? » Et si ton premier achat n’était pas ta maison ?",
   "00-bienvenue": "Will te dit « Joyeux Nwèl, la famille ! ». Et bienvenue aux 25 nouveaux abonnés qui nous ont rejoints depuis la dernière édition ! Et si le contenu te plaît, partage-le, c’est comme ça que la communauté grandit.",
   "00a-reseaux": FIXE_RES,
   "00b-programme": "Au programme aujourd’hui. 1, la question qu’on te pose à chaque Nwèl. 2, ta maison et ton investissement ne pèsent pas pareil sur ton crédit. 3, ta méthode en 4 étapes pour investir avant d’acheter ta maison. 4, l’exemple chiffré, pour que ce soit clair.",
   "00c-temoignage": "Le témoignage de la semaine. Merci Silla pour ton témoignage ! C’est un plaisir de t’avoir avec nous. « Au fait, je suis propriétaire d’un studio dans une marina, en Guadeloupe. » Toi aussi, envoie-nous ton témoignage en réponse à ce mail. Chaque semaine, on en partage un.",
   "06-tiroir": "Partie 1. La question qu’on te pose à chaque Nwèl. Alors tu te dis que l’étape logique, c’est ta maison, et que le bien à louer viendra après. Le problème, c’est que cet « après » risque de ne jamais arriver. Si ta maison passe en premier, son crédit prend presque toute ta capacité d’emprunt. Et ton projet d’investir reste au fond du tiroir.",
   "07-qui-paie": "Partie 2. Ta maison et ton investissement ne pèsent pas pareil sur ton crédit. Oublie un instant le prix d’achat. Ce qui compte, c’est qui rembourse le crédit, mois après mois. Pour ta maison, c’est ton salaire qui rembourse la mensualité. Pour ton bien loué, c’est le loyer de ton locataire qui rembourse le crédit.",
   "08-banque": "La banque additionne tout ce que tu rembourses chaque mois. Et ce total ne doit pas dépasser 35 % de tes revenus. Pour ta maison, toute la mensualité pèse sur ton plafond. Pour ton bien loué, la banque ajoute 70 % du loyer à tes revenus. Avec la location, ton plafond est beaucoup moins entamé, et il te reste de la place pour la suite.",
   "09-ordre": "Mais attention, cet ordre ne convient pas à tout le monde. Si ta famille a besoin de stabilité maintenant, ou si ton loyer te coûte déjà trop cher, commence par ta maison. L’idée, c’est de choisir l’ordre, pas de le subir.",
   "10-etape1": "Partie 3. Ta méthode en 4 étapes pour investir avant d’acheter ta maison. Étape 1, sépare les deux projets dans ta tête. Ta maison se choisit avec ton cœur : la vue, ton quartier et la place pour les enfants. Ton investissement, avec une calculette : là où les locataires veulent vivre, près de l’emploi et des écoles. Et ce n’est pas toujours dans ta commune.",
   "11-etape2": "Étape 2, fais le calcul de la banque avant d’aller la voir. Ton maximum : revenus nets × 35 %. Maison d’abord : maximum moins la mensualité de la maison, égale ce qui reste. Location d’abord : revenus plus 70 % du loyer, × 35 %, moins la mensualité du bien, égale ce qui reste. Tu vois tout de suite quel ordre te laisse de la place pour ton deuxième projet.",
   "12-etape3": "Étape 3, choisis un premier bien qui se paie tout seul. Le loyer doit couvrir tout ce que le bien coûte : le crédit, les charges, la taxe foncière, l’assurance et les mois sans locataire. Sinon, c’est ton salaire qui complète chaque mois. Tu vis loin ? Une procuration chez le notaire permet à quelqu’un de signer pour toi, et un professionnel de confiance fait les visites.",
   "13-etape4": "Étape 4, prépare déjà le deuxième achat. Une fois ton premier bien loué, garde une copie de chaque quittance et tes relevés de compte. Après quelques mois de loyers réguliers, ce dossier prouve à ta banque que ton projet tient la route. Et le prêt à taux zéro reste possible. Il demande de ne pas avoir été propriétaire de ta résidence principale depuis 2 ans, et ton logement loué ne compte pas pour cette condition. Fais quand même confirmer ton cas par ta banque.",
   "14-johan": "Partie 4. L’exemple chiffré, pour que ce soit clair. Prenons Johan. Il vit dans l’Hexagone et hésite entre deux chemins. Acheter d’abord sa maison, ou d’abord un T3 en Guadeloupe à louer. Il gagne 2 800 € nets par mois, paie 900 € de loyer, et sa future maison lui coûterait 950 € par mois. Exemple fictif aux chiffres ronds, pas des prix de marché.",
   "15-t3": "Ce T3, Johan l’a choisi pour qu’il se paie entièrement. Chaque mois, 800 € de loyer, moins 600 € de crédit, moins 150 € de charges, taxe foncière et assurance : il reste 50 € de marge pour les mois sans locataire. Reste à voir ce que la banque lui prêtera ensuite pour sa maison.",
   "16-deux-chemins": "Avec le T3, la banque ajoute 70 % du loyer, soit 560 €, à ses revenus. Elle compte donc 2 800 € + 560 € = 3 360 €. Ce que la banque laisse à Johan pour un nouveau crédit, chaque mois. Maison d’abord : 35 % de 2 800 € = 980 €, moins 950 € de maison, il reste 30 €. T3 loué d’abord : 35 % de 3 360 € = 1 176 €, moins 600 € de T3, il reste 576 €. Dans le premier cas, la porte reste fermée pendant des années. Dans le second, Johan garde de quoi financer une bonne partie de sa maison.",
   "17-chute": "Investir d’abord a aussi ses contraintes. Johan paie toujours son loyer, il gère un locataire, et ses loyers sont imposables. Mais il avance sur ses deux projets au lieu d’en sacrifier un. Ta maison, tu l’achèteras. Simplement, pas en premier.",
   "18-mentorat": FIXE_MENT + "Ciao, et bon Nwèl !",
   "19-coach": "P.S. Mission de coach. Si ton patrimoine locatif atteint au moins 500 000 €, ton expérience peut aider d’autres investisseurs à passer cette étape, avec MentorExpert Outsider School. Dans cette collaboration indépendante, Outsider School t’apporte les clients à accompagner, sa méthode et ses outils, de la formation continue et l’appui de l’équipe. Tu choisis ton rythme, et sur la page, une vidéo te présente la mission.",
  }),
 "161": dict(
  titre="Journal Débrouya #161",
  pre="« 2 % par mois, et j’ai déjà touché 3 fois. » Voici la question à poser avant de verser un euro.",
  ordre=["01-accroche", "00-bienvenue", "BTN_SUB", "00a-reseaux", "BTN_RES", "00b-programme", "00c-temoignage", "05-collegue", "06-rendement", "07-pyramide",
         "08-effondrement", "14-gerald", "15-bilan", "09-amf", "10-etape1", "11-etape2", "12-etape3", "13-etape4", "16-t2", "17-deux-chemins", "18-mentorat"],
  alt={
   "01-accroche": "Un ancien collègue t’envoie ce message sur WhatsApp : « Placement garanti, 2 % par mois. Places limitées jusqu’à dimanche. Moi, j’ai déjà touché 3 fois. » Et il a vraiment été payé. Alors, où est le piège ?",
   "00-bienvenue": "Will te dit « Bonne année, la famille ! ». Et bienvenue aux 29 nouveaux abonnés qui nous ont rejoints depuis la dernière édition ! Et si le contenu te plaît, partage-le, c’est comme ça que la communauté grandit.",
   "00a-reseaux": FIXE_RES,
   "00b-programme": "Au programme aujourd’hui. 1, où est le piège ? 2, ce que ce message a coûté à Gérald. 3, ta méthode en 4 étapes pour protéger ton épargne. 4, le même argent, dans un bien à louer.",
   "00c-temoignage": "Le témoignage de la semaine. Merci Christelle pour ton témoignage ! C’est un plaisir de t’avoir avec nous. « Bonjour, moi ça va. J’ai eu un retour de la banque, et après 5 mois d’attente, mon prêt a été accordé. Je suis en période de rétractation, et l’agent immobilier essaie de faire les signatures avec le notaire. » Toi aussi, envoie-nous ton témoignage en réponse à ce mail. Chaque semaine, on en partage un.",
   "05-collegue": "Partie 1. Où est le piège ? Ton collègue a versé 10 000 €. À 2 % par mois, il a déjà touché 3 fois 200 €. Mais d’où viennent ces 200 € ?",
   "06-rendement": "Quand un placement est sérieux, tu sais qui te paie, et pourquoi. Le loyer : ton locataire te paie pour habiter chez toi. Les intérêts du livret : la banque te paie parce qu’elle utilise ton argent.",
   "07-pyramide": "Mais quand personne ne t’explique d’où viennent les 2 %, ils viennent souvent des nouveaux inscrits. C’est sans doute avec leur argent que ton collègue a été payé. Les premiers encaissent, les suivants paient.",
   "08-effondrement": "Le jour où plus personne ne s’inscrit, tout s’effondre. Et les derniers entrés perdent leur argent. Voilà le piège. Quand tu entres, tu ne sais jamais si tu es parmi les derniers.",
   "14-gerald": "Partie 2. Ce que ce message a coûté à Gérald. Gérald, 45 ans, a reçu le même message que toi. Il avait 10 000 € d’épargne, et il a tout versé. Au début, tout va bien. Il touche 200 € par mois pendant 3 mois. Puis on lui réclame 1 000 € de frais pour récupérer son argent. Il paie, et le site disparaît. Exemple fictif aux chiffres ronds.",
   "15-bilan": "Ce que Gérald a perdu. Il a versé 10 000 € d’épargne et 1 000 € de frais. Il a reçu 3 fois 200 €, soit 600 €. Au final, il a perdu 10 400 €. Pourtant, une seule question aurait pu l’arrêter.",
   "09-amf": "Pas « combien ça rapporte ? », mais « d’où vient l’argent ? ». « Une promesse de rendement élevé et sans risque est toujours une arnaque ! », dit l’AMF, le gendarme de la Bourse.",
   "10-etape1": "Partie 3. Ta méthode en 4 étapes pour protéger ton épargne. Étape 1, demande d’où vient l’argent. « Concrètement, il gagne de l’argent comment, ce placement ? » « Euh… c’est un peu secret… » Si la personne esquive ou s’agace quand tu insistes, tu as ta réponse.",
   "11-etape2": "Étape 2, vérifie qui te le propose. Avant de verser un euro, cherche le nom exact de la société sur les listes noires de l’AMF, sur le registre ORIAS si c’est un conseiller, sur le registre REGAFI si c’est une banque ou un courtier en ligne. Attention, ces listes ne sont pas complètes, et des escrocs copient le nom de vraies sociétés. Au moindre doute, appelle AMF Épargne Info Service au 01 53 45 62 00.",
   "12-etape3": "Étape 3, ne décide jamais sous pression. Places limitées, jusqu’à dimanche. L’urgence sert à t’empêcher de vérifier. Un vrai placement sera encore là la semaine prochaine. Et si on te réclame des frais pour récupérer ton argent, ne paie pas. C’est ce qui a coûté 1 000 € de plus à Gérald.",
   "13-etape4": "Étape 4, mets ton épargne là où tout se vérifie. Un bien à louer n’a rien de magique. Mais tu sais d’où vient l’argent, et chaque chiffre se contrôle : le loyer du quartier, le crédit dans l’offre de prêt, les charges. Si le calcul ne tient pas, tu le vois avant de signer.",
   "16-t2": "Partie 4. Le même argent, dans un bien à louer. Avec ses 10 000 €, Gérald aurait pu payer les frais de notaire d’un T2. La banque lui aurait prêté le reste. Par mois, 450 € de crédit sur 25 ans et 130 € de charges, taxe foncière et assurance, soit 6 960 € par an. Le loyer de 650 € sur 11 mois rapporte 7 150 €. Il reste 190 € sur l’année, avant impôts. On compte 11 mois de loyer sur 12, pour prévoir un mois vide entre deux locataires. Exemple fictif aux chiffres ronds.",
   "17-deux-chemins": "Le placement miracle, moins 10 400 €. Le T2, plus 190 € par an et un bien à lui en 25 ans. Avant de verser un euro, demande toujours d’où vient l’argent.",
   "18-mentorat": FIXE_MENT + "Ciao, et bonne année !",
  }),
 "162": dict(
  titre="Journal Débrouya #162",
  pre="Louer ton appart chambre par chambre peut rapporter plus. À condition de faire le vrai calcul avant d’acheter.",
  ordre=["01-accroche", "00-bienvenue", "BTN_SUB", "00a-reseaux", "BTN_RES", "00b-programme", "00c-temoignage", "05-calcul", "06-qui-paie", "06b-depart", "07-comparer",
         "08-etape1", "09-etape2", "10-etape3", "11-etape4", "12-schoelcher", "13-famille", "14-colocation", "15-meubles", "16-chute", "17-mentorat"],
  alt={
   "01-accroche": "Ce T4 se loue 950 € à une famille. Ou 3 fois 450 € en colocation. « 400 € de plus par mois, le choix est vite fait ! » Pas si vite. Chacune des deux cache un piège que presque personne ne calcule.",
   "00-bienvenue": "Will te dit « Encore bonne année, la famille ! ». " + FIXE_BIENV,
   "00a-reseaux": FIXE_RES,
   "00b-programme": "Au programme aujourd’hui. 1, le calcul qui fait rêver. 2, chacune a son point faible. 3, ta méthode en 4 étapes pour une colocation qui rapporte vraiment. 4, l’exemple chiffré, pour que ce soit clair.",
   "00c-temoignage": FIXE_TEM,
   "05-calcul": "Partie 1. Le calcul qui fait rêver. Sur le papier, la colocation te rapporte 400 € de plus chaque mois, soit 4 800 € de plus par an. Mais une famille paie elle-même ce qu’en colocation, c’est toi qui paies : l’électricité, l’eau et internet, pour trois, et les meubles, avant même le premier colocataire. Et ce n’est que le premier piège. La famille, elle, a le sien.",
   "06-qui-paie": "Partie 2. Chacune a son point faible. Une famille reste souvent plusieurs années, mais tout ton loyer repose sur elle. Trois colocataires déménagent plus souvent, mais ton loyer repose sur trois personnes.",
   "06b-depart": "Le jour où quelqu’un s’en va. Quand un colocataire part, les deux autres continuent de payer. Il te reste 900 € par mois. Mais quand la famille part, tes 950 € s’arrêtent d’un coup, et rien ne rentre tant que tu n’as pas retrouvé de locataire.",
   "07-comparer": "Ne compare donc pas 950 € à 1 350 €, mais ce qu’il te reste vraiment à la fin de l’année, et le risque que tu prends. Bail commun ou bail par chambre ? On en a parlé dans l’édition de juillet.",
   "08-etape1": "Partie 3. Ta méthode en 4 étapes pour une colocation qui rapporte vraiment. Étape 1, mesure avant de faire ton offre. Avec un bail par chambre, au moins 9 m² et 20 m³ par chambre, sans compter le séjour. Un séjour et une cuisine assez grands pour trois. Idéalement, deux salles d’eau. Sinon, une chambre trop petite t’impose un bail commun, ou te coûte un loyer.",
   "09-etape2": "Étape 2, meuble selon la liste officielle. Un logement meublé doit contenir les équipements fixés par décret : lit et couette, volets ou rideaux, plaques, four ou micro-ondes, frigo avec congélateur, vaisselle, ustensiles, table et chaises, rangements, luminaires, matériel de ménage. Compte ce budget dès le départ, car tu le paies avant le premier loyer.",
   "10-etape3": "Étape 3, fixe un loyer charges comprises. Un forfait de charges, écrit dans le bail et payé avec le loyer, ne se régularise pas. Il doit rester raisonnable. Mais si trois clims font grimper la facture, c’est toi qui paies l’écart. Demande au vendeur ses factures passées.",
   "11-etape4": "Étape 4, compte un mois vide par chambre. Une famille reste souvent plus longtemps. Mais trois colocataires, ce sont trois départs possibles par an. Une famille : 1 mois vide, 950 € perdus. Une colocation : 3 mois vides de 450 €, soit 1 350 € perdus. Refais ton calcul avec ces mois vides. Si le bien se paie déjà seul loué à une famille, tu as un filet de sécurité, quelle que soit ton option.",
   "12-schoelcher": "Partie 4. L’exemple chiffré, pour que ce soit clair. Reprenons ce T4 à Schœlcher, en Martinique, et faisons le vrai calcul. Crédit, charges de copropriété, taxe foncière et assurance coûtent 850 € par mois, soit 10 200 € par an. Exemple fictif aux chiffres ronds, pas des prix de marché.",
   "13-famille": "Loué à une famille, 950 € fois 11 mois, 10 450 €, moins ce que coûte le bien, 10 200 €. Il reste 250 € sur l’année. Le bien se paie tout seul. Il rapporte peu, mais te laisse tranquille.",
   "14-colocation": "Loué en colocation, 3 fois 450 €. 1 350 € fois 12 mois, 16 200 €, moins 1 mois vide par chambre, 1 350 €, moins ce que coûte le bien, 10 200 €, moins l’électricité, l’eau et internet, 200 € par mois, 2 400 €. Il reste 2 250 € sur l’année.",
   "15-meubles": "Au lieu des 4 800 € espérés, la colocation rapporte 2 000 € de plus par an que la famille. Mais il faut d’abord avancer 6 000 € de meubles, remboursés en 3 ans par ce gain.",
   "16-chute": "Bref, la colocation rapporte plus, mais te demande du temps et 6 000 € d’avance. La famille rapporte moins, mais te laisse tranquille. Le bon choix, c’est celui dont tu as fait le vrai calcul, avec ton temps et ta trésorerie.",
   "17-mentorat": FIXE_MENT + "Ciao, et encore bonne année !",
  }),
 "163": dict(
  titre="Journal Débrouya #163",
  pre="Ton collègue roule en SUV neuf, toi tu mets de côté. Le plus riche des deux n’est pas celui qu’on croit.",
  ordre=["01-accroche", "00-bienvenue", "BTN_SUB", "00a-reseaux", "BTN_RES", "00b-programme", "00c-temoignage", "06-vitrine", "07-millionnaires", "08-calcul", "09-un-an",
         "10-deux-choix", "11-cinq-ans", "12-t2", "13-etape1", "14-etape2", "15-etape3", "16-etape4", "17-chute", "18-mentorat"],
  alt={
   "01-accroche": "Lundi matin, tout le monde félicite ton collègue Yannick pour son SUV neuf : « Bravo, Yannick ! ». Toi, ta voiture a 9 ans, tu mets 470 € de côté par mois et tu vises un premier bien à louer. Lequel de vous deux est le plus riche ?",
   "00-bienvenue": "Will te dit « Salut la famille ! ». " + FIXE_BIENV,
   "00a-reseaux": FIXE_RES,
   "00b-programme": "Au programme aujourd’hui. 1, lequel de vous deux est le plus riche ? 2, ce que ça coûte d’avoir l’air riche, en 5 ans. 3, ta méthode en 4 étapes pour mesurer ta vraie richesse. 4, ce que tu dois faire ce soir.",
   "00c-temoignage": FIXE_TEM,
   "06-vitrine": "Partie 1. Lequel de vous deux est le plus riche ? Yannick pose devant son SUV neuf, acheté 25 000 €. Presque tout le monde répondrait Yannick. Pourtant, cette carrosserie montre seulement ce qu’il a dépensé. Pas ce qu’il possède vraiment.",
   "07-millionnaires": "D’ailleurs, les vrais riches se remarquent rarement. En 1996, les chercheurs américains Stanley et Danko ont enquêté sur des millionnaires. La plupart vivaient en dessous de leurs moyens, dans un quartier ordinaire, avec une voiture rarement neuve.",
   "08-calcul": "Alors comment mesurer qui est vraiment riche ? Un seul calcul te donne la réponse. Ce que tu possèdes, moins ce que tu dois encore, égale ton patrimoine net.",
   "09-un-an": "Appliquons ce calcul à Yannick. Une voiture neuve perd environ 20 % de sa valeur dès la première année. Le SUV de Yannick, au bout d’un an : il vaut 20 000 €, il reste 20 500 € à rembourser. Ce que le SUV pèse dans son patrimoine : moins 500 €. Et sur 5 ans, l’écart avec toi se creuse encore.",
   "10-deux-choix": "Partie 2. Ce que ça coûte d’avoir l’air riche, en 5 ans. Imaginons que Yannick et toi gagniez le même salaire. Yannick signe un crédit de 25 000 € à 5 % et rembourse 470 € par mois pendant 5 ans. Toi, tu mets 470 € de côté chaque mois et tu gardes ta voiture, avec 1 000 € par an de réparations. Exemple fictif aux chiffres ronds.",
   "11-cinq-ans": "Cinq ans plus tard, voici les comptes. Yannick a remboursé 28 200 €, et il lui reste un SUV qui vaut 12 500 €. Toi, tu as épargné 28 200 €, moins 5 000 € de réparations : il te reste 23 200 €, plus ta voiture, pour ton projet T2.",
   "12-t2": "Avec ces 23 200 €, tu paies les frais de notaire et une bonne partie de ton apport pour ton T2. Une belle voiture n’est pas un crime. Le piège, c’est de dépenser pour paraître.",
   "13-etape1": "Partie 3. Ta méthode en 4 étapes pour mesurer ta vraie richesse. Étape 1, calcule ton patrimoine net. Prends une feuille et trace deux colonnes. Remplis-les honnêtement. Ce que tu as : épargne, logement, voiture, à leur valeur de revente. Moins ce que tu dois : crédit immobilier, crédit auto, prêts à la consommation, découvert. Puis fais la soustraction. Même négatif, ce chiffre est ton point de départ.",
   "14-etape2": "Étape 2, pose-toi une question avant un gros achat. Une fois ton chiffre connu, protège-le. « Je l’achète pour moi, ou pour qu’on me voie ? » Si c’est pour toi, achète sans culpabiliser. Si c’est pour le regard des autres, attends un mois avant de décider.",
   "15-etape3": "Étape 3, garde un budget plaisir. Car se priver de tout ne tient jamais longtemps. Fixe donc à l’avance une somme chaque mois pour profiter sans te justifier. Le reste financera ton projet.",
   "16-etape4": "Étape 4, refais ton calcul chaque mois de janvier. Compare-le à celui de l’an dernier, et tu sais tout de suite si tu avances. C’est lui, pas la voiture de ton collègue, qui mesure ta richesse.",
   "17-chute": "Partie 4. Ce que tu dois faire ce soir. Prends 15 minutes pour faire ton calcul. Puis note dans ton agenda de le refaire l’an prochain. Avoir l’air riche, ça se voit sur le parking. Être riche, ça ne fait pas de bruit.",
   "18-mentorat": FIXE_MENT + "Ciao !",
  }),
 "164": dict(
  titre="Journal Débrouya #164",
  pre="Quatre ans sans un souci, puis un préavis. Voici ce que son départ te coûte, et comment garder ton bon locataire.",
  ordre=["01-accroche", "00-bienvenue", "BTN_SUB", "00a-reseaux", "BTN_RES", "00b-programme", "00c-temoignage", "06-departs", "07-silence", "08-la-loi", "09-t2",
         "10-deux-chemins", "11-ecart", "12-etape1", "13-etape2", "14-etape3", "15-etape4", "16-chute", "17-mentorat"],
  alt={
   "01-accroche": "Depuis 4 ans, tu as le locataire idéal. Discret, soigneux, jamais un souci. Ce matin, il t’écrit : « Bonjour, je tenais à vous prévenir que je vais quitter le logement. Je vous envoie mon préavis cette semaine. » Pourquoi un si bon locataire s’en va-t-il ?",
   "00-bienvenue": "Will te dit « Salut la famille ! ». " + FIXE_BIENV,
   "00a-reseaux": FIXE_RES,
   "00b-programme": "Au programme aujourd’hui. 1, pourquoi ton meilleur locataire s’en va. 2, ce que son départ te coûte vraiment. 3, ta méthode en 4 étapes pour garder un bon locataire. 4, ce que tu dois faire cette semaine.",
   "00c-temoignage": FIXE_TEM,
   "06-departs": "Partie 1. Pourquoi ton meilleur locataire s’en va. Commençons par une évidence. Un locataire peut partir pour des raisons qui n’ont rien à voir avec toi : une mutation, il achète sa maison, un bébé en route.",
   "07-silence": "Mais d’autres départs mûrissent en silence : un chauffe-eau en panne, signalé trois fois, des messages sans réponse pendant des semaines, une grosse hausse de loyer au renouvellement du bail. Il paie, il patiente des mois, puis il visite ailleurs.",
   "08-la-loi": "Or ce chauffe-eau en panne, c’est à toi de le remplacer. La loi l’impose. Ton locataire, lui, s’occupe seulement du petit entretien, comme le détartrage. Quand il part pour ça, ce n’est pas ton logement qu’il quitte. C’est toi.",
   "09-t2": "Partie 2. Ce que son départ te coûte vraiment. Ton T2 à Sainte-Luce. Chaque mois : 720 € de loyer, moins 500 € de crédit, moins 120 € de charges, taxe foncière et assurance. Ta marge : 100 € par mois, soit 1 200 € par an. Puis un jour, le chauffe-eau tombe en panne. Le remplacer coûte 700 €. Exemple fictif aux chiffres ronds.",
   "10-deux-chemins": "Tu répares tout de suite : 1 200 € de marge moins 700 € de chauffe-eau, bilan de ton année plus 500 €, et ton locataire reste. Tu laisses traîner, il part : 1 200 € de marge, moins 700 € de chauffe-eau, moins 720 € pour un mois sans loyer, moins 800 € de remise en état pour l’usure normale. Bilan de ton année : moins 1 020 €.",
   "11-ecart": "1 520 € d’écart. Un seul départ efface ton année entière, et te met dans le rouge. Et ce chiffre ne compte ni ton temps, ni les visites, ni le risque d’un locataire moins sérieux.",
   "12-etape1": "Partie 3. Ta méthode en 4 étapes pour garder un bon locataire. Étape 1, réponds vite, même sans solution. Un message court rassure plus qu’un long silence. Et garde une trace de chaque demande et de chaque réparation, avec la date. Ton locataire : « Bonjour, le chauffe-eau ne chauffe plus. » Toi, 10 minutes après : « Bien reçu, merci de me prévenir. Je cherche un artisan et je reviens vers vous demain. »",
   "13-etape2": "Étape 2, entretiens avant que ça casse. Fais le tour du logement une fois par an, et prévois un budget pour ce qui vieillit : le chauffe-eau, la clim, les joints de salle de bain, la peinture. Et fixe toujours la date des travaux avec ton locataire.",
   "14-etape3": "Étape 3, révise ton loyer un peu chaque année. Applique la petite révision annuelle prévue par ton bail, selon l’IRL, l’indice officiel des loyers. Ton locataire s’y attend, et tu n’auras jamais besoin d’une grosse hausse. Attention, si ton logement est classé F ou G au diagnostic énergétique (DPE), son loyer est gelé.",
   "15-etape4": "Étape 4, s’il part quand même, prépare la relève. Demande-lui pourquoi il part, pour mieux garder le suivant. Et si ton bail le prévoit, organise les visites pendant son préavis. Les visites, ce que dit la loi : des horaires fixés ensemble, 2 h maximum par jour ouvrable, jamais le dimanche ni un jour férié.",
   "16-chute": "Partie 4. Ce que tu dois faire cette semaine. N’attends pas son préavis. Écris-lui simplement pour lui demander si tout va bien dans le logement. Un bon locataire, ça ne se trouve pas deux fois. Ça se garde.",
   "17-mentorat": FIXE_MENT + "Ciao !",
  }),
 "165": dict(
  titre="Journal Débrouya #165",
  pre="Tu as posé une question sur un crédit, et toute la table s’est tue. Voici ce que ce silence te coûte.",
  ordre=["01-accroche", "00-bienvenue", "BTN_SUB", "00a-reseaux", "BTN_RES", "00b-programme", "00c-temoignage", "06-silence", "07-france", "08-terrasse", "09-cousine",
         "10-t2", "11-trois-fois", "12-phrase", "13-etape1", "14-etape2", "15-etape3", "16-etape4", "17-chute", "18-mentorat"],
  alt={
   "01-accroche": "Dimanche midi, chez ta mère. Tu veux acheter un T2 pour le mettre en location, et ta banque vient de t’envoyer son offre de crédit. Alors tu demandes conseil à ton oncle : « Et toi, tonton, ton crédit, tu l’avais négocié comment ? » Ta mère répond : « On ne parle pas d’argent à table. » Qu’est-ce que ta famille ne te dit pas ?",
   "00-bienvenue": "Will te dit « Salut la famille ! ». " + FIXE_BIENV,
   "00a-reseaux": FIXE_RES,
   "00b-programme": "Au programme aujourd’hui. 1, ce que ta famille ne te dit pas. 2, ce que ce silence vous coûte. 3, ta méthode en 4 étapes pour parler d’argent en famille. 4, ce que tu dois faire cette semaine.",
   "00c-temoignage": FIXE_TEM,
   "06-silence": "Partie 1. Ce que ta famille ne te dit pas. À table, si tu dis que tu gagnes bien ta vie, on croit que tu te vantes. Et si tu dis que c’est dur, on croit que tu te plains. Alors chacun finit par se taire.",
   "07-france": "Et ta famille est loin d’être la seule. Enfant, tu savais combien gagnaient tes parents ? Si c’est non, tu es comme 63 % des gens interrogés. Enquête nationale Flashs pour Ymanci, 2025.",
   "08-terrasse": "Mais après le repas, ton oncle te rejoint sur la terrasse. Et là, loin des autres, il se confie. « Moi, j’ai signé la première offre de ma banque, sans comparer. Je l’ai regretté. »",
   "09-cousine": "Il n’en avait jamais parlé à personne, parce qu’il avait honte. L’an dernier, ta cousine Mélissa est donc tombée dans le même piège. Et toi, tu allais les imiter. Ce que ta famille te cache, c’est rarement une fortune. C’est souvent une erreur.",
   "10-t2": "Partie 2. Ce que ce silence vous coûte. Reprenons ton T2. Pour l’acheter, tu dois emprunter 120 000 € sur 20 ans. Chaque mois, assurance comprise : 730 € avec l’offre de ta banque, 700 € avec une autre banque. L’écart : 30 €. 30 € par mois, ça paraît petit. Mais sur 20 ans, ça fait 7 200 €. Exemple fictif aux chiffres ronds.",
   "11-trois-fois": "Et pour faire simple, disons que ton oncle et ta cousine ont emprunté la même somme que toi, avec le même écart. La même erreur, trois fois : ton oncle Raymond, 7 200 €, ta cousine Mélissa, 7 200 €, toi, si personne ne te prévient, 7 200 €. Perdus pour la famille : 21 600 €.",
   "12-phrase": "Pourtant, il suffisait d’une phrase de ton oncle. « J’ai signé sans comparer. Ne fais pas comme moi. » Dite à temps à ta cousine, puis à toi, elle vous évitait de perdre 14 400 €. Et des phrases comme celle-là, tu peux en obtenir sans gêner personne.",
   "13-etape1": "Partie 3. Ta méthode en 4 étapes pour parler d’argent en famille. Étape 1, choisis un moment à deux. Car devant toute la famille, personne n’a envie d’avouer une erreur. Ta mère a donc un peu raison, laisse la table tranquille. Profite plutôt de la vaisselle, ou d’un trajet en voiture.",
   "14-etape2": "Étape 2, raconte d’abord ton histoire. Car quand tu te confies en premier, l’autre a moins peur d’être jugé. « Moi, j’ai failli signer la première offre de ma banque. Et toi, ça s’est passé comment ? »",
   "15-etape3": "Étape 3, demande une leçon, pas un montant. Combien ton oncle gagne, ça ne regarde que lui. Mais ce qu’il a appris peut te servir. Trois questions à lui poser : Si c’était à refaire, tu changerais quoi ? Qu’est-ce que personne ne t’avait expliqué ? Qu’est-ce que tu aurais dû demander à la banque ?",
   "16-etape4": "Étape 4, vérifie le conseil, puis transmets-le. Car les taux et les règles changent. Même donné avec le cœur, un conseil peut être dépassé. Contrôle-le sur un site officiel ou auprès d’un professionnel. Et s’il est toujours bon, passe-le à ton tour à un petit frère, à une nièce ou à tes enfants.",
   "17-chute": "Partie 4. Ce que tu dois faire cette semaine. Appelle quelqu’un de ta famille qui a déjà acheté un bien. Raconte-lui ton projet, puis demande-lui ce qu’il ferait autrement aujourd’hui. Une erreur qu’on cache, toute la famille la paie. Une erreur qu’on raconte, toute la famille y gagne.",
   "18-mentorat": FIXE_MENT + "Ciao !",
  }),
 "166": dict(
  titre="Journal Débrouya #166",
  pre="Ton mur est fini, mais ton voisin jure que tu l’as construit chez lui. Voici comment savoir qui a raison.",
  ordre=["01-accroche", "00-bienvenue", "BTN_SUB", "00a-reseaux", "BTN_RES", "00b-programme", "00c-temoignage", "06-cadastre", "07-bornage", "08-resultat", "09-demolition",
         "10-mur", "11-deux-chemins", "12-ecart", "13-etape1", "14-etape2", "15-etape3", "16-etape4", "17-chute", "18-mentorat"],
  alt={
   "01-accroche": "Tu veux construire un logement à louer sur ton terrain. Tu viens juste de finir le mur de clôture. Et là, ton voisin arrive, furieux. « Ton mur est chez moi ! » Pourtant, sur le plan du cadastre, le mur est bien chez toi. Qui de vous deux a raison ?",
   "00-bienvenue": "Will te dit « Salut la famille ! ». " + FIXE_BIENV,
   "00a-reseaux": FIXE_RES,
   "00b-programme": "Au programme aujourd’hui. 1, qui de vous deux a raison ? 2, ce que coûtent 20 centimètres. 3, ta méthode en 4 étapes pour connaître tes vraies limites. 4, ce que tu dois faire cette semaine.",
   "00c-temoignage": FIXE_TEM,
   "06-cadastre": "Partie 1. Qui de vous deux a raison ? Avec ton plan, impossible de le savoir. Le cadastre sert à calculer les impôts. Il montre à peu près la forme de ton terrain. Mais il ne fixe pas ses limites.",
   "07-bornage": "Pour trancher, il faut un bornage. Un géomètre-expert étudie vos actes de propriété, mesure sur place, puis pose des bornes entre les deux terrains. Ensuite, chaque voisin signe le procès-verbal, c’est-à-dire le document qui fixe la limite.",
   "08-resultat": "Vous demandez donc un bornage, et le résultat tombe. Ton mur est construit 20 centimètres trop loin. Il est donc entièrement chez ton voisin.",
   "09-demolition": "20 centimètres, ça paraît ridicule. Pourtant, ton voisin a le droit de demander la démolition en justice. Même pour quelques centimètres, et même si tu ne l’as pas fait exprès. Le cadastre te donne une idée. Le bornage te donne une limite.",
   "10-mur": "Partie 2. Ce que coûtent 20 centimètres. Ton mur t’a coûté 6 000 €. Maintenant, tu dois le démolir, puis le reconstruire au bon endroit. Le bornage, lui, coûte 1 200 €. Comme les voisins partagent en général les frais, ta part est de 600 €. Exemple fictif aux chiffres ronds.",
   "11-deux-chemins": "Tu fais borner avant de construire : 600 € pour ta part du bornage, 6 000 € pour le mur, au bon endroit. Tu paies 6 600 €. Tu construis d’abord : 6 000 € pour le mur, au mauvais endroit, 600 € pour ta part du bornage, 2 000 € pour la démolition, 6 000 € pour le mur, refait au bon endroit. Tu paies 14 600 €.",
   "12-ecart": "Ces 20 centimètres te coûtent donc 8 000 € de plus, sans compter l’avocat si l’affaire va au tribunal. Et encore, ce n’est qu’un mur. Imagine la même erreur avec un coin de ta maison. Tout ça se vérifie avant de poser la première pierre.",
   "13-etape1": "Partie 3. Ta méthode en 4 étapes pour connaître tes vraies limites. Étape 1, cherche si un bornage existe déjà. Car s’il a déjà été fait, tu n’as pas à en payer un deuxième. Où chercher : dans ton acte de propriété et ses annexes, auprès de ton notaire, sur geofoncier.fr, le site des géomètres-experts.",
   "14-etape2": "Étape 2, avant d’acheter, lis la promesse de vente. C’est le contrat que tu signes avant l’acte définitif. Pour un terrain où construire un logement, il doit dire si les dimensions viennent d’un bornage. Dans un lotissement, ce bornage est obligatoire. Ailleurs, il ne l’est pas. Demande alors au vendeur de le faire avant de t’engager.",
   "15-etape3": "Étape 3, fais borner avant de construire. Seul un géomètre-expert peut le faire. Compte entre 500 et 2 000 €, selon le terrain. Et une fois le procès-verbal signé par les deux voisins, plus personne ne peut contester la limite.",
   "16-etape4": "Étape 4, parle à ton voisin avant de te fâcher. Propose-lui un bornage à frais partagés, de préférence par lettre recommandée. S’il refuse, fais appel à un conciliateur de justice. C’est gratuit. Et si ça ne suffit pas, tu peux demander au tribunal d’imposer le bornage.",
   "17-chute": "Partie 4. Ce que tu dois faire cette semaine. Ressors ton acte de propriété et cherche le mot « bornage ». S’il n’y est pas, demande un devis à un géomètre-expert avant de construire quoi que ce soit. Un bornage, tu le paies une fois. Un mur mal placé, tu le paies deux fois.",
   "18-mentorat": FIXE_MENT + "Ciao !",
  }),
}[NUM]

def nb(s):
    s = s.replace(" ?", "&nbsp;?").replace(" !", "&nbsp;!").replace("« ", "«&nbsp;").replace(" »", "&nbsp;»").replace(" €", "&nbsp;€").replace(" %", "&nbsp;%")
    return re.sub(r"(\d) (?=[^\W\d_])", r"\1&nbsp;", s)
esc = lambda t: t.replace('"', "&quot;")
def img(n):
    f = n + ".jpg"
    src = BASE + f if BASE else "data:image/jpeg;base64," + base64.b64encode(open(f"{O}/{f}", "rb").read()).decode()
    return f'<img src="{src}" alt="{esc(ED["alt"][n])}" width="600" style="display:block;width:100%;max-width:600px;height:auto;border:0;margin:0;">'
def p(t, size=17, color=INK, align="left", mb=14):
    return f'<p style="margin:0 0 {mb}px 0;{F}font-size:{size}px;line-height:1.55;color:{color};text-align:{align};">{nb(t)}</p>'
def btn(label, href, bg, fg, border):
    return (f'<a href="{href}" target="_blank" style="display:inline-block;background:{bg};border:2px solid {border};color:{fg};text-decoration:none;'
            f'{F}font-size:16px;font-weight:bold;line-height:1.2;border-radius:30px;padding:12px 22px;margin:0 6px 10px 6px;">{label}</a>')
def social(label, href, icon):
    src = (ICONS + icon + ".png") if BASE else ("data:image/png;base64," + base64.b64encode(open("/home/claude/debrouya-assets/commun/" + icon + ".png", "rb").read()).decode())
    return (f'<a href="{href}" target="_blank" style="display:inline-block;background:#FFFFFF;border:2px solid {TEAL};color:{TEAL};text-decoration:none;'
            f'{F}font-size:16px;font-weight:bold;line-height:22px;border-radius:30px;padding:11px 20px 11px 16px;margin:0 6px 10px 6px;min-width:118px;text-align:center;">'
            f'<img src="{src}" width="22" height="22" alt="" style="display:inline-block;width:22px;height:22px;border:0;vertical-align:middle;margin:0 8px 2px 0;">'
            f'<span style="vertical-align:middle;">{label}</span></a>')
# boutons centrés : align + text-align en ligne + tableau centré (certaines messageries ignorent align seul)
CELL = lambda inner, pb: (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="{BG}" align="center" style="background:{BG};padding:0 8px {pb}px 8px;text-align:center;">'
                          f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr><td align="center" style="text-align:center;">{inner}</td></tr></table></td></tr></table>')
B = []
for n in ED["ordre"]:
    if n == "BTN_SUB": B.append(CELL(btn("Invite tes amis à&nbsp;s’abonner&nbsp;→", LINK_SUB, ORANGE, INK, INK), 4))
    elif n == "BTN_COACH": B.append(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="{PEACH}" align="center" style="background:{PEACH};padding:20px 16px 36px 16px;text-align:center;">'
             f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr><td align="center" style="text-align:center;">{btn("Découvrir la mission de coach&nbsp;→", "https://www.mouvementlyannaj.com/newsletter-devenir-coach/", ORANGE, INK, INK)}</td></tr></table></td></tr></table>')
    elif n == "BTN_RES": B.append(CELL(social("Instagram", LINK_IG, "instagram") + social("YouTube", LINK_YT, "youtube"), 18))
    else: B.append(img(n))
B.append(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#F4E6D2" align="center" style="background:#F4E6D2;padding:18px 20px 20px 20px;">'
         + p("Qu’as-tu pensé de cette édition ? Dis-le-nous en répondant à ce mail (on lit tout !).", size=15, align="center", mb=0) + '</td></tr></table>')
html = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>{ED["titre"]}</title></head>\n'
        f'<body style="margin:0;padding:0;background:{BG};">\n<!-- ===== DÉBUT DU BLOC À COLLER DANS LE BLOC HTML DE LEARNYBOX ===== -->\n'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{BG}" style="background:{BG};"><tr><td align="center" style="padding:0 0 30px 0;">\n'
        '<table role="presentation" align="center" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;margin:0 auto;"><tr><td>\n'
        f'<div style="display:none;font-size:1px;line-height:1px;color:{BG};max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;">{nb(ED["pre"])}{"&zwnj;&nbsp;" * 60}</div>\n'
        + "\n".join(B).replace("Dis-le-nous", '<span style="white-space:nowrap;">Dis-le-nous</span>')
        + '\n</td></tr></table></td></tr></table>\n<!-- ===== FIN DU BLOC ===== -->\n</body></html>\n')
if BASE:
    out = f"{D}/{NUM} - CODE À COLLER dans LearnyBox.html"; open(out, "w").write(html)
    print("HTML", len(html.encode()) // 1024, "Ko | images", html.count("<img"), "→", out)
else:
    async def pdf():
        async with async_playwright() as pw:
            br = await pw.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = await br.new_page(viewport={"width": 414, "height": 900})
            await pg.set_content(html, wait_until="load"); h = await pg.evaluate("document.documentElement.scrollHeight")
            await pg.pdf(path=f"{D}/{NUM} - Aperçu téléphone.pdf", width="414px", height=f"{h+2}px", page_ranges="1", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            await pg.screenshot(path=f"{D}/full.png", full_page=True)
            pg2 = await br.new_page(viewport={"width": 320, "height": 900}); await pg2.set_content(html, wait_until="load")
            await pg2.screenshot(path=f"{D}/full320.png", full_page=True); await br.close()
    asyncio.run(pdf()); print("PDF ok", h if False else "")
