# Style « Nuit » — bonhommes blancs sous la lampe (mémoire du style de référence)

Analysé sur 3 vidéos de référence TikTok (« Elle t'a donné son Insta ? » 65 s, « Il t'a laissée en vu ? » 45 s,
« Il t'aime mais ne te le dit pas » 79 s). Moteur : `director/nuit/`. Projet exemple : `projects/nuit_demo/`.

## Format
* Vertical 9:16 (référence 576×1024, on rend en 1080×1920), 30 fps, **aucune coupe franche** : un seul
  plan fixe par décor ; changement de décor = **fondu au noir rapide** (≈0,2 s descente, 0,3 s remontée).
* Caméra quasi fixe, cadrage frontal plein pied. Seul mouvement : léger push-in imperceptible.
* Durée 45–80 s. Contenu : conseils « psychologie / séduction » en tutoiement, ton complice.

## Palette & éclairage
* Fond quasi noir bleuté : haut `#030409` → milieu `#0e0f17`. Noir aux bords (vignette forte).
* **Lampe suspendue** au centre : fil fin gris depuis le haut de l'écran, abat-jour = disque lumineux
  blanc-crème (y ≈ 22 % de la hauteur), halo radial, **cône de lumière trapézoïdal** chaud
  (`rgba(235,195,130)` ≈ 25 % → 5 %, bords doux) qui descend jusqu'au sol, **flaque de lumière ovale** au sol.
* Poussières/particules flottantes dans le cône (points crème, lents, scintillants).
* **Sol miroir** à y ≈ 67 % : bleu nuit `#1a2034` → `#07090f`, **reflet inversé** des personnages et
  des meubles (≈ 30 % d'opacité, s'estompe vers le bas).
* Teinte de la lampe selon le personnage / l'émotion : **chaude** (lui, rue) ou **rose/mauve**
  (`#e8a0b0`, chambre d'elle, mur `#24161f`).
* Moments « coup au cœur » : la lampe s'éteint, tout l'écran passe à ≈ 25 % de luminosité.

## Décors (toujours la nuit)
1. **Rue / toits** : skyline de silhouettes d'immeubles à peine visibles, milliers de **petites fenêtres
   allumées dorées** (bokeh), **guirlande lumineuse** en chaînette qui traverse l'écran à y ≈ 29 %
   (petites ampoules chaudes qui scintillent).
2. **Chambre / salon** : mur sombre, **grande fenêtre** à croisillon (cadre `#3a3f5c`) avec ville de nuit,
   **horloge murale** blanche (aiguilles qui tournent), **canapé** gris-bleu `#3b3e52` avec coussin.
3. **Couloir à casiers** : rangée de casiers gris-bleu foncé avec aérations et poignées.

## Personnages (vérifié en gros plan sur la référence)
* Construction **« pantin découpé »** : chaque segment (bras, avant-bras, cuisse, mollet) est une **gélule
  blanche séparée avec son propre contour noir** (~4–5 px en 1080), donc les **coudes et genoux montrent une
  jointure**. Torse = rectangle blanc fin (≈ 40 px de large), un peu plus large aux épaules. Pas de mains ni de pieds.
* Proportions (1080×1920, perso ≈ 575 px) : tête ronde Ø ≈ 160 px (≈ 28 % de la hauteur), contour ≈ 7 px,
  posée sur le haut du torse sans cou ; torse ≈ 172 ; jambes 2×124 ; bras 96 + 92 ; membres ≈ 25 px.
* **Blanc pur et plat** (`#ffffff`), membres arrière gris très clair `#e8e9ef`, contour `#15161d`. Aucun
  dégradé ni teinte de lampe sur les personnages : ils doivent ressortir nets et lumineux.
* Posture de repos en **léger déhanché** : genoux un peu rentrés, une jambe pliée, bras écartés du corps.
* **Visage** : yeux ovales verticaux noirs bien espacés (≈ 58 px), **sourcils = petits traits épais** au-dessus,
  petite bouche fine. Content : yeux `^ ^` + **joues = ovales GRIS foncé** (`#3b3d4a`, pas roses) ; rire :
  bouche ouverte en D noire avec **langue rose** qui bouge ; amoureux : yeux en cœurs rouges + joues roses ;
  choc : yeux plus grands, sourcils hauts, petite bouche en « o » ; inquiet : bouche ondulée + goutte bleue ;
  blasé / agacé : paupières en traits ; triste : sourcils en accent, bouche à l'envers ; larmes.
* **Elle** : **queue de cheval blanche en goutte** qui part de l'arrière-haut de la tête et pend sur le côté
  (elle se balance), **bande noire épaisse de cheveux** sur l'arrière du crâne, **un seul pompon rouge** à la
  racine, **robe trapèze courte** avec **fines bretelles**, les bras passent par-dessus la robe.
* Variantes : casquette rouge à visière, lunettes rondes fines.
* **Téléphone** : petit rectangle bleu clair dégradé très lumineux, halo bleu sur le visage.
* **Animation** (jamais figée) : respiration, balancement continu du bassin et de la tête, **petit rebond de
  réaction** à chaque changement d'expression ou de pose (avec léger dépassement), **bouche qui bouge**
  quand le perso parle / rit, clignements, **marche** avec rebond et balancier des bras (entrées par le côté
  de l'écran), coucou avec la main qui s'agite, cœur qui bat sur la poitrine. Les persos changent de geste
  toutes les 1–2 secondes.

## Habillage (UI « motion design »)
Police **Poppins** partout.
* **Titre d'accroche** en haut pendant ≈ 6 s : petite catégorie grise espacée (« SÉDUCTION »,
  « PSYCHOLOGIE »), ligne 1 blanche ExtraBold majuscules, ligne 2 **rouge `#ff3d5a`**, petit tiret rouge dessous.
* **Cartes info** : panneau `#1a1f2e` arrondi, bord blanc 8 %, ombre, petit label gris espacé, grosse
  valeur blanche (« 10 MIN », « 19:02 », « 87 FOIS »), sous-titre rouge (« DÉSESPÉRÉ », « OUBLIÉ »),
  **pastille rouge** en haut à droite. Apparition en pop (échelle 0,85 → 1 + fondu).
* **Étiquette rouge** contour rouge (« ATTENTION / UNE ERREUR », « EN RÉALITÉ / UN PIÈGE », « PLUS TARD / 14 HEURES »).
* **Téléphone DM Instagram** plein cadre : fond `#0b0b0f`, encoche, avatar à anneau dégradé, nom +
  « Instagram », barre « Message… » où le texte **se tape lettre par lettre**, bouton envoi violet,
  bulles envoyées **violettes `#7b5cff`**, badge « Vu » rouge.
* **Tampon** rouge incliné (« NON », « ENNUYEUX ») qui claque en arrivant.
* Bulles de dialogue (blanche à texte noir, ou sombre à texte blanc), bulle de pensée sombre avec
  mini-personnage dedans, icônes ❤ ! ? au-dessus des têtes, grande **croix rouge**, gros **cœur numéroté
  « 1 SIGNE »** qui file ensuite se ranger en petit en haut à gauche, barre « 5 SIGNES » (pastilles 1→5),
  carte graphique « SON INTÉRÊT POUR TOI » avec courbe verte qui se dessine.
* **Fin** : carte « À SUIVRE / LA SUITE DANS LA PROCHAINE VIDÉO » (2e ligne rouge), image assombrie.

## Sous-titres
* **Un seul mot à la fois**, synchronisé à la voix, blanc, Poppins SemiBold (≈ 52 px en 1080),
  centré à y ≈ 82 %, sans contour, ombre douce, sans animation. Casse et ponctuation d'origine retirée.

## Son
* Voix off française posée + **nappe musicale douce et continue** (lo-fi / piano, ≈ –30 dB sous la voix),
  petits « pop » discrets à l'apparition des cartes.
* Variante **sans musique** (demandée pour « 5 signes ») : `"music_db": null` dans direction.json → voix off
  intacte + effets sonores seuls, placés automatiquement : whoosh aux changements de décor et aux cartes,
  pop à chaque carte / étiquette / bulle / message, ding + scintillement sur le gros cœur numéroté, battement
  de cœur sur le cœur poitrine, clac sur tampon / croix, pas quand un perso marche, boum quand la lampe s'éteint.
* Voix off fournie : `input/voiceover.mp3` + `input/timings.json` (une liste de mots `{w,t0,t1}` par phrase),
  générée par l'alignement `director/audio_align.py` (pauses de la voix ↔ ponctuation du script).

