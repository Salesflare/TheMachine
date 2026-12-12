---
title: Slack
area: connections
summary: Lisez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la Boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: d84a4dd3068f6f84
---
## Ce que The Machine lit

Les conversations auxquelles vous participez : les canaux, les canaux privés, les messages directs et les messages de groupe. À la connexion, The Machine lit les 7 derniers jours, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais de conversation d’elle-même. Un canal peu actif est lu environ une fois par jour. Si une tâche a besoin des messages les plus récents, The Machine les lit immédiatement.

Les messages plus anciens, jusqu’à environ un an, arrivent ensuite progressivement dans [l’historique](history.md).

Les personnes apparaissent sous leur nom, tout comme les applications, jamais sous un identifiant Slack. Si le compte Slack d’une personne n’existe plus, elle apparaît comme un ancien utilisateur Slack.

## Ce qu’elle peut envoyer

Dans la [Boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis saisissez votre message dans le champ en bas. Pour répondre à un message précis, survolez-le et choisissez **Répondre dans le fil**, ou touchez le message sur un téléphone. Le message auquel vous répondez est encadré. Une réponse à un message déjà dans un fil reste dans ce fil. Sélectionnez **×** pour revenir au canal.

Rien n’est envoyé avant que vous appuyiez sur **Envoyer**. La touche Entrée ajoute une nouvelle ligne. Saisir `@name` ne prévient personne. Si vous saisissez `@channel`, `@here` ou `@everyone`, un avertissement s’affiche avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut tout de même préparer un brouillon de message direct à une personne. Une réponse au message Slack à l’origine d’une tâche est envoyée dans le fil de ce message. Le brouillon porte la mention **Dans le fil** et attend votre approbation.

Les réactions Slack apparaissent sur le message. Vous pouvez ajouter ou retirer des réactions uniquement si vous êtes déjà connecté à Slack avec un compte autorisé à en ajouter. La connexion standard ne demande pas cette autorisation.

## Ce qu’elle conserve

Les données lues restent sur votre Machine jusqu’à ce que vous les supprimiez ou supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune connexion Slack, et aucun modèle d’IA n’est entraîné avec vos messages Slack. The Machine utilise l’IA, qui peut se tromper. Vous voyez donc chaque message avant son envoi.

Quand un message arrive, Slack indique au service d’hébergement quelle conversation contient des nouveautés. Celui-ci transmet uniquement cette information à votre Machine et ne stocke rien.

## Connecter Slack

1. **Connexions**, **Chat**, **Slack**, puis **Se connecter avec Slack**. Autorisez la connexion dans Slack. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs arrivent en premier : une conversation contenant un nouveau message est lue ensuite, généralement en quelques minutes. Slack autorise les applications à lire environ une conversation par minute. Les anciens messages arrivent donc progressivement sur quelques heures.

Vous pouvez aussi utiliser une clé API Maton : connectez-vous sur maton.ai, connectez Slack sur ce site et copiez votre clé API Maton depuis la page d’accueil. Ouvrez ensuite **Ou utilisez une clé API Maton** sous Slack et collez la clé, ou exécutez `assistant connect slack` sur votre propre ordinateur. Une connexion Slack établie via Maton continue de fonctionner comme avant.

## Supprimer Slack

- Dans le tableau de bord : ouvrez **Connexions**, puis Slack, **Détails** et enfin **Déconnecter**. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi cliquer sur **Retirer** à côté de Slack sur votre page de configuration.

## Désinstaller Slack

Si vous vous êtes connecté avec Slack : ouvrez la page de gestion des applications de votre espace de travail dans Slack et supprimez The Machine. Elle cesse immédiatement de lire les conversations et vous demande de vous reconnecter. Les données déjà importées restent. Si vous utilisez Maton, supprimez la connexion Slack dans Maton et supprimez la clé API Maton que vous lui avez fournie. Un administrateur Slack peut aussi supprimer l’une ou l’autre des applications de l’espace de travail depuis la page de gestion des applications.
