---
title: Slack
area: connections
summary: Consultez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: f0a2d92c75e5b916
---
## Ce que Slack peut lire

Les conversations auxquelles vous participez : les canaux, les canaux privés, les messages directs et les messages de groupe. Slack lit les 7 derniers jours lorsque vous connectez votre compte, puis tous les nouveaux messages. The Machine ne rejoint jamais un canal et n’ouvre jamais une conversation de son propre chef. Un canal peu actif est lu environ une fois par jour. Si une tâche a besoin des messages les plus récents d’un canal, The Machine les lit immédiatement.

Les messages plus anciens, sur environ un an, sont importés ensuite, petit à petit, dans l’[historique](history.md).

Les personnes apparaissent sous leur nom, et les applications sous le leur, jamais avec un identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme un ancien utilisateur Slack.

## Ce que Slack peut envoyer

Depuis la [boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis écrivez dans le champ en bas. Pour répondre à un message précis, survolez-le et choisissez **Répondre dans le fil**, ou touchez le message sur un téléphone. Le message auquel vous répondez est encadré. Si vous répondez à un message déjà dans un fil, votre réponse y reste. Sélectionnez **×** pour revenir au canal.

Rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Entrée ajoute une nouvelle ligne. Saisir `@name` ne prévient personne. Si vous saisissez `@channel`, `@here` ou `@everyone`, un avertissement s’affiche avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut toujours rédiger un message direct à une personne. Si une tâche vient d’un message Slack, la réponse est ajoutée au fil de ce message. Son brouillon porte la mention **Dans le fil** et attend votre approbation.

Les réactions Slack s’affichent sur le message. Si vous avez connecté Slack avec **Se connecter avec Slack**, vous pouvez ajouter ou retirer vos propres réactions depuis le tableau de bord. Elles ne sont envoyées que lorsque vous appuyez dessus. Si vous vous êtes connecté avant l’ajout des réactions, le bouton de réaction n’apparaît pas. La fiche Slack affiche **Reconnecter pour ajouter des réactions**. Reconnectez Slack si vous souhaitez utiliser les réactions. Une connexion Slack via une clé API Maton ne permet pas d’envoyer de réactions.

## The Machine dans Slack

Si cette fonctionnalité est disponible pour votre équipe, mentionnez The Machine ou écrivez-lui dans Slack, et votre Machine vous répondra. Dans **Connexions**, **Chat**, **The Machine dans Slack**, vous pouvez voir les espaces de travail où elle se trouve. Le propriétaire ou l’administrateur d’une Fleet Travail peut appuyer sur **Ajouter à Slack**. La page de votre compte s’ouvre dans le navigateur, puis vous pouvez autoriser l’accès dans Slack. Cette fonctionnalité est proposée à certaines équipes à titre d’essai.

Posez-lui les mêmes questions que vous poseriez à Claude ou ChatGPT avec The Machine connectée : quelles tâches vous avez à faire, ce qui est prévu aujourd’hui, ce qu’une personne a écrit, ou demandez-lui de mettre une tâche en attente, de la renommer ou de la terminer. Elle utilise les mêmes outils qu’eux, sur votre Machine. Toute action qui écrit ou envoie quelque chose devient une tâche, et rien n’est envoyé sans votre accord. Un bonjour, un merci ou **help** reçoit une réponse immédiate.

## Ce qu’elle conserve

Tout ce que The Machine lit reste sur votre Machine, jusqu’à ce que vous le supprimiez ou supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune connexion Slack, et aucun modèle d’IA n’est entraîné avec vos données Slack. The Machine utilise l’IA, qui peut se tromper. Rien n’est donc envoyé sans votre approbation.

Lorsqu’un message arrive, Slack indique au service d’hébergement dans quelle conversation il y a du nouveau. Le service transmet uniquement cette information à votre Machine et ne conserve rien.

## Connecter Slack

1. Ouvrez **Connexions**, puis **Chat**, **Slack** et **Se connecter avec Slack**, puis autorisez l’accès dans Slack. Sur votre propre ordinateur, associez d’abord votre compte à celui de themachine.computer.
2. Les nouveaux messages et les messages directs arrivent en premier : les conversations avec un nouveau message sont ensuite lues, généralement en quelques minutes. Slack autorise les applications à lire environ une conversation par minute. Les anciens messages sont donc importés sur plusieurs heures.

Une connexion Maton existante continue de fonctionner. Ouvrez-la dans **Connexions**, puis **Chat**, et appuyez sur **Se connecter avec Slack**. Connectez-vous avec le même compte Slack et dans le même espace de travail pour conserver votre historique et vos paramètres.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez Slack, puis **Détails** et **Déconnecter**. Les données déjà importées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack dans votre page de configuration.

## Désinstaller Slack

Si vous vous êtes connecté avec Slack, ouvrez la page de gestion des applications de votre espace de travail dans Slack et supprimez The Machine. La lecture s’arrête immédiatement et vous devrez vous reconnecter. Les données déjà importées restent disponibles. Si vous utilisez Maton, supprimez la connexion Slack dans Maton ainsi que la clé API Maton que vous avez fournie. Un administrateur Slack peut aussi supprimer l’une ou l’autre application de l’espace de travail depuis la page de gestion des applications.
