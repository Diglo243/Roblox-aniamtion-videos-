# fable2d : fables animées 2D au style des vidéos de référence

Ce module est un moteur d'animation **2D vectorielle**, séparé du pipeline 3D `director/`. Il
reproduit le style des fables TikTok de référence : une scène-théâtre vue de profil qui se
transforme sur place, des personnages qui bougent sans arrêt, des signes qui apparaissent
(! ? étiquettes rouges, compteurs, bulles), une lumière qui raconte l'émotion, et des
sous-titres qui se construisent mot à mot avec les mots-clés en jaune.
L'analyse complète des références se trouve dans [`STYLE.md`](STYLE.md).

```
projects2d/<projet>/
    script.txt        ← le texte. *mots-clés* en jaune, « répliques » en italique, ligne vide = pause
    direction.js      ← la mise en scène, phrase par phrase, calée sur les mots de la voix off
    input/voiceover.mp3   (facultatif : sinon une voix française est synthétisée avec Piper)

python3 fable2d/make.py projects2d/<projet>                 # voix → alignement → rendu → son → vidéo
python3 fable2d/make.py projects2d/<projet> --from render   # garde la voix, relance le rendu
python3 fable2d/make.py projects2d/<projet> --stills 3,12.5 # aperçu rapide de quelques instants

→ projects2d/<projet>/output/final_tiktok_video.mp4   (1080×1920, 30 fps, H.264 + AAC, -14 LUFS)
→ projects2d/<projet>/work/contact_sheet.jpg            (planche de contrôle)
```

## Étapes

| Étape | Fichier | Rôle |
|---|---|---|
| Voix | `voice.py` | Utilise la voix off fournie telle quelle, sinon synthèse Piper (`fr_FR-tom-medium`) phrase par phrase avec des pauses maîtrisées. |
| Alignement | `voice.py` | Horodatage de chaque mot par Whisper (faster-whisper), puis alignement par programmation dynamique sur le texte du script. Les sous-titres affichent donc le texte exact au moment exact où il est prononcé. Découpage automatique en groupes de sous-titres par proposition. |
| Rendu | `render.js` + `engine/` | Canvas 2D dans Chromium headless, image par image (déterministe), sur 4 workers en parallèle. |
| Son | `make.py` | Voix, nappe musicale douce (piano et pad générés, atténués automatiquement quand la voix parle) et bruitages calés sur les signes (pop, whoosh, impact, craquement…), normalisés à -14 LUFS. |

## Le moteur (`engine/`)

* `actors.js` : personnages et accessoires. Chacun a des **poses procédurales** qui s'enchaînent
  en fondu (0,22 s), un idle permanent (respiration, clignement des yeux, regard) et des
  expressions (neutral, happy, sad, angry, scared, surprised, effort, tired, determined…).
  * `elephant` : paramètre `age` de 0 (bébé) à 1 (adulte), qui interpole les proportions.
    Actes : walk, pull, lie, sad, raise, lift, stumble, shake, nod.
  * `human` : bonhomme à tête ronde noire comme dans les références, avec `age`, `hat`
    (top, cap) et `color`. Actes : walk, run, point, talk, shrug, pull, sit, sad, flinch,
    cheer, hammer, crouch, lookUp.
  * accessoires : `stake` (piquet), `rope` (corde entre deux points d'ancrage, avec tension et
    rupture `snap`), `tree`.
* `fx.js` : mark (! ?), label (étiquette rouge), counter (« 10 ANS »), bubble, thought
  (bulle de pensée avec mini-scène), ring, cross, check, glow, rays, sweat, effort, dust,
  particles (cœurs, étincelles, zz), impact (« POW »), arrow, words.
* `stages.js` : `circus`, `dark` (scène sombre du pivot vers le spectateur, paramètre `warm`
  qui la fait virer à l'or), `field`.
* `captions.js` : sous-titres mot à mot (style « top » des références ou `bottom-caps`).
* `director.js` : la timeline. Tout se cale sur les mots de la voix off :

```js
export default function direct(D) {
  const at = (w, n) => D.at(w, n);           // début du n-ième « w » prononcé
  D.stage(0, 'circus');
  const el = D.actor('el', 'elephant', { x: -260, s: 0.78, age: 0 });
  el.walk(0, at('bébé'), 470);               // marche jusqu'à x=470 pendant « …bébé »
  el.act(at('tire'), D.end('libérer.'), 'pull').expr(at('tire'), 'effort');
  D.fx('mark', at('corde.'), at('corde.') + 1, { follow: 'el', anchor: 'head', text: '?' });
  D.camTo(at('tire'), at('forces'), { zoom: 1.3, cx: 380, cy: 1180 });
  D.tint(t0, t1, '#0b1430', 0.35);  D.dip(t);  D.shake(t0, t1, 8);  D.sfx(t, 'boom');
}
```

Un mot introuvable dans la voix off déclenche une erreur explicite, ce qui évite toute
désynchronisation silencieuse.

## Démo

`projects2d/elephant/` : « L'éléphant et la corde », 79,6 s. Fable au cirque, puis pivot vers le
spectateur sur la scène sombre. Résultat dans `output/elephant/final_tiktok_video.mp4`.

## Installation

`./setup.sh` installe aussi `piper-tts` et `faster-whisper`, et télécharge les voix Piper dans
`assets/voices/`. Le modèle Whisper « small » est téléchargé au premier lancement.
