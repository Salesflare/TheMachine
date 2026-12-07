---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle ne fait que les lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 6bb4a35c4853bc5d
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique ne sont pas transmis, pas plus que les notifications persistantes comme celles de la musique. Les nouvelles notifications de messages et de chat provenant d’une application que votre Machine lit déjà via sa propre connexion, comme Gmail, Slack ou Signal, ne sont pas transmises non plus tant que cette connexion fonctionne. Les appels, rappels et événements de ces applications sont tout de même transmis.

Pour une application qui gère plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté ne sont pas transmises, et uniquement si la ligne du compte dans la notification correspond exactement à son adresse ou à son espace de travail. Sans connexion, ou si elle rencontre un problème, elles sont transmises. Les notifications déjà reçues restent.

Les notifications des autres applications sont toujours transmises, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Agenda, car leurs connexions ne lisent qu’une partie des informations qu’elles signalent ou ne peuvent pas déterminer à quel compte une notification se rapporte. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord ne sont pas transmises.

### Appels

L’application The Machine peut aussi transmettre vos appels : entrants, sortants, manqués et refusés, avec le numéro et son pays, l’indication que la personne a masqué son numéro, le nom du contact affiché par votre téléphone, l’heure, la durée et l’application d’appel si ce n’est pas celle du téléphone.

Les appels ont leur propre connexion, distincte des notifications : dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les appels Android et appuyez sur **Autoriser l’accès au journal d’appels**. L’application vous indique où vont les données, puis Android demande l’autorisation d’accéder aux journaux d’appels. Un téléphone qui transmet uniquement ses appels indique que ses notifications sont désactivées, et votre Machine ne vous demande pas de les activer.

Les appels des 30 derniers jours sont transmis en premier, puis les nouveaux appels en arrière-plan. Ils apparaissent dans la chronologie et sont associés aux personnes par leur numéro. Ils sont transmis uniquement à votre Machine, jamais au Network.

Les appels apparaissent sur la fiche de votre téléphone dans **Connexions**, séparément des notifications. L’état des appels Android indique « Connecté » avec le nom du téléphone tant que celui-ci transmet ses appels. **Ouvrir sa carte** ouvre cette fiche. Si vous désactivez l’accès au journal d’appels, l’état « Connecté » disparaît lorsque le téléphone se reconnecte.

Pour arrêter la transmission, désactivez l’accès au journal d’appels de l’application The Machine dans les paramètres Android, ou supprimez le téléphone. Les appels déjà reçus restent.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle ne fait que lire les notifications et, si vous l’y autorisez, vos appels.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play et connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis retournez dans l’application. La page indique alors « Connecté ».

Les notifications sont ensuite transmises dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les envoie plus tard. La fiche porte le nom du modèle du téléphone et indique **En attente du téléphone** jusqu’à la première transmission.

Si une montre Wear OS est associée au même téléphone Android, installez aussi The Machine sur la montre pour utiliser la capture vocale, les tâches prioritaires et les notes de réunion. Consultez l’article [Application The Machine pour montre Wear OS](wear-os.md).

### Ou via l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application vous le demande. Activez ensuite Forward Notification Events dans les paramètres de l’application pour que les notifications soient transmises dès leur arrivée, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Supprimer un téléphone

Dans le tableau de bord : ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. La transmission s’arrête immédiatement et les données déjà envoyées mais pas encore lues sont également supprimées. Les données déjà reçues restent. Pour le reconnecter, ouvrez **Notifications Android** sous **En ajouter un autre** dans l’application The Machine sur le téléphone. Tant que la page indique **En attente du téléphone**, appuyez sur **Réessayer** pour tout reconfigurer.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. Si la fiche indique que l’accès aux notifications est désactivé, appuyez de nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez-y l’application OpenClaw. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration** et scannez-le dans l’application OpenClaw, comme indiqué dans la section Connecter le téléphone.
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Déconnecter

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails**, puis **Déconnecter**. Tous les téléphones cessent la transmission.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur la page de configuration.

## Supprimer l’accès sur le téléphone

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android, ou celui de l’application OpenClaw, ou dissociez le téléphone dans l’application OpenClaw. Pour les appels, désactivez l’accès au journal d’appels de l’application The Machine.
