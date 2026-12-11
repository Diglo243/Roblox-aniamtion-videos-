# edu3d — shorts éducatifs « simulation 3D » automatisés (9:16)

Script + voix off → vidéo verticale 1080×1920, 30 fps, H.264/AAC, dans le style des
références (`Et si… ?` simulés en 3D : herbe dense, animaux lisses type Blender, mots un par un,
pastilles noires à bord doré, cercles dorés, ✗ rouges / ✓ verts, transitions floues).

```
python3 edu3d/run.py projects/<nom>             # tout : align → plan → render → audio → assemble → qc
python3 edu3d/run.py projects/<nom> --preview   # rendu 3D en demi-résolution (brouillon rapide)
python3 edu3d/run.py projects/<nom> --from audio  # reprendre à une étape
python3 edu3d/reference.py refs/*.mp4           # mesurer des vidéos de référence -> assets/edu_style_profile.json
```

## Entrées (`projects/<nom>/input/`)

| fichier | rôle |
|---|---|
| `script.txt` | texte de la narration (FR ou EN), balises optionnelles ci-dessous |
| `voiceover.wav` (ou .mp3/.m4a) | voix off ; l'alignement mot à mot se fait sur ce fichier |
| `music*.mp3` (optionnel) | musique, placée 18–25 dB sous la voix |
| `assets/` (optionnel) | vrais rendus 3D (`trex_run_forest.mp4`…) ou modèles `*.glb` animés : ils remplacent le moteur procédural |
| `sfx/<nom>/*.wav` (optionnel) | vos propres bruitages (whoosh, impact, roar…) à la place des sons synthétisés |
| `config.json` (optionnel) | surcharge de `edu3d/config/default.json` |

### Balises du script
```
[BOX: | 8 TONNES]         pastille dorée (heure/jour/mois -> icône horloge animée)
[CIRCLE: ODORAT]          cercle doré + étiquette qui suit l'animal à l'écran
[X]   [CHECK]             croix rouge / coche verte au-dessus de l'animal
[SCENE: biome=forest time=golden species=wolf camera=orbit]
[SFX: roar]   [NOBOX]   [NOMARK]
```
Une balise placée après un point s'attache à la phrase qu'elle termine ; sinon, au mot qui suit.
Sans balise, les chiffres deviennent des pastilles et les mots « impossible / jamais / survit / parfait… »
déclenchent des ✗ / ✓ automatiquement (espacés d'au moins 6 s).

## Architecture

| étape | module | ce qu'elle fait |
|---|---|---|
| align | `director/audio_align.py` | horodatage de chaque mot (VAD + DP, ou Whisper si `WHISPER_MODEL`) |
| analyse | `script_analysis.py`, `lexicon.py` | phrases, espèces, habitats, actions, chiffres + unités, balises |
| plan | `planner.py` | découpe en plans de ~1,5 s, grammaire caméra (push, crash zoom, travelling, orbit, dolly zoom, contre-plongée…), transitions floues/flash, pastilles, overlays, cues son |
| assets | `assets.py` | associe une espèce à un clip ou un modèle GLB (`assets.json` : hauteur, longueur, type) |
| render | `render.js` + `engine/*.js` | Three.js image par image dans Chromium headless ; écrit aussi la position à l'écran de l'animal (`*.track.json`) |
| audio | `sound.py`, `mix.py`, `loudness.py` | voix normalisée à -16 LUFS, musique/ambiances/bruitages relatifs, ducking, SFX déplacés hors des phrases, limiteur true-peak -1 dBTP |
| assemble | `captions.py` + FFmpeg | sous-titres mot à mot (Nunito Black, y=0,743), pastilles, cercles/✗/✓ qui suivent l'animal, étalonnage, encodage |
| qc | `qc.py` | format, durée, synchro, loudness, true peak, écart musique/voix, masquage SFX, rythme, variété caméra, planche contact |

## Le moteur 3D (`engine/`)

* **Style lisse** (`lib.js: STYLE.smooth`) : normales lissées, tessellation dense, éclairage soleil + IBL doux,
  brume, profondeur de champ, herbe instanciée (~40 000 touffes) qui s'efface près de l'objectif.
* **Modèles GLB** : les modèles low-poly sont subdivisés (Loop ×2, `subdivide.js`, poids de squelette conservés)
  pour obtenir des formes rondes ; animations du fichier choisies selon l'action (Walk, Gallop, Attack, Eating, Idle, Death, Swim…).
* Bibliothèque fournie : `assets/library/models/quaternius/` (packs Quaternius, **CC0**) : renard, loup, chiens, cerf, élan,
  cheval, vache, taureau, âne, lama, T-rex, tricératops, vélociraptor, stégosaure, apatosaure, parasaurolophus,
  requin, baleine, dauphin, poissons, raie manta, grenouille, serpent, rat, araignée.
  Les autres espèces (lion, éléphant, girafe…) utilisent les animaux procéduraux du moteur ; pour un rendu
  identique aux références, ajoutez simplement `lion.glb` (animé) dans `input/assets/` ou `assets/library/`.
* Le moteur ne fabrique pas de 3D à partir d'images fixes : sans modèle ni clip, l'animal procédural est utilisé.

## Style
`config/default.json` = style des 5 références (mesuré avec `reference.py`, puis fusionné depuis
`assets/edu_style_profile.json`). `config/style_keywords.json` = ancien style (mots-clés seulement, grand cadre doré).
