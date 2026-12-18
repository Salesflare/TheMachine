---
title: Slack
area: connections
summary: Consultez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 0518bc059832e45b
---
## Ce que l’application lit

Les conversations auxquelles vous participez : les canaux, les canaux privés, les messages directs et les messages de groupe. À la connexion, elle lit les 7 derniers jours, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais une conversation d’elle-même. Un canal peu actif est consulté environ une fois par jour. Si une tâche a besoin des messages les plus récents, The Machine les lit tout de suite.

Les anciens messages, jusqu’à environ un an, sont ensuite importés progressivement dans l’[historique](history.md).

Les personnes apparaissent sous leur nom et les applications sous le leur, jamais avec un ID Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme un ancien utilisateur Slack.

## Ce qu’elle peut envoyer

Depuis la [Boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis écrivez dans le champ en bas. Pour répondre à un message précis, survolez-le et choisissez **Répondre dans le fil**, ou touchez le message sur un téléphone. Le message auquel vous répondez est encadré. Une réponse à un message déjà dans un fil reste dans ce fil. Sélectionnez **×** pour revenir au canal.

Rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. La touche Entrée ajoute une nouvelle ligne. Si vous saisissez `@name`, la personne ne reçoit pas de notification. Si vous saisissez `@channel`, `@here` ou `@everyone`, un avertissement s’affiche avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut tout de même rédiger un message direct à une personne. Une réponse au message Slack à l’origine d’une tâche est publiée dans le fil de ce message. Le brouillon indique **Dans le fil** et attend votre approbation.

Les réactions Slack s’affichent sur le message. Avec **Se connecter avec Slack**, vous pouvez ajouter ou retirer vos propres réactions depuis le tableau de bord. Elles ne sont envoyées que lorsque vous appuyez dessus. Une connexion créée avant l’ajout des réactions n’a pas de bouton de réaction. Sa carte Slack affiche **Se reconnecter pour ajouter des réactions**. Reconnectez-vous quand vous souhaitez utiliser les réactions. Une connexion Slack via une clé API Maton ne permet pas d’envoyer des réactions.

## Ce qu’elle conserve

Les données qu’elle lit restent sur votre Machine jusqu’à ce que vous les supprimiez ou que vous supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune connexion Slack, et aucun modèle d’IA n’est entraîné sur vos conversations Slack. The Machine utilise l’IA, qui peut se tromper. Rien n’est donc envoyé sans votre approbation.

Quand un message arrive, Slack indique au service d’hébergement quelle conversation a reçu un nouveau message. Le service transmet uniquement cette information à votre Machine et ne stocke rien.

## Connecter Slack

1. Sélectionnez **Connexions**, **Chat**, **Slack**, puis **Se connecter avec Slack**, et autorisez l’accès dans Slack. Sur votre ordinateur personnel, associez d’abord votre compte sur themachine.computer.
2. Les nouveaux messages, y compris les messages directs, sont importés en premier. Une conversation qui contient un nouveau message est ensuite consultée, généralement en quelques minutes. Slack limite la lecture des applications à environ une conversation par minute. Les anciens messages sont donc importés sur plusieurs heures.

Une connexion Maton existante continue de fonctionner. Ouvrez-la dans **Connexions**, puis **Chat**, et appuyez sur **Se connecter avec Slack**. Connectez-vous avec le même compte Slack dans le même espace de travail pour conserver votre historique et vos paramètres.

## Supprimer la connexion

- Dans le tableau de bord : sélectionnez **Connexions**, ouvrez Slack, puis **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack sur votre page de configuration.

## Désinstaller Slack

Si vous êtes connecté avec Slack, ouvrez la page Gérer les applications de votre espace de travail dans Slack, puis supprimez The Machine. La lecture s’arrête immédiatement et vous devrez vous reconnecter. Les données déjà importées sont conservées. Si vous utilisez Maton, supprimez la connexion Slack dans Maton, puis la clé API Maton que vous avez fournie. Un administrateur Slack peut aussi supprimer l’une ou l’autre des applications de l’espace de travail depuis la section Gérer les applications.
