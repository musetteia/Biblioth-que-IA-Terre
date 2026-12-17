---
titre: "Professeur IA : parcours d'apprentissage sur mesure"
resume: "Un projet qui fait de votre IA un professeur : diagnostic de départ, parcours choisi selon votre objectif, carnet de suivi, et proposition argumentée du prochain cours."
type: projet
usage: preparation-pedagogie
ia_compatibles: [claude]
langue: fr
niveau: debutant
statut: propose
version: 0.1
donnees: sources-ouvertes
filiation: original
version_plus_recente: aucune
licence: "[à définir]"
etiquettes: [apprentissage, cours, parcours, vibecoding, suivi]
controles: [aucune-donnee-protegee, sources-citees, aucun-nom-adresse]
auteur: "Adrian"
relu_par: "[pas encore relu]"
---

## Le problème résolu

Apprendre l'IA seul pose trois difficultés. On ne sait pas par où commencer, parce que les ressources vont du tutoriel de dix minutes au cours de mathématiques. On oublie d'une séance à l'autre, parce que rien ne garde la trace de ce qui est acquis. Et on ne sait pas quoi étudier ensuite, parce que personne ne compare son niveau à son objectif.

Ce projet transforme une IA conversationnelle en professeur particulier. Il commence par un diagnostic (votre objectif, votre niveau, votre temps), vous place dans l'un des cinq parcours, enseigne une notion à la fois en suivant une structure de séance fixe, tient un carnet de suivi, et termine chaque séance par une proposition argumentée pour la suivante. Il couvre le débutant complet comme le lecteur d'articles de recherche : le même module s'enseigne à quatre niveaux de profondeur.

Les cinq parcours : Comprendre, Utiliser, Vibecoder, Construire des agents, Approfondir.

## Entrées et sorties

- **Ce que vous donnez** : les instructions du projet, les cinq fichiers du dossier `connaissance/`, puis vos réponses au diagnostic. À partir de la deuxième séance, votre carnet de suivi.
- **Ce que vous recevez** : un cours adapté à votre niveau, des exercices, un carnet de suivi mis à jour à chaque séance, un point sur l'actualité du métier quand vous le demandez, et la proposition du prochain cours avec sa raison.

Le fichier `exemples/eleve-fictif.md` montre un diagnostic de départ, et `exemples/carnet-apres-trois-seances.md` le carnet correspondant après trois séances. L'élève est inventé. Les sources citées dans les fiches de modules sont réelles, publiques et datées.

## Limites connues

- **Une seule fiche de module est fournie rédigée** (C1, « Ce qu'est un grand modèle de langage »). Pour les 35 autres modules, le professeur génère lui-même le plan du module, en suivant `connaissance/consignes-generation-lecon.md` : il cherche des sources, écrit le plan, le contrôle et vous le fait accepter. La structure est la même pour tous ; le contenu et les sources peuvent différer d'un élève à l'autre, et leur qualité dépend de votre IA.
- **Aucun essai complet n'a encore été mené**, sur aucune IA. Le projet est écrit pour Claude. ChatGPT et Mistral ne seront déclarés compatibles qu'après un essai réel.
- **Le carnet de suivi n'est pas enregistré automatiquement partout.** Selon votre IA et votre formule, le professeur peut ou non écrire dans les fichiers du projet. Quand il ne le peut pas, il affiche le carnet à la fin de la séance et c'est à vous de l'enregistrer.
- **Le professeur peut se tromper.** Il peut expliquer une notion de travers ou citer une source qui ne dit pas ce qu'il affirme. Les fiches de modules réduisent ce risque, elles ne le suppriment pas. Vérifiez ce qui compte pour vous dans les sources citées.
- **Le point sur l'actualité du métier demande une IA qui sait chercher sur le web.** Sans cet outil, le professeur le dit et ne donne aucune actualité de mémoire.
- **Ce projet ne délivre aucun diplôme ni aucune attestation.** La validation d'un module repose sur vos réponses aux questions de la fiche.
- Les liens des fiches ont été ouverts le jour de la rédaction. Une page peut avoir bougé depuis : la date de consultation figure à côté de chaque lien.

## Pour adapter ce projet

- **Fournir une fiche rédigée pour un module** : quand un plan généré en séance vous paraît bon, relisez-le, vérifiez ses sources et proposez-le comme fiche. Tous les élèves suivants partiront du même contenu.
- **Ajouter un module** : copiez `connaissance/modele-fiche-module.md`, remplissez-le, et ajoutez sa ligne dans `connaissance/parcours.md`.
- **Créer un parcours** : ajoutez une section dans `connaissance/parcours.md` avec la liste ordonnée des modules. Un module peut servir à plusieurs parcours.
- **Changer le rythme** : modifiez le bloc « Réglages » en tête de `instructions.md` (durée d'une séance, fréquence du point métier).
- N'ajoutez dans les fiches que des sources publiques, datées et avec leur lien, sans nom de particulier.
