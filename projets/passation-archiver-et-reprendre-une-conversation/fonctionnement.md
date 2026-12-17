# Fonctionnement

## Lancer « archive »
- qui: vous
- entrée: Conversation en cours
- sortie: Demande d'archive

L'utilisateur écrit « archive » au fil de l'eau, avant que le contexte ne soit compacté.

```exemple
archive
```

## Écrire l'archive et l'index
- qui: ia
- entrée: Messages visibles et actions
- sortie: Parties d'archive et index mis à jour

Claude archive uniquement ce qui suit la partie précédente, signale tout trou, nettoie sans reformuler les consignes et met l'index à jour.

```exemple
archive-projet-exemple-2026-01-15-p01.md et son index.
```

## Lancer « passation »
- qui: vous
- entrée: Fin de session
- sortie: Demande de passation

L'utilisateur écrit « passation » quand il veut continuer dans une nouvelle conversation.

```exemple
passation
```

## Présenter le résumé
- qui: ia
- entrée: Conversation et archive
- sortie: Résumé complet à l'écran

Claude regroupe par projets, résout lui-même ce qu'il peut trancher, puis montre la passation et demande ce qui est faux ou manquant.

```exemple
Je vois 1 projet : Exemple. Titre de la tâche proposé : Suivi du chantier exemple.
```

## Écrire les fichiers de passation
- qui: ia
- entrée: Résumé validé
- sortie: Un fichier par projet avec consigne de reprise

Après validation, Claude écrit passation-[projet]-AAAA-MM-JJ.md, avec la consigne de reprise en tête et le titre de la tâche.

```exemple
passation-exemple-2026-01-15.md
```
