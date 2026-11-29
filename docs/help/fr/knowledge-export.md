---
title: Connaissances pour une autre IA
area: settings
summary: Emportez ce que votre Machine a appris vers n’importe quelle autre IA, dans des fichiers texte lisibles par toutes les IA.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9d357fb0d01b20af
---
Tout ce que votre Machine apprend vous appartient. Transmettez-le à une autre IA, comme ChatGPT ou Claude, ou gardez-le.

## Exporter

1. Dans **Paramètres** › **Général** › **Exporter**, appuyez sur **Exporter** à côté de **Connaissances pour une autre IA**.
2. **Texte des messages** est désactivé par défaut : seules la source et la date de chaque élément sont incluses. Activez cette option pour ajouter le texte.
3. Activez **Privé et Prudent** uniquement pour inclure les projets réservés à vous, les fils de discussion privés et les Fleet prudentes.
4. Vous pouvez définir une **Phrase secrète** (10 caractères minimum) pour chiffrer le fichier.
5. Appuyez sur **Télécharger**. Le fichier ne peut être téléchargé qu’une seule fois.

L’export fonctionne de la même façon sur une Machine hébergée et sur votre propre ordinateur.

## Contenu de l’export

- Personnes, organisations et projets : une page Markdown pour chacun, avec leurs relations.
- Informations et préférences : ce que votre Machine sait sur vous et sur eux.
- Informations antérieures : ce qui n’est plus valable (terminé ou remplacé), et par quoi. Les informations que vous avez supprimées ne sont pas incluses.
- Règles, style d’écriture et signatures : ce que suivent vos brouillons.
- Compétences : vos guides pratiques, activés ou non.
- Contexte : briefings d’équipe, lignes de résumé, promesses et tâches à faire.
- Historique : tâches terminées, propositions de votre Machine, modifications et décisions de votre part, messages envoyés et résultats. Le texte des messages est inclus uniquement si vous l’activez.
- Sources : la provenance de chaque élément, avec son identifiant et sa date.

Les contacts et les tâches sont aussi fournis dans des feuilles de calcul (CSV). Un fichier README à la racine explique à l’IA comment tout lire. Importez le fichier zip dans l’IA comme fichier de connaissances ou projet.

## Ce qui n’est pas inclus

Les mots de passe, clés et identifiants de connexion ne sont jamais inclus. Les données, paramètres et photos de vos collègues ne le sont pas non plus. Pour déplacer toute votre Machine, consultez [Passer sur un autre ordinateur](moving.md).

Pour les développeurs : [format du fichier](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
