# 📐 Guide de style : la série « Dans quelle classe sociale es-tu ? »

Analyse image par image des 7 vidéos de référence (coupes mesurées par ffmpeg, sous-titres lus
par OCR, couleurs échantillonnées au pixel, audio mesuré en LUFS et au spectrogramme).
Objectif : pouvoir refaire **exactement** ce rendu, puis l'appliquer à d'autres sujets.

> ⚠️ Ce n'est **pas** le style 3D Roblox du reste du dépôt : c'est une **animation 2D vectorielle
> « dessinée au crayon de couleur »**, façon infographie éducative / vulgarisation.

---

> **Synchro voix ↔ images : voir [REGLES_SYNCHRO.md](REGLES_SYNCHRO.md)** (calage automatique des mots, durées minimales, contrôle `--check`, planches `--qc`).

## 1. Fiche technique (mesurée)

| Paramètre | Valeur mesurée |
|---|---|
| Format | 9:16 vertical (source 576×1024, à produire en **1080×1920**) |
| Cadence | 30 i/s |
| Durée | **93 à 112 s** (moyenne ≈ 1 min 43) |
| Plans (vraies coupes de décor) | 25 à 37 par vidéo, **1 coupe toutes les 2,7–4,3 s** (médiane ≈ 3 s) |
| « Beats » visuels (un nouvel élément apparaît) | toutes les **0,8–1,5 s** : il se passe toujours quelque chose |
| Débit de parole | ≈ **2,1–2,4 mots affichés/s** (≈ 150–165 mots/min réels) |
| Pauses dans la voix | quasi aucune : 7 pauses > 0,12 s sur 106 s (≈ 0,3 s chacune) → voix **resserrée au montage** |
| Loudness finale | **−14,5 LUFS intégrés** (norme TikTok/Shorts), identique sur les 7 vidéos |
| Musique de fond | **aucune** (silences à −90 dB entre les phrases) |
| Effets sonores | courts, légers, **≈ 20–25 dB sous la voix** |
| Étalonnage | saturation moyenne 0,20–0,36, luminosité 0,47–0,69 : couleurs **pastel**, jamais criardes |

---

## 2. Concept de la série

* **Une série en 7 épisodes**, un par étage d'une **pyramide sociale** numérotée de 1 (extrême
  pauvreté, en bas) à 7 (le 1 %, au sommet).
* Chaque épisode = **une classe** décrite comme une « fiche » : revenus → métiers → logement →
  équipement → école → santé → vacances → la face cachée → la peur → le chiffre régional → la clé
  pour monter → appel à commenter + teaser de l'épisode suivant.
* Ton : **neutre, factuel, un peu dramatique**, tutoiement du spectateur (« Dans quelle classe
  sociale es-tu ? », « Tu connais quelqu'un qui s'en est sorti ? »).
* Ancrage géographique répété (« En Amérique latine… ») + **un chiffre choc** par vidéo
  (« le 1 % possède plus que les 90 % les moins riches », « 1 personne sur 4 », « +3 000 milliardaires »).

Ordre des références : v6 = niveau 1 (< 3 $/jour) · v5 = niveau 2 (< 8,30 $/jour) · v4 = niveau 3
(vulnérable) · v7 = niveau 4 (classe moyenne, > 17 $/jour) · v3 = niveau 5 (les 10 %) · v2 = niveau 6
(les riches héritiers) · v1 = niveau 7 (le 1 %).

---

## 3. Structure narrative (gabarit ≈ 230 mots)

