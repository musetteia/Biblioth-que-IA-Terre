---
name: preparation-seance-edgt
description: Prépare de bout en bout une présentation PowerPoint (.pptx) pour le groupe de l'École de Guerre – Terre (EDG-T, P 140-1) — recherche sourcée, plan, support aux couleurs EDG-T (bandeau vert, insignes, pied de page), notes du présentateur, contrôle qualité. À utiliser dès que l'utilisateur demande une « préparation de séance », une présentation, un exposé, un support ou des slides pour l'EDG-T / l'École de guerre, ou veut reprendre un support EDG-T existant.
---

# Préparation de séance EDG-T

Produit le support d'une intervention orale d'environ 20 minutes devant le groupe de l'École de
Guerre – Terre : officiers supérieurs, niveau universitaire attendu, prisme militaire. Le support
est pensé pour l'oral — ce n'est pas un document découpé en pages. Le contenu est confidentiel.

Le skill couvre le fond (cadrage, recherche, plan, notes) et la forme (bibliothèque de composants
`scripts/components.py`, calibrée sur un support de référence validé par l'auteur du skill).

## Ce qui est dans le skill

| Fichier | Rôle |
|---|---|
| `scripts/components.py` | Tous les composants visuels, la charte (couleurs, tailles, cotes) et `audit()` |
| `scripts/build_exemple.py` | Support de démonstration : un exemple d'appel par composant. **Modèle à copier** pour le script de production |
| `scripts/carte.py` | Cartes géographiques hors-ligne (frontières réelles, marqueurs exacts) |
| `scripts/controle.py` | Contrôles de contenu sur le fichier fini, et planches d'images pour le contrôle visuel |
| `assets/` | Insigne EDG-T (`insigne_edg_t.png`), logo CEMS-T (`logo_cems_t.png`), logo du ministère (`logo_ministere.png`), fond de carte mondial (`monde_50m.topojson`). Sur le site, ces quatre fichiers sont dans `pieces-jointes/` : les copier dans `assets/` avant le premier usage |
| `references/charte.md` | Cotes, tailles, palette, pièges connus — à lire avant de modifier un composant ou d'en créer un |

## Déroulé : on enchaîne, avec trois arrêts au plus

Tout se fait d'une traite. On ne s'arrête que sur les trois points ci-dessous ; chaque autre règle
de ce document s'applique sans demander.

**Arrêt 1 — Cadrage (seulement s'il manque quelque chose).** Thème, angle, thèse défendue, durée.
Si la demande les donne, les reformuler en une phrase en tête de réponse et lancer la recherche
sans attendre. Ne poser la question que si l'angle est réellement ambigu (deux lectures qui
donneraient deux présentations différentes) — une seule question, avec des options.

**Arrêt 2 — Plan (systématique).** Après la recherche, présenter le plan en tableau et attendre
la validation avant de produire :

| N° | Titre du bandeau | Complément | Mise en page | Illustration | Message de la slide |
|---|---|---|---|---|---|

C'est le seul arrêt systématique : produire sur un mauvais plan coûte tout le support.

**Arrêt 3 — Arbitrage de fond (seulement s'il se présente).** Sources contradictoires sur un
point structurant, ou donnée clé introuvable : exposer les versions avec leurs indices et laisser
l'utilisateur trancher. Le joindre à l'arrêt 2 quand c'est possible, pour ne solliciter qu'une fois. Ne
jamais combler un trou par une estimation.

Si l'utilisateur n'est pas disponible (tâche planifiée, « je regarde plus tard ») : retenir la lecture la
plus raisonnable, l'écrire en tête du résumé de livraison, et produire.

## Étape 1 — Recherche et sourçage

- Recherche approfondie avant toute rédaction ; privilégier les sources primaires (institutions,
  doctrine, rapports parlementaires, revues spécialisées, littérature académique).
- Chaque donnée, date ou fait porte une source identifiable et un indice de fiabilité :
  **A** officielle / institutionnelle · **B** presse spécialisée reconnue · **C** analyse d'expert
  identifié · **D** non vérifiée. Une donnée D ne structure jamais une slide.
- Jamais Wikipédia ni une citation informelle en source affichée : remonter à la source primaire.
- Vérifier les chiffres en les recalculant (ordres de grandeur, conversions, comparaisons).
- Tenir une table de travail fait → source → indice : elle alimente les pieds de slide et le
  résumé de livraison.

## Étape 2 — Structuration

- **Une slide = une idée.** Au plus 15 slides de contenu pour 20 minutes (hors titre, plan,
  fin) ; viser 12 à 15. Si le plan dépasse, consolider.
- Structure type : titre · plan · sections · synthèse · questions.
- Titre « Label : complément » : le label court va dans le bandeau, le complément juste dessous.
  Le label doit tenir sur une ligne (`C.banner_fits(label)`), sinon le raccourcir.
- Choisir la mise en page selon la nature de l'information, et varier d'une slide à l'autre :

| Nature de l'information | Composant |
|---|---|
| Comparaison, cause → effet, avant / après conceptuel | `add_two_column` |
| Fait chiffré à voir avant de le lire | `add_stat_strip` (défaut) ou `add_stat_cards` |
| Séquence temporelle | `add_timeline` (mode carte < 5 dates, mode nu ≥ 5) ou `add_vertical_timeline` |
| Concept, contexte géographique, matériel | `add_image_text` (+ `carte.render_map`) |
| Chaîne logique, processus | `add_flow` |
| Comparaison multicritère, arbitrage | `add_table` (5 colonnes × 6 lignes au plus, ligne retenue surlignée) |
| Contraste quantitatif | `add_bars` |
| Fait isolé à mettre en avant | `add_callout` |
| Synthèse finale | `add_dark_box` |

- Jamais de liste à puces brute : toute énumération se reformule dans l'une de ces formes.

## Étape 3 — Production

Écrire un script de production dans le dossier de travail, sur le modèle de
`scripts/build_exemple.py` (le lire d'abord : il montre chaque appel).

```python
import sys; sys.path.insert(0, "<dossier du skill>/scripts")
import components as C

prs = C.new_presentation()
C.add_title_slide(prs, "Titre", "Sous-titre", "12 janvier 2027")
C.add_plan_slide(prs, [("Partie", ["sous-partie", "sous-partie"]), ...])

SW = "Implication pour la suite."
s, top = C.content_slide(prs, "I. Label : complément du titre")
C.add_two_column(s, top, {"title": "...", "bullets": [...]}, {"title": "...", "bullets": [...]},
                 bottom=C.content_bottom(SW))
C.add_sowhat(s, SW)
C.add_source(s, "defense.gouv.fr — Revue nationale stratégique 2025 (A) ; ifri.org (C)")
C.set_notes(s, "Points de discours détaillés.")

C.add_closing_slide(prs)
C.audit(prs)            # doit revenir vide (hors renvois « à vérifier »)
prs.save("Titre_EDG-T.pptx")
```

Règles de construction :

- Chaque `add_*` renvoie la cote de son bord inférieur : enchaîner avec `y = C.add_...(s, top, ...)`
  puis `C.add_...(s, y + C.GAP, ...)`. Le contenu vit entre `top` et `C.content_bottom(SW)`.
- **Sur chaque slide de contenu** : `add_sowhat` (une implication — ce que le fait change pour la
  suite, l'opératif, la décision — jamais un rappel), `add_source` (chaque source suivie de son
  indice), `set_notes` (points de discours rédigés : c'est là que va le détail, pas sur la slide).
  Exception : la synthèse finale n'a pas de « So What ? » (`C.no_sowhat(s)`, et `C.no_source(s)`
  si elle n'apporte aucun fait nouveau).
- Si le contenu déborde, **scinder la slide** ; ne jamais réduire les tailles de la charte.
  Si la slide reste à moitié vide, agrandir un bloc (`bottom=`), aérer ou ajouter un élément.
- Illustrations, dans cet ordre de préférence :
  1. graphique d'information natif (les composants ci-dessus) ;
  2. carte : `carte.render_map(...)` puis `add_image_text` — jamais un pays dessiné à la main ;
  3. photographie de contexte, uniquement pour poser un décor, si un connecteur d'images est
     disponible et que le fichier se récupère réellement. Sinon ne pas insister : rester sur un
     visuel natif et lister dans le résumé les images que l'utilisateur pourrait ajouter lui-même.
- Sobre et militaire : pas de clip art, pas d'icônes colorées, pas de couleur hors palette.
- Aucune note de travail sur une slide (« à vérifier », « TODO »…) : elle va dans le résumé.
- Confidentialité : tout se fait dans l'espace de travail ; aucun lien de partage public, aucun
  envoi du contenu vers un service tiers ; cartes rendues hors-ligne.

## Étape 4 — Contrôle (obligatoire avant livraison)

1. `C.audit(prs)` dans le script : corriger tout ce qu'il signale (débordement, chevauchement,
   vide, titre trop long, source sans indice, notes absentes, note de travail). Les lignes
   « renvoi slide N → vérifier » se contrôlent à la main sur l'ordre final.
2. **Contrôle visuel** : produire une image par slide, puis **regarder chaque image**, une par une
   — un débordement ne se voit qu'à l'image. Dans le dossier de travail :

   ```
   soffice --headless --convert-to pdf --outdir qa/ support.pptx
   pdftoppm -jpeg -r 110 qa/support.pdf qa/slide
   python scripts/controle.py planches qa/
   ```

   (Si le skill pptx est présent, remplacer `soffice` par
   `python <skill pptx>/scripts/office/soffice.py`, qui évite les blocages du bac à sable.)
   `qa/slide-NN.jpg` : une image par slide ; `qa/planche-N.jpg` : quatre slides par planche, pour
   la vue d'ensemble. Regarder aussi la cohérence d'une slide à l'autre (couleurs, bandeau, tailles).
   Si `soffice` ou `pdftoppm` est absent et ne s'installe pas, le dire dans le résumé de livraison.
   Puis `python scripts/controle.py support.pptx` : textes de travail oubliés, sources sans indice,
   renvois « slide N », slides sans notes.
3. Si le skill pptx est présent : `python <skill pptx>/scripts/office/validate.py support.pptx`.
4. Vérifier le nombre de slides, la cohérence plan ↔ slides, et chaque chiffre contre sa source.
5. Corriger, régénérer, re-contrôler les slides modifiées.

## Livraison

Envoyer le fichier `.pptx` (nom : `Theme_EDG-T.pptx`, sans caractères spéciaux), avec un résumé
court :

- lecture retenue du sujet (si elle n'a pas été confirmée) ;
- sources principales et leur indice ;
- points de vigilance : données fragiles, arbitrages faits, images suggérées, limites rencontrées.

L'utilisateur retouche ensuite dans PowerPoint : toutes les formes sont natives et éditables.

## Reprendre un support existant

Pour modifier un support produit avec ce skill, repartir du script de production s'il existe ;
sinon ouvrir le `.pptx` avec python-pptx, ne toucher qu'aux slides demandées, et ne jamais
dégrader ce qui n'était pas à modifier. Re-contrôler en images les slides touchées et leurs
voisines.
