# Contribuer

Tout le monde peut proposer un projet, sans compte et sans installer quoi que ce soit. Chaque proposition est relue avant d'apparaître sur le site.

## D'abord : faire mettre votre projet aux normes par Claude

Avant de déposer, passez votre projet par le **guide de mise aux normes** : il donne à Claude toutes les consignes pour corriger votre projet à votre place (données réelles, noms, adresses, code qui accède au réseau, ressources distantes d'une application…), vous expliquer chaque changement et vous proposer des aménagements.

1. Téléchargez le [guide de mise aux normes](guide-mise-aux-normes.md) (ou installez-le comme skill : [preparer-depot.zip](preparer-depot.zip)).
2. Ouvrez une conversation avec Claude, joignez le guide et votre projet, puis écrivez : « Mets mon projet aux normes de la Bibliothèque IA Terre. »
3. Récupérez les fichiers corrigés et utilisez-les pour le formulaire. Le formulaire vous demande de confirmer cette étape.

Le guide réduit les refus ; il ne remplace pas la relecture humaine qui suit chaque dépôt.

## Proposer un projet

1. Ouvrez la page [Proposer un projet](proposer.html), après avoir fait passer votre projet par le guide ci-dessus.
2. Remplissez les champs obligatoires : titre, pseudo, résumé et IA testées.
3. Ajoutez le contenu : glissez votre fichier dans le premier cadre (prompt ou instructions en `.md` ou `.txt`, script en `.py`, skill en `.zip` ou `SKILL.md`), ou copiez-collez son texte. Pour un skill en `.zip`, seul `SKILL.md` est envoyé : si votre skill contient d'autres fichiers, dites-le dans le résumé.
4. Si votre projet a des documents liés (modèle, fiche, tableau), glissez-les dans le second cadre, « Pièces jointes » : Word (`.docx`), Excel (`.xlsx`), PowerPoint (`.pptx`), PDF ou page HTML autonome (`.html`), 10 fichiers et 15 Mo au maximum. Sont aussi acceptés les images `.png` (logo, insigne, schéma : 1,5 Mo au maximum par image ; leurs métadonnées sont retirées, l'image reste identique) et les fonds de carte `.topojson` (1 Mo au maximum, sans adresse de messagerie, numéro de téléphone ni clé). Une page HTML (un petit outil, par exemple) doit fonctionner hors ligne : tout appel réseau ou ressource distante est refusé, et le site ne la publie que dans une archive `.zip`. Les anciens formats (`.doc`, `.xls`, `.ppt`), les fichiers à macros, protégés par mot de passe ou contenant des objets incorporés sont refusés. Si un document ne contient que du texte, préférez le coller dans le champ du contenu (ou en `.md`) : c'est plus léger.
5. Cochez les quatre engagements : aucune donnée réelle, exemples fictifs, aucun nom ni adresse, aucun appel réseau.
6. Cliquez sur *Vérifier et préparer ma proposition*, puis sur *Envoyer ma proposition*.
7. Confirmez votre adresse : saisissez votre adresse de messagerie (personnelle ou non). La première fois, indiquez aussi une adresse sécurisée (`@intradef.gouv.fr` ou `@academie.def.gouv.fr`) : le code à 6 chiffres part sur cette adresse sécurisée et valide les deux. Aux dépôts suivants, le code est envoyé directement à votre adresse (enrôlement valable un an, renouvelé à chaque dépôt). Le dépôt n'est envoyé qu'après saisie du code. Vos adresses ne sont jamais publiées.

C'est tout : vous n'avez plus rien à faire. Les métadonnées de personnes de vos pièces jointes (auteur, dernier enregistrement) sont remplacées par « [personne] » ; le contenu de vos documents n'est jamais modifié. Les noms, adresses électroniques, numéros de téléphone, clés et mentions de protection sont retirés automatiquement avant l'envoi. Les parties facultatives (problème résolu, étapes, exemples) seront complétées par la personne qui relit. Votre saisie est gardée dans votre navigateur jusqu'à l'envoi : vous pouvez fermer la page et revenir.

## Proposer une application

Une application est une page web avec ses fichiers, qui a besoin de Claude (un jeu, un outil). Choisissez le type « Application », cochez ce qu'elle demande à Claude (appel à Claude, base de données), et déposez en pièce jointe **un seul fichier `.zip`** contenant `index.html` et ses fichiers. Tout doit être dans l'archive : bibliothèques, polices et données ne se chargent pas depuis Internet. Le quatrième engagement devient « la seule connexion est l'appel à Claude ». Le site ne fait pas tourner l'application : chaque utilisateur l'installe dans son propre compte Claude.

**Si l'application s'appuie sur un service Google** (Apps Script, que chaque utilisateur déploie dans son propre compte Google, par exemple pour écrire dans Google Sheets ou ranger des fichiers dans Drive) : cochez « Service Google », puis déclarez les services Google utilisés (Drive, Sheets, appels à des sites extérieurs) et la liste exacte des sites que le service contacte (ex. `catalogue.bnf.fr`). Placez les fichiers du service dans l'archive en `.gs` ou `.gs.txt`. Le quatrième engagement devient « les seules connexions sont celles déclarées dans la fiche ». Tout site ou service non déclaré fait refuser le dépôt. N'écrivez dans le code ni clé, ni identifiant de dossier ou de feuille : ils sont créés ou saisis par chaque installateur. Dans le champ du contenu, écrivez le mode d'emploi (à quoi ça sert, premiers pas, licences).

## Ce qui se passe ensuite

1. La proposition arrive par courriel chez les validateurs.
2. Un validateur la fait vérifier et compléter par Claude avec le skill `valider-depot` (à télécharger sur la page [Valider un dépôt](outils-validation/LISEZMOI-VALIDATEUR.md)), puis dépose le fichier validé dans le dossier `validations/` du dépôt GitHub.
3. Un robot fabrique la fiche et la vérifie.
4. Un administrateur relit et publie. Rien n'apparaît sur le site avant cette étape.

## Pour le responsable : ajouter à la main une proposition reçue autrement

Si une proposition arrive par un autre chemin (fichier téléchargé depuis le formulaire), sous Windows, glissez le fichier `proposition-xxx.json` sur `ajouter.bat`. Sinon, dans un terminal :

`python outils/importer.py proposition-xxx.json`

L'outil crée le projet complet (fiche, fonctionnement, installation, exemples), le vérifie, puis propose de le publier. Si la vérification échoue, rien n'est ajouté et les problèmes sont listés : corrigez-les avec le contributeur.

Le projet arrive avec le statut « proposé ». Il n'est relevé que par un relecteur qui n'en est pas l'auteur (voir *Faire relire un projet*).

## Faire relire un projet

Demandez à un camarade de l'essayer avec les exemples. S'il valide, il inscrit son nom dans le champ `relu_par` de la fiche et passe le statut à « relu ».

## Adapter un projet existant

`python outils/nouveau.py ma-version --depuis veille-hybridite`

La copie garde le lien vers l'original. Modifiez ce que vous voulez et re-attestez les contrôles. Cette méthode demande de modifier des fichiers à la main : elle s'adresse à ceux qui connaissent Git.

## Améliorer un projet publié

Modifiez les fichiers du projet, relancez `python outils/valider.py`, augmentez le numéro de version (1.0 vers 1.1 pour un ajustement, vers 2.0 pour un changement de fonctionnement) et décrivez le changement dans le message de commit.
