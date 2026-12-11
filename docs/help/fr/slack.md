---
title: Slack
area: connections
summary: Lisez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c318882d06fc9c40
---
## Ce que la Machine lit

Les conversations auxquelles vous participez : les canaux, les canaux privés, les messages directs et les messages de groupe. Quand vous connectez Slack, elle lit les 7 derniers jours, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais une conversation d’elle-même. Elle lit un canal peu actif environ une fois par jour. Si une tâche a besoin des messages les plus récents, The Machine les lit immédiatement.

Les messages plus anciens, jusqu’à environ un an, sont importés ensuite, petit à petit, dans l’[historique](history.md).

Les personnes apparaissent sous leur nom et les applications sous le leur, jamais avec un identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme un ancien utilisateur Slack.

## Ce qu’elle peut envoyer

Dans la [boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis écrivez dans le champ en bas. Pour répondre à un message en particulier, passez le curseur dessus et choisissez **Répondre dans le fil**, ou touchez le message sur votre téléphone. Le message auquel vous répondez est encadré. Une réponse à un message déjà dans un fil reste dans ce fil. Sélectionnez **×** pour revenir au canal.

Rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. La touche Entrée ajoute une ligne. Si vous saisissez `@name`, personne ne reçoit de notification. Si vous saisissez `@channel`, `@here` ou `@everyone`, un avertissement s’affiche avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut tout de même rédiger un message direct à une personne. Une réponse au message Slack à l’origine d’une tâche est publiée dans le fil de ce message. Le brouillon porte la mention **Dans le fil** et attend votre approbation.

## Ce qu’elle conserve

Ce qu’elle lit reste sur votre Machine jusqu’à ce que vous le supprimiez ou que vous supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune donnée de connexion à Slack. Aucun modèle d’IA n’est entraîné sur vos données Slack. The Machine utilise l’IA, qui peut se tromper. Vous voyez donc chaque message avant son envoi.

Quand un message arrive, Slack indique au service d’hébergement quelle conversation contient de nouveaux messages. Celui-ci transmet uniquement cette information à votre Machine et ne stocke rien.

## Connecter Slack

1. Ouvrez **Connexions**, puis **Chat** et **Slack**. Choisissez **Se connecter avec Slack**, puis autorisez l’accès dans Slack. Sur votre propre ordinateur, associez d’abord Slack à votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs arrivent en premier : une conversation contenant un nouveau message est ensuite lue, généralement en quelques minutes. Slack autorise les applications à lire environ une conversation par minute, donc les anciens messages sont importés en quelques heures.

Vous pouvez aussi utiliser une clé API Maton : connectez-vous sur maton.ai, connectez-y Slack et copiez votre clé API Maton depuis Accueil. Ouvrez ensuite **Ou utilisez une clé API Maton** sous Slack et collez la clé, ou exécutez `assistant connect slack` sur votre propre ordinateur. Une connexion Slack établie par Maton continue de fonctionner comme avant.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis Slack, **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack sur votre page de configuration.

## Désinstaller l’application dans Slack

Si vous vous êtes connecté avec Slack, ouvrez la page Gérer les applications de votre espace de travail dans Slack et supprimez The Machine. La lecture s’arrête immédiatement et vous devrez vous reconnecter. Les données déjà importées sont conservées. Si vous utilisez Maton, supprimez la connexion Slack dans Maton et la clé API Maton que vous avez fournie. Un administrateur Slack peut aussi supprimer l’une ou l’autre application de l’espace de travail depuis Gérer les applications.
