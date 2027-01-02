---
title: Telegram
area: connections
summary: Recevez vos tâches dans Telegram avec les mêmes boutons que dans le tableau de bord, et posez toutes vos questions à The Machine. C’est facultatif.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Use a bot of your own, Add my bot, Add more any time, Disconnect Telegram
translated: 9f76a3bde95a2b41
---
## Fonctionnement

Recevez vos tâches dans Telegram, pendant vos [heures de travail](work-hours.md). Chacune s’accompagne des boutons du tableau de bord : **Faire**, **Mettre en attente**, **Demander des modifications**, **Marquer comme fait**, **Pas nécessaire** et **Envoyer** pour un message préparé. Pour que The Machine lise plutôt vos chats Telegram, consultez [Chats Telegram](telegram-chats.md).

C’est facultatif : l’application mobile envoie les mêmes tâches sous forme de notifications.

## Ce que le bot peut envoyer

Uniquement les messages qui vous sont adressés. Tout message destiné à quelqu’un d’autre nécessite toujours votre approbation dans la tâche.

## Connecter le bot

Vous n’avez rien à créer ni à copier : The Machine a un bot pour tout le monde.

1. Dans **Paramètres**, sous **Notifications**, appuyez sur **Connecter** à côté de Telegram. Telegram s’ouvre sur le bot de The Machine.
2. Appuyez sur **Démarrer** dans Telegram dans les 10 minutes.
3. Vérifiez le nom dans **Paramètres**. Si ce n’est pas le vôtre, appuyez sur **Annuler**.

