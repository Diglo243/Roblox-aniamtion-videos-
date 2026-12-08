# DA « Recap 2D » — style de montage de référence

Mesuré sur 4 vidéos de référence (TikTok, 576×1024, 30 fps, 90–106 s). Planches : `ref_1..4.jpg`
(une image par plan), `montage_mot_a_mot.jpg` (4 s à 6 i/s), `cadre_type.png`.
Préréglage technique : `style.json` (dans ce dossier).

## Format & histoire
* **Vertical 9:16**, **90–105 s**, biographie / « lore » d'un personnage racontée à la 3e personne
  par une voix off FR rapide et dramatique : enfance → drame → ascension → trahison → fin amère.
* **Hook** dès la 1re seconde : la voix énonce un fait choc sur le personnage **sans le nommer**
  (le nom vient juste après), et l'image ouvre sur un **gros plan du visage** du personnage.
* **Fin systématique** : bulle blanche « 💬 QUEL PERSONNAGE ENSUITE ? » en haut + pastille rouge
  **ABONNE-TOI** en bas, sur un plan calme de nuit.

## Image
* **Illustration 2D cartoon**, personnages **chibi / grosse tête** (tête ≈ 1/3 du corps), visages
  caricaturaux très expressifs (rage, choc mains sur la tête, larmes, sourire en coin),
  contour fin foncé, ombrage doux. Personnage **toujours le même modèle** d'un plan à l'autre.
* **Décors en aplats vectoriels simples** (formes géométriques, pas de texture) : skyline violette au
  coucher de soleil avec palmiers, rue de maisons pastel + route à pointillés jaunes, ville de nuit
  (fenêtres jaunes, lune), cimetière (tombes R.I.P.), désert + caravane, intérieur bois sombre,
  prison (barreaux), banque/bâtiment à colonnes, campagne, carte stylisée.
* **Fonds « émotion »** : rouge sombre en vignette pour la colère / le piège, noir + douche de
  lumière pour « seul », or pour l'argent.
* **Objets-inserts plein cadre** : lettre manuscrite qui s'écrit, portrait encadré + bougies, écran
  de téléphone « Appel entrant… », écran TV « FLASH », dossier/checklist, logo FBI/FIB, carte,
  grille « wanted » de visages barrés de rouge.
* **Palette** : nuits bleu marine `#1B2340`, couchers violet→rose→orange `#5B3A8C → #E2557A → #F6A04D`,
  intérieurs brun `#3A2A22`, rouge drame `#6E1010`. Saturation moyenne ≈ 0,45, luminosité basse (≈ 0,29) :
  image plutôt sombre, le texte jaune ressort.
* **Composition** : sujet centré, pieds vers 85–90 % de la hauteur ; zone 68–78 % réservée au
  sous-titre ; tiers supérieur libre pour l'étiquette.

## Mouvement (dans le plan)
* **Lent push-in / dérive** continue (zoom ≈ 3–6 % par plan), parallaxe légère.
* Animation « motion design » : objets qui tombent (lettres, billets verts, éclats de verre), voiture
  qui entre en glissant, flocons/pluie, phares, scintillements, petit rebond des personnages.
* Pas de vrai jeu d'acteur : poses fixes + secousse, apparition « pop », bulles symboles (`!!!`, `#@!`, `?`).

## Montage
* **Coupe toutes les 1,4–2 s** (médiane 1,4–2,0 s, moyenne 1,8–2,7 s ; min ≈ 0,7 s ; max ≈ 4,9 s) →
  **22–32 coupes/min**. Coupes sèches, jamais de fondu.
* **Une idée = un plan** : chaque groupe nominal de la voix off a son illustration (nom → portrait,
  lieu → décor, objet → insert).
* Variation d'échelle d'un plan à l'autre : plan large décor → gros plan visage → insert objet.
* Retour d'un même décor/insert plusieurs fois dans la vidéo (motif : tombe, caravane, banque).

## Texte à l'écran (3 couches)
1. **Sous-titre** : MAJUSCULES, sans-serif extra-gras (Inter/Poppins Black), **jaune `#FFD21F`**,
   contour sombre fin + ombre portée, centré à **y ≈ 73 %**. **Mot par mot cumulatif** : la phrase se
   construit au rythme de la voix (« PENDANT » → « PENDANT NEUF » → « PENDANT NEUF ANS, »), puis
   repart à zéro tous les 2–4 mots. Ponctuation conservée.
