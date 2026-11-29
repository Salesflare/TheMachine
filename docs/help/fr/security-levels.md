---
title: Niveaux de sécurité
area: security
summary: Un seul réglage, **Standard** ou **Prudent**, définit vos paramètres de sécurité et de confidentialité. L’admin d’une Fleet Travail choisit le niveau pour toute la Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 6b5ff7d5803b6c7b
---
## Deux niveaux

Ouvrez **Paramètres**, puis **Sécurité**.

- **Standard** : les réglages par défaut actuels. Rien ne change.
- **Prudent** : des réglages plus stricts, pour limiter les informations sur votre téléphone et ce qui est partagé.

Un niveau sert de point de départ. Si vous modifiez ensuite un réglage, le niveau passe à **Personnalisé**. Choisissez de nouveau un niveau pour réinitialiser les réglages.

## Ce que le niveau Prudent change pour vous

- **Texte dans les notifications** désactivé : une notification indique « Nouvelle tâche » ou « Prête », sans préciser le contenu de la tâche.
- **Proposer d’enregistrer les identifiants** désactivé. Les sites où vous êtes connectée restent enregistrés jusqu’à ce que vous appuyiez sur **Oublier tous les identifiants enregistrés**.
- **Rechercher les contacts pro**, **Proposer de partager des apprentissages** et **Partager ce qu’on demande à l’aide** désactivés.
- **Vérifier lesquels de mes contacts ont une Machine** et **Laisser les personnes qui ont mon e-mail me trouver** désactivés.
- **Ce que d’autres Machines peuvent demander à la mienne** réglé sur **Désactivé** : aucun rendez-vous ne peut être planifié avec d’autres Machines. Consultez [Les amis et le Network](friends.md#scheduling-with-other-machines).
- Dans une Fleet Famille, les disponibilités vous sont soumises avant d’être communiquées. Avec des amis, le contexte des réunions n’est pas communiqué.

Le niveau Prudent conserve votre historique comme le niveau Standard : les informations sur la façon dont votre Machine a effectué son travail restent enregistrées jusqu’à ce que vous supprimiez les éléments concernés, avec la même protection sur le disque.

## Niveau d’une Fleet Travail

Le propriétaire ou un admin de la Fleet choisit le niveau dans les paramètres de la Fleet : dans **Paramètres** › **Compte**, appuyez sur **Fleet**. Tout le monde dans la Fleet voit ce niveau. En mode Prudent :

- Les réponses aux collègues attendent votre accord, sans noms, et concernent seulement les personnes de vos comptes professionnels.
- Les mises en relation et les transferts attendent aussi votre accord.
- Le Graph d’équipe partage les e-mails des clients sans leurs pièces jointes.
- Les notifications des tâches professionnelles n’affichent aucun texte.
- Les contacts professionnels ne sont pas recherchés.
- Votre Machine ne vérifie pas vos contacts sur Network et ne permet pas qu’on vous trouve par e-mail, sauf si vous avez activé ces options vous-même.
- Tout le monde doit se reconnecter tous les 7 jours.
- Un lien d’invitation ne fonctionne qu’avec l’adresse e-mail à laquelle il a été envoyé.

Les membres peuvent choisir des réglages plus stricts que ceux de la Fleet, mais pas moins stricts. Leurs propres choix sont conservés et réappliqués si la Fleet repasse en mode Standard.

## Identique dans les deux niveaux

Rien n’est envoyé sans votre accord : vous voyez chaque brouillon et appuyez sur **Envoyer**. **Faire** et les agents de programmation fonctionnent de la même façon. Pour vous connecter, un code d’authentification ou une clé d’accès est toujours nécessaire.
