---
title: Slack
area: connections
summary: Lisez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la Boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 8953d0e8d7467a75
---
## Ce que The Machine lit

Les conversations dont vous faites partie : les canaux, les canaux privés, les messages directs et les messages de groupe. Quand vous connectez Slack, The Machine lit les 7 derniers jours, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais une conversation d’elle-même. Un canal peu actif est lu environ une fois par jour. Si une tâche a besoin des messages les plus récents, The Machine les lit tout de suite.

Les messages plus anciens, datant d’environ un an, sont importés plus tard dans l’[historique](history.md), petit à petit.

Un message transféré est importé avec le nom de la personne qui l’a écrit, une publication d’application avec son contenu et un fichier partagé avec son nom. Le fichier lui-même n’est pas lu.

Les personnes apparaissent sous leur nom et les applications sous le leur, jamais sous un identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme un ancien utilisateur Slack.

## Ce que The Machine peut envoyer

Depuis la [Boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis écrivez dans le champ en bas. Pour répondre à un message précis, passez le curseur dessus et choisissez **Répondre dans le fil**, ou appuyez sur le message depuis un téléphone. Le message auquel vous répondez est encadré. Si vous répondez à un message qui se trouve déjà dans un fil, votre réponse y reste. Sélectionnez **×** pour revenir au canal.

Rien n’est envoyé avant que vous appuyiez sur **Envoyer**. La touche Entrée ajoute une nouvelle ligne. Si vous saisissez `@name`, la personne ne reçoit pas de notification. Si vous saisissez `@channel`, `@here` ou `@everyone`, un avertissement s’affiche avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut tout de même rédiger un message direct à une personne. Une réponse au message Slack à l’origine de la tâche est ajoutée au fil de ce message. Le brouillon indique **Dans le fil** et attend votre approbation.

Les réactions Slack s’affichent sur le message. Avec **Se connecter avec Slack**, vous pouvez ajouter ou retirer vos propres réactions depuis le tableau de bord. Elles ne sont envoyées que lorsque vous appuyez dessus. Si vous vous êtes connecté avant l’ajout des réactions, le bouton permettant d’en ajouter n’apparaît pas. La carte Slack affiche alors **Reconnecter pour ajouter des réactions**. Reconnectez-vous pour pouvoir les ajouter. Une connexion Slack via une clé API Maton ne permet pas d’envoyer de réactions.

## The Machine dans Slack

Si cette fonctionnalité est disponible pour votre équipe, mentionnez The Machine ou écrivez-lui dans Slack. Votre Machine vous répond. Dans **Connexions**, **Chat**, **The Machine dans Slack**, vous voyez les espaces de travail où elle est présente. Le propriétaire d’une Fleet Travail ou un administrateur peut appuyer sur **Ajouter à Slack**. La page de votre compte s’ouvre dans le navigateur, puis vous pouvez autoriser l’accès dans Slack. La fonctionnalité est en phase d’essai auprès de certaines équipes.

Posez-lui les mêmes questions que vous poseriez à Claude ou ChatGPT avec The Machine connectée : quelles tâches vous attendent, ce qui est prévu aujourd’hui, ce qu’une personne a écrit, ou demandez-lui de mettre une tâche en attente, de la renommer ou de la terminer. Elle utilise les mêmes outils que ces services, sur votre Machine. Toute action qui écrit ou envoie quelque chose devient une tâche, et rien n’est envoyé sans votre accord. Un bonjour, un merci ou **help** reçoit une réponse immédiate.

Exemples et détails sur ses réponses dans un canal : [Demander à The Machine dans Slack et Telegram](ask-in-chat.md).

## Ce que The Machine conserve

Tout ce que The Machine lit reste sur votre Machine jusqu’à ce que vous le supprimiez ou supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune connexion Slack, et aucun modèle d’IA n’est entraîné sur vos données Slack. The Machine utilise l’IA, qui peut se tromper. Rien n’est donc envoyé sans votre approbation.

Lorsqu’un message arrive, Slack indique au service d’hébergement quelle conversation contient de nouveaux messages. Celui-ci transmet uniquement cette information à votre Machine et ne stocke rien.

## Connecter Slack

1. Ouvrez **Connexions**, puis **Chat**, **Slack** et **Se connecter avec Slack**, puis autorisez l’accès dans Slack. Si vous utilisez votre propre ordinateur, associez-le d’abord à votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs sont importés en premier : une conversation contenant un nouveau message est lue ensuite, généralement en quelques minutes. Slack limite les applications à environ une conversation lue par minute. Les messages plus anciens sont donc importés sur plusieurs heures.

Une connexion Maton existante continue de fonctionner. Ouvrez-la dans **Connexions**, puis **Chat**, et appuyez sur **Se connecter avec Slack**. Connectez-vous avec le même compte Slack dans le même espace de travail pour conserver votre historique et vos paramètres.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis Slack, **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack sur votre page de configuration.

## Désinstaller l’application dans Slack

Si vous êtes connecté avec Slack, ouvrez la page de gestion des applications de votre espace de travail dans Slack et supprimez The Machine. Elle cesse immédiatement de lire les conversations et vous demande de vous reconnecter. Les données déjà importées sont conservées. Si vous utilisez Maton, supprimez la connexion Slack dans Maton et la clé API Maton que vous lui avez fournie. Un administrateur Slack peut également supprimer l’une ou l’autre application de l’espace de travail depuis la page de gestion des applications.
