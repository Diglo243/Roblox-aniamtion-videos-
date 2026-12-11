# Analyse technique des 4 vidéos de référence — identité visuelle 2D

Méthode : extraction image par image (planches 1 img/s, séquences à 10 et 30 img/s autour des
transitions et des mouvements de caméra), détection automatique des coupes franches (différence
d'images hors bande des sous-titres), mesure du niveau sonore dans les pauses, recadrages pleine
résolution sur les visages, les textes et les décors.

| Vidéo | Durée | Coupes franches | Durée moy. / médiane d'un décor | Images en mouvement |
|---|---|---|---|---|
| Réf. 1 (personnage en pyjama rose) | 94,9 s | 15 | 5,9 s / 5,2 s | 40 % |
| Réf. 2 (« Maxime », sweat rouge) | 94,0 s | 6 | 13,4 s / 14,6 s | 56 % |
| Réf. 3 (« Gérard », Alicante) | 67,4 s | 15 | 4,2 s / 2,9 s | 39 % |
| Réf. 4 (voisin, médecin) | 93,0 s | 23 | 3,9 s / 2,9 s | 31 % |

Fichiers sources : 576×1024, 30 img/s, H.264 + AAC 44,1 kHz (version téléchargée, donc réduite ;
l'original est en 1080×1920).

## A. Direction artistique

**Rendu général** : dessin vectoriel 2D plat, contour sombre uniforme (#1D1B22 environ, ~6 px en
1080 de large) sur *tous* les éléments, aplats sans dégradé. Les seuls dégradés sont une lumière très
douce sur les murs (centre plus clair, haut un peu assombri) et un léger vignettage. Pas de texture,
pas d'ombre portée sur les personnages hormis une petite ombre de contact au sol.

**Personnages** (tous construits sur le même gabarit) :
* tête en **œuf** (légèrement plus étroite au menton), ~1/5,5 de la hauteur totale, petites oreilles
  en demi-cercle, cheveux en « casque » dont le bord avant passe au-dessus des sourcils ;
* **yeux** : grands disques blancs cerclés d'un trait épais, petite pupille noire avec un point de
  lumière, le regard peut être décalé ; sourcils épais en arc (couleur des cheveux) ;
* **nez** : un simple trait en crochet (forme de « J ») ; **joues** roses translucides ; bouche petite
  (trait souriant, demi-lune rouge foncé ouverte quand le personnage parle, « O » quand il est choqué) ;
* cou fin rectangulaire cerclé ; **torse** trapèze étroit aux épaules arrondies, vêtement plein
  (sweat à capuche avec cordons et poche kangourou, costume avec revers + cravate, pyjama boutonné,
  blouse, gilet, veste de serveur…) ;
* **bras et jambes** : longs tubes de la couleur du vêtement, articulés au coude/genou, **mains rondes
  sans doigts**, chaussures en ovale plat ;
* accessoires : barbe pleine, moustache, lunettes rondes, bonnet, chapeau de paille, casquette ;
* les personnages sont **toujours de face**, l'apparence est strictement constante dans la vidéo.

**Décors** : intérieur type « boîte » vu de face — mur (≈ 70 % de la hauteur) en papier peint à
**rayures verticales** deux tons (ou à pois, ou à panneaux), plinthe blanche cerclée, **parquet**
marron avec lattes en perspective (≈ 30 % du bas). Accessoires récurrents : plante en pot, fenêtre à
rideaux avec immeubles, cadre « montagnes », lampe suspendue, bibliothèque, canapé, tapis ovale à
pointillés, lit, table de nuit + réveil, bureau, table à nappe rayée, drapeau, télévision, enceinte,
poster. Extérieurs : ciel en léger dégradé, soleil, mer, sable, palmiers, immeubles, devanture à
store rayé. Fond marine + projecteurs pour les scènes « plateau / médias », version nuit (mur
marine, fenêtre étoilée, bokeh coloré pour la fête).

**Palette** : murs pastel (lilas #EADCF0, menthe #DCEBDF, crème #F3E6C8, jaune #F6DFA0, bleu
#D9E6F0), parquet #A9734A, accents saturés pour les vêtements et les étiquettes (rouge #D8312A,
bleu #24479B, jaune #F7C934, vert #5FD07A).

**Typographie** : linéale géométrique très grasse (Poppins Black / ExtraBold), toujours en
**MAJUSCULES**.

## B. Animation des personnages

* Animation par **poses** (pantin articulé) : bras qui se lèvent (poing levé, salut, mains sur les
  hanches, main à l'oreille pour le téléphone, main sur la tête, bras croisés, haussement
  d'épaules), changement de pose en ~5-8 images avec un léger dépassement.
* Respiration / balancement discret, clignement des yeux, bouche animée pendant les répliques.
* Expressions : neutre souriant, joie, choc (yeux agrandis, bouche en O), colère (sourcils en V),
  tristesse, suffisance (paupières mi-closes), sommeil (yeux fermés + « Zz »).
* Apparitions : le personnage est souvent déjà en place à la coupe ; les secondaires **apparaissent
  en « pop »** ; déplacements latéraux rares (entrée/sortie en marchant).
* Interactions avec les objets : téléphone en main, objets qui **poppent** à côté (passeports,
  badges, étiquette de prix), dormir dans le lit puis se lever, s'asseoir derrière une table/un bureau.

## C. Montage

* **Coupes franches uniquement** pour changer de décor (pas de fondu ni de volet) : un décor tous les
  ~4 à 14 s, à chaque changement de lieu ou saut temporel (« 4 ANS PLUS TARD »).
* À l'intérieur d'un décor, la **caméra recadre presque à chaque proposition** : travellings avant et
  arrière, panoramiques verticaux vers un objet (poster), zooms de x1 à x2,5 sur le visage, avec une
  courbe **ease-in-out de ~0,4-0,5 s** (≈ 12-15 images). En pratique : un changement visuel (recadrage,
  étiquette, objet, pose) **toutes les 1 à 2 s**, aucun temps mort.
* Alternance plan large (personnage en pied + décor) / plan moyen / gros plan.
* **Synchronisation au mot** : l'étiquette, l'objet ou le geste apparaît exactement sur le mot qui
  le nomme.

## D. Effets visuels et textes

* **Sous-titres** : 1 à 3 mots, centrés à ~75 % de la hauteur, majuscules, blanc avec contour sombre
  épais + ombre décalée ; le **mot prononcé passe au jaune** (transition ~3 images), certains mots
  forts passent au **rouge** (négations, chiffres, mots-clés : « PAS », « TROP », « 3H »…). Ponctuation
  et guillemets « » conservés.
* **Étiquettes-titres** en haut de l'image (15-35 % de la hauteur) : encadré coloré (bleu, rouge, jaune,
  blanc, noir, vert) à contour épais, **ombre portée dure** décalée, inclinaison ±3°, empilables (2-3),
  **apparition « pop »** avec dépassement (≈ 6-7 images) et disparition par rétrécissement (≈ 4 images).
* **Bulles de dialogue** blanches arrondies avec pointe, texte sombre ou rouge (cri).
* Cartes « appli » (en-tête coloré, étoiles, barre de progression, compteur), horloge digitale
  rouge sur fond noir, calendrier, badge « × 27 », étiquette de prix, mot barré remplacé (« IMMIGRÉ »
  → « EXPATRIÉ »), puces d'épisode en haut à gauche (« PARTIE 1 », « 11:00 »).
* Icônes : Zz, notes de musique, « BOUM ! », point d'exclamation, cœurs, étincelles, rayons de soleil
  derrière le personnage à sa présentation.
* Secousse de caméra sur les chocs.

## Son

Voix off au premier plan ; dans les pauses le niveau reste autour de −46 à −52 dB : un **fond
musical très discret** (et quelques bruitages de « pop ») sous la voix.

## Ce qui fait l'identité (à respecter absolument)

1. Contour sombre uniforme + aplats, personnages-pantins de face aux yeux ronds cerclés.
2. Décor-boîte rayures + plinthe + parquet, accessoires simples.
3. Étiquettes inclinées à ombre dure qui « poppent » sur le mot, en majuscules grasses.
4. Sous-titres 2-3 mots, mot actif jaune / rouge.
5. Coupes franches entre décors, recadrages eased continus dans le décor.

## Outils retenus

| Besoin | Outil |
|---|---|
| Dessin vectoriel 2D, rendu image par image déterministe | **skia-python** (moteur Skia de Chrome), CPU |
| Transcription | **faster-whisper** (mots horodatés) ou alignement texte/voix (`director/audio_align.py`) |
| Encodage | **FFmpeg** (libx264 High, yuv420p, AAC 192 kb/s) |
| Bruitages / fond musical | synthèse procédurale numpy (`director/sfx.py`) |
| Police | Poppins 700/800/900 (fournie dans `assets/fonts`) |

Le comparatif visuel référence / prototype est dans `docs/comparaison_reference_vs_prototype.jpg`
(ligne du haut : références, ligne du bas : prototype généré automatiquement).
