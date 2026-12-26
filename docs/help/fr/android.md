---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine. Elle se contente de lire.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique sont exclus, tout comme les notifications persistantes, par exemple celles de la musique. Les notifications de nouveaux e-mails et de nouveaux messages de chat sont aussi exclues si votre Machine les lit déjà via sa propre connexion à une application comme Gmail, Slack ou Signal, tant que cette connexion fonctionne. Les appels, rappels et événements de ces applications sont toujours transmis.

Pour une application avec plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté sont exclues, et uniquement si la ligne du compte dans la notification correspond exactement à son adresse ou à son espace de travail. Sans connexion, ou si elle rencontre un problème, ces notifications sont transmises. Celles qui ont déjà été reçues restent.

Les messages de votre chat avec le bot Telegram de votre Machine sont des notifications à part. Ils sont conservés, mais ne sont jamais utilisés pour créer des tâches et n’apparaissent jamais comme source d’une tâche.

Les notifications des autres applications sont toujours transmises, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Agenda, car leurs connexions ne lisent qu’une partie des informations qu’elles signalent ou ne peuvent pas déterminer le compte concerné. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord sont exclues.

Les personnes qui vous écrivent sur Messenger, Instagram ou par SMS apparaissent aussi dans votre Graph, même si seul votre téléphone les affiche. Si un nom complet correspond à une seule personne que vous connaissez, le message lui est associé. Sinon, le chat reste indépendant et vous pouvez le fusionner. Si deux personnes que vous connaissez portent ce nom, le message n’est associé à aucune d’elles. Un prénom, un pseudonyme ou un SMS d’une nouvelle personne ne sont associés à personne.

Vos propres réponses dans ces applications n’apparaissent pas dans les notifications. Votre Machine ne vous indiquera donc jamais que vous n’avez pas répondu.

Les notifications de nouveaux messages de LinkedIn, X, Teams et Intercom peuvent demander à votre Machine de vérifier plus tôt l’application connectée. Lorsqu’elle peut associer un aperçu à un chat LinkedIn, X ou Teams, elle l’affiche dans la [Boîte de réception](inbox.md) jusqu’à ce que le message complet arrive.

### Appels

L’application The Machine peut aussi recevoir vos appels : entrants, sortants, manqués et refusés. Elle reçoit le numéro et son pays, indique si l’appelant a masqué son numéro, et affiche le nom du contact indiqué par votre téléphone, l’heure, la durée et l’application utilisée pour appeler si ce n’est pas celle du téléphone.

Les appels ont leur propre connexion, indépendante des notifications. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les appels Android et appuyez sur **Autoriser l’accès au journal d’appels**. L’application vous indique ce qui est transmis, puis Android demande l’autorisation d’accéder au journal d’appels. Sur un téléphone qui envoie uniquement ses appels, les notifications sont indiquées comme désactivées et votre Machine ne vous demande pas de les activer.

Les appels des 30 derniers jours sont transmis en premier, puis les nouveaux appels en arrière-plan. Ils apparaissent dans la chronologie et sont associés aux personnes à partir de leur numéro. Ils sont transmis uniquement à votre Machine, jamais au Network.

Les appels apparaissent sur la fiche de votre téléphone dans **Connexions**, séparément de ses notifications. La connexion Appels Android indique Connecté, avec le nom du téléphone, tant que celui-ci transmet ses appels. **Ouvrir sa carte** ouvre cette fiche. Si vous désactivez l’accès au journal d’appels, la mention Connecté disparaît lors de la prochaine vérification du téléphone.

Pour arrêter la transmission, désactivez l’accès au journal d’appels de l’application The Machine dans les paramètres Android, ou retirez le téléphone. Les appels déjà reçus sont conservés.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle se contente de lire les notifications et, si vous l’autorisez, vos appels.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play, puis connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis revenez dans l’application. La page indique alors Connecté.

Les notifications sont ensuite transmises dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les envoie plus tard. La fiche porte le nom du modèle du téléphone et indique **En attente du téléphone** jusqu’à ce que le téléphone envoie ses premières données.

Si une montre Wear OS est associée au même téléphone Android, installez aussi The Machine sur la montre pour enregistrer des notes vocales, accéder à vos tâches et prendre des notes de réunion. Consultez l’article [Application pour montre Wear OS](wear-os.md).

### Ou via l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, sélectionnez les notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application vous le demande. Activez ensuite **Transférer les événements de notification** dans les paramètres de l’application pour que les notifications arrivent au fur et à mesure, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Retirer un téléphone

Dans le tableau de bord : ouvrez **Connexions**, sélectionnez Android, puis appuyez sur **Retirer** à côté du téléphone. Celui-ci cesse aussitôt d’envoyer des données et les éléments qu’il a envoyés mais qui n’ont pas encore été lus sont également supprimés. Les éléments déjà reçus sont conservés. Pour le reconnecter, ouvrez **Notifications Android** sous **En ajouter un autre** dans l’application The Machine sur le téléphone. Lorsque la page indique **En attente du téléphone**, appuyez sur **Réessayer** pour tout reconfigurer.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. La fiche indique **En attente du téléphone** jusqu’à ce qu’il se connecte, généralement au bout de quelques minutes. Si la fiche indique que l’accès aux notifications est désactivé, appuyez à nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez l’application OpenClaw sur celui-ci. Un nouveau téléphone doit d’abord être associé :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration** et scannez-le dans l’application OpenClaw, comme indiqué dans la section Connecter le téléphone.
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Déconnecter l’application

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez Android, puis **Détails** et **Déconnecter**. Tous les téléphones cessent d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur la page de configuration.

## Retirer l’accès sur le téléphone

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android. Si vous l’avez connectée via l’application OpenClaw, désactivez cet accès pour cette application ou dissociez le téléphone dans celle-ci. Pour les appels, désactivez l’accès au journal d’appels de l’application The Machine.
