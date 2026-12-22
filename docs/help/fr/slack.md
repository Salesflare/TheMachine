---
title: Slack
area: connections
summary: Lisez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la Boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 2692138da5604a7c
---
## Ce que The Machine lit

Les conversations auxquelles vous participez : les canaux, les canaux privés, les messages directs et les messages de groupe. À la connexion, elle lit les 7 derniers jours, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais une conversation d’elle-même. Un canal peu actif est lu environ une fois par jour. Si une tâche a besoin des messages les plus récents, The Machine les lit immédiatement.

Environ un an d’anciens messages est ensuite importé sous forme d’[historique](history.md), petit à petit.

Un message transféré indique son auteur, une publication d’application indique son contenu et un fichier partagé indique son nom. Le fichier lui-même n’est pas lu.

Les personnes apparaissent sous leur nom et les applications sous le leur, jamais avec un identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme ancien utilisateur Slack.

## Ce qu’elle peut envoyer

Dans la [Boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis écrivez dans le champ en bas. Pour répondre à un message précis, passez le curseur dessus et choisissez **Répondre dans le fil**, ou touchez le message sur un téléphone. Le message auquel vous répondez est encadré. Une réponse à un message déjà dans un fil reste dans ce fil. Sélectionnez **×** pour revenir au canal.

Aucun message n’est envoyé avant que vous appuyiez sur **Envoyer**. Entrée ajoute une nouvelle ligne. Si vous saisissez `@name`, personne ne sera averti. Si vous saisissez `@channel`, `@here` ou `@everyone`, un avertissement s’affiche avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut tout de même préparer un brouillon de message direct à une personne. Une réponse au message Slack à l’origine d’une tâche est publiée dans le fil de ce message. Le brouillon indique **Dans le fil** et attend votre approbation.

Les réactions Slack apparaissent sur le message. Avec Se connecter avec Slack, vous pouvez ajouter ou retirer vos propres réactions depuis le tableau de bord. Elles ne sont envoyées que lorsque vous appuyez dessus. Si vous vous êtes connecté avant l’ajout des réactions, le bouton de réaction n’apparaît pas. La fiche Slack indique **Se reconnecter pour ajouter des réactions**. Reconnectez-vous si vous voulez les utiliser. Une connexion Slack établie avec une clé API Maton ne permet pas d’envoyer des réactions.

## The Machine dans Slack

Si votre équipe y a accès, mentionnez The Machine ou écrivez-lui dans Slack : votre Machine vous répond. **Connexions**, **Chat**, **The Machine dans Slack** affiche les espaces de travail dont elle fait partie. Le propriétaire ou un administrateur d’une Fleet Travail peut appuyer sur **Ajouter à Slack** à cet endroit. La page de votre compte s’ouvre dans le navigateur, puis vous pouvez autoriser l’application dans Slack. Cette fonctionnalité est proposée à certaines équipes pendant sa phase de test.

Posez-lui les mêmes questions que vous poseriez à Claude ou ChatGPT avec The Machine connectée : quelles tâches vous avez à faire, ce qui est prévu aujourd’hui, ce qu’une personne a écrit, ou demandez-lui de mettre une tâche en attente, de la renommer ou de la terminer. Elle utilise les mêmes outils que ces assistants, sur votre Machine. Toute action qui écrit ou envoie quelque chose devient une tâche, et rien n’est envoyé sans votre accord. Un bonjour, un merci ou **help** reçoit une réponse immédiate.

## Ce qu’elle conserve

Ce qu’elle lit reste sur votre Machine jusqu’à ce que vous le supprimiez ou supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucun identifiant de connexion Slack, et aucun modèle d’IA n’est entraîné avec vos données Slack. The Machine utilise l’IA, qui peut se tromper. Rien n’est donc envoyé sans votre approbation.

Quand un message arrive, Slack indique au service d’hébergement dans quelle conversation il y a du nouveau. Le service transmet uniquement cette information à votre Machine et ne stocke rien.

## Connecter Slack

1. **Connexions**, **Chat**, **Slack**, puis **Se connecter avec Slack**, et autorisez l’application dans Slack. Sur votre propre ordinateur, associez-la d’abord à votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs arrivent en premier : une conversation contenant un nouveau message est lue ensuite, généralement en quelques minutes. Slack autorise les applications à lire environ une conversation par minute. Les messages plus anciens sont donc importés sur plusieurs heures.

Une connexion Maton existante continue de fonctionner. Ouvrez-la dans **Connexions**, puis **Chat**, et appuyez sur **Se connecter avec Slack**. Connectez-vous avec le même compte Slack dans le même espace de travail pour conserver votre historique et vos paramètres.

## Retirer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Slack, sélectionnez **Détails**, puis **Déconnecter**. Les données déjà importées restent conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack sur votre page de configuration.

## Désinstaller l’application dans Slack

Si vous vous êtes connecté avec Slack, ouvrez la page Gérer les applications de votre espace de travail dans Slack et supprimez The Machine. Elle cesse immédiatement de lire les conversations et vous demande de vous connecter à nouveau. Les données déjà importées restent conservées. Si vous utilisez Maton, supprimez la connexion Slack dans Maton et supprimez la clé API Maton que vous lui avez fournie. Un administrateur Slack peut aussi supprimer l’une ou l’autre application de l’espace de travail depuis la page Gérer les applications.
