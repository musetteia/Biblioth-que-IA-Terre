# Fonctionnement

## Installer le script dans le classeur
- qui: vous
- entrée: Classeur Google Sheets, archive du projet
- sortie: Menu RETEX et liens personnels

Sur ordinateur, coller Code.gs et Page.html dans Extensions > Apps Script, puis suivre la mise en place.

```exemple
Mets en place le RETEX de mon groupe
```

## Préparer un module
- qui: ia
- entrée: Emploi du temps avec horaires
- sortie: Bloc d'activités à importer

Claude établit la liste des activités à évaluer et la contrôle par script.

```exemple
RETEX module 7
```

## Faire saisir les membres
- qui: vous
- entrée: Liens personnels
- sortie: Réponses dans le classeur

Chaque membre renseigne chaque activité à son heure de fin, puis valide le module.

```exemple
Suivi par le lien rédacteur
```

## Produire le RETEX final
- qui: ia
- entrée: Réponses exportées en CSV
- sortie: Classeur Excel au canevas, sans nom

Claude compte par script, rédige, puis vérifie le classeur avant de le livrer.

```exemple
Produis le RETEX final du module 7
```
