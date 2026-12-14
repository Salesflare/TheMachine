---
title: Slack
area: connections
summary: Consultez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 5bf3b07b04dc9495
---
## Ce que l’application lit

Les conversations auxquelles vous participez : canaux, canaux privés, messages directs et messages de groupe. Lors de la connexion, elle lit les 7 derniers jours, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais une conversation d’elle-même. Un canal peu actif est consulté environ une fois par jour. Si une tâche a besoin des messages les plus récents d’un canal, The Machine les lit tout de suite.

Les anciens messages, jusqu’à environ un an, arrivent ensuite dans l’[historique](history.md), petit à petit.

Les personnes apparaissent sous leur nom et les applications sous le leur, jamais sous un identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme un ancien utilisateur Slack.

## Ce qu’elle peut envoyer

Dans la [boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis saisissez votre message dans le champ en bas. Pour répondre à un message précis, passez le curseur dessus et choisissez **Répondre dans le fil**, ou touchez le message sur votre téléphone. Le message auquel vous répondez est encadré. Une réponse à un message déjà dans un fil reste dans ce fil. Sélectionnez **×** pour revenir au canal.

Aucun message n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Entrée ajoute une nouvelle ligne. Saisir `@name` ne prévient personne. Si vous saisissez `@channel`, `@here` ou `@everyone`, un avertissement s’affiche avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut quand même préparer un brouillon de message direct à une personne. Une réponse au message Slack à l’origine de la tâche est publiée dans le fil de ce message. Le brouillon affiche **Dans le fil** et attend votre approbation.

Les réactions Slack apparaissent sur le message. Avec Se connecter avec Slack, vous pouvez ajouter ou retirer votre propre réaction depuis le tableau de bord. Elle n’est envoyée que lorsque vous appuyez dessus. Une connexion établie avant l’ajout des réactions ne comporte pas de bouton de réaction. La fiche Slack affiche **Se reconnecter pour ajouter des réactions**. Reconnectez-vous quand vous souhaitez utiliser les réactions. Slack connecté avec une clé API Maton ne peut pas envoyer de réactions.

## Ce qu’elle conserve

Les données qu’elle lit restent sur votre Machine jusqu’à ce que vous les supprimiez ou supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune connexion Slack, et aucun modèle d’IA n’est entraîné sur vos données Slack. The Machine utilise l’IA, qui peut se tromper. Vous voyez donc chaque message avant son envoi.

Quand un message arrive, Slack indique au service d’hébergement quelle conversation contient une nouveauté. Celui-ci transmet uniquement cette information à votre Machine et ne conserve rien.

## Connecter Slack

1. Choisissez **Connexions**, **Chat**, **Slack**, puis **Se connecter avec Slack**, et autorisez l’accès dans Slack. Sur votre propre ordinateur, associez d’abord votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs arrivent en premier : une conversation contenant un nouveau message est lue ensuite, généralement en quelques minutes. Slack autorise les applications à lire environ une conversation par minute. Les messages plus anciens arrivent donc au fil de quelques heures.

Une connexion Maton existante continue de fonctionner. Ouvrez-la dans **Connexions**, puis **Chat**, et appuyez sur **Se connecter avec Slack**. Connectez-vous avec le même utilisateur Slack, dans le même espace de travail, pour conserver votre historique et vos paramètres.

## Supprimer la connexion

- Dans le tableau de bord : choisissez **Connexions**, ouvrez Slack, puis **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack sur votre page de configuration.

## Désinstaller l’application dans Slack

Si vous vous êtes connecté avec Slack, ouvrez la page de gestion des applications de votre espace de travail dans Slack et supprimez The Machine. La lecture s’arrête immédiatement et vous devrez vous reconnecter. Les données déjà importées sont conservées. Si vous utilisez Maton, supprimez la connexion Slack dans Maton, puis supprimez la clé API Maton que vous avez fournie. Un administrateur Slack peut aussi supprimer l’une ou l’autre application de l’espace de travail depuis la section de gestion des applications.