Sur une Machine hébergée, votre page de configuration propose aussi **Connecter**. Sur votre ordinateur, commencez par [associer votre Machine à un compte](friends.md#a-machine-on-your-own-computer). Le bouton **Connecter** n’apparaît pas ? Votre Machine a peut-être besoin d’une mise à jour. Votre propre bot fonctionne dans les deux cas.

Un compte Telegram ne peut être associé qu’à une Machine. Si vous le connectez à une autre Machine, le bot cesse d’envoyer des messages à la première.

Le bot de The Machine transmet vos messages via nos serveurs. Ils sont chiffrés à destination de votre propre Machine, puis supprimés dès qu’elle les reçoit, au plus tard après 24 heures. Les messages que votre Machine vous envoie sont transmis sans être conservés. Si votre Machine est éteinte, le bot vous indique que votre message est en attente. Avec votre propre bot, les messages sont envoyés directement de votre Machine à Telegram. Telegram peut lire les messages envoyés à n’importe quel bot et ceux qu’il vous renvoie.

## Passer de votre propre bot au bot de The Machine

Le bot que vous avez créé continue de fonctionner. Rien ne change tant que vous ne le décidez pas. Pour passer au bot de The Machine, appuyez sur **Utiliser le bot de The Machine** à côté de Telegram, dans **Paramètres**, sous **Notifications**, puis sur **Démarrer**. Si Telegram affiche un bouton **Connecter**, appuyez dessus.

Les nouvelles tâches arrivent alors depuis le bot de The Machine. Les messages les plus récents de votre ancien bot contiennent un lien vers le tableau de bord à la place de leurs boutons. Pendant les 10 premières minutes, appuyez sur **Annuler** pour revenir à votre ancien bot. Ensuite, **Déconnecter** désactive le bot de The Machine. Vous pourrez alors ajouter à nouveau le vôtre avec son jeton.

## Utiliser votre propre bot à la place

Sur une Machine hébergée :

1. Dans Telegram, envoyez un message à @BotFather et saisissez /newbot. Copiez le jeton qu’il vous donne.
2. Sur votre page de configuration, sous **Ajouter à tout moment**, ouvrez Telegram et appuyez sur **Utiliser votre propre bot**. Collez le jeton, puis appuyez sur **Ajouter mon bot**.

Vous pouvez l’ajouter quand vous le souhaitez.

Sur votre ordinateur, l’installateur vous le demande. Sinon, exécutez `assistant telegram on` avec votre identifiant utilisateur Telegram.

## Ce que ça change dans votre OpenClaw

Uniquement sur votre ordinateur, et seulement tant que vos tâches arrivent par le bot d’OpenClaw. L’installateur configure une seule fois deux éléments dans OpenClaw, là où vous n’aviez rien configuré, et vous en informe :

- Aperçus des liens désactivés (`channels.telegram.linkPreview`). Sinon, Telegram ouvre automatiquement le premier lien d’un message, avant même que vous appuyiez dessus.
- Une note indiquant à quel message une réponse a été envoyée (`logging.audit.messages`), si vous avez connecté [Santé de votre Machine](gateway-log.md). Elle reste sur votre ordinateur, sans le texte des messages. C’est ce qui vous permet de savoir qu’un message est resté sans réponse.

Vous pouvez les modifier à nouveau quand vous le souhaitez : The Machine ne les configurera pas une seconde fois. Avec un bot réservé à The Machine (ci-dessous), elle n’en a pas besoin et ne configure ni l’un ni l’autre.

## Créer un bot dédié à vos tâches

Une fois Telegram activé avec le bot d’OpenClaw, The Machine peut avoir son propre bot, réservé à son usage. Ses boutons fonctionnent alors toujours, et vous pouvez aussi répondre à **Demander des modifications** par message vocal.

1. Dans Telegram, envoyez un message à @BotFather et saisissez /newbot. Copiez le jeton qu’il vous donne.
2. Dans **Paramètres**, sous **Notifications**, à côté de Telegram, appuyez sur **Configurer** ou **Utiliser votre propre bot**, collez le jeton, puis appuyez sur **Connecter**.
3. Appuyez sur **Ouvrir Telegram**, puis sur **Démarrer** dans le nouveau bot. Vous seule pouvez le faire : votre bot ne répond à personne d’autre.

À partir de là, vos nouvelles tâches, vos rappels et vos questions arrivent dans ce bot. Les messages les plus récents de l’ancien bot contiennent un lien vers le tableau de bord à la place de leurs boutons. Vous n’avez rien d’autre à modifier dans @BotFather.

## Tout lui demander

Dans le bot de The Machine ou dans le vôtre, écrivez ou dites ce que vous voulez savoir : « Qu’est-ce que j’ai promis à Sam ? » The Machine consulte vos messages, réunions, personnes et tâches.

- Une demande de travail devient une tâche et est lancée immédiatement : « Écris à Sam que vendredi me convient. » Le résultat vous est envoyé dans Telegram. Rien n’est envoyé sans votre accord.
- Photos et fichiers : envoyez-en un avec votre question, ou transférez un message en précisant quoi en faire.
- Autocollants : envoyez un cœur, en autocollant ou avec l’emoji seul, et The Machine vous renvoie un autocollant de son propre pack. Vous pouvez aussi en demander un : « Envoie-moi un autocollant de fête. » Si The Machine n’en trouve pas qui corresponde, ou si vous en envoyez un pendant qu’elle attend une réponse, il est envoyé dans le chat. Un 👍 que vous saisissez peut servir de oui dans le chat, mais jamais un autocollant.
- Réactions, disponibles pour certaines personnes pendant la phase de test : réagissez à une réponse pour l’afficher aussi dans l’application. Pour une question, votre réaction compte comme réponse. Les réactions que vous ajoutez dans l’application ne s’affichent pas dans Telegram. Consultez [Réagir avec un emoji](main-chat.md#react-with-an-emoji).
- Si votre Machine redémarre ou si Telegram est en panne, vous recevrez la réponse quand tout sera de nouveau disponible. Si elle a été tronquée pendant l’envoi, votre Machine vous indique qu’elle ne vous est peut-être pas parvenue.
- Pour continuer, écrivez simplement. C’est la même conversation que dans [Chat](main-chat.md), dans l’application, conservée jusqu’à ce que vous la supprimiez. Envoyez /new pour recommencer.

Exemples de questions : [Demander à The Machine dans Slack et Telegram](ask-in-chat.md).

**Déconnecter**, au même endroit, rétablit l’ancien bot et supprime le jeton de votre Machine.

## Supprimer le bot

- Bot de The Machine : appuyez sur **Déconnecter** à côté de Telegram dans **Paramètres**, sous **Notifications**, ou envoyez /disconnect au bot.
- Votre propre bot, sur une Machine hébergée : appuyez sur **Déconnecter Telegram** sur votre page de configuration. Votre bot et son jeton sont supprimés de votre Machine.
- Votre propre bot, sur votre ordinateur : `assistant telegram off`. Ajoutez `--remove-bot` pour que le bot soit aussi oublié.

## Supprimer votre propre bot dans Telegram

Envoyez un message à @BotFather, saisissez /deletebot et sélectionnez votre bot.
