# Valider un dépôt avec l'aide de l'IA

Vous êtes validateur : vous recevez les dépôts par courriel. Vous n'avez besoin ni du dossier du projet, ni de connaître Git pour l'étape de validation : il suffit du fichier joint au courriel et du skill **valider-depot**.

## 1. Installer le skill (une seule fois)
1. Téléchargez le fichier `valider-depot.zip` sur la page « Valider un dépôt » du site (bouton vert en haut de la page, avec la date de sa dernière modification), ou par ce lien direct : https://github.com/musetteia/Biblioth-que-IA-Terre/raw/main/outils-validation/valider-depot.zip
2. Dans Claude, **Paramètres**, **Capacités** : activez **Exécution de code et création de fichiers**. Sur une offre d'équipe ou d'entreprise, c'est un propriétaire du compte qui l'active.
3. Dans Claude, **Customize** (Personnaliser), **Skills** : cliquez sur **+**, puis **Create skill**, puis **Upload a skill**, et choisissez `valider-depot.zip`. Les libellés peuvent varier selon la version.
4. Vérifiez que le skill apparaît dans la liste, et qu'il est activé. L'offre gratuite de Claude suffit.

Sur Claude Code : copiez le dossier `valider-depot` dans `~/.claude/skills/`.

## 2. Valider un dépôt (à chaque courriel)
1. Ouvrez le courriel « [Bibliothèque IA] Dépôt : … » et enregistrez le fichier joint `proposition-….json`.
2. Ouvrez une conversation Claude et glissez le fichier dedans.
3. Écrivez : **Valide ce dépôt avec le skill valider-depot.**
4. Claude présente ce qui a été retiré et ce qu'il complète, vous demande votre pseudo de validateur, puis vous remet **un seul fichier** : `valide-….json`. La fiche de validation s'affiche dans la conversation (elle est aussi rangée dans le fichier).
5. Relisez la fiche. Si quelque chose ne va pas, dites-le dans la conversation : il corrige et refait le fichier.
6. Si le dépôt a des **pièces jointes** (Word, Excel, PowerPoint, PDF, pages HTML, images PNG, fonds de carte TopoJSON), elles sont à l'intérieur du fichier `.json` : n'ouvrez jamais un document de votre côté, laissez Claude les contrôler et les lire. Le skill refuse les documents à macros, objets incorporés, mots de passe, etc. (l'auteur doit alors les corriger), anonymise les noms d'auteur dans les métadonnées, et vous signale les noms, numéros ou consignes suspectes présents dans le texte. À la fin, Claude vous donne son avis sur l'intention du dépôt (« aucun signal », « signaux à vérifier » ou « refus conseillé ») : c'est une aide, la décision est la vôtre.
6 bis. Si le dépôt est une **application** (type « Application », un seul `.zip`), Claude contrôle l'archive et vous signale ce qui demande votre relecture : appels `fetch` / `Worker`, binaire `.wasm` (origine et licence), cohérence des capacités déclarées. Le site n'exécute jamais l'application : chaque utilisateur l'installe dans son propre compte Claude. Avant de publier, installez-la vous-même dans votre Claude en suivant l'onglet « Installation » de la fiche. Si l'application déclare un **service Google** (Apps Script, déployé par chaque installateur dans son propre compte Google), Claude vérifie que chaque site cité et chaque service Google utilisé figurent dans la fiche ; **vous devez lire en entier chaque fichier `.gs`, y compris le service principal (`Code.gs`)**, et noter la liste des autorisations que Google demandera à l'installateur.
7. Si le résumé indique qu'un skill comportait d'autres fichiers (scripts, références), le formulaire n'a transmis que `SKILL.md` : demandez le reste à l'auteur (son adresse de messagerie vérifiée figure dans le courriel).

## 3. Déposer le résultat (compte GitHub avec droit d'écriture)
1. Sur GitHub, ouvrez **d'abord** le dossier `validations` du dépôt de la bibliothèque (https://github.com/musetteia/Biblioth-que-IA-Terre/tree/main/validations), puis **Add file**, **Upload files**. (Si vous le faites depuis la page d'accueil du dépôt, le fichier atterrit à la racine et le robot l'ignore.)
2. Glissez le fichier unique `valide-….json`, **jamais un .zip** : les pièces jointes sont déjà à l'intérieur.
3. En bas, choisissez **Create a new branch for this commit and start a pull request**, puis **Propose changes**, puis **Create pull request**.
4. Le robot fabrique le projet et l'ajoute à la demande de fusion (suivi dans l'onglet **Actions** : coche verte = conforme, croix rouge = motif affiché).
5. Quand la coche verte du robot apparaît, cliquez sur **Merge pull request** puis **Confirm merge** : la fusion publie le site (quelques minutes). Si une croix rouge apparaît, ouvrez le détail : le motif est écrit en clair ; corrigez avec l'auteur et recommencez.

## Ce que le skill ne fait jamais
- Il ne modifie pas le contenu du contributeur (prompt, skill, code) : il le copie tel quel, aux éléments épurés près.
- Il n'écrase pas ce que le contributeur a renseigné.
- Il ne publie rien, n'envoie rien, n'accède à aucun réseau.
- Il refuse de produire le fichier si un nom de personne (prénom et nom), un marquage, une adresse, un téléphone ou une clé subsiste.

Si une clé ou un mot de passe figurait dans le dépôt, il a déjà circulé par courriel : prévenez l'auteur pour qu'il la révoque.
