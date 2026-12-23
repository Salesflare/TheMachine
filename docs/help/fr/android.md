---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle ne fait que les lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: e266ad36d7db15d7
---
## Ce qui est lu

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique sont exclus, tout comme les notifications persistantes, par exemple celles de musique. Les notifications de nouveaux e-mails et de nouveaux messages dans les chats sont également exclues si elles viennent d’une application que votre Machine lit déjà via sa propre connexion, comme Gmail, Slack ou Signal, tant que cette connexion fonctionne. Les appels, rappels et événements de ces applications sont toujours transmis.

Si une application possède plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté sont exclues, et uniquement si la ligne du compte dans la notification correspond exactement à son adresse ou à son espace de travail. Sans connexion, ou si elle rencontre un problème, ces notifications sont transmises. Celles déjà reçues restent.

Les messages de votre chat avec le propre bot Telegram de votre Machine sont ses propres notifications. Ils sont conservés, mais ne sont jamais lus pour créer des tâches et ne sont jamais indiqués comme source d’une tâche.

Les notifications des autres applications sont toujours transmises, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Calendar, car leurs connexions ne lisent qu’une partie des informations qu’elles signalent ou ne peuvent pas déterminer à quel compte correspond une notification. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord sont exclues.

Les notifications de nouveaux messages de LinkedIn, X, Teams et Intercom peuvent demander à votre Machine de vérifier plus tôt l’application connectée. Lorsqu’elle peut associer un aperçu à un chat LinkedIn, X ou Teams, elle l’affiche dans la [Boîte de réception](inbox.md) en attendant de recevoir le message complet.

### Appels

L’application The Machine peut aussi transmettre vos appels : entrants, sortants, manqués et refusés. Elle indique le numéro et son pays, si l’appelant l’a masqué, le nom du contact affiché par votre téléphone, l’heure, la durée et l’application d’appel si ce n’est pas celle du téléphone.

Les appels utilisent leur propre connexion, distincte des notifications : dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez les appels Android et appuyez sur **Autoriser l’accès au journal d’appels**. L’application vous explique où vont les données, puis Android demande l’autorisation d’accéder au journal d’appels. Pour un téléphone qui ne transmet que ses appels, les notifications apparaissent comme désactivées et votre Machine ne vous demande pas de les activer.

Les appels des 30 derniers jours sont transmis en premier, puis les nouveaux appels en arrière-plan. Ils apparaissent dans la chronologie et sont associés aux personnes par leur numéro. Ils sont transmis uniquement à votre Machine, jamais au Network.

Les appels apparaissent sur la fiche de votre téléphone dans **Connexions**, séparément de ses notifications. La connexion aux appels Android indique « Connectée » avec le nom du téléphone tant que celui-ci transmet ses appels. **Ouvrir sa carte** ouvre cette fiche. Si vous désactivez l’accès au journal d’appels, l’état « Connectée » disparaît à la prochaine connexion du téléphone.

Pour arrêter la transmission, désactivez l’accès au journal d’appels de l’application The Machine dans les paramètres Android, ou supprimez le téléphone. Les appels déjà transmis restent.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle ne fait que lire les notifications et, après votre accord, vos appels.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play, puis connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez les notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis retournez dans l’application. La page indique alors « Connectée ».

Les notifications sont ensuite transmises dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les envoie plus tard. La fiche porte le nom du modèle du téléphone et indique **En attente du téléphone** jusqu’à la première transmission.

Si une montre Wear OS est associée au même téléphone Android, installez aussi The Machine sur la montre pour enregistrer des notes vocales, consulter vos tâches et prendre des notes de réunion. Consultez l’article [Application Wear OS pour montre](wear-os.md).

### Ou via l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, choisissez les notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application vous le demande. Activez ensuite Forward Notification Events dans les paramètres de l’application pour que les notifications soient transmises dès leur arrivée, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Supprimer un téléphone

Dans le tableau de bord, ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. Il cesse immédiatement d’envoyer des données, et celles qu’il avait envoyées mais qui n’avaient pas encore été lues sont également supprimées. Les données déjà reçues restent. Pour le reconnecter, ouvrez **Notifications Android** dans **En ajouter un autre**, dans l’application The Machine sur le téléphone. Tant que la page indique **En attente du téléphone**, appuyez sur **Réessayer** pour tout configurer à nouveau.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. Si la fiche indique que l’accès aux notifications est désactivé, appuyez à nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez celle-ci sur le téléphone. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration** et scannez-le dans l’application OpenClaw, comme indiqué dans la section « Connecter le téléphone ».
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Déconnecter le téléphone

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails**, et appuyez sur **Déconnecter**. Tous les téléphones cessent d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone dans la page de configuration.

## Déconnecter le téléphone depuis celui-ci

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android, ou celui de l’application OpenClaw, ou dissociez le téléphone dans l’application OpenClaw. Pour les appels, désactivez l’accès au journal d’appels de l’application The Machine.
