---
name: retex-module-groupe
description: "RETEX d'un module pour un groupe (stage, promotion) : liens personnels de saisie sans mail, activités tirées d'un emploi du temps, suivi, puis RETEX final au canevas Excel. Pour « RETEX module N », « mets en place le RETEX de mon groupe », « produis le RETEX final »."
---

# RETEX de module pour un groupe

Le rédacteur du RETEX d'un groupe (l'utilisateur) fait renseigner à chaud, par chaque membre, chaque activité d'un module, puis produit la synthèse. Le dispositif est un classeur Google Sheets auquel est lié un script (fichiers `Code.gs` et `Page.html`, dans l'archive jointe au projet). Il n'envoie aucun mail et n'installe aucun déclencheur.

## Fonctionnement à connaître avant de répondre

- **Tout se règle dans le classeur**, rien dans le code : onglets `Paramètres` (nom du groupe, formation, seuil), `Membres` (une ligne par personne), `Modules`, `Activités`. Les onglets `Saisies`, `Statuts`, `Réponses` sont tenus par le script.
- **Un lien par membre**, créé à partir de l'onglet `Membres` et écrit dans la colonne « Lien personnel ». Le rédacteur transmet à chacun le sien, par le moyen de son choix. Le lien vaut pour tous les modules. Pas de compte Google nécessaire pour saisir, téléphone possible.
- **Chaque activité s'ouvre à la saisie à son heure de fin.** La page compare cette heure à l'heure courante à chaque affichage et à chaque enregistrement : il n'y a donc rien à lancer à l'heure dite.
- **Fin de module** : quand la dernière activité est ouverte, le membre complète l'ensemble, rédige le bilan du module et valide. La validation est définitive ; seul le rédacteur peut la rouvrir.
- **Suivi** : un « lien rédacteur » (onglet `Paramètres`) affiche, par module, le nombre de validations, le seuil et les listes nominatives (validés, en cours, non commencés).
- **Sortie** : onglet `Réponses` (questionnaires validés uniquement, une ligne par membre et par activité, plus une ligne `BILAN`). Le menu produit aussi un onglet « RETEX NN » brut : comptages et verbatims sans nom, au format canevas.

Trois demandes possibles. Identifier laquelle, puis suivre la section correspondante.

| Demande | Section |
|---|---|
| Premier usage, « mets en place », « comment installer » | A. Mise en place |
| « RETEX module N », emploi du temps fourni, avant ou pendant un module | B. Préparer un module |
| « Produis le RETEX final », fichier de réponses fourni | C. Produire le RETEX final |

## Règles communes

- Ne jamais inventer une activité, un intitulé, une date, un horaire ni un chiffre. Ce qui manque est demandé une fois ; ce qui est douteux est signalé dans la note de l'activité (« Intitulé à confirmer », « Horaire à confirmer »).
- Les noms des membres restent dans le classeur de l'utilisateur. Ne pas les demander, ne pas les recopier dans un livrable, ne pas les enregistrer en mémoire. Aucun nom dans le RETEX.
- Ne publier aucun contenu du RETEX sur une page web ou un lien partageable. Aucun extrait de réponse dans une recherche externe.
- Les questions portent sur les attendus (périmètre du module, source de l'emploi du temps, canevas imposé, échéance), jamais sur la matière, et sont posées en une seule fois avant de produire.
- Indiquer à chaque étape sur quel appareil et dans quelle application l'utilisateur agit. La mise en place et l'import d'un module se font sur ordinateur.

## A. Mise en place (une fois par groupe)

Lire `references/mise-en-place.md` et guider l'utilisateur pas à pas en suivant ce document. Lui remettre les deux fichiers à coller avec SendUserFile : `Code.gs` et `Page.html` (à extraire de l'archive .zip jointe au projet), tels quels, sans les modifier ni les recopier dans la réponse.

Le script ne se déploie pas depuis Claude : l'utilisateur fait lui-même les gestes dans Google. S'il rencontre un message d'erreur, lui demander de le copier tel quel et le traiter avec la section « Dépannage » du même document.

## B. Préparer un module

But : remettre un bloc que l'utilisateur colle dans le classeur (menu RETEX > Importer un module).

1. **Obtenir l'emploi du temps avec les horaires.** Toute source convient : captures d'écran de l'agenda (vue jour ou semaine), liste collée (date, intitulé, heure de fin), programme en PDF, Word ou Excel, export d'agenda. Sans horaires, demander la pièce une fois. Si une capture tronque des intitulés, demander la vue jour.
2. **Établir la liste.** Pour chaque activité : date, intitulé officiel recopié sans reformulation, heure de fin, phase (par journée ou par séquence). Écarter ce qui ne s'évalue pas : repas, pauses, déplacements, travail personnel, perceptions de matériel. En cas de doute sur une activité, la garder et le dire.
   - Activité répétée par sous-groupes sur plusieurs créneaux : une seule ligne, heure de fin du premier créneau, note explicative.
   - Activité sur plusieurs jours : une ligne, date et heure de fin du dernier jour, sauf si l'utilisateur veut un avis par journée.
   - Heure de fin inconnue : ne pas l'inventer. Poser la question ; à défaut de réponse, retenir une heure prudente (fin de la demi-journée) et l'écrire en note comme hypothèse à confirmer.
   - Activité sans appréciation chiffrée (travail en comité, visite libre…) : `"sans_appreciation": true`, uniquement si l'utilisateur le demande.
