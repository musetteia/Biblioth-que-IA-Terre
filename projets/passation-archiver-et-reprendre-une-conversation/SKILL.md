---
name: passation
description: "Sauvegarde une longue conversation (projet Claude ou Claude Code) et prépare la reprise dans une nouvelle : archive épurée et horodatée, index sommaire, fichier de passation. Deux commandes : \"archive\" (au fil de l'eau) et \"passation\" (archive finale puis passation). À utiliser quand l'utilisateur dit \"archive\", \"passation\", \"fais la passation\", \"résume pour repartir\", ou que la conversation devient longue."
---

# Archive et passation

Trois fichiers complémentaires, enregistrés selon l'environnement (voir « Où écrire ») :
- **L'archive** : la conversation telle qu'elle apparaît à l'écran, épurée, structurée, horodatée. Mémoire de secours, relue seulement en cas de doute, jamais chargée en entier par défaut.
- **L'index** : un sommaire de l'archive (sujets, décisions, fichiers, mots-clés, avec l'heure de chaque passage) pour retrouver vite une information, puis aller la lire au bon endroit dans l'archive.
- **La passation** : l'état utile pour repartir dans une nouvelle conversation. Courte.

## Où écrire (selon l'environnement)
- **Projet Claude (outil Projects disponible)** : project_write, chemins sous `claude/`. Lecture : project_read, project_search, project_info.
- **Claude Code, ou tout environnement avec accès aux fichiers locaux (Write, Read, Grep)** : dossier `passation/` à la racine du répertoire de travail (le créer), mêmes noms de fichiers sans le préfixe `claude/`. Lecture : Grep sur l'index, puis Read avec offset et limit sur la partie concernée. Ne pas utiliser SendUserFile. Donner à l'utilisateur le chemin des fichiers. Pour reprendre : nouvelle session, « Lis passation/passation-….md ».
  - **Git** : l'archive contient toute la conversation. Si le répertoire est un dépôt git et que `passation/` n'est pas ignoré, ajouter `passation/` au `.gitignore` et le dire à l'utilisateur, pour ne pas la publier par un commit.
  - **Heures** : Claude Code n'indique pas toujours l'heure des messages. La prendre dans le champ `timestamp` des lignes du transcript (heure UTC, à convertir dans le fuseau de l'utilisateur), sinon écrire « heure inconnue ».
- **Conversation sans projet ni accès aux fichiers** : produire les .md et les envoyer avec SendUserFile, en disant qu'il faudra les rattacher à la nouvelle conversation.
Partout où ce texte dit `claude/…`, `project_write`, `project_info` ou `project_search`, lire l'équivalent de l'environnement.

## Commande « archive » (à lancer au fil de l'eau)

Le système peut compacter le contexte à tout moment et on ne peut pas l'en empêcher : l'archive ne peut contenir que ce qui est encore visible. D'où un fonctionnement par parties : chaque appel archive uniquement ce qui suit la partie précédente, sans réécrire les anciennes.

**Déclenchement.** À la demande de l'utilisateur, idéalement avant la saturation (vers 50 à 60 % du contexte) et avant tout compactage : après un compactage, le début de la conversation n'existe plus que sous forme de résumé. Claude ne mesure pas lui-même le remplissage du contexte et ne prétend pas le connaître ; si l'utilisateur donne le pourcentage, le noter dans l'archive.

1. **Identifier l'archive en cours.** Si une archive de cette conversation a déjà été faite dans le contexte visible, la reprendre. Sinon (début de conversation ou contexte compacté), lister les documents du projet (project_info) et repérer les fichiers `claude/archive-*-index.md` récents. En cas de doute sur celui qui correspond, demander à l'utilisateur. Aucun trouvé : nouvelle archive.
2. **Lire l'index** (petit fichier) pour connaître la fin de la dernière partie.
3. **Détecter les trous.** Si le contenu visible ne commence pas là où la dernière partie s'arrête (contexte compacté), ne pas combler : écrire une section « TROU » avec les bornes connues, et recopier tel quel ce que le résumé de compaction conserve, étiqueté « résumé de compaction, pas un verbatim ». Ne rien reconstituer de mémoire.
   **Claude Code uniquement (exception à « ne pas combler »)** : le transcript complet de la session est un fichier .jsonl sous `~/.claude/projects/<répertoire de travail encodé>/`. Son chemin est en général indiqué dans le résumé de compaction ; sinon, prendre le .jsonl modifié le plus récemment dans ce dossier, et vérifier qu'il contient bien les derniers messages visibles avant de s'en servir. Les lignes peuvent être très longues : chercher avec Grep plutôt que tout lire. Le lire (Grep, ou Read avec offset et limit) pour combler le trou avec ce qu'il contient, au lieu de ne recopier que le résumé. Le format du transcript n'est pas officiellement documenté : n'en tirer que le texte des messages et les actions, ne rien deviner, et écrire « source : transcript » dans la section. Si le fichier est introuvable (il est supprimé par défaut après 30 jours), garder la section « TROU ».
4. **Écrire la nouvelle partie** : `claude/archive-[sujet]-[AAAA-MM-JJ]-p[NN].md` (NN sur deux chiffres ; la date est celle de la première partie). Si la partie est trop longue pour être écrite d'un coup, la couper en deux parties successives. Puis réécrire l'index, petit fichier : `claude/archive-[sujet]-[AAAA-MM-JJ]-index.md`.
5. **Confirmer en deux lignes** : fichiers écrits, plage couverte, trou éventuel. Ne pas afficher l'archive à l'écran.

Une seule archive chronologique par conversation, même si elle touche plusieurs projets (c'est la passation qui sépare par projet).

### Format d'une partie

```
# Archive — [sujet] — partie [NN]
Couvre : du [JJ/MM HH:MM] au [JJ/MM HH:MM] (fuseau de l'utilisateur)
Partie précédente : [nom du fichier ou « aucune »]
Trou en amont : [« aucun » ou bornes connues]

## [JJ/MM HH:MM] Utilisateur
[message nettoyé]

## [JJ/MM HH:MM] Claude (réponse au message de [JJ/MM HH:MM])
[réponse nettoyée]
Actions : [une ligne par action notable : recherche, lecture, commande lancée et son résultat, fichier créé ou modifié avec son chemin et ce qui a changé, test et son résultat, erreur rencontrée et sa cause]
Références : [gros contenus : titre, URL ou chemin, conclusion en une ligne]
```

### Format de l'index (sommaire)
L'index sert à retrouver vite un passage sans lire l'archive : table des parties, sommaire par sujet, liste des décisions. Une ligne par bloc, jamais de recopie. Il est mis à jour à chaque archive. Chaque ligne donne la date et l'heure du passage, qu'on retrouve avec Grep sur le titre `## [JJ/MM HH:MM]` dans la partie indiquée.

```
# Index archive — [sujet] — [AAAA-MM-JJ]
| Partie | Fichier | Couvre (début → fin) | Trou en amont |

## Sommaire
- [JJ/MM HH:MM] · p[NN] · [sujet du bloc] · fichiers/chemins : … · mots-clés : …

## Décisions et consignes
- [JJ/MM HH:MM] · p[NN] · [décision ou consigne de l'utilisateur, en une ligne]
```

### Règles de nettoyage (conversation quasi verbatim, non reformulée)
- **Périmètre** : uniquement les messages affichés dans la conversation (ceux de l'utilisateur et les réponses visibles de Claude) et les actions notables. Rien d'autre.
- **Retirer** : hésitations, faux départs, répétitions, fautes de frappe et artefacts de dictée vocale, politesses, annonces de ce qu'on va faire.
- **Garder, avec les mots d'origine** : chaque consigne, contrainte, décision, correction, revirement, question, réponse, chiffre, nom, version, chemin de fichier.
- **Ne jamais reformuler le sens d'une consigne de l'utilisateur.** Passage ambigu : le laisser tel quel, avec la mention [ambigu], plutôt que l'interpréter.
- **Réponses de Claude** : tout le contenu des messages visibles (explications, listes, options, recommandations, chiffres), sans les tournures redondantes. Elles peuvent être condensées : il n'est pas nécessaire de reprendre les phrases à l'identique, mais aucune information ne doit être perdue.
- **Gros contenus** (pages web lues, code existant, tableaux, sorties d'outils) : référence seulement (source, titre, chemin, conclusion en une ligne), pas de recopie. Exception : un texte produit par Claude et livré uniquement dans la conversation, sans fichier ni source, est conservé en entier, sinon il n'existerait plus nulle part.
- **Travail technique** (code, fichiers, commandes) : les actions sont le cœur de l'archive. Noter tout ce qui a changé l'état du travail : fichiers modifiés, commandes et résultats, tests, décisions techniques, erreurs et corrections. Seuls les contenus bruts volumineux (sortie complète, fichier entier) passent en référence.
- **Horodatage** : l'heure d'un message de l'utilisateur est celle indiquée dans le contexte ; une réponse de Claude porte l'heure du message auquel elle répond. Heure absente : écrire « heure inconnue ». Jamais d'heure inventée ni estimée.
- **Rien d'inventé, d'estimé ni de lissé** : les erreurs et les essais ratés restent.
- Une partie ne contient que ce qui suit la précédente : pas de chevauchement.

## Commande « passation » (en fin de session)

### Étape 0 — Archive à jour
Lancer d'abord « archive » pour que l'archive couvre la conversation jusqu'à maintenant (si elle est déjà à jour, le vérifier dans l'index et passer).

### Étape 1 — Regrouper (sans écrire de fichier)
Relire la conversation et identifier les **projets**, pas les sujets.
- Critère de découpe : les **dépendances**. Deux volets qui se contraignent mutuellement (ex. hardware et software d'une même IA) restent dans le **même** projet, en sections distinctes.
- On sépare uniquement ce qui peut être repris indépendamment (ex. une IA et une cuisine d'été = 2 fichiers).

### Étape 1 bis — Résoudre avant de présenter (sans écrire de fichier)
Une passation ne doit contenir aucune question que Claude peut trancher lui-même. Pour chaque point qui ressemble à une question ouverte, un doute, un test à faire ou une hypothèse, appliquer dans l'ordre :
1. **La réponse est dans la conversation ou l'archive** (relire, project_search) : l'écrire comme fait ou décision, avec l'heure du message qui la porte.
2. **Claude peut le vérifier avec ses outils** (lire un document, tester ce qui est chargé, comparer deux fichiers) : le faire maintenant et noter le résultat. Si ce n'est pas faisable maintenant, en faire une tâche de la « Prochaine étape », jamais une question à l'utilisateur.
3. **Proposition de Claude que l'utilisateur a vue sans la contester ensuite** : l'écrire « retenu, non contesté » avec l'heure, et non « non validé ».
4. **Ce que seul l'utilisateur peut trancher** (un choix, une préférence, une information qu'il est seul à avoir) : le mettre sous « Décisions à prendre par l'utilisateur », en question fermée avec l'option recommandée par Claude.
5. **Ce que personne ne peut vérifier** (cause d'un blocage, unité d'un compteur) : une ligne sous « Sources et points à vérifier », sans bloquer la reprise.

### Étape 2 — Montrer le résumé à l'écran
Un seul message contenant :
1. Une ligne de regroupement : « Je vois N projet(s) : … », puis une ligne « Titre de la tâche proposé : … » (voir la règle du titre).
2. Le contenu complet de chaque passation, selon le modèle ci-dessous.
3. La question : « Qu'est-ce qui est faux, manquant, ou mal regroupé ? »

Ne rien écrire dans un fichier de passation avant la réponse de l'utilisateur.

### Étape 3 — Écrire les fichiers
Après validation (et corrections), créer un fichier par projet dans les documents du projet : `claude/passation-[projet]-AAAA-MM-JJ.md`. Terminer par un bloc à copier contenant la consigne de reprise (identique à celle qui est en tête du fichier) et le titre de la tâche à donner à la nouvelle conversation. Ce message final ne contient aucune question, sauf les points de « Décisions à prendre par l'utilisateur ».

### Règle du titre de la nouvelle conversation
Claude ne peut pas renommer une conversation et ne voit pas le titre de l'ancienne. Le titre automatique de la nouvelle conversation se construit à partir de ce qui est lu en premier : le titre de la tâche est donc placé en tête du fichier et au début de la consigne de reprise.
- **Titre de la tâche** : court, stable, repris à l'identique d'une reprise à l'autre (ex. « Skill passation »). Si l'utilisateur donne le titre de l'ancienne conversation, l'utiliser. Sinon le dériver de l'objectif, et le lui proposer à l'étape 2.
- **Reprise n°** : 1 + le numéro de la passation de départ de cette conversation (1 si c'est la première). Le titre attendu est « [Titre de la tâche] — suite [n] ».
- Dire à l'utilisateur que le titre automatique n'est pas garanti : s'il diffère, il se renomme à la main dans l'application.

## Modèle de fichier de passation

```
# Passation — [projet] — [date]
Titre de la tâche : [titre stable]
Reprise n° : [n]

## Consigne de reprise
« Suite de « [titre de la tâche] » (reprise n°[n]). Lis cette passation et exécute la « Prochaine étape » sans attendre. Commence par deux lignes disant ce que tu as compris (objectif, prochaine étape), sans liste d'ambiguïtés. Ne me demande rien de ce que la passation ou l'archive contient : pour un détail, cherche-le dans l'archive indiquée (recherche dans l'index, puis lecture de la seule partie concernée), sans la charger en entier. Ne me pose que les points de « Décisions à prendre par l'utilisateur », une question fermée à la fois, avec ton option recommandée. Si la prochaine étape est irréversible ou modifie un document existant, demande-moi d'abord. »

## Objectif
## Problématique
## Décisions structurantes
(décision + raison, une ligne chacune)
## Liens et contraintes croisées
(seulement si plusieurs volets : "le choix X dans le volet A impose Y dans le volet B")
## État
- Validé :
- En cours :
- Pas commencé :
## Fichiers et livrables
(nom, version, emplacement, déjà livré ou non)
## Essais ratés
(ce qui a été tenté, pourquoi ça a échoué)
## Contraintes propres à cette tâche
(exigences exprimées pendant la conversation, hors préférences générales)
## Décisions à prendre par l'utilisateur
(seulement ce que Claude ne peut ni trouver dans la conversation ou l'archive, ni vérifier lui-même, ni trancher : question fermée + option recommandée. Sinon écrire « rien »)
## Sources et points à vérifier
(source + indice de fiabilité si connu ; ce qui n'est pas confirmé)
## Archive
(nom du fichier index de l'archive de la conversation, avec la plage couverte et les trous éventuels)
## Prochaine étape
(L'action concrète que Claude exécute en premier dans la nouvelle conversation, avec son critère de réussite. Y mettre les vérifications et tests que Claude peut faire seul. Préciser si elle exige une validation de l'utilisateur avant d'agir.)
```

Pour un projet à plusieurs volets : sections Objectif, Décisions structurantes, Liens et contraintes croisées en tronc commun, puis une sous-partie par volet pour État, Fichiers, Essais ratés, Décisions à prendre par l'utilisateur.

## Règles de fidélité (passation)
- **Rien d'inventé ni d'estimé.** Chaque élément vient de la conversation. Si un point reste incertain après l'étape 1 bis, l'écrire tel quel sous « Sources et points à vérifier », sans bloquer la reprise.
- **Conserver tels quels** les chiffres, noms, versions, chemins de fichiers et formulations exactes des décisions.
- **Court : 1 à 2 pages par fichier.** Si c'est plus long, garder un tronc commun court et déporter le détail en annexes (par volet), à charger seulement si nécessaire. Le détail complet reste dans l'archive.
- **Ne pas dupliquer** ce qui est déjà dans la mémoire ou les fichiers du projet (faits durables, principes de travail) : y renvoyer en une ligne. La passation porte l'état transitoire de la tâche.
- **Ne pas lisser les échecs** : ils servent à ne pas refaire les mêmes erreurs.
- Vérifier avant de présenter : chaque décision a sa raison ; chaque point sous « Décisions à prendre par l'utilisateur » ne peut être résolu ni par la conversation, ni par l'archive, ni par un test de Claude (sinon l'étape 1 bis n'a pas été faite) ; la consigne de reprise est en tête du fichier ; aucune rubrique n'est remplie par supposition (la laisser vide avec « rien » plutôt que de combler).
