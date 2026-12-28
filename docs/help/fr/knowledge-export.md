---
title: Connaissances pour une autre IA
area: settings
summary: Emportez ce que votre Machine a appris vers une autre IA, sous forme de fichiers simples lisibles par n’importe quelle IA.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9c09055d277692e6
---
Tout ce que votre Machine apprend vous appartient. Transférez-le vers une autre IA, comme ChatGPT ou Claude, ou gardez-le.

## Exporter

1. Dans **Paramètres** › **Général** › **Exporter**, appuyez sur **Exporter** à côté de **Connaissances pour une autre IA**.
2. **Texte des messages** est désactivé par défaut : seuls l’origine de chaque élément et sa date sont indiquées. Activez cette option pour inclure le texte.
3. Activez **Privé et Prudent** uniquement pour inclure les projets réservés à vous seul, les fils de discussion privés et les Fleets au niveau Prudent.
4. Vous pouvez définir une **Phrase secrète** (10 caractères minimum) pour chiffrer le fichier.
5. Appuyez sur **Télécharger**. Le fichier ne peut être téléchargé qu’une seule fois.

Le fonctionnement est le même sur une Machine hébergée et sur votre propre ordinateur.

## Contenu de l’export

- Personnes, organisations et projets : une page Markdown pour chacun, avec leurs relations.
- Faits et préférences : ce que votre Machine sait à votre sujet et au sujet des autres.
- Faits passés : ce qui n’est plus vrai (terminé ou remplacé), avec ce qui l’a remplacé. Les faits que vous avez supprimés n’y figurent pas.
- Règles, style d’écriture et signatures : ce que suivent vos brouillons.
- Compétences : vos guides pratiques, activés ou désactivés.
- Contexte : briefs d’équipe, lignes de synthèse, promesses et tâches en cours.
- Événements : tâches terminées, propositions de votre Machine, modifications et décisions de votre part, éléments envoyés et résultats. Le texte des messages est inclus uniquement si vous activez cette option.
- Sources : l’origine de chaque élément, avec son identifiant et sa date, ainsi que les modifications apportées à un message après sa lecture. Pour un message supprimé de sa source, seuls son identifiant et sa date de suppression sont conservés. Les messages que vous avez exclus et les personnes que vous avez supprimées n’y figurent pas du tout.
- Création : le modèle d’IA et la version de votre Machine qui ont rédigé chaque élément, ainsi que les instructions de départ.

Les contacts et les tâches sont aussi fournis sous forme de feuilles de calcul (CSV). Un fichier README placé à la racine explique à l’IA comment tout lire. Importez le fichier zip dans l’IA en tant que fichier de connaissances ou projet.

## Éléments exclus

Les mots de passe, clés et identifiants de connexion ne sont jamais inclus. Les données, paramètres et photos de vos collègues ne le sont pas non plus. Pour transférer toute votre Machine, consultez [Passer à un autre ordinateur](moving.md).

Pour les développeurs : [le format de fichier](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
