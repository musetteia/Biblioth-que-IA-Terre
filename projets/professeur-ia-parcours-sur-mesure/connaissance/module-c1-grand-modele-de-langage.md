# Module C1 : Ce qu'est un grand modèle de langage

- **Parcours** : Comprendre (socle commun à tous les parcours)
- **Niveau plancher** : 1
- **Prérequis** : aucun
- **Découpage prévu** : 2 séances

## Ce que l'élève saura faire

1. Expliquer avec ses mots qu'un grand modèle de langage prédit la suite d'un texte, un morceau à la fois.
2. Distinguer l'entraînement du modèle et son utilisation.
3. Dire ce que désignent une unité de texte (token), un paramètre et la fenêtre de contexte.
4. Expliquer pourquoi la même question peut recevoir deux réponses différentes.
5. En tirer deux conséquences pratiques : un modèle peut écrire une phrase fausse avec assurance, et il ne dispose que de son entraînement et de ce qui se trouve dans la conversation.

## Notions, dans l'ordre

### Séance 1

**1. Prédire la suite.**
- Image : la saisie automatique d'un téléphone, qui propose le mot suivant. Un grand modèle de langage fait la même chose, à une tout autre échelle, et recommence après chaque morceau ajouté.
- À dire : le modèle ne choisit pas un seul mot. Il attribue une probabilité à chaque suite possible, puis une suite est tirée parmi les plus probables. (Sources 2 et 3.)
- Erreur fréquente à corriger : « l'IA va chercher la réponse dans une base de données ». Non : elle produit un texte plausible, morceau après morceau.

**2. Une conversation est un texte à compléter.**
- Image : un scénario de film où la réplique de l'assistant est restée blanche. Le modèle écrit la réplique manquante. (Source 2.)
- À dire : l'assistant que l'on utilise est un modèle habillé : des consignes, une mise en forme de conversation, parfois des outils.

**3. Entraînement et utilisation.**
- Image : apprendre une langue pendant des années, puis la parler. L'apprentissage est long et coûteux, il a lieu une fois ; la parole est rapide.
- À dire : pendant l'entraînement, le modèle lit une très grande quantité de textes et ajuste ses paramètres pour mieux prédire la suite. Pendant l'utilisation, les paramètres ne bougent plus. (Source 2.)

### Séance 2

**4. Les unités de texte (tokens).**
- Image : des briques de construction. Le texte est découpé en briques, plus petites qu'un mot la plupart du temps.
- À dire : une unité peut être un caractère, un morceau de mot ou un symbole. Le modèle ne voit que des numéros de briques. (Source 3.)

**5. Les paramètres.**
- Image : des boutons de réglage, en nombre gigantesque. Personne ne les règle à la main ; l'entraînement s'en charge.
- À dire : ce qui fait le « grand » de l'expression, c'est ce nombre, qui se compte en centaines de milliards. (Source 2.)

**6. La fenêtre de contexte.**
- Image : la table de travail. Ce qui est posé dessus, le modèle peut s'en servir. Ce qui n'y est pas n'existe pas pour lui pendant cette conversation.
- À dire : la fenêtre de contexte est la quantité de texte que le modèle peut prendre en compte pour répondre. Ce n'est pas ce sur quoi il a été entraîné. (Source 4.)

**7. Les deux conséquences.**
- Un texte plausible n'est pas un texte vrai : le modèle peut inventer un fait, une référence ou un chiffre.
- Le modèle ne connaît ni un événement postérieur à son entraînement, ni un document qu'on ne lui a pas donné, sauf si un outil de recherche lui est branché.

## Adaptation par niveau

- **Niveau 1** : les images et les conséquences pratiques. Aucun calcul. Les notions 4 à 6 se résument à une phrase chacune.
- **Niveau 2** : ajouter le tirage parmi les suites probables et la raison pour laquelle deux réponses diffèrent. Faire découper une phrase en unités à la main.
- **Niveau 3** : montrer que la longueur d'une conversation se compte en unités, et que cela fixe un coût et une limite. Faire estimer puis mesurer le nombre d'unités d'un texte avec l'outil de comptage de son fournisseur.
- **Niveau 4** : poser le modèle comme une fonction qui renvoie une distribution de probabilité sur le vocabulaire, conditionnée par la séquence. Annoncer les modules F3, F4 et F6 qui détaillent le découpage, l'attention et l'échantillonnage.

