---
titre: "RETEX de module pour un groupe"
resume: "Chaque membre d'un groupe renseigne à chaud les activités d'un module par lien personnel ; l'IA produit ensuite le RETEX au canevas Excel."
type: application
usage: synthese
ia_compatibles: [claude]
capacites: [service-google]
domaines_declares: []
autorisations_google: [sheets]
langue: fr
niveau: avance
statut: relu
version: 0.1
donnees: exemples-fictifs
filiation: original
version_plus_recente: aucune
licence: "[à définir]"
etiquettes: [retex, module, groupe, formation, google-sheets]
controles: [aucune-donnee-reelle, exemples-fictifs, aucun-nom-adresse, services-declares]
auteur: "Adrian"
relu_par: "Adrian"
validation_ia: "Validé avec l'aide de l'IA, par Adrian, le 2026-12-17"
---

## Le problème résolu

Faire remplir un retour d'expérience par chaque membre d'un groupe, activité par activité et à chaud, puis en tirer une synthèse fiable demande de relancer, compter et rédiger à la main. Les noms des membres ne doivent pas sortir du groupe.

## Entrées et sorties

- **Ce que vous donnez** : Un classeur Google Sheets où l'on installe le script (aucun mail, aucun déclencheur), l'emploi du temps du module, puis les réponses exportées en CSV.
- **Ce que vous recevez** : Un lien personnel de saisie par membre, un suivi nominatif réservé au rédacteur, puis un RETEX final sans nom au format canevas Excel, avec comptages et verbatims.

Un exemple se trouve dans le dossier `exemples/`.

## Limites connues

- Le script s'installe à la main dans Google (Extensions > Apps Script) et ne se déploie pas depuis Claude. Il demande un compte Google pour le rédacteur seulement. Le simulateur de test d'origine n'est pas publié : toute modification du script se relit avec soin.

## Pour adapter ce projet

Adaptez les exemples et les consignes à votre cas, sans y mettre de donnée sensible.
