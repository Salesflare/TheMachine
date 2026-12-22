---
title: Slack
area: connections
summary: Lisez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la Boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 3643ad23d6cc9ee7
---
## Ce que Slack lit

Les conversations dont vous faites partie : canaux, canaux privés, messages directs et messages de groupe. Slack lit les 7 derniers jours lorsque vous connectez votre compte, puis tous les nouveaux messages. Slack ne rejoint jamais un canal et n’ouvre jamais une conversation de son propre chef. Un canal peu actif est lu environ une fois par jour. Si une tâche a besoin des messages les plus récents, The Machine les lit immédiatement.

Les messages plus anciens, jusqu’à environ un an, sont importés plus tard dans [l’historique](history.md), petit à petit.

Un message transféré indique qui l’a écrit, une publication d’application indique son contenu et un fichier partagé indique son nom. Le fichier lui-même n’est pas lu.

Les personnes apparaissent sous leur nom et les applications sous le leur, jamais avec leur identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme ancienne utilisatrice de Slack.

## Ce que Slack peut envoyer

Depuis la [Boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis écrivez dans le champ en bas. Pour répondre à un message précis, passez le curseur dessus et choisissez **Répondre dans le fil**, ou touchez le message sur un téléphone. Le message auquel vous répondez est encadré. Une réponse à un message déjà dans un fil reste dans ce fil. Sélectionnez **×** pour revenir au canal.

Rien n’est envoyé avant que vous appuyiez sur **Envoyer**. La touche Entrée ajoute une nouvelle ligne. Si vous écrivez `@name`, personne ne recevra de notification. Si vous écrivez `@channel`, `@here` ou `@everyone`, un avertissement s’affiche avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut tout de même préparer un message direct à une personne. Une réponse au message Slack à l’origine d’une tâche est publiée dans le fil de ce message. Le brouillon porte la mention **Dans le fil** et attend votre approbation.

Les réactions Slack s’affichent sur le message. Avec **Se connecter avec Slack**, vous pouvez ajouter ou retirer vos propres réactions depuis le tableau de bord. Elles ne sont envoyées que lorsque vous appuyez dessus. Une connexion établie avant l’ajout des réactions ne propose pas de bouton de réaction. La fiche Slack indique **Reconnecter pour ajouter des réactions**. Reconnectez votre compte pour pouvoir en ajouter. Une connexion Slack via une clé API Maton ne permet pas d’envoyer de réactions.

## The Machine dans Slack

Si votre équipe y a accès, mentionnez The Machine ou écrivez-lui dans Slack, et votre Machine vous répond. **Connexions**, **Chat**, **The Machine dans Slack** affiche les espaces de travail où elle se trouve. La personne propriétaire ou administratrice d’une Fleet Travail peut appuyer sur **Ajouter à Slack** : la page de votre compte s’ouvre dans le navigateur, puis autorisez l’accès dans Slack. Cette fonctionnalité est en test auprès de certaines équipes.

Posez-lui les mêmes questions que vous poseriez à Claude ou ChatGPT avec The Machine connectée : quelles tâches figurent sur votre liste, que se passe-t-il aujourd’hui, qu’a écrit une personne, ou demandez-lui de mettre une tâche en attente, de la renommer ou de la terminer. Elle utilise les mêmes outils, sur votre Machine. Toute action qui écrit ou envoie quelque chose devient une tâche, et rien n’est envoyé sans votre accord. Un bonjour, un merci ou **aide** reçoit une réponse immédiate.

## Ce que Slack conserve

Les données lues restent sur votre Machine jusqu’à ce que vous les supprimiez ou supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune connexion Slack, et aucun modèle d’IA n’est entraîné sur vos données Slack. The Machine utilise l’IA, qui peut se tromper. Rien n’est donc envoyé sans votre approbation.

À l’arrivée d’un message, Slack indique au service d’hébergement quelle conversation a reçu de nouveaux messages. Celui-ci transmet uniquement cette information à votre Machine et ne stocke rien.

## Connecter Slack

1. Ouvrez **Connexions**, puis **Chat**, **Slack** et **Se connecter avec Slack**, puis autorisez l’accès dans Slack. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs sont importés en premier : les conversations ayant reçu un nouveau message sont ensuite lues, généralement en quelques minutes. Slack autorise les applications à lire environ une conversation par minute. Les anciens messages sont donc importés au fil de quelques heures.

Une connexion Maton existante continue de fonctionner. Ouvrez-la dans **Connexions**, puis **Chat**, et appuyez sur **Se connecter avec Slack**. Connectez-vous avec le même compte Slack dans le même espace de travail pour conserver votre historique et vos paramètres.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez Slack, puis **Détails** et **Déconnecter**. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack, sur votre page de configuration.

## Désinstaller l’application dans Slack

Si vous vous êtes connecté avec Slack, ouvrez la page Gérer les applications de votre espace de travail dans Slack et supprimez The Machine. Elle cesse immédiatement de lire les messages et vous demande de vous connecter à nouveau. Les données déjà importées restent. Si vous utilisez Maton, supprimez la connexion Slack dans Maton et la clé API Maton fournie. Une personne administratrice de Slack peut aussi supprimer l’une ou l’autre application de l’espace de travail dans Gérer les applications.
