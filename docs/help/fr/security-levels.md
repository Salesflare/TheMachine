---
title: Niveaux de sécurité
area: security
summary: Un seul réglage, Standard ou Prudent, définit vos paramètres de sécurité et de confidentialité. L’admin d’une Fleet Travail choisit un niveau pour toute la Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: df722642c7fc2ef1
---
## Deux niveaux

Ouvrez **Paramètres**, puis **Sécurité**.

- **Standard** : les réglages par défaut actuels. Rien ne change.
- **Prudent** : des réglages plus stricts, pour limiter ce qui se trouve sur votre téléphone et ce qui est partagé.

Un niveau sert de point de départ. Si vous modifiez un réglage, le niveau affiché devient **Personnalisé**. Choisissez à nouveau un niveau pour rétablir ses réglages.

## Ce que le mode Prudent change pour vous

- **Texte dans les notifications** désactivé : une notification indique « Nouvelle tâche » ou « Prête », sans préciser le contenu de la tâche.
- **Proposer d’enregistrer les identifiants** désactivé. Les sites auxquels vous êtes connecté et dont vous avez enregistré les identifiants le restent jusqu’à ce que vous appuyiez sur **Oublier tous les identifiants enregistrés**.
- **Rechercher les contacts pro**, **Proposer de partager des apprentissages** et **Partager ce qu’on demande à l’aide** désactivés.
- **Vérifier lesquels de mes contacts ont une Machine** et **Laisser les personnes qui ont mon e-mail me trouver** désactivés.
- **Ce que d’autres Machines peuvent demander à la mienne** réglé sur **Désactivé** : aucun échange de disponibilités avec d’autres Machines. Consultez [Amis et Network](friends.md#scheduling-with-other-machines).
- Dans une Fleet Famille, les créneaux libres ou occupés nécessitent d’abord votre accord. Avec vos amis, le contexte des réunions n’est pas partagé.

Le mode Prudent conserve votre historique comme le mode Standard : l’historique du travail effectué par votre Machine reste jusqu’à ce que vous supprimiez les éléments concernés, et il est protégé sur le disque de la même manière.

## Niveau d’une Fleet Travail

La personne propriétaire de la Fleet ou un admin choisit le niveau dans les paramètres de la Fleet : dans **Paramètres** › **Compte**, appuyez sur **Fleet**. Tous les membres de la Fleet le voient. En mode Prudent :

- Les réponses aux collègues attendent votre accord, sans noms, et uniquement à propos de personnes de vos comptes professionnels.
- Les présentations et les transferts attendent aussi votre accord.
- Le Graph d’équipe partage les e-mails des clients, sans leurs pièces jointes.
- Les notifications des tâches professionnelles n’affichent aucun texte.
- Les contacts professionnels ne sont pas recherchés.
- Votre Machine ne vérifie pas vos contacts sur Network et ne permet pas qu’on vous trouve par e-mail, sauf si vous avez activé cette option vous-même.
- Tout le monde doit se reconnecter tous les 7 jours.
- Un lien d’invitation ne fonctionne qu’avec l’adresse e-mail à laquelle il a été envoyé.

Les membres peuvent choisir des réglages plus stricts que ceux de la Fleet, mais pas moins stricts. Leurs choix personnels sont conservés et réappliqués si la Fleet repasse en mode Standard.

## Identique dans les deux niveaux

Rien n’est partagé sans votre accord. **Faire** et les agents de programmation fonctionnent de la même manière. Pour vous connecter, vous devez toujours utiliser un code d’authentification ou une clé d’accès.
