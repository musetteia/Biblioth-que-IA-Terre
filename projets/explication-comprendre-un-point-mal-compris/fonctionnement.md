# Fonctionnement

## Appeler le skill
- qui: vous
- entrée: Un mot ou une phrase de la conversation
- sortie: Appel du skill

L'utilisateur écrit « explication » ou « explication profonde » suivi du point mal compris.

```exemple
explication contexte
```

## Trouver le point de rupture
- qui: ia
- entrée: Conversation
- sortie: Niveau et point de rupture

Claude déduit le niveau de ce qui est visible et repère où la compréhension décroche. Si le mot est ambigu, il demande lequel.

```exemple
Le terme « contexte » est pris au sens technique, pas courant.
```

## Expliquer
- qui: ia
- entrée: Point de rupture
- sortie: Explication express ou profonde

Explication calée sur le niveau, avec un support seulement s'il apporte plus que le texte.

```exemple
En 6 lignes : le contexte est tout ce que l'IA voit à un instant donné.
```

## Raccrocher au travail
- qui: ia
- entrée: Conversation avant l'appel
- sortie: Ligne de raccrochage

Claude rappelle où en était le travail et attend le signal de l'utilisateur pour reprendre.

```exemple
On en était au choix du format : dites-moi quand reprendre.
```