3. **Rédiger le bloc** au format ci-dessous. Références `MNN-ANN` (module, puis rang), stables : une activité déjà importée garde sa référence, même si son intitulé ou son horaire change ; une activité ajoutée reçoit le numéro suivant. Heures en heure locale du groupe (fuseau de l'onglet `Paramètres`, Europe/Paris par défaut).

```json
{
  "module": { "id": "07", "code": "LOGISTIQUE", "intitule": "Intitulé officiel du module", "periode": "Du 2 au 6 novembre 2026" },
  "activites": [
    { "ref": "M07-A01", "phase": "Lundi 2 novembre", "date": "02/11", "intitule": "Intitulé officiel de l'activité",
      "note": "", "sans_appreciation": false, "fin": "2026-11-02 10:30" }
  ]
}
```

4. **Contrôler** : enregistrer le bloc dans un fichier et exécuter `python3 scripts/controle_module.py bloc.json`. Corriger toute anomalie, relire chaque avertissement. Puis recompter contre la source : nombre d'activités, aucune oubliée, aucun intitulé modifié.
5. **Livrer** dans la réponse : le bloc dans un bloc de code, la liste des points « à confirmer », puis les gestes, sur ordinateur, dans le classeur Google Sheets :
   - menu **RETEX > 3. Importer un module (liste des activités)**, coller le bloc, cliquer sur **Importer** ; le message affiché donne l'heure de la première ouverture et celle du questionnaire complet ;
   - à faire avant la fin de la première activité ; une activité déjà terminée s'ouvre aussitôt ;
   - rien à renvoyer aux membres : leurs liens ne changent pas.

**Correction en cours de module** : redonner le bloc corrigé avec les mêmes références et le réimporter (les saisies restent attachées à leur référence), ou corriger directement la cellule dans l'onglet `Activités`. Une activité annulée : supprimer sa ligne dans l'onglet `Activités`. Module terminé et RETEX remis : mettre `CLOS` dans la colonne « État » de l'onglet `Modules`.

## C. Produire le RETEX final

Seuil de lancement : celui de l'onglet `Paramètres` (80 % par défaut, arrondi au-dessus : 13 pour 16). En dessous, produire seulement si l'utilisateur le décide, et l'écrire en tête du livrable.

1. **Obtenir les réponses.** Sur ordinateur, dans le classeur : ouvrir l'onglet `Réponses`, puis Fichier > Télécharger > Valeurs séparées par des virgules (.csv), et joindre le fichier. Le CSV ne contient que l'onglet affiché ; préférer ce format au classeur entier, qui contient les liens personnels. Demander aussi l'effectif du groupe s'il n'a pas été donné.
2. **Compter par script, jamais de tête** : `python3 scripts/stats_reponses.py reponses.csv --module NN --effectif N [--seuil 80]`. Le résultat (JSON, sans nom) donne, par activité, les comptages, les pourcentages sur les avis exprimés hors « Non suivi », la lecture (favorable, avis partagés, majorité défavorable, base faible) et les textes par rubrique, « RAS » et équivalents écartés. Traiter toute entrée de `alertes` et vérifier `reconciliation_ok` avant d'aller plus loin.
3. **Rédiger**, une ligne de canevas par activité puis une ligne de bilan du module : points positifs, points perfectibles, conclusions et propositions.
   - Chaque item : le fait observé, pourquoi c'est un point fort ou une faiblesse, sa portée.
   - Points positifs sans complaisance. Points perfectibles sur le contenu, la conduite ou le format, jamais sur les personnes, et réparables.
   - Propositions concrètes, avec le niveau d'application et l'effet attendu ; écarter l'évident.
   - Indiquer (n) = nombre de commentaires concordants. Un commentaire isolé n'est pas une tendance.
   - Séparer ce qui vient des répondants de l'analyse du rédacteur, signalée comme telle.
   - Guillemets pour un verbatim exact seulement ; sinon reformuler. Retirer tout nom de personne cité dans un commentaire.
4. **Construire le classeur .xlsx** (lire le skill xlsx à ce moment, une fois le contenu rédigé) :
   - onglet du module au canevas : MODULE, TITRE CONFERENCE / ACTIVITE, DATE, POINTS POSITIFS, POINTS PERFECTIBLES, CONCLUSIONS/PROPOSITIONS, OBSERVATIONS (dernière colonne vide, réservée à l'encadrement). Si l'utilisateur fournit le canevas de son organisme, reprendre ses colonnes et ses intitulés à l'identique ;
   - en tête de la cellule des points positifs, la ligne de comptage de l'activité ; couleur de la cellule de titre selon la lecture (vert favorable, jaune avis partagés, orange majorité défavorable, gris base faible) ;
   - ligne « BILAN DU MODULE » ;
   - onglet Synthèse en une page (taux de réponse, activités à conserver, activités à revoir, messages clés) ;
   - annexe des appréciations par activité.
5. **Vérifier par un contrôle distinct de la rédaction** : chiffres du classeur recalculés et comparés à la sortie du script, aucun nom, chaque verbatim entre guillemets retrouvé dans la source, orthographe, rendu visuel du classeur. Corriger avant de livrer.
6. **Livrer** le fichier avec SendUserFile et deux phrases : taux de réponse, constats majeurs. Rappeler de passer le module à `CLOS`.

Sans Claude, l'utilisateur dispose déjà de la matière brute : menu **RETEX > Produire le RETEX brut d'un module** (comptages et verbatims, sans analyse).

## Modifier le script

`Code.gs` et `Page.html` ont été testés sur un simulateur des services Google. Ce simulateur n'est pas publié sur la bibliothèque : une modification n'est donc pas couverte par les tests d'origine, et il faut la relire avec soin. Ne jamais y ajouter d'envoi de mail ni de déclencheur sans demande explicite. Toute fonction appelable depuis le menu commence par `reserveAuRedacteur_()` : la page Web est publique, et sans ce contrôle un visiteur pourrait appeler la fonction.
