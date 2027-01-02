# 🎬 Roblox 3D TikTok Director

Pipeline automatique qui transforme **un script + une voix off + une vidéo de référence** en une
vidéo narrative 3D de style Roblox, verticale 9:16, prête pour TikTok / Shorts / Reels.

```
projects/<mon_projet>/input/
    script.txt          ← le texte de l'histoire
    voiceover.mp3       ← la voix off (mp3, wav, m4a…)  — utilisée telle quelle, jamais modifiée
    reference.mp4       ← la vidéo modèle (mp4, mov, webm…)

python3 director/run.py projects/<mon_projet>

→ projects/<mon_projet>/output/final_tiktok_video.mp4   (1080×1920, 30 fps, H.264 High + AAC 192k)
→ output/<mon_projet>/final_tiktok_video.mp4            (copie)
```

## Ce que fait le pipeline

| Étape | Fichier | Rôle |
|---|---|---|
| 1. Analyse de la référence | `director/analyze_reference.py` | durée, détection de **chaque coupe** (liste des plans, durée moyenne/médiane, coupes/min, courbe de rythme), énergie de mouvement, **détection des sous-titres jaunes** (position verticale, taille, mots par sous-titre), colorimétrie, planche-contact `work/reference/contact_sheet.jpg` |
| 2. Analyse de la voix off | `director/audio_align.py` | durée exacte, détection des pauses (VAD), **alignement mot par mot** du script sur l'audio (programmation dynamique qui cale la ponctuation sur les silences ; Whisper utilisé automatiquement si un modèle local est fourni via `WHISPER_MODEL`) |
| 3. Découpage en plans | `director/storyboard.py` | personnages (narrateur « je », prénoms, rôles : mère, prof, policier…, foules, pronoms il/elle), lieux (14 décors), jour/nuit, actions, émotions, accessoires, effets ; chaque phrase → 1 à N plans calés sur le rythme de la référence, chaque sous-plan illustre **la proposition prononcée à ce moment** ; grammaire caméra par type de moment (hook, établissement, émotion, choc, dialogue, action, suspense, fin) |
| 4. Rendu 3D | `director/engine/*.js`, `director/render.js` | moteur Three.js rendu image par image dans Chromium headless (déterministe, 30 fps exacts), en parallèle |
| 5. Montage | `director/run.py`, `director/subtitles.py` | assemblage, étalonnage, **sous-titres jaunes contour noir épais** mot par mot (animation « pop »), voix off originale, encodage TikTok |
| 6. Contrôle qualité | `director/qc.py` | 9:16, 30 fps, codecs, synchro durée vidéo = durée voix off, absence d'images noires, toutes les phrases illustrées, cohérence du casting, rythme ; planche-contact du résultat `work/qc/contact_sheet.jpg` |

### Direction artistique (moteur 3D)
* **Personnages** style R6 : têtes cubiques arrondies, corps/bras/jambes géométriques, visages
  dessinés avec 16 expressions (joie, tristesse, pleurs, colère, choc, peur, amour, sommeil…),
  clignement des yeux, bouche synchronisée quand le personnage parle, 12 coiffures, tenues
  (costume, uniforme de police, blouse de médecin…), apparence **identique dans tous les plans**.
* **35+ animations** : marche, course, pleurs, choc, colère, peur, saut, fête, danse, salut,
  pointer, réfléchir, téléphone, câlin, coup, pousser, chute, dormir, assis, travailler sur
  ordinateur, rire, regarder autour, à genoux, se faufiler, donner…
* **14 décors** : rue résidentielle, centre-ville, devant la maison, école (extérieur), parc,
  forêt, plage, salon, chambre, cuisine, salle de classe, couloir à casiers, supermarché, hôpital —
  versions jour / coucher de soleil / nuit (lampadaires, fenêtres éclairées, étoiles).
* **Caméra** : plan d'établissement en grue, plan large, plan moyen en travelling avant, gros plan,
  très gros plan, crash-zoom, contre-plongée, plongée, orbite, travelling latéral, suivi,
  champ/contre-champ par-dessus l'épaule, plan à deux, plan hollandais ; caméra « à l'épaule »
  légère ; anti-collision (la caméra ne traverse jamais un mur ni ne se fait masquer par un meuble
  ou un autre personnage).
* **Effets** : flash, zoom-punch, tremblement, lignes de vitesse, vignettage sombre/rouge, pluie,
  confettis, billets, cœurs, étincelles, symboles au-dessus des têtes (! ? 💢 💧 Zz ★).

## La bande : personnages officiels de la chaîne

`assets/brand/cast.json` définit les personnages récurrents du compte (couleurs signature violet
`#7B3FE4`, orange `#FF7A1A`, jaune `#FFD23F`) :

