# Les parcours

Cinq parcours. Chacun est une liste ordonnée de modules. Un module porte un code (une lettre et un numéro), un niveau plancher et un objectif. Le niveau plancher est le niveau de profondeur le plus bas auquel le module a un sens.

Niveaux de profondeur :

- **1** : l'image et l'usage. Comprendre de quoi on parle et s'en servir.
- **2** : le mécanisme. Savoir expliquer comment cela marche.
- **3** : la mise en œuvre. Savoir le construire ou le régler soi-même.
- **4** : la théorie. Mathématiques, articles de recherche.

État d'une fiche : **rédigée** (le fichier `module-….md` est fourni avec le projet) ou **générée en séance** (le professeur prépare le plan du module avec l'élève, en suivant `consignes-generation-lecon.md`, à partir de l'objectif ci-dessous).

## Quel parcours pour quel objectif

| Si l'élève dit… | Parcours | Entrée |
|---|---|---|
| « Je veux comprendre de quoi tout le monde parle. » | Comprendre | C1 |
| « Je veux m'en servir mieux dans mon travail de tous les jours. » | Utiliser | C1 puis U1 |
| « Je veux fabriquer un outil sans être développeur. » | Vibecoder | C1, C2, C4 puis V1 |
| « Je veux construire un agent ou brancher une IA sur mes outils. » | Construire des agents | C3 puis A1 |
| « Je veux comprendre la théorie, lire les articles. » | Approfondir | F1 |

Les modules C1, C2 et C4 sont le socle commun : tout élève qui ne les maîtrise pas les suit avant le reste, quel que soit son parcours.

## Parcours Comprendre

| Code | Module | Niveau plancher | Objectif | Fiche |
|---|---|---|---|---|
| C1 | Ce qu'est un grand modèle de langage | 1 | Expliquer qu'un modèle prédit la suite d'un texte et en tirer les conséquences pratiques. | rédigée |
| C2 | Ce qu'un modèle fait mal | 1 | Reconnaître une réponse inventée, une information périmée, un calcul faux, et savoir quoi vérifier. | générée en séance |
| C3 | Le vocabulaire sans jargon | 1 | Distinguer modèle, assistant, agent, interface de programmation, et savoir de quoi parle un article. | générée en séance |
| C4 | Ce qu'on ne donne jamais à une IA en ligne | 1 | Savoir quelles informations ne se collent pas dans un outil en ligne, et pourquoi. | générée en séance |
| C5 | Choisir son outil | 1 | Comparer des assistants sur des critères vérifiables plutôt que sur leur réputation. | générée en séance |

## Parcours Utiliser

| Code | Module | Niveau plancher | Objectif | Fiche |
|---|---|---|---|---|
| U1 | Écrire une demande claire | 1 | Formuler une demande qui dit le but, le destinataire, le format et les contraintes. | générée en séance |
| U2 | Donner du contexte et des exemples | 1 | Améliorer une réponse en fournissant des documents et des exemples plutôt qu'en reformulant. | générée en séance |
| U3 | Vérifier une réponse | 1 | Contrôler un fait, un chiffre et une citation avant de s'en servir. | générée en séance |
| U4 | Projets et documents de référence | 2 | Monter un espace de travail avec des consignes et des documents, et savoir ce qu'il retient. | générée en séance |
| U5 | Tâches répétées : modèles de demande et compétences | 2 | Transformer une tâche répétée en procédure réutilisable. | générée en séance |
| U6 | Recherche et veille sourcées | 2 | Mener une recherche dont chaque affirmation renvoie à une source ouverte. | générée en séance |

## Parcours Vibecoder

Le « vibecoding » consiste à faire écrire un programme par une IA en décrivant ce qu'on veut, sans écrire le code soi-même. Ce parcours apprend à le faire en gardant la maîtrise de ce qui est produit.

