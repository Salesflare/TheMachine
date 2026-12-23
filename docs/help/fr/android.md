---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle ne fait que lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: b9149214f3273260
---
## Ce que The Machine lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique sont exclus, tout comme les notifications persistantes, par exemple celles de la musique. Les notifications de nouveaux e-mails et de nouveaux messages provenant d’une application que votre Machine lit déjà via sa propre connexion sont également exclues, comme Gmail, Slack ou Signal, tant que cette connexion fonctionne. Les appels, les rappels et les événements de ces applications sont tout de même transmis.

Pour une application qui gère plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté sont exclues, si la ligne de compte de la notification correspond exactement à l’adresse ou à l’espace de travail de ce compte. Sans connexion, ou si celle-ci rencontre un problème, elles sont transmises. Les notifications déjà reçues restent disponibles.

Les messages de votre chat avec le propre bot Telegram de votre Machine sont des notifications à part. Ils sont conservés, mais ne sont jamais lus pour créer des tâches et n’apparaissent jamais comme source d’une tâche.

Les notifications des autres applications sont toujours transmises, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Calendar, car leurs connexions ne lisent qu’une partie de ce qu’elles signalent ou ne peuvent pas déterminer à quel compte correspond une notification. Avec l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord sont exclues.

Les notifications de nouveaux messages provenant de LinkedIn, X, Teams et Intercom peuvent demander à votre Machine de vérifier plus tôt l’application connectée. Si elle peut associer un aperçu à un chat LinkedIn, X ou Teams, elle l’affiche dans la [Boîte de réception](inbox.md) en attendant l’arrivée du message complet.

### Appels

L’application The Machine peut aussi transmettre vos appels : entrants, sortants, manqués et refusés, avec le numéro et son indicatif de pays, l’indication d’un numéro masqué, le nom du contact affiché par votre téléphone, l’heure, la durée et l’application utilisée pour appeler si ce n’est pas celle du téléphone.

Les appels ont leur propre connexion, distincte des notifications. Dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez les appels Android et appuyez sur **Autoriser l’accès au journal d’appels**. L’application indique où vont les données, puis Android demande l’accès au journal d’appels. Si un téléphone n’envoie que ses appels, ses notifications apparaissent comme désactivées et votre Machine ne vous demande pas de les activer.

Les 30 derniers jours sont transmis en premier, puis les nouveaux appels en arrière-plan. Les appels s’affichent dans la chronologie et sont associés aux personnes par leur numéro. Ils sont envoyés uniquement à votre Machine, jamais au Network.

Les appels apparaissent sur la fiche de votre téléphone dans **Connexions**, séparément des notifications. La mention « Connectée » s’affiche pour les appels Android, avec le nom du téléphone, tant que celui-ci transmet ses appels. **Ouvrir sa carte** ouvre cette fiche. Si vous désactivez l’accès au journal d’appels, la mention « Connectée » disparaît à la prochaine connexion du téléphone.

Pour arrêter la transmission, désactivez l’accès au journal d’appels pour l’application The Machine dans les paramètres Android, ou retirez le téléphone. Les appels déjà transmis restent disponibles.

## Ce que The Machine peut faire

Rien sur votre téléphone. Elle ne fait que lire les notifications et, une fois que vous l’y autorisez, vos appels.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play et connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez les notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis revenez dans l’application. La page indique alors « Connectée ».

Les notifications sont ensuite transmises dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les envoie plus tard. La fiche porte le nom du modèle du téléphone et indique « En attente du téléphone » jusqu’à la première transmission.

Si une montre Wear OS est associée au même téléphone Android, installez aussi The Machine sur la montre pour enregistrer des notes vocales, consulter vos tâches et prendre des notes de réunion. Consultez l’article sur [Application Wear OS pour montre](wear-os.md).

### Ou avec l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, choisissez les notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. Revenez au tableau de bord et appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application vous le demande. Activez ensuite l’option Forward Notification Events dans les paramètres de l’application, pour que les notifications soient transmises dès leur arrivée, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Retirer un téléphone

Dans le tableau de bord : ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. La transmission s’arrête immédiatement, et les éléments transmis qui n’ont pas encore été lus sont également supprimés. Ceux déjà importés restent disponibles. Pour le reconnecter, ouvrez **Notifications Android** sous **En ajouter un autre** dans l’application The Machine sur le téléphone. Tant que la page indique **En attente du téléphone**, appuyez sur **Réessayer** pour refaire la configuration.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. La fiche indique **En attente du téléphone** jusqu’à ce qu’il se connecte, généralement en quelques minutes. Si la fiche indique que l’accès aux notifications est désactivé, appuyez de nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez cette application sur le téléphone. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration** et scannez-le dans l’application OpenClaw, comme indiqué dans la section Connecter le téléphone.
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Déconnecter

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails** et enfin **Déconnecter**. Tous les téléphones cessent alors d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur la page de configuration.

## Retirer l’accès sur le téléphone

Désactivez l’accès aux notifications pour l’application The Machine dans les paramètres Android, ou pour l’application OpenClaw, ou dissociez le téléphone dans l’application OpenClaw. Pour les appels, désactivez l’accès au journal d’appels pour l’application The Machine.
