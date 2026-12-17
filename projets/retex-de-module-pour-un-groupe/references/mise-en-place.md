# Mise en place – à faire une fois par groupe

Environ 20 minutes, sur ordinateur, avec un compte Google personnel. Guider l'utilisateur étape par étape ; attendre son retour entre deux étapes s'il le souhaite.

Libellés : ceux des étapes 2 et 4 marqués d'un astérisque (*) et ceux des écrans d'autorisation n'ont pas pu être relevés dans la documentation française de Google. Les présenter comme « libellé attendu » et demander à l'utilisateur de dire ce qu'il voit s'il ne le trouve pas. Les autres viennent de la documentation Google en français ou du script lui-même.

## 1. Créer le classeur

- Ordinateur, navigateur, Google Sheets : créer une feuille de calcul vierge et la nommer, par exemple « RETEX – nom du groupe ».
- Ne pas partager ce classeur : il contient les noms, les liens personnels et toutes les saisies.

## 2. Installer le script

- Dans le classeur : menu **Extensions > Apps Script**. Un éditeur s'ouvre dans un nouvel onglet du navigateur.
- Fichier `Code.gs` : remplacer tout son contenu par celui du fichier `Code.gs` remis (extrait de l'archive .zip du projet).
- Ajouter un fichier HTML : bouton **+** à côté de « Fichiers », puis **HTML*** ; le nommer exactement `Page` (sans extension) ; remplacer tout son contenu par celui du fichier `Page.html` remis.
- Enregistrer (icône disquette, ou Ctrl + S).

## 3. Créer les onglets

- Revenir sur l'onglet du navigateur où se trouve le classeur et le recharger (F5). Un menu **RETEX** apparaît à droite du menu Aide après quelques secondes.
- Menu **RETEX > 1. Installer ou réparer les onglets**. À la première exécution, Google demande une autorisation : choisir son compte, puis accepter. Un écran indique que l'application n'est pas validée par Google : c'est normal pour un script personnel ; ouvrir les options avancées de cet écran et poursuivre vers le projet. Relancer ensuite la commande du menu si rien ne s'est passé.
- Les onglets `Paramètres`, `Membres`, `Modules`, `Activités`, `Saisies`, `Statuts`, `Réponses` sont créés.

Le script n'utilise que le classeur : il ne contient aucun envoi de mail, aucun déclencheur et aucun appel à un service externe.

## 4. Renseigner le groupe

- Onglet `Paramètres`, colonne « Valeur » : « Nom du groupe », « Formation / promotion », « Seuil de lancement (%) » (80 par défaut), « Fuseau horaire » (Europe/Paris par défaut ; c'est lui qui fixe l'heure d'ouverture des activités), « Validation complète exigée » (oui : appréciation et trois rubriques pour chaque activité suivie, plus le bilan ; non : appréciation seule).
- Onglet `Membres` : une ligne par membre, colonnes « Nom » et « Prénom » seulement. Laisser vides « ID », « Jeton » et « Lien personnel ». L'effectif du groupe est le nombre de lignes renseignées.

## 5. Déployer l'application Web

- Dans l'éditeur Apps Script : **Déployer > Nouveau déploiement**.
- À côté de « Sélectionner le type », cliquer sur l'icône de réglages (« Activer les types de déploiement »), choisir **Application Web**.
- Réglages : exécuter l'application en tant que **moi*** ; accès : **Tout le monde*** (les membres n'ont alors pas besoin de compte Google).
- Cliquer sur **Déployer**, autoriser si demandé, puis **Copier** l'URL de l'application Web. Elle se termine par `/exec`.
- Coller cette URL dans l'onglet `Paramètres`, ligne « URL de l'application Web ».

## 6. Créer les liens

- Menu **RETEX > 2. Générer les liens personnels**. Chaque ligne de l'onglet `Membres` reçoit son lien ; le « Lien rédacteur (suivi) » apparaît dans l'onglet `Paramètres`.
- Essai : ouvrir son propre lien dans un autre navigateur ou en navigation privée. La page affiche « Aucun questionnaire n'est ouvert pour le moment » tant qu'aucun module n'est importé.
- Transmettre à chaque membre son lien, individuellement. Message type :

> RETEX du groupe : voici votre lien personnel, valable pour tous les modules. Chaque activité s'ouvre à la saisie à son issue : renseignez-la à chaud, depuis un téléphone ou un ordinateur. En fin de module, complétez l'ensemble, rédigez le bilan, puis validez ; après validation, plus de modification. Ce lien est personnel : ne le transmettez pas. La page affiche un bandeau Google indiquant qu'elle a été créée par un utilisateur : c'est normal.

## Vie courante

| Besoin | Geste |
|---|---|
| Nouveau module | Menu RETEX > 3. Importer un module (bloc préparé avec Claude) |
| Contrôle avant un module | Menu RETEX > 4. Vérifier la configuration |
| Horaire ou intitulé qui change | Corriger la cellule dans l'onglet `Activités`, ou réimporter le bloc corrigé. Effet immédiat |
| Avancement du groupe | Ouvrir le lien rédacteur (onglet `Paramètres`) |
| Membre qui a validé par erreur | Onglet `Statuts`, cliquer sur sa ligne, menu RETEX > Rouvrir la saisie validée |
| Lien diffusé par erreur | Onglet `Membres`, cliquer sur la ligne, menu RETEX > Révoquer le lien, puis lui transmettre le nouveau |
| Nouveau membre | Ajouter sa ligne dans `Membres`, menu RETEX > 2. Générer les liens personnels (les autres liens ne changent pas) |
| Départ d'un membre | Supprimer sa ligne dans `Membres` : son lien cesse de fonctionner, l'effectif baisse d'un |
| Module terminé | Onglet `Modules`, colonne « État » : `CLOS` |
| Matière brute du RETEX | Menu RETEX > Produire le RETEX brut d'un module |

Mise à jour du script (nouvelle version de `Code.gs` ou de `Page.html`) : coller le nouveau contenu, enregistrer, puis **Déployer > Gérer les déploiements***, modifier le déploiement existant (icône crayon), choisir une nouvelle version, **Déployer**. L'URL et les liens ne changent pas. Ne pas créer un second déploiement : son URL serait différente et les liens distribués ne mèneraient plus à la bonne version.

## Dépannage

- **Le menu RETEX n'apparaît pas** : recharger le classeur ; vérifier que `Code.gs` a bien été enregistré.
- **« Lien invalide ou révoqué »** : lien tronqué à la copie, lien révoqué, ou ligne du membre supprimée. Recopier le lien depuis l'onglet `Membres`.
- **« Onglet … absent »** : menu RETEX > 1. Installer ou réparer les onglets (sans effet sur les données).
- **Page Google « accès requis » ou demande de connexion pour les membres** : le déploiement n'est pas ouvert à tous. Modifier le déploiement et régler l'accès sur tout le monde. Certains comptes d'organisation interdisent ce réglage : utiliser un compte Google personnel.
- **Une activité ne s'ouvre pas** : menu RETEX > 4. Vérifier la configuration. Une heure de fin illisible laisse l'activité fermée et bloque la validation du module ; format attendu `AAAA-MM-JJ HH:MM`.
- **« Import refusé, rien n'a été écrit »** : le message liste chaque anomalie du bloc ; le corriger avec Claude et réimporter.
- **Tout autre message d'erreur** : le copier tel quel dans la conversation.

## Limites à dire à l'utilisateur

- Les liens sont des liens au porteur : qui détient un lien peut saisir au nom de son titulaire. Pas d'autre authentification.
- Le script a été testé sur un simulateur des services Google et la page dans un navigateur simulé, pas sur les serveurs de Google. Le premier essai réel (étape 6) fait partie de la mise en place.
- Rien n'est envoyé automatiquement : ni rappel, ni alerte de seuil. Le rédacteur consulte le lien de suivi et relance lui-même.
- Les données restent dans le compte Google du rédacteur.
