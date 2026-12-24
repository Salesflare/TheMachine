---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle ne fait que les lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique sont exclus, tout comme les notifications persistantes, par exemple celles de musique. Les nouveaux e-mails et les notifications de chat des applications que votre Machine lit déjà via sa propre connexion sont également exclus, comme Gmail, Slack ou Signal, tant que cette connexion fonctionne. Les appels, rappels et événements de ces applications sont quand même reçus.

Pour une application qui compte plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté sont exclues, à condition que la ligne du compte dans la notification corresponde exactement à l’adresse ou à l’espace de travail de ce compte. Sans connexion, ou si elle rencontre un problème, ces notifications sont reçues. Celles déjà reçues restent.

Les messages de votre chat avec le bot Telegram de votre Machine sont ses propres notifications. Elles sont conservées, mais ne sont jamais lues pour en extraire des tâches et ne sont jamais indiquées comme source d’une tâche.

Les notifications des autres applications sont toujours reçues, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Calendar. Leurs connexions ne lisent qu’une partie des notifications qu’elles envoient, ou ne peuvent pas déterminer à quel compte une notification s’adresse. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord sont exclues.

Les personnes qui vous écrivent sur Messenger, Instagram ou par SMS apparaissent aussi dans votre Graph, même si seul le téléphone affiche leurs messages. Si un nom complet correspond à une personne que vous connaissez, le chat est associé à cette personne. Sinon, il reste indépendant, et vous pouvez le fusionner. Si deux personnes que vous connaissez portent ce nom, le chat n’est associé à aucune des deux. Un prénom, un pseudonyme ou un SMS d’une nouvelle personne n’est associé à personne.

Vos propres réponses dans ces applications n’apparaissent pas dans une notification. Votre Machine ne dira donc jamais que vous n’y avez pas répondu.

Les notifications de nouveaux messages de LinkedIn, X, Teams et Intercom peuvent demander à votre Machine de vérifier plus tôt l’application connectée. Si elle peut associer un aperçu à un chat LinkedIn, X ou Teams, elle l’affiche dans la [Boîte de réception](inbox.md) en attendant de recevoir le message complet.

### Appels

L’application The Machine peut aussi recevoir vos appels : entrants, sortants, manqués et refusés. Elle récupère le numéro et son pays, si l’appelant a masqué son numéro, le nom du contact affiché par votre téléphone, l’heure, la durée et l’application utilisée pour appeler, si ce n’est pas celle du téléphone.

Les appels ont leur propre connexion, distincte des notifications. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les appels Android et appuyez sur **Autoriser l’accès au journal d’appels**. L’application explique quelles données sont transmises, puis Android demande l’accès au journal d’appels. Si un téléphone n’envoie que ses appels, les notifications y apparaissent comme désactivées et votre Machine ne vous demande pas de les activer.

Les appels des 30 derniers jours sont d’abord importés, puis les nouveaux appels sont reçus en arrière-plan. Ils apparaissent dans la chronologie et sont associés aux personnes par leur numéro. Ils sont envoyés uniquement à votre Machine, jamais au Network.

Les appels apparaissent sur la fiche de votre téléphone dans **Connexions**, séparément de ses notifications. La mention « Connectée » apparaît pour les appels Android, avec le nom du téléphone, tant que celui-ci envoie ses appels. **Ouvrir sa carte** ouvre cette fiche. Si vous désactivez l’accès au journal d’appels, la mention « Connectée » disparaît à la prochaine connexion du téléphone.

Pour arrêter l’envoi, désactivez l’accès au journal d’appels de l’application The Machine dans les paramètres Android, ou supprimez le téléphone. Les appels déjà reçus sont conservés.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle ne fait que lire les notifications et, une fois que vous l’avez autorisée, vos appels.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play et connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis revenez dans l’application. La page indique alors que la connexion est établie.

Les notifications sont ensuite reçues dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les envoie plus tard. La fiche porte le nom du modèle du téléphone et affiche **En attente du téléphone** jusqu’à ce que celui-ci envoie ses premières données.

Si une montre Wear OS est associée au même téléphone Android, installez aussi The Machine sur la montre pour enregistrer des notes vocales, vos tâches et des notes de réunion. Consultez l’article [Application pour montre Wear OS](wear-os.md).

### Ou via l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application le demande. Activez ensuite Transférer les événements de notification dans les paramètres de l’application pour recevoir les notifications dès leur arrivée, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Supprimer un téléphone

Dans le tableau de bord : ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. Il cesse immédiatement d’envoyer des données. Celles qu’il a envoyées mais qui n’ont pas encore été lues sont également supprimées. Les données déjà reçues sont conservées. Pour le reconnecter, ouvrez **Notifications Android** sous **En ajouter un autre** dans l’application The Machine sur le téléphone. Tant que la page affiche **En attente du téléphone**, appuyez sur **Réessayer** pour tout reconfigurer.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. La fiche affiche **En attente du téléphone** jusqu’à sa prochaine connexion, généralement après quelques minutes. Si elle indique que l’accès aux notifications est désactivé, appuyez à nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez l’application OpenClaw sur ce téléphone. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration** et scannez-le dans l’application OpenClaw, comme expliqué dans la section Connecter le téléphone.
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails**, puis **Déconnecter**. Tous les téléphones cessent d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur la page de configuration.

## Supprimer la connexion sur le téléphone

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android. Si vous l’avez connectée via l’application OpenClaw, désactivez cet accès pour cette application ou dissociez le téléphone dans OpenClaw. Pour les appels, désactivez l’accès au journal d’appels de l’application The Machine.
