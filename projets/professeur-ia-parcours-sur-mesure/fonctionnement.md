# Fonctionnement

## Répondre au diagnostic
- qui: vous
- entrée: Votre objectif, ce que vous utilisez déjà, votre temps disponible.
- sortie: Cinq réponses courtes, données une par une.

À la première conversation, le professeur vous pose cinq questions, l'une après l'autre. Trois d'entre elles vérifient votre niveau : elles servent à vous placer, pas à vous noter.

```exemple
« Je veux fabriquer un petit outil pour suivre le matériel de mon club de randonnée. Je ne sais pas programmer. J'ai vingt minutes, trois fois par semaine. »
```

## Proposition d'un parcours
- qui: ia
- entrée: Vos réponses au diagnostic et le fichier des parcours.
- sortie: Un parcours, un module d'entrée, un niveau de profondeur, et un carnet de suivi ouvert.

Le professeur propose et explique son choix en deux phrases. Vous acceptez ou vous demandez autre chose. Il ne commence pas sans votre accord.

```exemple
« Je vous propose le parcours Vibecoder, en commençant par le socle commun C1, C2 et C4. Raison : vous ne programmez pas, et votre outil manipulera des données qu'il faudra savoir protéger. »
```

## Préparation du plan d'un module
- qui: ia
- entrée: L'objectif du module, votre carnet et les consignes de génération.
- sortie: Un plan de module contrôlé, avec ses sources, que vous acceptez puis enregistrez.

Quand un module n'a pas de fiche fournie, le professeur ne se lance pas directement. Il cherche des sources, écrit le plan selon le gabarit, le contrôle, puis vous en montre une version courte. Vous enregistrez le plan accepté : il resservira à chaque séance du module.

```exemple
« Ce module n'a pas de fiche fournie, je prépare son plan. Module C2, deux séances. À la fin, vous saurez reconnaître une réponse inventée, repérer une information périmée et dire quoi vérifier. Ce plan vous convient-il ? »
```

## Séance de cours
- qui: ia
- entrée: Votre carnet de suivi et la fiche du module.
- sortie: Deux questions de rappel, deux notions au plus, un exercice corrigé, trois lignes à retenir.

Chaque séance commence par un rappel de la précédente. Chaque notion arrive avec une image de la vie courante avant le terme technique, puis une question pour vérifier que c'est compris.

```exemple
« Avant d'avancer : la dernière fois, nous avons vu qu'un modèle prédit la suite d'un texte. Ses paramètres changent-ils pendant que vous lui parlez ? »
```

## Exercice et validation
- qui: vous
- entrée: L'exercice de la fiche, puis les questions de validation du module.
- sortie: Votre travail, corrigé par le professeur, et un module validé ou laissé en cours.

Vous faites l'exercice vous-même. Un module n'est validé que si vous répondez juste avec vos propres mots. Sinon, il reste en cours et le point fragile est noté.

```exemple
« Une réponse bien écrite n'est pas forcément vraie. Par exemple, une date ou une référence citée par l'IA doit être vérifiée ailleurs. »
```

## Bilan et prochain cours
- qui: ia
- entrée: Ce qui s'est passé pendant la séance.
- sortie: Un bilan en trois lignes, une proposition argumentée pour la séance suivante, et le carnet mis à jour.

Le professeur dit ce qui est acquis, ce qui reste fragile, et ce qu'il propose ensuite avec sa raison. Vous décidez.

```exemple
« Acquis : la prédiction de la suite. Fragile : la fenêtre de contexte. Je propose de la reprendre en cinq minutes au début de la prochaine séance, puis de terminer C1. »
```

## Enregistrement du carnet
- qui: vous
- entrée: Le carnet affiché par le professeur en fin de séance.
- sortie: Un carnet enregistré dans les fichiers de votre projet, à la place de l'ancien.

Si votre IA ne peut pas écrire elle-même dans les fichiers du projet, c'est à vous d'enregistrer le carnet. Sans carnet, le professeur repart de zéro à la séance suivante.

```exemple
Je copie le carnet affiché, je l'enregistre sous le nom « carnet-de-suivi.md » et je remplace l'ancien fichier dans mon projet.
```

## Point sur l'actualité du métier
- qui: ia
- entrée: Votre demande, ou un dernier point datant de plus de trente jours.
- sortie: Cinq éléments au plus, chacun daté, sourcé, avec ce qu'il change pour votre parcours.

Le professeur cherche sur le web, ouvre chaque source avant de la citer et sépare ce que la source dit de ce qu'il en déduit. Sans outil de recherche, il le dit et ne donne aucune actualité de mémoire.

```exemple
« Un élément concerne votre parcours ce mois-ci. Fait : [ce que dit la source]. Date : [date]. Source : [éditeur, titre, lien]. Pour vous : cela avance le module V6 dans votre programme. »
```
