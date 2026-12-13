---
title: Slack
area: connections
summary: Consultez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 4d32dda44775365b
---
## Ce qu’elle lit

Les conversations dont vous faites partie : les canaux, les canaux privés, les messages directs et les messages de groupe. Elle lit les 7 derniers jours au moment de la connexion, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais de conversation d’elle-même. Un canal peu actif est lu environ une fois par jour. Si une tâche a besoin des messages les plus récents, The Machine les lit aussitôt.

Environ un an d’anciens messages arrive plus tard sous forme d’[historique](history.md), petit à petit.

Les personnes apparaissent sous leur nom et les applications sous le leur, jamais sous un identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme un ancien utilisateur Slack.

## Ce qu’elle peut envoyer

Depuis la [boîte de réception](people.md#reply-from-the-timeline), ouvrez un canal Slack ou un message direct de groupe, puis écrivez dans la zone en bas. Pour répondre à un message précis, passez le curseur dessus et choisissez **Répondre dans le fil**, ou touchez le message sur votre téléphone. Le message auquel vous répondez est encadré. Une réponse à un message déjà dans un fil reste dans ce fil. Sélectionnez **×** pour revenir au canal.

Rien n’est envoyé avant que vous appuyiez sur **Envoyer**. La touche Entrée ajoute une nouvelle ligne. Saisir `@name` ne prévient personne. Saisir `@channel`, `@here` ou `@everyone` affiche un avertissement avant l’envoi. Si votre connexion ne permet pas de publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut quand même préparer un brouillon de message direct destiné à une personne. La réponse au message Slack à l’origine de la tâche est publiée dans le fil de ce message. Son brouillon indique **Dans le fil** et attend votre approbation.

Les réactions Slack s’affichent sur le message. Avec la connexion à Slack, vous pouvez ajouter ou retirer vos propres réactions depuis le tableau de bord. L’action n’est effectuée que lorsque vous appuyez dessus. Une connexion établie avant l’ajout des réactions n’affiche pas de bouton pour réagir. Sa carte Slack indique **Reconnecter pour ajouter des réactions**. Reconnectez-vous quand vous souhaitez les utiliser. Une connexion Slack via une clé API Maton ne permet pas d’envoyer des réactions.

## Ce qu’elle conserve

Les données lues restent sur votre Machine jusqu’à ce que vous les supprimiez ou supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune connexion Slack, et aucun modèle d’IA n’est entraîné sur vos données Slack. The Machine utilise l’IA, qui peut se tromper. Vous voyez donc chaque message avant son envoi.

Quand un message arrive, Slack indique au service d’hébergement quelle conversation contient une nouveauté. Le service transmet uniquement cette information à votre Machine et ne stocke rien.

## Connecter Slack

1. Ouvrez **Connexions**, **Chat**, **Slack**, puis **Se connecter avec Slack**, et autorisez l’accès dans Slack. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs arrivent en premier : une conversation contenant un nouveau message est ensuite lue, généralement en quelques minutes. Slack autorise les applications à lire environ une conversation par minute. Les anciens messages arrivent donc sur plusieurs heures.

Ou utilisez une clé API Maton : connectez-vous sur maton.ai, connectez Slack sur ce site, puis copiez votre clé API Maton depuis l’Accueil. Ouvrez ensuite **Ou utilisez une clé API Maton** sous Slack et collez la clé, ou exécutez `assistant connect slack` sur votre propre ordinateur. Une connexion Slack établie via Maton continue de fonctionner comme avant.

## Supprimer Slack

- Dans le tableau de bord : **Connexions**, ouvrez Slack, puis **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack sur la page de configuration.

## Désinstaller l’application dans Slack

Si vous vous êtes connecté avec Slack, ouvrez la page Gérer les applications de votre espace de travail dans Slack et supprimez The Machine. La lecture s’arrête aussitôt et vous devrez vous reconnecter. Les données déjà importées sont conservées. Si vous utilisez Maton, supprimez la connexion Slack dans Maton et la clé API Maton que vous avez fournie. Un administrateur Slack peut aussi supprimer l’une ou l’autre application de l’espace de travail, dans Gérer les applications.
