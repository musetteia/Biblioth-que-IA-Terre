---
titre: "Explication : comprendre un point mal compris"
resume: "Explique en français, à votre niveau, un mot ou une phrase mal compris, sans faire dérailler le travail : mode express ou mode profond."
type: skill
usage: preparation-pedagogie
ia_compatibles: [claude]
langue: fr
niveau: debutant
statut: relu
version: 0.1
donnees: exemples-fictifs
filiation: original
version_plus_recente: aucune
licence: "[à définir]"
etiquettes: [explication, pedagogie, comprehension, vulgarisation]
controles: [aucune-donnee-reelle, exemples-fictifs, aucun-nom-adresse, aucun-appel-reseau]
auteur: "Adrian"
relu_par: "Adrian"
validation_ia: "Validé avec l'aide de l'IA, par Adrian, le 2026-12-17"
---

## Le problème résolu

Au milieu d'un travail avec l'IA, un mot ou un raisonnement échappe et l'on perd le fil. Ce skill explique uniquement le point désigné, au niveau déduit de la conversation, puis raccroche au travail en cours sans le modifier.

## Entrées et sorties

- **Ce que vous donnez** : Le mot ou la phrase à expliquer, après l'appel « explication » (express) ou « explication profonde » (approfondi).
- **Ce que vous recevez** : Express : le point de rupture, une explication en 5 à 8 lignes et une proposition d'approfondir. Profond : prérequis, étapes numérotées, analogie et sa limite, exemple, erreurs fréquentes, supports (schéma, interface, vidéo vérifiée) et question de contrôle.

Un exemple se trouve dans le dossier `exemples/`.

## Limites connues

- Le niveau est déduit de la conversation seulement : avec peu d'indices, l'IA part d'un niveau intermédiaire et le dit.
- Une vidéo n'est proposée qu'après une recherche web réelle ; sans recherche web disponible, aucune vidéo n'est donnée.
- Le schéma interactif suppose un outil capable d'en produire (artefact ou fichier HTML dans Claude Code).

## Pour adapter ce projet

Adaptez les exemples et les consignes à votre cas, sans y mettre de donnée sensible.