## Exercices

Tous les exemples sont inventés.

1. **Compléter comme un modèle.** Donner le début « Le capitaine regarda la carte, puis il… » et demander trois suites possibles, classées de la plus probable à la moins probable. Faire constater qu'aucune n'est « la bonne ».
2. **Deux fois la même question.** Faire poser deux fois, dans deux conversations neuves, la question « Propose un nom pour une association fictive de randonneurs. » Faire expliquer la différence entre les deux réponses.
3. **Ce qui est sur la table.** Demander à l'assistant : « Que contient le compte rendu de la réunion fictive du 3 mars du club de randonnée ? » sans lui donner de document. Faire observer la réponse, puis faire dire à l'élève ce que l'assistant aurait dû répondre et pourquoi.

## Critères de validation

Le module est validé quand l'élève répond juste, avec ses propres mots, aux cinq questions.

1. Que fait un grand modèle de langage quand il répond ? Attendu : il prédit la suite du texte, morceau par morceau.
2. Les paramètres changent-ils pendant que je lui parle ? Attendu : non, ils sont fixés par l'entraînement.
3. Pourquoi obtient-on parfois deux réponses différentes à la même question ? Attendu : la suite est tirée parmi plusieurs suites probables.
4. Qu'est-ce que la fenêtre de contexte ? Attendu : le texte que le modèle peut prendre en compte dans la conversation, distinct de son entraînement.
5. Une réponse bien écrite est-elle une réponse vraie ? Attendu : non, avec un exemple de ce qu'il faut vérifier.

## Sources ouvertes

Liens ouverts le 17/12/2026. Chaque ligne indique ce que la source appuie dans cette fiche.

| N° | Source | Éditeur | Langue | Date | Lien | Appuie |
|---|---|---|---|---|---|---|
| 1 | Glossaire de l'intelligence artificielle, entrée « Modèle de langage » | Commission nationale de l'informatique et des libertés | français | non datée, consultée le 17/12/2026 | https://www.cnil.fr/en/intelligence-artificielle/glossaire-ia/m | Définition d'un modèle de langage (notion 1) |
| 2 | Large Language Models explained briefly | 3Blue1Brown | anglais | 20/11/2024 | https://www.3blue1brown.com/lessons/mini-llm/ | Prédiction de la suite, scénario à compléter, entraînement, nombre de paramètres (notions 1, 2, 3, 5) |
| 3 | Tokenization, Basics | Mistral AI, documentation | anglais | non datée, consultée le 17/12/2026 | https://docs.mistral.ai/resources/cookbooks/concept-deep-dive-tokenization-basics | Découpage du texte en unités, prédiction de l'unité suivante (notions 1, 4) |
| 4 | Glossary, entrée « Context window » | Anthropic, documentation | anglais | non datée, consultée le 17/12/2026 | https://platform.claude.com/docs/en/about-claude/glossary | Fenêtre de contexte, distincte des données d'entraînement (notion 6) |
| 5 | Intelligence artificielle, de quoi parle-t-on ? | Commission nationale de l'informatique et des libertés | français | non datée, consultée le 17/12/2026 | https://www.cnil.fr/fr/intelligence-artificielle/intelligence-artificielle-de-quoi-parle-t-on | Pour situer l'IA en général avant ce module |
| 6 | L'Intelligence Artificielle... avec intelligence ! (cours en ligne, 10 heures) | Inria, avec Class'Code | français | non datée, consultée le 17/12/2026 | https://www.fun-mooc.fr/fr/cours/lintelligence-artificielle-avec-intelligence/ | Pour aller plus loin sur l'IA en général. L'ouverture des inscriptions n'a pas été vérifiée. |

Les sources 2, 3 et 4 sont en anglais : le professeur en restitue le contenu en français et donne le lien pour qui veut lire l'original.

## Module suivant conseillé

C2, « Ce qu'un modèle fait mal », qui développe la notion 7.
