---
title: Slack
area: connections
summary: Lisez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c17781ad2df3d670
---
## Ce que The Machine lit

Les conversations dont vous faites partie : canaux, canaux privés, messages directs et messages de groupe. Quand vous connectez Slack, The Machine lit les 7 derniers jours, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais une conversation d’elle-même. Elle lit les canaux peu actifs environ une fois par jour. Si une tâche a besoin des messages les plus récents d’un canal, The Machine les lit immédiatement.

Les anciens messages, jusqu’à environ un an, arrivent ensuite, petit à petit, dans [l’historique](history.md).

Les personnes apparaissent sous leur nom et les applications sous le leur, jamais sous un identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme un ancien utilisateur Slack.

## Ce qu’elle peut envoyer

Dans la [boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis écrivez dans le champ en bas. Pour répondre à un message précis, passez le curseur dessus et choisissez **Répondre dans le fil**, ou touchez le message sur un téléphone. Le message auquel vous répondez est encadré. Une réponse à un message déjà dans un fil reste dans ce fil. Sélectionnez **×** pour revenir au canal.

Rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. La touche Entrée ajoute une nouvelle ligne. Si vous saisissez `@name`, la personne ne reçoit pas de notification. Si vous saisissez `@channel`, `@here` ou `@everyone`, un avertissement s’affiche avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, vous pouvez seulement la lire.

Une tâche peut tout de même préparer un brouillon de message direct à une personne. Une réponse au message Slack à l’origine de la tâche est publiée dans le fil de ce message. Son brouillon porte la mention **Dans le fil** et attend votre approbation.

Les réactions Slack s’affichent sur le message. Avec **Se connecter avec Slack**, vous pouvez ajouter ou retirer vos propres réactions depuis le tableau de bord. Elles ne sont envoyées que lorsque vous appuyez dessus. Si vous vous êtes connecté avant l’ajout des réactions, aucun bouton de réaction ne s’affiche. La carte Slack indique alors **Reconnectez-vous pour ajouter des réactions**. Reconnectez-vous si vous souhaitez en ajouter. Slack connecté avec une clé API Maton ne permet pas d’envoyer des réactions.

## The Machine dans Slack

Si cette fonctionnalité est disponible pour votre équipe, mentionnez The Machine ou écrivez-lui dans Slack, et votre Machine vous répondra. **Connexions**, **Chat**, **The Machine dans Slack** affiche les espaces de travail où elle se trouve. Le propriétaire ou un administrateur d’une Fleet Travail peut appuyer sur **Ajouter à Slack** à cet endroit. La page de votre compte s’ouvre dans le navigateur, puis vous pouvez autoriser l’accès dans Slack. La fonctionnalité est en période d’essai pour certaines équipes.

## Ce qu’elle conserve

Les données qu’elle lit restent sur votre Machine jusqu’à ce que vous les supprimiez ou supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune connexion Slack, et aucun modèle d’IA n’est entraîné avec vos données Slack. The Machine utilise l’IA, qui peut se tromper. Rien n’est donc envoyé sans votre approbation.

Lorsqu’un message arrive, Slack indique au service d’hébergement quelle conversation a été mise à jour. Le service transmet cette seule information à votre Machine et ne conserve rien.

## Connecter Slack

1. **Connexions**, **Chat**, **Slack**, puis **Se connecter avec Slack**. Autorisez l’accès dans Slack. Sur votre propre ordinateur, associez d’abord votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs arrivent en premier : les conversations contenant un nouveau message sont lues ensuite, généralement en quelques minutes. Slack autorise les applications à lire environ une conversation par minute. Les anciens messages arrivent donc sur plusieurs heures.

Une connexion Maton existante continue de fonctionner. Ouvrez-la dans **Connexions**, puis **Chat**, et appuyez sur **Se connecter avec Slack**. Connectez-vous avec le même utilisateur Slack dans le même espace de travail pour conserver votre historique et vos paramètres.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Slack, **Détails**, puis **Déconnecter**. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack dans votre page de configuration.

## Désinstaller Slack

Si vous vous êtes connecté avec Slack : ouvrez la page de gestion des applications de votre espace de travail dans Slack et supprimez The Machine. Elle cesse aussitôt de lire les conversations et vous demande de vous connecter à nouveau. Les données déjà importées restent. Si vous utilisez Maton, supprimez la connexion Slack dans Maton et supprimez la clé API Maton que vous avez fournie. Un administrateur Slack peut aussi supprimer l’une ou l’autre application de l’espace de travail depuis la page de gestion des applications.
