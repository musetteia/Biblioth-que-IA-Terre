## Étapes communes

Ce projet s'installe dans un espace de travail dédié de votre IA (un « projet »), qui garde des consignes et des documents de référence d'une conversation à l'autre.

Dans la fiche de ce projet, l'onglet des fichiers affiche chaque fichier avec un bouton « Copier le contenu ». Il n'y a rien à télécharger ni à décompresser : vous copiez, vous collez.

1. **Créez un projet** dans votre IA et nommez-le « Professeur IA ».
2. **Collez les consignes.** Copiez le contenu de `instructions.md` dans la zone des consignes du projet. Si vous voulez changer la durée des séances, modifiez le bloc « Réglages » en haut du texte.
3. **Ajoutez les documents de référence.** Ajoutez aux fichiers du projet les cinq fichiers du dossier `connaissance/` : `parcours.md`, `consignes-generation-lecon.md`, `module-c1-grand-modele-de-langage.md`, `modele-fiche-module.md` et `carnet-de-suivi-modele.md`. Si votre IA ne propose pas de coller du texte comme fichier, enregistrez d'abord chaque contenu dans un fichier du même nom avec un éditeur de texte simple, puis ajoutez ce fichier.
4. **Lancez la première séance.** Ouvrez une conversation dans le projet et écrivez : « Bonjour, je commence. » Le professeur doit vous demander si vous avez un carnet, puis poser la première question du diagnostic, seule.
5. **Pour tester avant de vous lancer** : répondez au diagnostic avec les réponses de `exemples/eleve-fictif.md`. Le professeur doit proposer le parcours Vibecoder avec une entrée par le socle commun, et ouvrir un carnet de la même forme que `exemples/carnet-apres-trois-seances.md`.
6. **À la fin de chaque séance**, enregistrez le carnet affiché dans les fichiers du projet, sous le nom `carnet-de-suivi.md`, à la place de l'ancien.
7. **Quand le professeur prépare le plan d'un module**, enregistrez ce plan dans les fichiers du projet sous le nom qu'il vous indique. Il s'en servira aux séances suivantes au lieu de le refaire.

## Claude

1. Il vous faut un compte Claude qui donne accès aux projets.
2. Suivez les étapes communes. Les consignes se collent dans les instructions du projet, les documents de référence s'ajoutent aux fichiers du projet.
3. Le point sur l'actualité du métier demande que la recherche sur le web soit activée dans la conversation.
4. Selon votre formule et vos réglages, Claude peut garder de lui-même une mémoire du projet ou écrire dans ses fichiers. Ne comptez pas dessus sans l'avoir constaté : tant que vous n'avez pas vu le carnet mis à jour dans les fichiers du projet, enregistrez-le vous-même (étape commune 6).

Les noms des menus changent selon les versions de Claude. En cas de doute, consultez l'aide officielle : [ce que sont les projets](https://support.claude.com/en/articles/9517075-what-are-projects).
