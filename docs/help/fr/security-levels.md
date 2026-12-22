---
title: Niveaux de sécurité
area: security
summary: Un seul réglage, **Standard** ou **Prudent**, définit vos paramètres de sécurité et de confidentialité. L’administrateur d’une Fleet Travail choisit le niveau pour toute la Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: 6010c104c76304f6
---
## Deux niveaux

Ouvrez **Paramètres**, puis **Sécurité**.

- **Standard** : les paramètres par défaut actuels. Rien ne change.
- **Prudent** : un niveau plus strict, si vous voulez moins de données sur votre téléphone et moins de partage.

Un niveau sert de point de départ. Modifiez ensuite les paramètres de votre choix : le niveau affiché devient **Personnalisé**. Choisissez à nouveau un niveau pour rétablir ses paramètres.

## Ce que le niveau Prudent change pour vous

- **Texte dans les notifications** désactivé : une notification indique « Nouvelle tâche » ou « Prête », sans préciser le contenu de la tâche.
- **Proposer d’enregistrer les identifiants** désactivé. Les sessions des sites pour lesquels vous avez enregistré vos identifiants restent actives jusqu’à ce que vous touchiez **Oublier tous les identifiants enregistrés**.
- **Rechercher les contacts pro**, **Proposer de partager des apprentissages** et **Partager ce qu’on demande à l’aide** désactivés.
- **Vérifier lesquels de mes contacts ont une Machine** et **Laisser les personnes qui ont mon e-mail me trouver** désactivés.
- **Ce que d’autres Machines peuvent demander à la mienne** réglé sur **Désactivé** : aucune planification avec d’autres Machines. Consultez l’article [Les amis et le Network](friends.md#scheduling-with-other-machines).
- Dans une Fleet Famille, les disponibilités vous sont soumises pour approbation. Avec vos amis, le contexte des réunions est refusé.

Le niveau **Prudent** conserve votre historique comme **Standard** : les traces du travail effectué par votre Machine restent jusqu’à ce que vous supprimiez les éléments concernés. Elles sont protégées sur le disque de la même façon.

## Niveau d’une Fleet Travail

Le propriétaire de la Fleet ou un administrateur choisit le niveau dans les paramètres de la Fleet : dans **Paramètres** › **Compte**, sélectionnez **Fleet**. Tout le monde dans la Fleet voit le niveau choisi. Lorsqu’il est **Prudent** :

- Les réponses aux collègues attendent votre accord, sans noms, et portent seulement à propos des personnes de vos comptes professionnels.
- Les mises en relation et les transferts attendent aussi votre accord.
- Le Graph d’équipe partage les e-mails des clients sans leurs pièces jointes.
- Les notifications des tâches professionnelles n’affichent aucun texte.
- Les contacts professionnels ne sont pas recherchés.
- Votre Machine ne vérifie pas vos contacts sur le Network et ne permet pas qu’on vous trouve par e-mail, sauf si vous avez activé cette option vous-même.
- Tout le monde doit se reconnecter tous les 7 jours.
- Un lien d’invitation ne fonctionne qu’avec l’adresse e-mail à laquelle il a été envoyé.

Les membres peuvent choisir des paramètres plus stricts que ceux de la Fleet, mais pas moins stricts. Leurs propres choix sont conservés et réappliqués si la Fleet repasse à **Standard**.

## Identique dans les deux niveaux

Rien n’est partagé sans votre accord. **Faire** et les agents de programmation fonctionnent de la même façon. La connexion nécessite toujours un code d’authentification ou une clé d’accès.
