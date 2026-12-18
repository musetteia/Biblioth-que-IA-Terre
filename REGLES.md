# Règles de publication

Ces règles s'appliquent à tout projet de la bibliothèque. Elles protègent les utilisateurs et la communauté. Le script de vérification en contrôle une partie ; le reste repose sur vous et sur le relecteur.

## Règle d'or

**Cette bibliothèque est hors du réseau sécurisé de la Défense. N'y publiez rien de protégé ni de non public.** Par défaut, tous les exemples sont fictifs ou anonymisés au point d'être sans lien avec une situation réelle. Une seule exception encadrée existe : les faits de sources ouvertes (voir plus bas).

## Ce qui est interdit dans un projet

- Tout document ou texte portant une mention de protection, quelle qu'elle soit.
- Les noms de personnes réelles, de lieux ou d'unités réels, de matériels ou d'opérations réels (sauf dans l'exception « sources ouvertes » ci-dessous, et dans ses limites).
- Les adresses électroniques, numéros de téléphone, adresses IP, mots de passe, clés ou jetons.
- Les scripts qui accèdent au réseau, lancent des commandes système ou exécutent du texte comme du code.
- Les fichiers qui ne sont pas du texte simple (formats autorisés : md, txt, py, json, csv, yaml). Taille maximale par fichier : 1 Mo (500 000 caractères de texte au plus à la réception).
- Exception : les **pièces jointes** d'un projet, rangées dans `pieces-jointes/`, peuvent être des documents Word (`.docx`), Excel (`.xlsx`), PowerPoint (`.pptx`), PDF ou des pages HTML autonomes (`.html`), 10 au plus et 15 Mo en tout. Sont aussi acceptés les images `.png` (logo, insigne, schéma : 1,5 Mo au maximum par image ; leurs métadonnées sont retirées, l'image reste identique) et les fonds de carte `.topojson` (1 Mo au maximum, sans adresse de messagerie, numéro de téléphone ni clé). Elles sont contrôlées à la réception, par le validateur puis par le robot : sont refusés les macros, objets incorporés ou ActiveX, liens vers d'autres fichiers, JavaScript ou lancement de programme dans un PDF, fichiers chiffrés, anciens formats (`.doc`, `.xls`, `.ppt`), mentions de protection, clés et mots de passe. Une page HTML doit fonctionner **hors ligne** : sont refusés tout appel réseau (`fetch`, `XMLHttpRequest`, `WebSocket`…), toute ressource distante (script, image, feuille de style, police), les cadres et objets intégrés, les formulaires qui envoient des données et l'évaluation de texte comme du code (`eval`, `new Function`). Le site ne sert **jamais** une page HTML telle quelle : elle n'est publiée que dans une archive `.zip` à télécharger puis à ouvrir hors ligne. Les métadonnées de personnes sont anonymisées ; les noms ou numéros présents dans le texte d'un document sont signalés au validateur, qui décide.
- Exception pour le type **application** : sa pièce jointe est un seul fichier `.zip` (une page `index.html` et ses fichiers : scripts, moteur `.wasm`, données `.json`, styles, images, polices). L'archive est contrôlée à fond : extensions autorisées seulement, aucun chemin piégé, aucune « bombe » de décompression, aucune adresse distante dans le code ni dans les ressources (les bibliothèques et polices sont embarquées dans l'archive, pas chargées depuis Internet), aucune évaluation de texte comme du code, aucune connexion directe (`WebSocket`…). `fetch`, `XMLHttpRequest` et les `Worker` sont signalés au validateur, qui vérifie qu'ils ne visent que des fichiers de l'archive. **Le site n'héberge ni n'exécute jamais une application** : il publie l'archive et la fiche, et chaque utilisateur l'installe dans son propre compte Claude, avec son propre forfait. Un contrôle automatique ne prouve pas tout pour un programme : le validateur relit le code, et l'utilisateur n'installe que ce dont il fait confiance à l'origine.

## Les quatre contrôles à attester

Avant publication, l'auteur vérifie lui-même chacun de ces points, puis les inscrit dans le champ `controles` de la fiche. Sans les quatre, le projet n'est pas accepté.

1. **aucune-donnee-reelle** : le projet ne contient aucune information réelle.
2. **exemples-fictifs** : tous les exemples sont inventés.
3. **aucun-nom-adresse** : aucun nom réel, aucune adresse, aucun numéro.
4. **aucun-appel-reseau** : le projet n'envoie ni ne télécharge rien par lui-même.

