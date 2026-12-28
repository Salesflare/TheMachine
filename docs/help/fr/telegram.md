---
title: Telegram
area: connections
summary: Recevez vos tâches sur Telegram, avec les mêmes boutons que sur le tableau de bord, et posez toutes vos questions à The Machine via votre propre bot. C’est facultatif.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: d51225b1e54e4973
---
## Fonctionnement

Recevez vos tâches sur Telegram, via votre propre bot et pendant vos [heures de travail](work-hours.md). Chaque tâche comporte les boutons du tableau de bord : **Faire**, **Mettre en attente**, **Demander des modifications**, **Marquer comme fait**, **Pas nécessaire** et **Envoyer** pour envoyer un message préparé. Pour que The Machine lise plutôt vos chats Telegram, consultez l’article [Chats Telegram](telegram-chats.md).

C’est facultatif : l’application mobile envoie les mêmes tâches sous forme de notifications.

## Ce qui peut être envoyé

Uniquement des messages qui vous sont destinés, depuis votre propre bot. Tout message destiné à une autre personne nécessite toujours votre approbation dans la tâche.

## Connecter Telegram

Sur une Machine hébergée :

1. Dans Telegram, envoyez un message à @BotFather, puis envoyez /newbot. Copiez le jeton qu’il vous donne.
2. Sur votre page de configuration, sous **Ajouter d’autres éléments à tout moment**, ouvrez Telegram, collez le jeton et appuyez sur **Ajouter mon bot**.

Vous pouvez l’ajouter quand vous le souhaitez.

Sur votre propre ordinateur, le programme d’installation vous le demande. Vous pouvez aussi exécuter `assistant telegram on` avec votre identifiant utilisateur Telegram.

## Créer un bot réservé à vos tâches

Une fois Telegram connecté, The Machine peut avoir un bot qui lui est réservé. Ses boutons fonctionnent alors toujours, et vous pouvez aussi répondre à **Demander des modifications** avec un message vocal.

1. Dans Telegram, envoyez un message à @BotFather, puis envoyez /newbot. Copiez le jeton qu’il vous donne.
2. Dans **Paramètres**, à côté de Telegram, appuyez sur **Notifications**, puis sur **Configurer**. Collez le jeton et appuyez sur **Connecter**.
3. Appuyez sur **Ouvrir Telegram**, puis sur Démarrer dans le nouveau bot. Vous seul pouvez le faire : le bot ne répondra à personne d’autre.

Dès lors, les nouvelles tâches, les rappels et les questions arriveront dans ce bot. Les messages récents de l’ancien bot comporteront un lien vers le tableau de bord à la place de leurs boutons. Vous n’avez rien d’autre à modifier dans @BotFather.

## Poser toutes vos questions

Dans ce bot, écrivez ou dites ce que vous voulez savoir, par exemple : « Qu’est-ce que j’ai promis à Sam ? » Il consulte vos messages, vos réunions, vos contacts et vos tâches.

- Les demandes de travail deviennent des tâches et démarrent tout de suite : « Écris à Sam pour lui dire que vendredi me convient. » Le résultat vous est envoyé sur Telegram. Rien n’est envoyé sans votre accord.
- Photos et fichiers : envoyez-en un avec votre question, ou transférez un message en précisant quoi en faire.
- Si votre Machine redémarre ou si Telegram est hors service, la réponse arrive dès que les deux sont de nouveau disponibles.
- Pour continuer, écrivez simplement. Le bot se souvient des derniers messages pendant une semaine. Envoyez /new pour repartir de zéro.

**Déconnecter**, au même endroit, rétablit l’ancien bot et supprime le jeton de votre Machine.

## Le supprimer

- Sur une Machine hébergée : appuyez sur **Déconnecter Telegram** sur votre page de configuration. Votre bot et son jeton sont supprimés de votre Machine.
- Sur votre propre ordinateur : `assistant telegram off`. Ajoutez `--remove-bot` pour que le bot soit aussi oublié.

## Supprimer le bot dans Telegram

Écrivez à @BotFather, envoyez /deletebot et sélectionnez votre bot.