| Temps | Bloc | Exemple tiré des références |
|---|---|---|
| 0–3 s | **HOOK** : la pyramide entière, la caméra monte/descend jusqu'au bon étage, titre « DANS QUELLE CLASSE SOCIALE ES-TU ? » mot par mot, puis « NIVEAU X » + étiquette géante | « LE 1 % » |
| 3–10 s | **Définition chiffrée** : revenu par jour / par mois / par personne, pièces de monnaie qui tombent, calendrier | « Moins de 8,30 $ par jour, environ 250 $ par mois » |
| 10–25 s | **Qui sont-ils ?** : métiers montrés côte à côte avec étiquettes | médecins, directeurs, avocats… |
| 25–50 s | **Check-list du quotidien** (1 objet = 1 plan) : logement, voiture/moto, électroménager, école, santé, vacances | « Un frigo, une machine à laver, une télé, le wifi » |
| ≈ 50 % | **PIVOT** introduit par une banderole : « Vu de l'extérieur… », « Mais attention… », « Mais la vérité dérange… » | « Vu de l'extérieur, tout va bien. En réalité, tout est payé à crédit. » |
| 50–75 % | **La fragilité / la peur** : licenciement, maladie, crise… éléments tamponnés « LICENCIÉ » en rouge, ombres menaçantes | « Un licenciement, une maladie… et en quelques mois, c'est le retour à la pauvreté » |
| 75–85 % | **Chiffre macro** sur fond nuit étoilée / globe / carte | « En Amérique latine, une personne sur trois en fait partie » |
| 85–95 % | **La clé pour monter** (1 ou 2 points numérotés) | « 1. Une éducation qui ouvre des portes. 2. Épargner avant le prochain coup dur » |
| 95–100 % | **CTA** : retour sur la pyramide, question en banderole (« DIS-LE EN COMMENTAIRE »), bouton **ABONNE-TOI** cliqué par une main, teaser « Pour la prochaine classe sociale… » / « Le dernier chapitre : LE 1 % » | |

