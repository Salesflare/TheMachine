---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle ne fait que les lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 36c16ea3e1e8db54
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique sont exclus, tout comme les notifications persistantes, par exemple celles de musique. Les notifications de nouveaux e-mails et de nouveaux messages de chat provenant d’une application que votre Machine lit déjà via sa propre connexion sont également exclues, comme Gmail, Slack ou Signal, tant que cette connexion fonctionne. Les appels, rappels et événements de ces applications sont quand même reçus.

Pour les applications qui ont plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté sont exclues, lorsque la ligne du compte dans la notification correspond exactement à son adresse ou à son espace de travail. Sans connexion ou en cas de problème avec celle-ci, elles sont reçues. Les notifications déjà reçues restent.

Les messages de votre chat avec le bot Telegram de votre Machine sont ses propres notifications. Ils sont conservés, mais ne sont jamais lus pour en extraire des tâches et ne sont jamais indiqués comme étant à l’origine d’une tâche.

Les notifications des autres applications sont toujours reçues, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Agenda, car leurs connexions ne lisent qu’une partie des informations qu’elles signalent ou ne peuvent pas déterminer le compte concerné. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord sont exclues.

Les personnes qui vous écrivent sur Messenger, Instagram ou par SMS comptent aussi dans votre Graph, même si seul le téléphone les affiche. Si un nom complet correspond à une seule personne que vous connaissez, la notification lui est associée. Sinon, la conversation reste indépendante et vous pouvez la fusionner. Si deux personnes que vous connaissez portent ce nom, la notification n’est associée à aucune des deux. Un prénom, un pseudonyme ou un SMS d’une nouvelle personne n’est associé à personne.

Vos propres réponses dans ces applications ne figurent pas dans une notification. Votre Machine ne dit donc jamais que vous n’y avez pas répondu.

Les notifications de nouveaux messages de LinkedIn, X, Teams et Intercom peuvent demander à votre Machine de vérifier plus tôt l’application connectée. Lorsqu’elle peut faire correspondre un aperçu à une conversation LinkedIn, X ou Teams, elle l’affiche dans la [Boîte de réception](inbox.md) jusqu’à l’arrivée du message complet.

### Appels

L’application The Machine peut aussi recevoir vos appels : entrants, sortants, manqués ou refusés, avec le numéro et son pays, l’indication que l’appelant a masqué son numéro, le nom du contact affiché par votre téléphone, l’heure, la durée et l’application d’appel si ce n’est pas celle du téléphone.

Les appels ont leur propre connexion, distincte des notifications. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les appels Android et appuyez sur **Autoriser l’accès au journal d’appels**. L’application indique ce qui sera transmis, puis Android demande l’accès au journal d’appels. Si un téléphone n’envoie que ses appels, ses notifications sont indiquées comme désactivées et votre Machine ne vous demande pas de les activer.

Les appels des 30 derniers jours sont transmis en premier, puis les nouveaux appels en arrière-plan. Ils apparaissent dans la chronologie et sont associés aux personnes à partir de leur numéro. Ils sont envoyés uniquement à votre Machine, jamais au Network.

Les appels apparaissent sur la fiche de votre téléphone dans **Connexions** et sont comptabilisés séparément de ses notifications. La mention « Connectée » s’affiche pour les appels Android, avec le nom du téléphone, tant que celui-ci envoie ses appels. **Ouvrir sa carte** ouvre cette fiche. Si vous désactivez l’accès au journal d’appels, la mention « Connectée » disparaît lors de la prochaine vérification du téléphone.

Pour arrêter l’envoi, désactivez l’accès au journal d’appels de l’application The Machine dans les paramètres Android, ou supprimez le téléphone. Les appels déjà reçus restent.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle ne fait que lire les notifications et, si vous l’autorisez, vos appels.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play et connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis revenez dans l’application. La page indique alors « Connectée ».

Les notifications sont ensuite reçues dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les envoie plus tard. La fiche porte le nom du modèle du téléphone et affiche En attente du téléphone jusqu’à ce que celui-ci envoie ses premières notifications.

Si une montre Wear OS est associée au même téléphone Android, installez aussi The Machine sur la montre pour enregistrer des notes vocales, consulter vos tâches et prendre des notes de réunion. Consultez l’article [Application pour montre Wear OS](wear-os.md).

### Ou via l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application le demande. Activez ensuite Forward Notification Events dans ses paramètres pour recevoir les notifications dès leur arrivée, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis lancez `assistant connect android`.

## Supprimer un téléphone

Dans le tableau de bord : ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. Celui-ci cesse immédiatement d’envoyer des données, et les données envoyées qui n’ont pas encore été lues sont également supprimées. Les données déjà reçues sont conservées. Pour le reconnecter, ouvrez **Notifications Android** sous **En ajouter un autre** dans l’application The Machine sur le téléphone. Tant que la page affiche **En attente du téléphone**, appuyez sur **Réessayer** pour le configurer à nouveau.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. La fiche affiche **En attente du téléphone** jusqu’à ce qu’il se connecte, généralement en quelques minutes. Si la fiche indique que l’accès aux notifications est désactivé, appuyez de nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez cette application sur le téléphone. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration**, puis scannez-le dans l’application OpenClaw, comme indiqué dans la section Connecter le téléphone.
- Sur votre propre ordinateur : lancez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Déconnecter

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails** et enfin **Déconnecter**. Tous les téléphones cessent d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur votre page de configuration.

## Supprimer l’accès sur le téléphone

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android, ou celui de l’application OpenClaw, ou dissociez le téléphone dans l’application OpenClaw. Pour les appels, désactivez l’accès au journal d’appels de l’application The Machine.