| Code | Module | Niveau plancher | Objectif | Fiche |
|---|---|---|---|---|
| V1 | Ce que le vibecoding permet, et ce qu'il ne permet pas | 1 | Dire quels projets s'y prêtent et lesquels demandent un développeur. | générée en séance |
| V2 | Cadrer le besoin en une page | 1 | Écrire un cahier des charges court : qui s'en sert, pour faire quoi, avec quelles données, et ce qui est exclu. | générée en séance |
| V3 | Faire construire par petites étapes | 2 | Découper un projet en étapes vérifiables et n'en demander qu'une à la fois. | générée en séance |
| V4 | Tester et faire corriger | 2 | Écrire des cas d'essai, décrire une panne de façon exploitable, et refuser une correction qui casse autre chose. | générée en séance |
| V5 | Lire ce que l'IA a écrit | 2 | Comprendre la structure d'un programme assez pour savoir ce qu'il fait de vos données. | générée en séance |
| V6 | Sécurité : clés, données, dépendances | 2 | Ne jamais publier une clé, savoir où partent les données, et vérifier ce que le programme installe. | générée en séance |
| V7 | Garder l'historique : gestion de versions | 2 | Enregistrer chaque étape, revenir en arrière, et travailler sur une copie avant de modifier l'original. | générée en séance |
| V8 | Publier et entretenir | 3 | Mettre un outil à disposition, le mettre à jour, et savoir quand l'arrêter. | générée en séance |
| V9 | Projet fil rouge | 2 | Mener un petit outil de bout en bout, sur des données inventées, en appliquant V2 à V8. | générée en séance |

## Parcours Construire des agents

| Code | Module | Niveau plancher | Objectif | Fiche |
|---|---|---|---|---|
| A1 | Interface de programmation, trousse de développement, cadre logiciel | 2 | Distinguer les trois et savoir lequel choisir pour commencer. | générée en séance |
| A2 | La boucle d'un agent, sans cadre logiciel | 3 | Écrire à la main la boucle « demander, agir, observer, recommencer ». | générée en séance |
| A3 | Donner des outils à un modèle | 3 | Décrire un outil, recevoir la demande d'appel, exécuter et renvoyer le résultat. | générée en séance |
| A4 | Brancher des outils par un protocole commun | 3 | Relier un modèle à un service extérieur par un protocole standard, et en mesurer les risques. | générée en séance |
| A5 | Répondre à partir de ses propres documents | 3 | Construire une recherche dans un fonds documentaire et l'injecter dans la demande. | générée en séance |
| A6 | Évaluer un agent | 3 | Mesurer la régularité d'un agent sur plusieurs essais et sur des cas limites. | générée en séance |
| A7 | Servir et déployer | 3 | Exposer un agent derrière un serveur et le mettre en ligne. | générée en séance |
| A8 | Orchestration | 3 | Savoir quand un cadre d'orchestration apporte quelque chose, après avoir fait sans. | générée en séance |

## Parcours Approfondir

| Code | Module | Niveau plancher | Objectif | Fiche |
|---|---|---|---|---|
| F1 | Les mathématiques utiles | 4 | Réviser vecteurs, matrices, probabilités et descente de gradient au niveau nécessaire pour la suite. | générée en séance |
| F2 | Réseaux de neurones et rétropropagation | 4 | Dériver l'apprentissage d'un petit réseau et l'implémenter. | générée en séance |
| F3 | Représenter le texte : unités et plongements | 4 | Expliquer le découpage du texte et la représentation vectorielle des unités. | générée en séance |
| F4 | L'attention et l'architecture transformeur | 4 | Écrire le calcul de l'attention et suivre une unité à travers une couche. | générée en séance |
| F5 | Entraîner : pré-entraînement, ajustement, alignement | 4 | Décrire les phases d'entraînement et ce que chacune change. | générée en séance |
| F6 | Générer : échantillonnage et température | 4 | Relier les réglages de génération à la distribution de probabilité. | générée en séance |
| F7 | Évaluer un modèle et connaître ses limites | 4 | Lire un résultat d'évaluation avec esprit critique. | générée en séance |
| F8 | Lire un article de recherche | 4 | Lire un article en trois passes et en restituer l'apport et les limites. | générée en séance |
