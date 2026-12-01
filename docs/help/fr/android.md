---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle ne fait que les lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 55399c81b63599d0
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique sont exclus, tout comme les notifications persistantes, par exemple celles de la musique. Les nouvelles notifications de courrier et de chat provenant d’une application que votre Machine lit déjà via sa propre connexion sont également exclues, comme Gmail, Slack ou Signal, tant que cette connexion fonctionne. Les appels, rappels et événements de ces applications continuent d’arriver.

Si une application comporte plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté sont exclues, à condition que la ligne du compte dans la notification corresponde exactement à l’adresse ou à l’espace de travail de ce compte. Sans connexion, ou si elle rencontre un problème, ces notifications arrivent. Celles qui sont déjà arrivées restent.

Les notifications des autres applications arrivent toujours, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Agenda, car leurs connexions ne lisent qu’une partie des informations signalées ou ne peuvent pas déterminer le compte concerné par une notification. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord sont exclues.

### Appels

L’application The Machine peut aussi récupérer vos appels : entrants, sortants, manqués et refusés, avec le numéro et son indicatif de pays, si l’appelant l’a masqué, le nom du contact affiché par votre téléphone, l’heure, la durée et l’application utilisée pour appeler si ce n’est pas celle du téléphone. Une fois l’accès aux notifications accordé, elle vous demande l’autorisation une fois, puis Android demande l’accès au journal des appels.

Les appels des 30 derniers jours sont récupérés en premier, puis les nouveaux appels en arrière-plan. Ils apparaissent dans la chronologie et sont associés aux personnes par leur numéro. Ils sont envoyés uniquement à votre Machine, jamais au Network.

Pour arrêter, désactivez l’accès au journal des appels de l’application The Machine dans les paramètres Android, ou retirez le téléphone. Les appels déjà importés restent.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle ne fait que lire les notifications et, si vous l’autorisez, vos appels.

## Connecter l’application

1. Installez l’application The Machine depuis Google Play et connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis retournez dans l’application.

Les notifications arrivent ensuite au fur et à mesure. Si le téléphone est hors ligne, l’application les conserve et les envoie plus tard.

### Ou via l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez un Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application vous le demande. Activez ensuite Forward Notification Events dans les paramètres de l’application pour recevoir les notifications au fur et à mesure, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Retirer un téléphone

Dans le tableau de bord : ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. L’envoi s’arrête immédiatement, et les données envoyées qui n’ont pas encore été lues sont également supprimées. Les données déjà importées restent.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. Si la carte indique que l’accès aux notifications est désactivé, appuyez de nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw : ouvrez l’application OpenClaw sur ce téléphone. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration** et scannez-le dans l’application OpenClaw, comme indiqué dans la section Connecter l’application.
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails**, puis **Déconnecter**. Tous les téléphones cessent d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur votre page de configuration.

## Retirer l’accès sur le téléphone

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android, ou celui de l’application OpenClaw, ou dissociez le téléphone dans l’application OpenClaw. Pour les appels, désactivez l’accès au journal des appels de l’application The Machine.
