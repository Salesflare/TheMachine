---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle ne fait que les lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: c3462cc43df079d3
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique ne sont pas transmis, pas plus que les notifications persistantes, comme celles de la musique. Les notifications de nouveaux e-mails et de nouveaux messages de chat provenant d’une application que votre Machine lit déjà via sa propre connexion ne sont pas transmises non plus, par exemple Gmail, Slack ou Signal, tant que cette connexion fonctionne. Les appels, les rappels et les événements de ces applications sont tout de même transmis.

Pour une application avec plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté ne sont pas transmises, et uniquement si la ligne du compte dans la notification correspond exactement à l’adresse ou à l’espace de travail de ce compte. Sans connexion, ou si elle rencontre un problème, les notifications sont transmises. Celles déjà reçues restent.

Les notifications des autres applications sont toujours transmises, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Agenda, car leurs connexions ne lisent qu’une partie des informations qu’elles signalent ou ne peuvent pas identifier le compte concerné. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord ne sont pas transmises.

### Appels

L’application The Machine peut aussi transmettre vos appels : entrants, sortants, manqués et refusés. Elle transmet le numéro et son pays, si l’appelant l’a masqué, le nom du contact affiché sur votre téléphone, l’heure, la durée et l’application utilisée pour appeler, s’il ne s’agit pas de l’application Téléphone.

Les appels ont leur propre connexion, distincte des notifications. Dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez Android calls et appuyez sur **Autoriser l’accès au journal d’appels**. L’application vous indique quelles données sont transmises, puis Android vous demande l’autorisation d’accéder au journal d’appels. Un téléphone qui transmet uniquement ses appels indique que les notifications sont désactivées, et votre Machine ne vous demande pas de les activer.

Les appels des 30 derniers jours sont transmis en premier, puis les nouveaux appels sont transmis en arrière-plan. Ils apparaissent dans la chronologie et sont associés aux personnes grâce à leur numéro. Ils sont envoyés uniquement à votre Machine, jamais au Network.

Les appels apparaissent sur la fiche de votre téléphone dans **Connexions**, comptabilisés séparément de ses notifications. Android calls affiche Connectée, avec le nom du téléphone, tant que celui-ci transmet ses appels. **Ouvrir sa carte** ouvre cette fiche. Si vous désactivez l’accès au journal d’appels, l’état Connectée disparaît lorsque le téléphone se reconnecte.

Pour arrêter la transmission, désactivez l’accès au journal d’appels de l’application The Machine dans les paramètres Android, ou supprimez le téléphone. Les appels déjà transmis restent.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle ne fait que lire les notifications et, une fois que vous l’y autorisez, vos appels.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play et connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez Notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis retournez dans l’application. La page indique alors Connectée.

Les notifications sont ensuite transmises dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les envoie plus tard. La fiche porte le nom du modèle du téléphone et indique En attente du téléphone jusqu’à ce que celui-ci envoie ses premières données.

### Ou via l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, choisissez Notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application vous le demande. Activez ensuite Forward Notification Events dans les paramètres de l’application pour que les notifications soient transmises dès leur arrivée, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Supprimer un téléphone

Dans le tableau de bord : ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. Il cesse immédiatement d’envoyer des données, et les données qu’il a envoyées mais qui n’ont pas encore été lues sont également supprimées. Les données déjà reçues restent. Pour le reconnecter, ouvrez **Notifications Android** sous **En ajouter un autre** dans l’application The Machine sur le téléphone. Tant que la page indique **En attente du téléphone**, appuyez sur **Réessayer** pour tout reconfigurer.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. Si la fiche indique que l’accès aux notifications est désactivé, appuyez de nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez l’application OpenClaw sur celui-ci. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration** et scannez-le dans l’application OpenClaw, comme indiqué dans la section Connecter le téléphone.
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Déconnecter le téléphone

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails**, et appuyez sur **Déconnecter**. Tous les téléphones cessent alors d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur votre page de configuration.

## Déconnecter le téléphone depuis celui-ci

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android, ou celui de l’application OpenClaw, ou dissociez le téléphone dans l’application OpenClaw. Pour les appels, désactivez l’accès au journal d’appels de l’application The Machine.
