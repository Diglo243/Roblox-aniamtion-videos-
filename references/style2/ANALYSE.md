# Style 2 — « Voici <prénom> » (têtes blanches)

Références : ref1-4.mp4 (Manon, Julia, Louis, Axel), environ 85 à 91 s chacune.

## Personnages
- Tête **ronde blanche**, sans nez ni oreilles. Cheveux en « casque » de couleur. Membres fins en bâton, mains blanches rondes.
- Visages « meme » très expressifs : rire XD (`><`, grande bouche rouge, larmes), yeux mi-clos blasés, grands yeux choqués, pleurs.
- Dans le moteur : `setStyle('meme')` (director/engine2d/character.js), puis `drawCharacter` comme d'habitude.
  Les expressions disponibles sont laugh, joy, happy, smug, shocked, scared, cry, angry, love, sleepy, serious et worried.

## Décors
- Intérieurs plats et détaillés (salon, classe, fast-food, chambre) avec un trait fin sombre et des couleurs douces.
- Plans d'insert : un objet ou un visage sur un **fond rayonnant** (`rays`), une **bulle ronde** au-dessus de la tête (`insert`).
- Fête : faisceaux colorés (`beams`), guirlande de fanions (`bunting`), guirlande lumineuse (`stringLights`) et ballons (`balloon`).
- Téléphone en messagerie (`chat`), badge de chapitre « À 15 ANS » (`badge`), minuteur (`timer`) et traits de choc (`burstLines`).
- Tous ces helpers sont dans director/engine2d/meme.js.

## Texte
- Titre d'ouverture « VOICI » en blanc et **prénom en jaune**, police ronde épaisse (LG), légèrement incliné : `title('VOICI','MANON')`.
- Sous-titres de 2 mots en majuscules, blanc avec le mot prononcé en jaune, contour noir épais, vers y≈1460.
  Dans le film : `captionFont: 'LG'`.

## Rythme
- Changement de plan toutes les 2 à 4 s, avec beaucoup de zooms et de punchs sur les réactions.
- Chapitres « À N ans » ou étapes de vie, puis une chute finale émotionnelle ou ironique.