Pour une **application**, le quatrième engagement est remplacé par **seul-appel-claude** : la seule connexion de l'application est l'appel à Claude, par les services de l'artefact, et aucun autre site. L'application déclare aussi ses capacités (`capacites` : `sample` pour l'appel à Claude, `db` pour la base de données de l'utilisateur) ; le contrôle refuse une capacité utilisée dans le code mais non déclarée. Une application qui fonctionne seule, sans IA ni connexion, déclare la capacité `aucune` (jamais combinée à une autre) et garde alors l'engagement d'origine **aucun-appel-reseau**. Seule exception aux adresses refusées dans le code : une liste fermée d'identifiants d'espaces de noms XML (formats Word/Office, Dublin Core), écrits à l'identique entre guillemets pour fabriquer un fichier ; ils sont signalés au validateur.

**Application avec service Google déclaré.** Une application peut s'appuyer sur un petit service Google Apps Script que **chaque utilisateur déploie dans son propre compte Google** (capacité `service-google`). Rien ne passe par ce site ni par l'auteur. Le quatrième engagement est alors **services-declares** (à la place de seul-appel-claude) : les seules connexions de l'application sont celles déclarées dans la fiche. Rien n'est contourné : l'application déclare dans sa fiche `domaines_declares` (les sites que le service contacte, par exemple `catalogue.bnf.fr`) et `autorisations_google` (`drive`, `sheets`, `urlfetch`). Les fichiers du service (`.gs`, ou `.gs.txt`) se déposent dans l'archive ; le contrôle refuse tout site cité dans un `.gs` qui n'est pas déclaré, tout service Google utilisé mais non déclaré, tout identifiant réel de dossier ou de feuille écrit dans le code, toute clé, toute messagerie, agenda ou contact, toute évaluation de texte. Sans cette déclaration, un `.gs` est refusé comme n'importe quel fichier hors liste. La page de l'application, elle, ne cite toujours aucune adresse distante : l'adresse du service est saisie par l'installateur. Le validateur relit **en entier** chaque fichier `.gs`, y compris le service principal (`Code.gs`).

## Ce que doit contenir une fiche

- Un titre, un résumé, et les champs de classement (type, usage, IA compatibles, langue, niveau).
- Trois sections : *Le problème résolu*, *Entrées et sorties*, *Limites connues*.
- Un fichier `fonctionnement.md` (facultatif pour une première proposition, à ajouter ensuite) : au moins deux étapes, qui fait quoi (vous ou l'IA), avec un exemple fictif par étape. Sans lui, l'onglet « Fonctionnement » n'apparaît pas.
- Un fichier `installation.md` : la marche à suivre, commune puis par IA.
- Un exemple d'entrée et de sortie attendue (recommandé, facultatif pour une première proposition) : fictif, ou, dans l'exception « sources ouvertes », tiré de sources publiques citées.

## Exception : faits réels de sources ouvertes

Certains projets (une veille, par exemple) n'ont de sens qu'avec des faits réels. Ils peuvent déclarer `donnees: sources-ouvertes` à la place de `exemples-fictifs`, aux conditions suivantes.

- **Seulement des informations publiques.** Chaque fait réel vient d'une source ouverte, datée, avec son lien. Aucune information protégée, aucune information non publique, aucune mention de protection.
- **Les exemples sont présentés comme des exemples** : datés, non mis à jour, et jamais repris comme une situation à jour.
- **Pas de particulier ni d'adresse.** Les titulaires de fonctions publiques, et les personnes visées par un acte officiel public (une liste de sanctions, par exemple), peuvent être nommés comme dans la source citée. Aucun nom de particulier, aucune adresse, aucun numéro.
- **Trois contrôles à attester** à la place des quatre : `aucune-donnee-protegee`, `sources-citees`, `aucun-nom-adresse`. Les contrôles `aucune-donnee-reelle` et `exemples-fictifs` ne s'appliquent pas, car ils seraient faux.
- **Le relecteur vérifie chaque fait réel contre sa source** avant de passer le projet à « relu ».
- Les autres contrôles du script (mentions de protection, adresses électroniques, numéros, mots de passe, scripts) restent actifs.
- Le formulaire « Proposer un projet » reste réservé aux exemples fictifs.

## Statuts

- Tout nouveau projet est **proposé**.
- Seul un relecteur, autre que l'auteur, passe un projet à **relu** puis **recommandé**, et inscrit son nom dans `relu_par`.
- L'auteur ne relève jamais lui-même le statut de son projet.

## Adaptations

Adapter un projet crée un nouveau projet. Il garde le lien vers son original (champ `filiation`), repart en statut « proposé » et doit être de nouveau attesté : les contrôles ne sont jamais hérités.

## Limites de la vérification automatique

Le script de vérification est un premier filtre. Il repère des motifs courants (adresses, numéros, mots de marquage, imports réseau). Il ne comprend pas le sens d'un texte : il ne garantit pas qu'un projet est sans risque. La relecture humaine reste obligatoire.

## Licence

La licence applicable aux projets n'est pas encore décidée. Tant qu'elle ne l'est pas, ne publiez que ce que vous avez le droit de partager.