| Personnage | Rôle | Signature |
|---|---|---|
| **Nino** | narrateur / héros | cheveux orange en pics, sweat violet à éclair jaune, baskets orange |
| **Lila** | meilleure amie | queue de cheval noire, lunettes, haut jaune à cœur, jupe violette |
| **Mamie Rose** | grand-mère | chignon blanc, lunettes, gilet rose à boutons dorés |
| **Max** | rival | mèche blonde, blouson noir à col rouge |
| **Papa Bruno** | père | casquette et chemise à carreaux verte, barbe |
| **Maman Sofia** | mère | carré brun, haut orange |
| **Pixel** | mascotte | chat orange au collier violet et grelot doré |

Le pipeline les applique **automatiquement** à chaque nouveau projet (`director/brand.py`) : le
narrateur « je » devient Nino (le prénom du script est conservé), les mères Maman Sofia, les pères
Papa Bruno, les grands-mères Mamie Rose, les rivaux / riches / brutes Max, les amies / sœurs Lila ;
Pixel fait une apparition dans le premier et le dernier plan. Un `appearance` dans le `cast.json`
d'un projet garde la priorité ; `"brand": false` dans `style.json` désactive la bande pour un projet.
Planche de référence : `assets/brand/brand_sheet.png`, fiches verticales : `assets/brand/cards/`
(régénérées avec `director/brand_sheet.py`).

### Style par défaut de la chaîne
`assets/brand/style.json` s'applique à **toutes** les vidéos (avant le `style.json` du projet) :
sous-titres mot par mot, police Poppins, blanc à contour noir, « HUSH » en majuscules, et un
montage nerveux (`max_shot_cut` : tout plan plus long que ~1,25 s est découpé automatiquement en
angles de couverture — plan rapproché, contre-angle — sans couper les animations).

## Réalisation dirigée (projets exigeants)

Pour une histoire très spécifique, le découpage automatique peut être remplacé par une liste de
plans écrite par le réalisateur, calée automatiquement sur la voix off :

* `projects/<p>/direction.py` → génère `direction.json` : pour chaque phrase du script, une liste de
  plans (`env`, `actors`, `crowd`, `camera`, `fx`, `worldProps`, `envOpts`, `sfx`), la coupe se faisant
  sur un mot (`"cut": "mot"`) ou au prorata (`"w"`).
* `projects/<p>/style.json` → corrections du style mesuré sur la référence (police, couleur, taille,
  position et mode mot-par-mot des sous-titres ; étalonnage ; volume des effets sonores).
