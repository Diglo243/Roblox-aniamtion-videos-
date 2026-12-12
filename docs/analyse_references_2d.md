# Analyse des vidéos de référence (format « Pourquoi c'est horrible de… ? »)

Références analysées (576×1024, 30 fps) :

| # | Sujet | Durée | Plans | Plan moyen | Plan médian |
|---|---|---|---|---|---|
| 1 | avoir les yeux hazel | 82,5 s | ~70 | 1,15 s | 1,13 s |
| 2 | naître le 21 juin | 194,6 s | ~96 | 2,0 s | 1,7 s |
| 3 | avoir ses règles | 122,3 s | ~57 | 2,1 s | 1,7 s |

Les coupes ont été mesurées par détection de changement de plan (ffmpeg `scdet`), et les voix off transcrites mot à mot (Whisper) pour étudier la synchronisation texte/image.

## 1. Structure narrative (identique dans les trois vidéos)

1. **Accroche (0–2 s)** : « Pourquoi c'est horrible de/d'… ? », en gros plan sur le héros dans la situation-type (bébé au calendrier, élève choquée, visage en très gros plan).
2. **Vie racontée à la 2ᵉ personne (« tu »), par âges** : maternelle/CP → collège → lycée/16 ans → 18 ans → travail. Chaque âge est **un gag complet** (situation, échec, réaction) et s'annonce par une étiquette ou un tableau (« CP », « COLLÈGE », « CE1 », « 18 ANS », « MAIRIE »).
3. **Escalade comique** : chaque nouvel âge empire la situation précédente (« Du coup… », « Sauf qu'en… »).
4. **Révélation factuelle** (souvent un plan graphique sur fond uni) : « dans un œil il n'y a aucun pigment vert… », « la fête de la musique existe depuis 1982 », « une femme sur dix… ».
5. **Retournement final + rappel** d'un élément du début (le crayon du CP, « c'est pour toi », « les règles c'est les règles »).
6. **Question au spectateur** : « Et toi, … ? » (appel au commentaire).

## 2. Identité graphique

* **Personnages** : tête énorme et ronde (≈ 1,25 × la largeur du torse, ≈ 1/3 de la hauteur totale), torse en trapèze arrondi, bras en « capsules » qui pendent le long du corps et se terminent par une main ronde sans doigts, jambes droites et courtes, chaussures en demi-ovales.
* **Visage** : deux yeux noirs ovales avec un reflet blanc, des cils (2 traits) chez les filles, un petit nez en « c », une bouche simple, des **joues roses** permanentes, des sourcils fins qui portent l'expression. Les cheveux forment une « calotte » qui couvre le haut du crâne (raie, frange, chignons, couettes, tresses).
* **Trait** : contour **noir/brun très foncé, épais et uniforme** autour de chaque forme. Aplats sans dégradés, ombre légère sur un côté du torse.
* **Couleurs** : pastels saturés (vert d'eau, jaune paille, rose, lilas, bleu ciel) pour les décors, couleurs franches pour les vêtements. Chaque héros garde **une couleur signature** (vert pour 1, orange pour 2, sarcelle pour 3) d'un âge à l'autre.
* **Décors** : très détaillés mais en aplats (papier peint à motifs, lambris, carrelage, parquet, tableau vert, affiches, guirlandes de fanions, fenêtres avec nuages). Le **flou d'arrière-plan** est fréquent sur les plans rapprochés (effet de profondeur de champ).
* **Objets** : même trait épais (gâteau, serviette, passeport, crayons, enceinte…). Les objets importants passent en **insert plein cadre** sur un fond uni ou une surface (bureau, mur).

## 3. Mise en scène et animation

* Les personnages sont **toujours en mouvement**, de façon discrète (respiration, clignement des yeux) ou franche : marcher, pointer, lever la main, tendre un objet, s'asseoir, sursauter, se retourner, rire, pleurer.
* **Chaque proposition de la phrase a son image** : « ton père ouvre la fenêtre (geste) → te prend dans ses bras (bébé dans les bras) → il te dit (gros plan qui parle) ».
* Les objets cités apparaissent **au mot près** (« le stylo troue le papier », « une serviette », « Bonne fête papa » écrit sur le gâteau).
* Les nombres et les dates deviennent du graphisme : calendrier « 21 JUIN », « DIMANCHE 20 », « 18 ANS », étiquettes « MARRON CLAIR ».
* Le **dialogue** est montré par des bulles ou par un gros plan du personnage qui parle (la bouche bouge).

## 4. Caméra et montage

* Grammaire de plans : **plan large** d'installation → **plan moyen** (taille) → **gros plan** visage pour la réaction → **insert** objet.
* Mouvement permanent : **lent zoom avant** sur presque tous les plans, **zoom-punch** sur le mot fort, léger tremblement sur les chocs.
* Transitions : majoritairement **coupe sèche** sur un mot ; quelques fondus très courts (≈ 0,15 s) et un « whip » flou.
* Rythme : 1,1 s par plan (réf. 1) à 1,7 s (réf. 2 et 3). Aucun plan fixe au-delà de ~3 s.

## 5. Sous-titres

* Réf. 2 et 3 : **Poppins gras blanc**, casse normale avec ponctuation, **1 à 2 mots** à la fois, au centre de l'écran (≈ 60 % de la hauteur, sur la poitrine du personnage), fin contour et ombre portée.
* Réf. 1 : **majuscules très grasses**, contour noir épais, **mot-clé en jaune**, 2–3 mots, même position.
* Changement de groupe au rythme exact de la voix.

## 6. Ce que le pipeline 2D reproduit (`director2d/`)

| Élément de la référence | Implémentation |
|---|---|
| Personnages à grosse tête et contour épais | `engine/rig.js` : squelette articulé (épaules, coudes, hanches), 24 expressions, 14 coiffures, 10 styles de hauts, version enfant aux proportions propres, vue de dos |
| Gestuelle continue | `engine/anim.js` : 60 actions (pointer, écrire, découper, déchirer, manger, donner, poser, gratter la guitare, taper, scier, écraser…), cinématique inverse des mains, marche/course, clignements, bouche qui parle, sursauts |
| Objets au mot près | `engine/props.js` : objets tenus en main ou posés, animables (texte qui s'écrit, encre qui bave, tampon, gâteau écrasé, parchemin retourné…) |
| Décors détaillés | `engine/sets.js` : maternelle, classe, cuisine, cantine, salle de musique, scène de concert, bureau (jour/nuit), atelier Renaissance, fonds graphiques |
| Caméra | images clés, zoom lent, zoom-punch, tremblement, flou d'arrière-plan automatique sur les plans serrés |
| Graphismes | étiquettes, bulles, flèches, cercles, symboles (! ? colère, sueur, ampoule, POC), confettis, notes |
| Synchro voix | `align.py` (Whisper + alignement sur le script) ; dans `direction.py`, chaque coupe et chaque action est calée sur un mot (`"@mot"`) |
| Sous-titres | groupes de 1–2 mots calés sur la voix, style de la réf. 2/3 (le style de la réf. 1 s'obtient avec `upper=True, highlight=True, outline=14`) |