Règles d'écriture : phrases très courtes (5–12 mots), une idée = un plan, beaucoup de
**listes de trois**, chiffres précis, aucune phrase moralisatrice avant le pivot, une phrase
« punchline » qui conclut chaque bloc (« C'est pour ça qu'on l'appelle vulnérable »).

---

## 4. Direction artistique

### 4.1 Le rendu « crayon de couleur »
* **Aplats de couleur** + **contour noir épais** (≈ 3 px à 576 px de large, soit ≈ 5–6 px en 1080)
  légèrement irrégulier, comme tracé à la main.
* **Texture de hachures diagonales** sur TOUTE l'image (fond, décor, personnages) : traits fins
  inclinés à ≈ 60–70°, opacité 15–25 %, blancs et sombres alternés → effet papier/crayon. C'est la
  signature n°1 du style. Elle est **fixe** (ne bouge pas avec la caméra).
* Pas d'ombres portées réalistes, pas de dégradés (sauf ciel nuit très léger).

### 4.2 Palette (échantillonnée)
| Usage | Hex |
|---|---|
| Ciel jour | `#A9CBE1` (fond `#BFD8EA`) |
| Mur intérieur vert pâle | `#DEEEDB` |
| Mur beige / crème | `#EFE6D2` |
| Parquet | `#BF8D63` |
| Rideaux / jaune accent | `#F4C950` / `#F2C542` |
| Bleu écran / mobilier | `#5891C4` |
| Peau (tons variés) | `#774731`, `#8A5A3C`, `#C68E5E` |
| T-shirts | sarcelle `#4AA69F`, orange `#F99B42`, violet `#8E6BC4`, bordeaux `#8E2F4A`, vert `#4E9A5A` |
| Pantalon | bleu marine `#2E3A66` |
| Joues | lilas `#9C8CC4` (cercles semi-transparents) |
| Fond « richesse » (salon du 1 %) | prune `#4A2A45` + lustres dorés |
| Fond « chiffre macro » | bleu nuit `#1F2A4A` + petites étoiles |
| Sous-titre mot-clé | jaune `#FFD21F` |
| Banderoles | rouge `#C8372D`, bleu `#2F5DA8`, vert `#2E8B57`, violet `#6B3FA0`, orange brique `#C8642D`, bleu nuit `#27365E` |

Chaque niveau de la pyramide a **sa couleur de sol** (1 = terre `#B08A62`, 2 = brique, 3 = beige,
4 = gris, 5 = vert pelouse, 6 = bleu-gris, 7 = jaune or) — on retrouve cette couleur dans les décors
de l'épisode.

### 4.3 Personnages
* Silhouette **simple et identique pour tous** : grosse tête ronde (≈ 35 % de la hauteur), corps
  rectangulaire arrondi, bras-bâtons avec petites mains rondes, jambes rectangulaires, chaussures
  ovales marron foncé.
* **Yeux énormes** : deux cercles blancs cerclés de noir, pupille noire ronde, regard face caméra.
  Petits sourcils traits (montent = surprise, descendent en V = inquiet, en /\ = triste).
* **Joues** : deux cercles lilas semi-transparents. Bouche = simple arc.
* Différenciation uniquement par : couleur de peau, coiffure (chignon, queue, chauve + lunettes,
  cheveux courts), couleur du T-shirt, accessoire (lunettes, casque de chantier, toque de diplômé,
  mallette, couronne dorée pour le 1 %).
* Personnages **toujours de face**, debout, au centre-bas du cadre (pieds à ≈ 90 % de la hauteur).
* Expressions utilisées : neutre souriant, inquiet, triste (yeux mi-clos), surpris, endormi (Zz),
  les yeux qui clignent.
* Foules = mêmes personnages miniatures alignés en grille, T-shirts de couleurs aléatoires ; les
  « autres » sont parfois **grisés** pour faire ressortir le héros en couleur.

### 4.4 Décors (catalogue)
Tous dessinés **de face, en élévation plate** (comme une scène de théâtre, sans perspective) :
pyramide à 7 étages · salon modeste (fenêtre à rideaux jaunes, télé, frigo, machine à laver) ·
chambre de fortune (matelas, cartons, mur de parpaings) · bidonville en tôles colorées · favela en
rangées de maisons briques · rue de ville colorée (immeubles pastel, route grise à pointillés) ·
bureau vitré avec skyline · maison de classe moyenne · villa moderne · temple/banque à colonnes avec
pelouse · salon prune à lustres du 1 % · salle de classe (tableau vert « 1+1=2 / A B C » + horloge) ·
université à colonnes · hôpital (croix rouge) · plage (parasol rouge, mer) · nuit étoilée + globe
terrestre · carte d'Amérique latine · chantier (échafaudage) · épicerie / stand « EMPANADAS ».

### 4.5 Objets-icônes (props)
Pièces « 1$ », billets en liasses, tirelire rose (avec ✕ rouge quand vide), enveloppe « SALAIRE »,
calendrier « MOIS 30 », horloge, compteur digital rouge « 23:40 », graphique en courbe/barres sur
chevalet, camembert, jauge de niveau d'études, contrat, titre de propriété tamponné « PAYÉ », tampon
rouge « LICENCIÉ », dominos qui tombent (SANTÉ / DETTES / REPAS / ÉCOLE / MAISON), coffre-fort, lingots,
échelle, tapis roulant, roue de hamster, sablier, bulle de pensée, point d'interrogation, ombres noires
aux yeux jaunes (menace / pouvoir caché).

---

## 5. Textes à l'écran (3 couches)

### 5.1 Sous-titre « karaoké » (un seul mot à la fois)
* **Un mot à la fois**, en MAJUSCULES, police **Montserrat Black / ExtraBold** (Poppins 800 en
  remplacement), sans ponctuation.
* Taille ≈ 5 % de la hauteur (≈ 95 px en 1920), centré, **position ≈ 84 % de la hauteur**
  (parfois 94 % quand le décor l'exige ; jamais sur le visage).
* **Code couleur** : mots-clés (noms, verbes forts, chiffres, adjectifs) en **jaune `#FFD21F`**,
  mots-outils (le, de, avec, pas, ils…) en **blanc** → ≈ 50 % / 50 %.
* Contour noir épais (≈ 8 px en 1080) + petite ombre portée noire décalée vers le bas.
* Apparition : *cut* sec, avec un micro « pop » (échelle 90 % → 100 % en 2–3 images).

### 5.2 Banderoles (rubans)
* Ruban horizontal avec **queues pliées en V** aux deux bouts, couleur vive (cf. palette), texte
  **blanc** majuscule Montserrat Bold, 2–3 % de hauteur, contour fin sombre.
* Légère **rotation de −3° à +3°**, placées en haut du cadre (≈ 8–45 % de la hauteur).
* Elles résument la phrase en cours (« UNE MOTO POUR LIVRER », « VU DE L'EXTÉRIEUR… »). Deux
  banderoles empilées de couleurs différentes = idée + précision.
* Animation : se **déroule depuis le centre** (largeur 0 → 105 % → 100 %) en ≈ 6 images.

### 5.3 Titres et chiffres
* Gros titres à mi-hauteur en **jaune contour noir** (« LES 10 % », « 2 VOITURES », « MOINS DE 8,30 $ »),
  ou en **rouge** pour le négatif (« FORTES INÉGALITÉS »), ou **vert** pour le positif (« LEUR ARGENT GROSSIT »).
* Chiffres dans des **cartouches noirs arrondis** à texte blanc (« 6 100 $ », « +3 000 », « +800 MILLIONS »).
* Petites étiquettes blanches contour noir sous les objets/personnages (« MÉDECIN », « LOCATION »,
  « ÉPARGNE »).
* Les « … » en fin de banderole créent le suspense avant le pivot.

---

## 6. Animation

Tout est **léger, rapide et élastique** — aucun mouvement de personnage complexe :

| Mouvement | Réglage |
|---|---|
| Apparition d'objet / personnage | **pop** : échelle 0 → 115 % → 100 %, 6–8 images, courbe *back-out* |
| Apparition en série (foule, pièces, couronnes) | pops **en cascade**, décalage 2–3 images, ligne par ligne |
| Banderole | déroulé horizontal 6 images + léger rebond |
| Disparition | coupe sèche (rarement un *pop* inverse) |
| Caméra dans un plan | **zoom avant très lent** (100 → 106 % sur la durée du plan) ou micro-panoramique |
| Hook / pyramide | **panoramique vertical rapide** (« whip ») du bas vers l'étage visé, puis zoom avant sur l'étage |
| Transition entre deux étages de la pyramide | glissement vertical (la pyramide défile) |
| Personnage | clignement des yeux toutes les 2–4 s, changement d'expression en *cut*, bras qui se lève (salut, pointer, montrer un objet) en 4 images, petit rebond quand il « parle » |
| Objets animés | pièces qui tombent, aiguille qui tourne, courbe qui se trace, barre de progression qui se remplit, dominos qui basculent, eau qui monte, ombre qui s'approche |
| Tampon | « LICENCIÉ » / « PAYÉ » : arrive grand (140 %) et s'écrase à 100 % en 3 images + micro-tremblement |
| Bouton ABONNE-TOI | apparaît en pop, main-curseur qui glisse et clique → bouton devient « ✓ ABONNÉ » gris |

---

## 7. Montage

* **Coupes franches** uniquement (pas de fondus), une coupe de décor toutes les ≈ 3 s, mais un
  **nouvel élément toutes les ≈ 1 s** à l'intérieur du plan (banderole, objet, étiquette, expression).
* Le changement de plan tombe **sur le mot-clé** prononcé (le mot jaune).
* **Rimes visuelles** : les décors reviennent (salon, temple, pyramide) pour que l'œil se repère ;
  la pyramide ouvre, coupe le milieu (rappel de l'étage) et ferme chaque vidéo.
* Les plans « chiffre macro » passent sur **fond nuit** pour créer une rupture.
* Fin en **boucle** : la dernière image (pyramide) ressemble à la première → rewatch.

---

## 8. Son

* **Voix off** française, posée et claire (style TTS haut de gamme type documentaire), hauteur
  médium (fondamentale mesurée ≈ 165–185 Hz),
  débit rapide, **montée de tension** sur les pivots ; silences coupés au montage (≤ 0,3 s).
* **Pas de musique.**
* **Effets sonores discrets, à −20 / −25 dB sous la voix** (mesuré au spectrogramme), toujours
  synchronisés sur une apparition :

| Événement | Son |
|---|---|
| Cascade d'éléments (foule, pièces) | petits « blip » montants en arpège (ding-ding-ding aigus ≈ 2–4 kHz) |
| Apparition d'une banderole / étiquette | « bloop » 2 notes (≈ 1,8 kHz puis 2,4 kHz) |
| Changement de décor important | *whoosh* grave court |
| Courbe qui monte, ascension | glissando montant (slide whistle / riser 300 → 800 Hz, ≈ 1 s) |
| Mise en avant (chiffre, titre) | « ding » tenu ≈ 1,4 kHz |
| Tampon / négatif | « thud » sourd + petit buzzer |
| Pièces | cliquetis de monnaie |
| Clic ABONNE-TOI | clic de souris |

* Mix final normalisé à **−14 LUFS** (pic −1 dBTP).

---

## 9. Réglages prêts à l'emploi

`docs/style_pyramide/style.json` contient la version machine de ce guide (sous-titres, couleurs,
rythme, niveau des SFX) au format des `style.json` du pipeline. Note : le moteur actuel du dépôt est
3D (Three.js) ; pour reproduire ce rendu 2D il faut un moteur de dessin 2D (hachures, pops, banderoles)
et l'ajout de la **coloration des mots-clés** dans `director/subtitles.py`.
