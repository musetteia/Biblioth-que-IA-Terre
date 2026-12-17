# Fonctionnement

## Donner le sujet
- qui: vous
- entrée: Sujet, durée, consignes
- sortie: Demande de préparation de séance

L'utilisateur indique le sujet, la durée et ce qu'il attend ; il peut joindre un support existant à reprendre.

```exemple
Prépare une séance de 20 minutes sur la manœuvre logistique
```

## Recherche et plan
- qui: ia
- entrée: Sujet
- sortie: Notes de recherche sourcées et plan proposé

Claude cherche des sources, note leur fiabilité (A à D), propose un plan et s'arrête pour validation.

```exemple
Plan en 3 parties, 12 slides
```

## Valider le plan
- qui: vous
- entrée: Plan proposé
- sortie: Plan validé ou corrigé

L'utilisateur valide ou corrige le plan avant la production.

```exemple
Plan validé, retire la partie 3
```

## Produire le support
- qui: ia
- entrée: Plan validé
- sortie: Fichier .pptx avec notes du présentateur

Claude construit le support avec les composants de la charte, une idée par slide, et les notes pour l'oral.

```exemple
support.pptx
```

## Contrôler le rendu
- qui: ia
- entrée: Fichier .pptx
- sortie: Images des slides regardées une à une, points de contenu corrigés

Claude produit une image par slide, les regarde une par une, corrige les débordements, puis lance le contrôle de contenu.

```exemple
0 point restant, 14 slides vérifiées
```

## Valider le support
- qui: vous
- entrée: Support et résumé de livraison
- sortie: Support livrable

L'utilisateur relit le support, les notes et les points signalés, puis demande les retouches.

```exemple
OK, remplace la slide 7
```