2. **Étiquette contextuelle** (pastille arrondie, petite, en haut ~y 25–35 %) : texte blanc gras
   MAJUSCULES sur fond noir/marine avec liseré blanc fin — variantes liseré **jaune** (lieu/date :
   « 9 ANS », « LOS SANTOS »), **vert** (positif : « LIBÉRÉ », « +2 SURVIVANTS »), **rouge/rose**
   (danger : « LE FRAPPE »), **violet**. Apparition pop + légère flottaison.
3. **Tampon choc** : grand mot rouge `#D62828` sur rectangle blanc, incliné ±5°, entrée en
   « stamp » (échelle 1,4 → 1 + secousse) : « DÉJÀ MORT », « CRASH ! », « VIRÉ », « ACCUSÉ », « NON. »,
   « PIÈGE ». 1 tous les ~10–15 s, sur les retournements.

## Son — règle de la chaîne
* **Voix off seule** : ni musique de fond, ni effets sonores (même si les références en ont).
  La voix est seulement normalisée en volume (−14 LUFS) pour TikTok.

## Publication — règle de la chaîne
* Chaque vidéo est livrée avec **un titre + exactement 4 hashtags** (`TITLE`, `HASHTAGS` dans `direction.py`)
  → `output/publication.txt` à côté de la vidéo.
* Titre : court (< 60 caractères), accroche sur le retournement de l'histoire, 1 emoji max, sans spoiler la fin.
* Hashtags : 1 jeu/univers, 1 personnage, 1 large (#gta…), 1 format (#histoire, #lore…).
* Chaque vidéo est aussi livrée avec **un prompt de miniature TikTok** (`THUMB_PROMPT` dans `direction.py`, ajouté à `publication.txt`) :
  format 9:16 (1080×1920), même DA (cartoon 2D chibi, gros contours brun foncé, couleurs saturées, fond simple),
  visage du personnage en gros plan, son nom gravé en blanc gras MAJUSCULE au milieu du front (voir « Miniature TikTok » plus bas).

## Animation — règles anti-statique / anti-incohérence (depuis la vidéo n°3)
Le moteur anime désormais tout seul chaque personnage (respiration, balancement, bras qui bougent, tête qui penche) et
**joue l'émotion** : `joy` sautille, `rage` tremble, `shock` sursaute, `cry` sanglote, `think` penche la tête…
Chaque plan doit en plus contenir **au moins une action** :
* `acts=[dict(type=…, at=s, dur=s)]` : `jump`, `punch`, `wave`, `nod`, `raise` (bras en l'air), `fall` (tombe, `dir=±1`), `stomp`.
* `to=dict(x=…, at=…, dur=…)` : le personnage **marche** jusqu'à un point (jambes animées, se tourne dans le bon sens).
* `poseAt=[t, pose]` : changement de pose **fluide** ; `exprAt=[t, expr]` : changement d'expression ; `flipAt=t` : se retourne.
* `on="<id>"` : le personnage **suit un accessoire qui bouge** (bateau, voiture, capsule…) : il monte dedans, avance et tangue avec lui.
  Ex. bateau : `props=[dict(type="rowboat", id="boat", …, front=True)]` + `A("luffy", …, sit=True, on="boat")`.
* Caméra : si aucun `cam` n'est donné, chaque plan a automatiquement un zoom avant, arrière ou un travelling.

Contrôle qualité obligatoire avant le rendu final :
1. `python3 director/recap2d/build.py projects/<p> --stills` → `projects/<p>/check_sheet.jpg` (début / milieu / fin de **chaque** plan),
   à relire pour vérifier mouvement et continuité (personne qui flotte, objet qui part seul, personnage hors cadre…).
2. Les avertissements `LINT` doivent être corrigés (accessoire en mouvement sans passager, personnage assis sur rien,
   hors champ, plan long sans action). `--strict` bloque le rendu tant qu'il en reste.

## Miniature TikTok (depuis la vidéo Naruto)
* Le prompt `THUMB_PROMPT` décrit **seulement le visage du personnage en gros plan** (visage),
  avec **son nom gravé au milieu du front, en lettres blanches, grasses, en MAJUSCULES** (sur la plaque du bandeau si le personnage en porte un).
  Aucun autre texte (ni titre, ni nom sur la poitrine).
* **Aucun grand titre**, aucun texte au-dessus ou derrière sa tête, pas d'autre texte.
