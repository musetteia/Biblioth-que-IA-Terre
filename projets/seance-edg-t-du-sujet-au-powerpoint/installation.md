## Étapes communes

1. Récupérez le dossier du projet ; le fichier essentiel est `SKILL.md`.
2. Si votre outil sait charger un skill, installez-le. Sinon, copiez le contenu de `SKILL.md` au début d'une conversation.
3. Pour tester : utilisez `exemples/entree-fictive.md` et comparez avec `exemples/sortie-attendue.md`.
4. Relisez et vérifiez toujours ce que l'IA produit avant de l'utiliser.

Les noms des menus changent selon les versions des outils : en cas de doute, consultez l'aide de votre outil.

## Claude

Suivez les étapes communes dans Claude.

### Organisation des fichiers de ce skill

Le téléchargement du projet contient tout à plat ou presque. Pour que le skill fonctionne, il faut recréer cette organisation (le skill s'attend à trouver les images et le fond de carte dans `assets/`) :

```
preparation-seance-edgt/
├── SKILL.md
├── references/charte.md
├── scripts/            components.py, carte.py, build_exemple.py, controle.py
└── assets/             insigne_edg_t.png, logo_cems_t.png, logo_ministere.png, monde_50m.topojson
```

1. Créez un dossier `preparation-seance-edgt/` avec ces trois sous-dossiers.
2. Mettez `SKILL.md` à la racine, `charte.md` dans `references/`, les quatre fichiers `.py` dans `scripts/`.
3. Mettez les quatre fichiers du dossier `pieces-jointes/` (trois images PNG et le fond de carte) dans `assets/`.
4. Installez le dossier comme skill dans Claude, ou donnez-le à Claude avec le fichier `SKILL.md`.

### Ce qu'il faut dans l'environnement de Claude

- Python avec les bibliothèques `python-pptx` et `Pillow`.
- Pour le contrôle visuel (étape 4) : LibreOffice (`soffice`) et `pdftoppm`. Sans eux, le support est produit mais le rendu en images n'est pas vérifié : Claude doit alors le dire dans son résumé de livraison.
