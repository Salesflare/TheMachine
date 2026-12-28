---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle ne fait que lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: bda1a3e8b2a76951
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique sont exclus, tout comme les notifications persistantes, par exemple celles de la musique. Les notifications de nouveaux e-mails et de nouveaux chats sont également exclues si elles viennent d’une application que votre Machine lit déjà via sa propre connexion, comme Gmail, Slack ou Signal, tant que cette connexion fonctionne. Les appels, rappels et événements de ces applications sont tout de même transmis.

Pour une application qui gère plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté sont exclues, si la ligne du compte dans la notification correspond exactement à son adresse ou à son espace de travail. Sans connexion, ou si elle rencontre un problème, ces notifications sont transmises. Celles qui ont déjà été transmises restent.

Les messages dans votre chat avec le bot Telegram de votre Machine sont ses propres notifications. Ils sont conservés, mais ne sont jamais analysés pour en extraire des tâches et ne sont jamais indiqués comme source d’une tâche.

Les notifications des autres applications sont toujours transmises, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Calendar. Leurs connexions ne lisent qu’une partie des éléments signalés par les notifications, ou ne permettent pas de savoir à quel compte une notification se rapporte. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord sont exclues.

Tous les messages qui se suivent dans un même chat sont transmis, jusqu’aux 30 derniers, même si la notification n’affiche que le plus récent.

Les personnes qui vous écrivent sur Messenger, Instagram ou par SMS apparaissent aussi dans votre Graph, même si seul le téléphone vous les montre. Si leur nom complet correspond à une seule personne que vous connaissez, le chat est associé à cette personne. Sinon, le chat reste indépendant et vous pouvez le fusionner. Si deux personnes que vous connaissez portent ce nom, le chat n’est associé à aucune des deux. Un prénom, un pseudonyme ou un SMS d’une nouvelle personne n’est associé à personne.

Vos propres réponses dans ces applications ne figurent pas dans les notifications. Votre Machine ne dira donc jamais que vous n’y avez pas répondu.

Les notifications de nouveaux messages de LinkedIn, X, Teams et Intercom peuvent demander à votre Machine de vérifier plus tôt l’application connectée. Lorsqu’elle peut associer un aperçu à un chat LinkedIn, X ou Teams, elle l’affiche dans la [Boîte de réception](inbox.md) en attendant le message complet.

### Appels

L’application The Machine peut aussi transmettre vos appels : entrants, sortants, manqués et refusés, avec le numéro et son pays, l’indication que la personne a masqué son numéro, le nom du contact affiché par votre téléphone, l’heure, la durée et l’application utilisée pour appeler si ce n’est pas celle du téléphone.

Les appels ont leur propre connexion, distincte des notifications. Dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez les appels Android et appuyez sur **Autoriser l’accès au journal d’appels**. L’application vous indique où vont les données, puis Android demande l’accès au journal d’appels. Sur un téléphone qui transmet uniquement ses appels, les notifications apparaissent comme désactivées et votre Machine ne vous demande pas de les activer.

Les appels des 30 derniers jours sont transmis en premier, puis les nouveaux appels en arrière-plan. Ils s’affichent dans la chronologie et sont associés aux personnes par leur numéro. Ils sont transmis uniquement à votre Machine, jamais au Network.

Chaque appel n’apparaît qu’une fois, même après la réinstallation de l’application, le passage à un nouveau téléphone ou la connexion d’un deuxième téléphone. Si un appel figurait plusieurs fois dans la liste, il est automatiquement regroupé.

Les appels sont transmis sur la carte de votre téléphone dans **Connexions** et comptabilisés séparément de ses notifications. La ligne des appels Android indique « Connecté » et le nom du téléphone tant que celui-ci transmet ses appels. **Ouvrir sa carte** ouvre cette carte. Si vous désactivez l’accès au journal d’appels, le statut « Connecté » disparaît dès que le téléphone se reconnecte.

Pour arrêter la transmission, désactivez l’accès au journal d’appels de l’application The Machine dans les paramètres Android, ou supprimez le téléphone. Les appels déjà transmis restent.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle ne fait que lire les notifications et, une fois que vous l’y autorisez, vos appels.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play et connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez les notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis retournez dans l’application. La page indique alors que la connexion est établie.

Les notifications sont ensuite transmises dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les transmet plus tard. La carte porte le nom du modèle du téléphone et indique **En attente du téléphone** jusqu’à ce que le téléphone envoie ses premières données.

Si une montre Wear OS est associée au même téléphone Android, installez aussi The Machine sur la montre pour enregistrer des notes vocales, consulter vos tâches et prendre des notes de réunion. Consultez l’article [Application pour montre Wear OS](wear-os.md).

### Ou via l’application OpenClaw

Cela fonctionne uniquement sur une Machine qui utilise encore OpenClaw. Dans tous les autres cas, utilisez l’application The Machine.

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, choisissez les notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application vous le demande. Activez ensuite « Forward Notification Events » dans les paramètres de l’application afin que les notifications soient transmises dès leur arrivée, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Supprimer un téléphone

Dans le tableau de bord, ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. Il cesse immédiatement d’envoyer des données, et les données qu’il avait envoyées mais qui n’avaient pas encore été lues sont également supprimées. Les données déjà importées restent. Pour le reconnecter, ouvrez **Notifications Android** sous **En ajouter un autre** dans l’application The Machine sur le téléphone. Lorsque la page indique **En attente du téléphone**, appuyez sur **Réessayer** pour tout reconfigurer.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. La carte indique **En attente du téléphone** jusqu’à ce qu’il se connecte, généralement en quelques minutes. Si la carte indique que l’accès aux notifications est désactivé, appuyez de nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez cette application sur le téléphone. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration**, puis scannez-le dans l’application OpenClaw, comme indiqué dans la section Connecter le téléphone.
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Déconnecter le téléphone

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails** et **Déconnecter**. Tous les téléphones cessent d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur la page de configuration.

## Supprimer l’accès sur le téléphone

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android. Si vous avez associé le téléphone via l’application OpenClaw, désactivez cet accès pour cette application ou dissociez le téléphone dans l’application. Pour les appels, désactivez l’accès au journal d’appels de l’application The Machine.
