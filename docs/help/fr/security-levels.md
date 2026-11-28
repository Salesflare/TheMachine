---
title: Niveaux de sécurité
area: security
summary: Un seul réglage, Standard ou Prudent, définit vos paramètres de sécurité et de confidentialité. L’admin d’une Fleet Travail choisit le niveau pour toute la Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 9e607c8503623763
---
## Deux niveaux

Ouvrez **Paramètres**, puis **Sécurité**.

- **Standard** : les paramètres par défaut actuels. Rien ne change.
- **Prudent** : des paramètres plus stricts, pour réduire les données présentes sur votre téléphone et celles qui sont conservées.

Un niveau sert de point de départ. Si vous modifiez un paramètre, le niveau devient **Personnalisé**. Choisissez à nouveau un niveau pour rétablir ses paramètres.

## Ce que Prudent change pour vous

- **Texte dans les notifications** désactivé : une notification indique « Nouvelle tâche » ou « Prête », sans préciser le contenu de la tâche.
- **Proposer d’enregistrer les identifiants** désactivé. Les identifiants enregistrés pour les sites auxquels vous êtes connecté restent enregistrés jusqu’à ce que vous appuyiez sur **Oublier tous les identifiants enregistrés**.
- **Rechercher les contacts pro**, **Proposer de partager des apprentissages** et **Partager ce qu’on demande à l’aide** désactivés.
- **Vérifier lesquels de mes contacts ont une Machine** et **Laisser les personnes qui ont mon e-mail me trouver** désactivés.
- **Conserver les détails de « Faire »** désactivé : ils sont conservés 30 jours, au lieu de l’être jusqu’à ce que vous les supprimiez.
- **Ce que d’autres Machines peuvent demander à la mienne** réglé sur **Désactivé** : aucune planification avec d’autres Machines. Consultez l’article [Les amis et le Network](friends.md#scheduling-with-other-machines).
- Dans une Fleet Famille, votre accord est demandé avant de partager vos disponibilités. Avec vos amis, le contexte des réunions n’est pas partagé.

## Niveau d’une Fleet Travail

Le propriétaire de la Fleet ou un admin choisit le niveau dans les paramètres de la Fleet : dans **Paramètres** › **Compte**, appuyez sur **Fleet**. Tous les membres de la Fleet voient ce niveau. Quand il est réglé sur Prudent :

- Les réponses aux collègues nécessitent votre accord, sans indiquer de nom, et seulement à propos des personnes issues de vos comptes professionnels.
- Les présentations et les transferts nécessitent aussi votre accord.
- Le Graph d’équipe partage les e-mails des clients sans leurs pièces jointes.
- Les notifications des tâches professionnelles n’affichent aucun texte.
- Les contacts professionnels ne sont pas recherchés.
- Votre Machine ne vérifie pas vos contacts sur le Network et ne permet pas de vous trouver avec votre adresse e-mail, sauf si vous avez activé ces options vous-même.
- Tout le monde doit se reconnecter tous les 7 jours.
- Un lien d’invitation ne fonctionne qu’avec l’adresse e-mail à laquelle il a été envoyé.

Les membres peuvent choisir des paramètres plus stricts que ceux de la Fleet, mais pas moins stricts. Leurs propres choix sont conservés et réapparaissent si la Fleet repasse sur Standard.

## Les mêmes dans les deux niveaux

Rien n’est envoyé sans votre accord : vous voyez chaque brouillon et appuyez sur **Envoyer**. Faire et les agents de programmation fonctionnent de la même façon. La connexion nécessite toujours un code d’authentification ou une clé d’accès.
