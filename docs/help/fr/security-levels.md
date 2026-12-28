---
title: Niveaux de sécurité
area: security
summary: Un seul réglage, Standard ou Prudent, définit vos paramètres de sécurité et de confidentialité. L’admin d’une Fleet Travail choisit le niveau de la Fleet.
covers: settings:security
code: machine/security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: a5ed90dccee60108
---
## Deux niveaux

Ouvrez **Paramètres**, puis **Sécurité**.

- **Standard** : les réglages par défaut actuels. Rien ne change.
- **Prudent** : des réglages plus stricts, pour réduire les informations sur votre téléphone et ce qui est partagé.

Un niveau sert de point de départ. Si vous modifiez un réglage, le niveau devient **Personnalisé**. Sélectionnez de nouveau un niveau pour rétablir ses réglages. Le niveau Standard ne réactive jamais les apprentissages ni les sujets de l’aide pour l’équipe de The Machine : vous pouvez les réactiver uniquement avec **Aider à améliorer The Machine**.

## Ce que le mode Prudent change pour vous

- **Texte dans les notifications** désactivé : une notification indique « Nouvelle tâche » ou « Prêt », sans préciser le contenu de la tâche.
- **Proposer d’enregistrer les identifiants** désactivé. Les sites auxquels vous êtes connecté et que vous avez enregistrés le restent jusqu’à ce que vous touchiez **Oublier tous les identifiants enregistrés**.
- **Rechercher les contacts pro** désactivé, et les apprentissages et les sujets de l’aide ne sont pas transmis à l’équipe de The Machine.
- **Vérifier lesquels de mes contacts ont une Machine** et **Laisser les personnes qui ont mon e-mail me trouver** désactivés.
- **Ce que d’autres Machines peuvent demander à la mienne** réglé sur **Désactivé** : aucune planification avec d’autres Machines. Consultez [Les amis et le Network](friends.md#scheduling-with-other-machines).
- Dans une famille, vous devez d’abord donner votre accord pour partager vos disponibilités. Avec vos amis, le contexte de la réunion n’est pas partagé.

Le mode Prudent conserve votre historique comme le mode Standard : les activités de votre Machine restent enregistrées jusqu’à ce que vous supprimiez ce qui les concerne, et sont protégées sur le disque de la même façon.

## Niveau d’une Fleet Travail

Le propriétaire ou un admin de la Fleet choisit le niveau dans les paramètres de la Fleet : dans **Paramètres** › **Compte**, appuyez sur **Fleet**. Tout le monde dans la Fleet voit le niveau choisi. En mode Prudent :

- Les réponses aux collègues attendent votre accord, sans noms et seulement à propos des personnes liées à vos comptes professionnels.
- Les mises en relation et les transferts attendent aussi votre accord.
- Le Graph de l’équipe partage les e-mails des clients, sans leurs pièces jointes.
- Les notifications des tâches professionnelles n’affichent pas leur texte.
- Les contacts professionnels ne sont pas recherchés.
- Votre Machine ne vérifie pas vos contacts sur le Network et ne permet pas qu’on vous trouve avec votre e-mail, sauf si vous avez activé ces options vous-même.
- Tout le monde doit se reconnecter tous les 7 jours.
- Un lien d’invitation ne fonctionne qu’avec l’adresse e-mail à laquelle il a été envoyé.

Les membres peuvent choisir des réglages plus stricts que ceux de la Fleet, mais pas moins stricts. Leurs choix personnels sont conservés et s’appliquent de nouveau si la Fleet repasse en mode Standard.

## Identique dans les deux niveaux

Rien n’est envoyé sans votre accord. Les actions **Faire** et les agents de programmation fonctionnent de la même façon. Pour vous connecter, un code d’authentification ou une clé d’accès est toujours nécessaire.
