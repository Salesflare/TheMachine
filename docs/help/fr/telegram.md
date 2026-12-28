---
title: Telegram
area: connections
summary: Recevez vos tâches sur Telegram, avec les mêmes boutons que sur le tableau de bord, et posez vos questions à The Machine via votre propre bot. Facultatif.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: 2d385d0461f784bd
---
## Fonctionnement

Recevez vos tâches sur Telegram, via votre propre bot, pendant vos [heures de travail](work-hours.md). Chaque tâche est accompagnée des boutons du tableau de bord : **Faire**, **Mettre en attente**, **Demander des modifications**, **Marquer comme fait**, **Pas nécessaire** et **Envoyer** pour un message préparé. Pour que The Machine lise plutôt vos chats Telegram, consultez [Chats Telegram](telegram-chats.md).

C’est facultatif : l’application mobile envoie les mêmes tâches sous forme de notifications.

## Ce que le bot peut envoyer

Uniquement des messages qui vous sont destinés, envoyés par votre propre bot. Pour envoyer un message à quelqu’un d’autre, vous devez toujours l’approuver depuis la tâche.

## Connecter le bot

Sur une Machine hébergée :

1. Dans Telegram, envoyez un message à @BotFather et saisissez /newbot. Copiez le jeton qu’il vous donne.
2. Sur votre page de configuration, sous **Ajouter d’autres éléments à tout moment**, ouvrez Telegram, collez le jeton et appuyez sur **Ajouter mon bot**.

Vous pouvez l’ajouter quand vous le souhaitez.

Sur votre ordinateur, l’installateur vous le demande. Sinon, exécutez `assistant telegram on` avec votre identifiant utilisateur Telegram.

## Ce que ça change dans votre OpenClaw

Uniquement sur votre ordinateur, et seulement tant que vos tâches arrivent par le bot d’OpenClaw. L’installateur configure une seule fois deux éléments dans OpenClaw, là où vous n’aviez rien configuré, et vous en informe :

- Aperçus des liens désactivés (`channels.telegram.linkPreview`). Sinon, Telegram ouvre automatiquement le premier lien d’un message, avant même que vous appuyiez dessus.
- Une note indiquant à quel message une réponse a été envoyée (`logging.audit.messages`), si vous avez connecté [Santé de votre Machine](gateway-log.md). Elle reste sur votre ordinateur, sans le texte des messages. C’est ce qui vous permet de savoir qu’un message est resté sans réponse.

Vous pouvez les modifier à nouveau quand vous le souhaitez : The Machine ne les configurera pas une seconde fois. Avec un bot réservé à The Machine (ci-dessous), elle n’en a pas besoin et ne configure ni l’un ni l’autre.

## Créer un bot dédié à vos tâches

Une fois Telegram connecté, The Machine peut avoir un bot qui lui est réservé. Ses boutons fonctionnent alors toujours, et vous pouvez aussi répondre à **Demander des modifications** avec un message vocal.

1. Dans Telegram, envoyez un message à @BotFather et saisissez /newbot. Copiez le jeton qu’il vous donne.
2. Dans **Paramètres**, ouvrez **Notifications**, puis appuyez sur **Configurer** à côté de Telegram. Collez le jeton et appuyez sur **Connecter**.
3. Appuyez sur **Ouvrir Telegram**, puis sur **Démarrer** dans le nouveau bot. Vous seul pouvez le faire : le bot ne répond à personne d’autre.

À partir de là, vos nouvelles tâches, vos rappels et vos questions arrivent dans ce bot. Les messages les plus récents de l’ancien bot contiennent un lien vers le tableau de bord à la place de leurs boutons. Vous n’avez rien d’autre à modifier dans @BotFather.

## Tout lui demander

Dans ce bot, écrivez ou dites ce que vous voulez savoir : « Qu’est-ce que j’ai promis à Sam ? » Il consulte vos messages, vos réunions, vos contacts et vos tâches.

- Une demande de travail devient une tâche et est lancée immédiatement : « Écris à Sam que vendredi me convient. » Le résultat vous est envoyé dans Telegram. Rien n’est envoyé sans votre accord.
- Photos et fichiers : envoyez-en un avec votre question, ou transférez un message en précisant quoi en faire.
- Si votre Machine redémarre ou si Telegram est indisponible, la réponse arrive dès que le service concerné est de nouveau disponible.
- Pour continuer, écrivez simplement. Le bot garde en mémoire les derniers messages pendant une semaine. Envoyez /new pour recommencer.

Exemples de questions : [Demander à The Machine dans Slack et Telegram](ask-in-chat.md).

**Déconnecter**, au même endroit, rétablit l’ancien bot et supprime le jeton de votre Machine.

## Supprimer le bot

- Sur une Machine hébergée : appuyez sur **Déconnecter Telegram** sur votre page de configuration. Votre bot et son jeton sont supprimés de votre Machine.
- Sur votre ordinateur : `assistant telegram off`. Ajoutez `--remove-bot` pour que le bot soit également oublié.

## Supprimer le bot dans Telegram

Envoyez un message à @BotFather, saisissez /deletebot et sélectionnez votre bot.
