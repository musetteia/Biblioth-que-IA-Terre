# Charte EDG-T — cotes, tailles, palette, pièges

Valeurs relevées dans le support de référence `IA_EDG-T_v2.pptx` (géométrie et polices lues dans
le fichier). Elles sont codées en tête de `scripts/components.py` (constantes et dictionnaire `T`).
Modifier là, jamais slide par slide.

## Format et zones (pouces)

| Élément | Cote |
|---|---|
| Diapositive | 13,333 × 7,5 (16:9) |
| Bandeau vert | y 0 → 0,97, pleine largeur |
| Insigne EDG-T (bandeau, gauche) | x 0,18 · y 0,10 · h 0,76 |
| Logo CEMS-T (droite) | x 12,26 · y 0,03 · l 0,92 |
| Titre du bandeau | x 0,93 · largeur utile 11,15 |
| Complément du titre | x 0,35 · y 1,07 · h 0,55 (une ligne) |
| Contenu | x 0,35 → 12,98 (largeur 12,63) ; départ y 1,72 avec complément, 1,22 sans |
| Box « So What ? » | bas à y 6,70 ; hauteur 0,62 à ~1,0 selon le texte |
| Source | y 6,82 · h 0,25 |
| Pied de page | y 7,10 · h 0,22 ; numéro de slide à droite |

Diapositive de titre et de fin : logo du ministère en haut à gauche, CEMS-T en haut à droite,
insigne centré, bande verte y 6,51 → 7,50 portant « École de Guerre – Terre / P 140-1 » et
« SI VIS PACEM PARA BELLUM ».

## Palette

| Nom | Hex | Usage |
|---|---|---|
| GREEN | 375623 | bandeau, accent principal, compléments de titre, chiffres |
| NAVY | 122238 | titres de carte, corps de texte, bloc de synthèse |
| MAROON | 8A2B2B | accent secondaire : alerte, risque, rupture |
| GREY | 5A6B7A | légendes, sources, texte discret |
| CARD_BG | F4F6F8 | fond des cartes et encadrés |
| RULE | D0D5DA | filets, bordures de tableau |
| GOLD / GOLD_BG | B8860B / FBF3D9 | « So What ? », ligne de tableau retenue |
| BROWN | 6F5E54 | numéro de slide |

Dans le XML : jamais de `#` devant un hexadécimal, jamais d'hexadécimal à 8 chiffres.

## Tailles (Arial partout)

| Élément | Taille |
|---|---|
| Titre du bandeau | 22 gras, blanc, une ligne |
| Complément du titre | 18 gras, vert |
| Titre de carte | 18 gras, centré |
| Corps de carte | 12 (porté jusqu'à 15 automatiquement dans une carte haute et peu remplie) |
| Encadré : label / corps | 12 gras / 11 |
| Chiffre clé / légende | 26 gras / 9 majuscules |
| Flux, frise : repère / détail | 10 gras / 10 |
| Tableau | 10 (en-tête gras blanc sur vert) |
| « So What ? » : label / texte | 13 gras italique or / 12 |
| Source | 9 italique gris |
| Pied de page | 8 vert |
| Titre de la slide de titre | 38 gras (réduit jusqu'à 30 si long) |

Ne jamais descendre sous ces tailles pour faire rentrer du texte : scinder la slide.
Arial Black est interdite (substitution de police non fiable au rendu de contrôle) : Arial gras.

Écart connu : les instructions écrites du projet demandaient des tailles plus grandes (bandeau 28,
complément 32, corps 14-15, label « So What ? » 19 sur sa propre ligne). Le support de référence
validé utilise les tailles ci-dessus ; c'est lui qui fait foi. Pour changer d'échelle, modifier le
dictionnaire `T`, régénérer `build_exemple.py` et re-contrôler chaque image.

## Mesure du texte

`C.text_width`, `C.count_lines`, `C.text_height` mesurent le texte avec les métriques d'Arial
(Liberation Sans). Les composants s'en servent pour calculer leurs hauteurs ; s'en servir aussi
pour tout nouveau bloc. Un texte en majuscules se mesure en majuscules.

## Budget vertical

Recalculer le budget de chaque slide à partir de zéro (de `top` à `C.content_bottom(SW)`), jamais
en décalant tous les blocs d'une constante. Empreintes fixes : rangée de chiffres 1,30 ; cartes
statistiques 1,45 ; frise en cartes ≈ 2,64 ; frise nue ≈ 1,9 ; flux ≥ 1,0 ; ligne de
tableau ≥ 0,40. Espace minimal entre deux blocs : `C.GAP` (0,15).

## Pièges connus

- **Complément de titre long** : il passe sur deux lignes ; `content_slide` renvoie alors un `top`
  plus bas. Toujours partir du `top` renvoyé, jamais d'une valeur en dur.
- **Titre de bandeau long** : au-delà de la largeur utile il passe sur deux lignes dans le
  bandeau. `audit()` le signale ; raccourcir le label (le sens reste porté par le complément).
- **Carte haute, texte court** : le composant agrandit et aère le corps. Si la carte reste vide,
  réduire sa hauteur ou y mettre une image (`image=`).
- **Frise de moins de 5 dates** : mode carte automatique. Une carte dont le détail passe sur deux
  lignes est agrandie pour toutes les cartes de la frise.
- **Flèche avec libellé** : la zone centrale de `add_two_column` s'élargit pour que le libellé
  tienne sur une ligne.
- **Barres** : `common_scale=True` si toutes les paires ont la même unité ; `False` si les unités
  diffèrent (chaque paire est alors normalisée sur son propre maximum — le dire à l'oral).
- **Tableau** : les hauteurs de ligne sont calculées sur le texte ; donner `col_widths` pour
  élargir la colonne la plus bavarde.
- **Carte géographique** : ne jamais appeler `ax.set_aspect()` ; `carte.py` calcule la hauteur de
  la figure avec le facteur cos(latitude). Les noms de pays sont en anglais
  (`python scripts/carte.py --pays fra`). `carte.content_bbox(png)` contrôle une carte déjà rendue.
- **Renvois « slide N »** : le numéro final peut différer de celui du plan. `audit()` liste chaque
  renvoi avec le titre de la slide visée : les vérifier après toute insertion ou suppression.
- **Ombres** : les composants retirent le style hérité du thème ; toute forme ajoutée à la main
  doit passer par `C._rect`, `C._line` ou `C._no_shadow`.
- **Images** : `add_image` et `add_card(image=...)` conservent le ratio. Formats PNG ou JPEG
  uniquement (python-pptx ne lit ni SVG ni EMF).

## Ajouter un composant

Signature `add_xxx(slide, top, données, ...)`, retour = cote du bord inférieur ; enregistrer le
bloc avec `C._reg(slide, "nom", x, y, w, h)` pour que `audit()` le contrôle ; passer tout texte par
`C._text` (mesure et contrôle de débordement inclus) ; ajouter un exemple dans `build_exemple.py`.
