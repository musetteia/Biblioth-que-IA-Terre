## Étapes communes

1. Téléchargez le projet depuis la fiche. L'archive `retex-module-groupe.zip` (dans `pieces-jointes/`) contient le script Google : `Code.gs` et `Page.html`. Les autres fichiers sont le skill : `SKILL.md`, `references/mise-en-place.md`, `scripts/`.
2. Lisez d'abord ce que le script demandera : Google Sheets. Il lit et écrit dans le classeur où vous l'installez, dans votre propre compte Google. Il n'envoie aucun mail et n'installe aucun déclencheur.
3. Installez le skill (dossier `SKILL.md`, `references/`, `scripts/`) dans Claude, ou donnez-lui `SKILL.md` au début d'une conversation.
4. Dites à Claude : « Mets en place le RETEX de mon groupe ». Il vous guide pas à pas, d'après `references/mise-en-place.md`, pour coller `Code.gs` et `Page.html` dans le classeur (Extensions > Apps Script, sur ordinateur) et créer les liens personnels.
5. Pour tester : utilisez `exemples/entree-fictive.md` et comparez avec `exemples/sortie-attendue.md`.
6. Relisez et vérifiez toujours ce que l'IA produit avant de l'utiliser. Utilisez d'abord des données fictives.

Les noms des menus changent selon les versions des outils : en cas de doute, consultez l'aide de votre outil.

## Claude

Suivez les étapes communes dans Claude. Le skill utilise Python 3 pour les contrôles et les comptages, et le skill xlsx de Claude pour construire le classeur du RETEX final.