* Effets spéciaux d'ombre : `shadow: {action, prop, lift}` (l'ombre fait autre chose que le
  personnage), `noShadow`, `shadowFrom` (l'ombre réapparaît), foules d'ombres seules (`shadowOnly`).
* Décors « ville colorée » : `town_plaza`, `shadow_wall`, `town_street`, `hills` (ville en
  contrebas, fissures, effondrement animé), `cave_entrance`, `cave`, `cross_section` (vue en coupe
  de la ville au-dessus du vide), `construction`, `school_new`.
* Effets sonores synthétisés (`director/sfx.py` : whoosh, grondement, craquement, boum, cloche,
  caisse, alarme, moteur, vent, battements de cœur, scintillement, foule…) mixés **à bas niveau**
  sous la voix (réglable via `sfx_gain_db`).

Exemples complets : `projects/ombre/`, `projects/foin/`, `projects/hush/` (adaptation plan par plan de
la référence : chaque phrase reprend les plans de la référence dans le même ordre, avec le même
cadrage, et leurs durées relatives — `FR()/HEAD()/BODY()` calculent la caméra à partir de la largeur
du sujet dans le cadre vertical).

## Ajuster le résultat

* `projects/<p>/cast.json` : noms, genre, rôle de chaque personnage, et optionnellement
  `"appearance"` (`skin`, `shirt`, `pants`, `shoes`, `hair: {style, color}`, `shirtDesign`,
  `sleeves`, `accessory`) pour imposer un look précis.
* `projects/<p>/work/storyboard.json` (+ `storyboard.txt` lisible) : chaque plan peut être modifié
  (décor, caméra, action, émotion, effets) puis relancé avec
  `python3 director/run.py projects/<p> --from render --keep-storyboard`
  (seuls les plans modifiés sont re-rendus).

## Installation

```
./setup.sh          # npm (three, polices), playwright/chromium, numpy/pillow/fonttools
```
Dépendances : Node ≥ 18, Python ≥ 3.10, FFmpeg avec libx264 + libass.

Blender n'est pas utilisé : sans GPU, un rendu Cycles d'une minute de vidéo 1080×1920 prendrait
des heures ; le moteur Three.js produit la même esthétique « Roblox » en quelques minutes sur CPU.

## Style « bonshommes » 2D (parchemin, main qui dessine)

Style par défaut de la chaîne : **cahier d'écolier** (voir `CLAUDE.md`), réglé dans `director/doodle/style.json` ; un `projects/<nom>/style.json` peut le surcharger. Aperçu : `projects/style_demo`.

Second moteur, indépendant de la 3D : `director/doodle/` (canvas 2D, 1080×1920, 30 fps).

* `lib.js` : bonshommes articulés, expressions, objets vectoriels, main qui trace, mascotte « le Papier »
* `engine.js` : fond, caméra, teinte nuit, carton titre, sous-titres jaunes mot à mot
* caméra : `ZM` (zooms sur les temps forts), `PORTALS`/`INNER` (plongée dans une tête ou un écran, puis sortie)
* `audio.py` : bruitages discrets sous la voix ; musique désactivée par défaut
* `projects/<nom>/scenes.js` : mise en scène calée sur la voix (exemple : `projects/adulte`)

```
python3 director/doodle/captions.py whisper.json projects/<nom>/input/script.txt projects/<nom>/words.json
director/doodle/make.sh projects/<nom>      # → output/<nom>/final_tiktok_video.mp4
```

## Format « Bite Test » (`director/bite/`)

Épisodes sans voix off : des mâchoires mordent des objets de plus en plus durs. Tout est dessiné en code et les
bruitages sont synthétisés. `heads.js` = personnages, `items.js` = objets, `engine.js` = gestes, dégâts et tableau de bord,
`sfx.py` = son (numpy + scipy). Un épisode est un simple `projects/<nom>/episode.js` (liste des mâchoires, des objets et,
pour chaque cran, l'image de début et celle de la morsure). Rendu : `director/bite/make.sh projects/morsure en` (ou `fr`) ;
images de contrôle : `node director/bite/render.js projects/morsure <dossier> --stills 18,205,268`.

### Format « Claw Test » (`director/claw/`)
Même principe avec des griffes : `beasts.js` (bêtes), `items.js` (objets découpés en tranches), `engine.js` (gestes ; la
chronologie est calculée à partir de `stop`, l'objet qui casse les griffes de chaque bête). Réutilise `draw.js`, `parts.js`,
`render.js` et `synth.py` de `director/bite/`. Rendu : `director/claw/make.sh projects/claws en`.

### Format « Headbutt Test » (`director/ram/`)
Coups de tête : `beasts.js` (têtes, point d'impact `k`, angle de charge `r`), `items.js` (point d'impact `rx`/`iy`), `engine.js`
(charges, fissures et morceaux partageant la même géométrie, finale du poussin). Rendu : `director/ram/make.sh projects/headbutt en`.

### Format « Lava Teeth » (`director/lava/`)
Dents de lave : l'objet fond (`melt`), les dents refroidissent (`heat`) puis s'effritent. `TOOTHFX` (dans `bite/parts.js`) change la
matière des dents. Objets dans `items.js` (`drip` = couleur fondue). Rendu : `director/lava/make.sh projects/lava en`.

### Format « Tail Test » (`director/tail/`)
Coups de queue : queue articulée (`spine`, `tail`), objets envoyés au loin ou brisés (`brk` dans `items.js`), finale du bus qui
retombe. Rendu : `director/tail/make.sh projects/tails en`.

### Format « Stomach Test » (`director/acid/`)
Estomacs vus en coupe : lancer, œsophage (`GUL`), dissolution par trous d'acide (`eaten`), rot si c'est trop dur, finale en statue
d'or. Objets : `c0` (centre), `size`, `goo`. Rendu : `director/acid/make.sh projects/stomach en`.

### Format « Tongue Test » (`director/tongue/`)
Langues-élastiques (`drawTongue`, tension), objets avalés (`rx`/`iy` = point de collage), claque en retour si c'est trop lourd, finale
où le caméléon lèche l'écran et aspire la caméra (boucle). Rendu : `director/tongue/make.sh projects/tongues en`.

### Format « Explain » (`director/explain/`)
Explications sans paroles : `core.js` (scènes, caméra `cam`, passages en loupe `IRIS`, petits visages), un `episode.js` par sujet
(`SCENES`, `IRIS`, `SND`, `END`), `sfx.py` (bibliothèque de bruitages par nom). Rendu : `director/explain/make.sh projects/onion`.

### « Claw Test », épisode 2 (`director/claw2/`)
Suite de la vidéo la plus vue : même moteur (`claw/engine.js`), nouvelles bêtes et nouveaux objets. Un épisode peut définir `FIN` (finale
propre : durée, patte, titre, dessins). Rendu : `director/claw2/make.sh projects/claws2 en`.
