---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle ne fait que lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 33d9fe97e6b7740f
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique ne sont pas transmis, pas plus que les notifications en continu, comme celles de musique. Les notifications de nouveaux e-mails et de chat provenant d’une application que votre Machine lit déjà via sa propre connexion, comme Gmail, Slack ou Signal, ne sont pas transmises non plus tant que cette connexion fonctionne. Les appels, rappels et événements de ces applications sont toujours transmis.

Pour une application qui gère plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté ne sont pas transmises, et uniquement si la ligne du compte dans la notification correspond exactement à son adresse ou à son espace de travail. Sans connexion, ou si elle rencontre un problème, les notifications sont transmises. Celles déjà transmises restent.

Les notifications des autres applications sont toujours transmises, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Agenda, car leurs connexions ne lisent qu’une partie des notifications qu’elles envoient ou ne peuvent pas déterminer à quel compte une notification s’adresse. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord ne sont pas transmises.

### Appels

L’application The Machine peut aussi transmettre vos appels : entrants, sortants, manqués et refusés, avec le numéro et son pays, l’indication d’un numéro masqué, le nom du contact affiché par votre téléphone, l’heure, la durée et l’application d’appel si ce n’est pas celle du téléphone.

Les appels ont leur propre connexion, distincte des notifications. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les appels Android et appuyez sur **Autoriser l’accès au journal d’appels**. L’application vous indique ce qui est transmis, puis Android demande l’accès au journal d’appels. Un téléphone qui transmet uniquement ses appels indique que les notifications sont désactivées, et votre Machine ne vous demande pas de les activer.

Les appels des 30 derniers jours sont transmis en premier, puis les nouveaux appels en arrière-plan. Ils apparaissent dans la chronologie et sont associés aux personnes grâce à leur numéro. Ils sont transmis uniquement à votre Machine, jamais au Network.

Pour arrêter, désactivez l’accès au journal d’appels de l’application The Machine dans les paramètres Android, ou retirez le téléphone. Les appels déjà transmis restent.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle ne fait que lire les notifications et, une fois que vous avez donné votre accord, vos appels.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play et connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis retournez dans l’application. La page indique alors que la connexion est établie.

Les notifications sont ensuite transmises dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les transmet plus tard. La carte porte le nom du modèle du téléphone et indique « En attente du téléphone » jusqu’à ce que le téléphone transmette des données pour la première fois.

### Ou via l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application vous le demande. Activez ensuite « Transférer les événements de notification » dans les paramètres de l’application pour que les notifications soient transmises dès leur arrivée, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Retirer un téléphone

Dans le tableau de bord : ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. Il cesse immédiatement d’envoyer des données, et celles qu’il a envoyées mais qui n’ont pas encore été lues sont aussi supprimées. Les données déjà transmises restent.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. Si la carte indique que l’accès aux notifications est désactivé, appuyez à nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez l’application OpenClaw sur le téléphone. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration**, puis scannez-le dans l’application OpenClaw, comme indiqué dans « Connecter le téléphone ».
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Déconnecter le téléphone

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails**, puis **Déconnecter**. Tous les téléphones cessent d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur votre page de configuration.

## Retirer l’accès sur le téléphone

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android, ou celui de l’application OpenClaw, ou dissociez le téléphone dans l’application OpenClaw. Pour les appels, désactivez l’accès au journal d’appels de l’application The Machine.
