---
title: Telegram
area: connections
summary: Recevez vos tâches sur Telegram avec les mêmes boutons que sur le tableau de bord, et posez vos questions à The Machine via votre propre bot. C’est facultatif.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: c3f57d1bec794d67
---
## Fonctionnement

Recevez vos tâches sur Telegram, via votre propre bot, pendant vos [heures de travail](work-hours.md). Chacune comprend les mêmes boutons que sur le tableau de bord : **Faire**, **Mettre en attente**, **Demander des modifications**, **Marquer comme fait**, **Pas nécessaire** et **Envoyer** pour un message préparé. Pour que The Machine lise plutôt vos chats Telegram, consultez [Chats Telegram](telegram-chats.md).

C’est facultatif : l’application mobile envoie les mêmes tâches sous forme de notifications.

## Ce qui peut être envoyé

Seuls les messages qui vous sont destinés, envoyés par votre propre bot. Tout message destiné à quelqu’un d’autre nécessite tout de même votre approbation dans la tâche.

## Connecter Telegram

Sur une Machine hébergée :

1. Dans Telegram, envoyez un message à @BotFather, puis envoyez /newbot. Copiez le jeton qu’il vous donne.
2. Sur votre page de configuration, sous **Ajouter à tout moment**, ouvrez Telegram, collez le jeton et appuyez sur **Ajouter mon bot**.

Vous pouvez l’ajouter quand vous voulez.

Sur votre ordinateur, l’installateur vous le demande, ou exécutez `assistant telegram on` avec votre identifiant utilisateur Telegram.

## Créer un bot pour vos tâches

Une fois Telegram connecté, The Machine peut avoir un bot qu’elle seule utilise. Ses boutons fonctionnent alors toujours, et vous pouvez aussi répondre à **Demander des modifications** avec un message vocal.

1. Dans Telegram, envoyez un message à @BotFather, puis envoyez /newbot. Copiez le jeton qu’il vous donne.
2. Dans **Paramètres**, **Notifications**, à côté de Telegram, appuyez sur **Configurer**, collez le jeton, puis appuyez sur **Connecter**.
3. Appuyez sur **Ouvrir Telegram**, puis sur **Démarrer** dans le nouveau bot. Vous seule pouvez le faire : le bot ne répond à personne d’autre.

À partir de là, les nouvelles tâches, les rappels et les questions arrivent dans ce bot. Les derniers messages de l’ancien bot affichent un lien vers le tableau de bord à la place de leurs boutons. Vous n’avez rien d’autre à modifier dans @BotFather.

## Posez-lui vos questions

Dans ce bot, écrivez ou dites ce que vous voulez savoir : « Qu’est-ce que j’ai promis à Sam ? » The Machine cherche dans vos messages, vos réunions, vos contacts et vos tâches.

- Une demande de travail devient une tâche et démarre immédiatement : « Écris à Sam pour lui dire que vendredi me convient. » Le résultat s’affiche dans Telegram. Rien n’est envoyé sans votre accord.
- Photos et fichiers : envoyez-en un avec votre question, ou transférez un message en précisant quoi en faire.
- Pour continuer, écrivez simplement. The Machine garde en mémoire les derniers messages pendant une semaine. Envoyez /new pour recommencer.

**Déconnecter**, au même endroit, réactive l’ancien bot et supprime le jeton de votre Machine.

## Supprimer l’intégration

- Sur une Machine hébergée : appuyez sur **Déconnecter Telegram** sur votre page de configuration. Votre bot et son jeton sont supprimés de votre Machine.
- Sur votre ordinateur : `assistant telegram off`. Ajoutez `--remove-bot` pour supprimer aussi le bot de la mémoire.

## Supprimer le bot dans Telegram

Envoyez un message à @BotFather, envoyez /deletebot, puis sélectionnez votre bot.
