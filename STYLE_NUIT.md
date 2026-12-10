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

## Personnages
* Bonhommes **tout blancs** (`#f4f5f8`), fin contour sombre `#141724`, ombrage léger gris-lavande.
* **Grosse tête ronde** (≈ 15 % de la hauteur du perso), visage minimaliste : petits yeux ovales noirs,
  sourcils fins, petite bouche, joues roses quand content / gêné, yeux en cœur amoureux, yeux `^ ^` rieurs,
  goutte de sueur bleue, clignements.
* Membres = **gros traits arrondis** articulés (coude, genou), torse fin, pas de mains/pieds détaillés.
* **Elle** : queue de cheval sur le côté + **nœud rouge** `#ff3d5a`, **robe blanche trapèze**.
* Variantes : casquette rouge, lunettes rondes.
* Accessoire roi : **le téléphone** (rectangle bleu lumineux `#4fb8ff` qui éclaire le visage).
* Animation : respiration, balancement doux, transitions de pose souples (≈ 0,35 s), marche,
  coucou, main au menton, main sur la hanche, épaules haussées, assis sur le canapé, cœur qui bat
  sur la poitrine, tremblement de stress.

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
