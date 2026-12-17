---
titre: "Passation : archiver et reprendre une conversation"
resume: "Sauvegarde une longue conversation (archive épurée, index, fichier de passation) pour la reprendre dans une nouvelle sans perdre le fil."
type: skill
usage: redaction
ia_compatibles: [claude]
langue: fr
niveau: intermediaire
statut: relu
version: 0.1
donnees: exemples-fictifs
filiation: original
version_plus_recente: aucune
licence: "[à définir]"
etiquettes: [passation, archive, conversation, reprise, contexte]
controles: [aucune-donnee-reelle, exemples-fictifs, aucun-nom-adresse, aucun-appel-reseau]
auteur: "Adrian"
relu_par: "Adrian"
validation_ia: "Validé avec l'aide de l'IA, par Adrian, le 2026-12-17"
---

## Le problème résolu

Une longue conversation sature le contexte de l'IA et finit par être compactée : le début disparaît et le travail est difficile à reprendre. Ce skill archive la conversation au fil de l'eau, en tient un index, puis prépare un fichier de passation court pour repartir dans une nouvelle conversation, avec une consigne de reprise prête à coller.

## Entrées et sorties

- **Ce que vous donnez** : La conversation en cours (projet Claude ou Claude Code). Deux commandes : « archive » (au fil de l'eau, idéalement vers 50 à 60 % du contexte) et « passation » (en fin de session).
- **Ce que vous recevez** : Une archive épurée et horodatée, découpée en parties ; un index sommaire pour retrouver un passage ; un fichier de passation par projet (objectif, décisions, état, essais ratés, décisions à prendre, prochaine étape) avec la consigne de reprise.

Un exemple se trouve dans le dossier `exemples/`.

## Limites connues

- L'IA ne mesure pas le remplissage du contexte : c'est à l'utilisateur de lancer « archive » avant tout compactage, sinon la partie compactée reste un trou signalé.
- Dans un projet Claude, les fichiers sont écrits dans les documents du projet ; dans Claude Code, dans un dossier passation/ (à exclure de git).
- La fidélité dépend de ce qui est encore visible dans la conversation : rien n'est reconstitué de mémoire.
- Le titre de la nouvelle conversation n'est pas garanti : il peut se renommer à la main.

## Pour adapter ce projet

Adaptez les exemples et les consignes à votre cas, sans y mettre de donnée sensible.
