---
title: Notifications Android
area: connections
summary: Les notifications et les appels de votre téléphone Android, via l’application The Machine.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/phone_threads.py, machine/sending/phone_reply.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: dfb0dac260bbdbec
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’application The Machine. Les codes à usage unique ne sont pas transmis, pas plus que les notifications persistantes, comme celles de la musique. Les notifications de nouveaux e-mails et de nouveaux chats provenant d’une application que votre Machine lit déjà via sa propre connexion, comme Gmail, Slack ou Signal, ne sont pas transmises non plus tant que cette connexion fonctionne. Les appels, rappels et événements de ces applications sont transmis.

Pour une application avec plusieurs comptes, comme Gmail ou Slack, seules les notifications du compte connecté ne sont pas transmises, à condition que la ligne du compte dans la notification corresponde exactement à son adresse ou à son espace de travail. Sans connexion, ou si elle rencontre un problème, les notifications sont transmises. Celles qui ont déjà été transmises restent.

Les messages de votre chat avec le bot Telegram de votre Machine sont ses propres notifications. Ils sont conservés, mais ne sont jamais utilisés pour créer des tâches et ne sont jamais indiqués comme source d’une tâche.

Les notifications des autres applications sont toujours transmises, notamment celles de WhatsApp, Teams, LinkedIn, X, Salesflare et Google Calendar, car leurs connexions ne lisent qu’une partie des notifications ou ne peuvent pas déterminer à quel compte une notification s’adresse. Via l’application OpenClaw, les notifications de WhatsApp, Telegram, Signal et Discord ne sont pas transmises.

Les personnes qui vous écrivent sur Messenger, Instagram ou par SMS sont aussi ajoutées à votre Graph, même si seul votre téléphone les affiche. Si leur nom complet correspond à une personne que vous connaissez, le lien est établi avec cette personne. Sinon, le chat reste indépendant et vous pouvez le fusionner. Si deux personnes que vous connaissez portent ce nom, le lien n’est établi avec aucune des deux. Un prénom, un pseudonyme ou un SMS d’une nouvelle personne n’est associé à personne.

Vos propres réponses dans ces applications n’apparaissent pas dans les notifications. Votre Machine ne vous dira donc jamais que vous n’avez pas répondu.

Les nouvelles notifications de messages de LinkedIn, X, Teams et Intercom peuvent demander à votre Machine de vérifier plus tôt l’application connectée. Si elle peut associer un aperçu à un chat LinkedIn, X ou Teams, elle l’affiche dans la [Boîte de réception](inbox.md) en attendant l’arrivée du message complet.

### Appels

L’application The Machine peut aussi recevoir vos appels : entrants, sortants, manqués et refusés. Elle indique le numéro et son pays, si l’appelant a masqué son numéro, le nom du contact affiché par votre téléphone, l’heure, la durée et l’application utilisée pour appeler, si ce n’est pas celle du téléphone.

Les appels utilisent leur propre connexion, séparée des notifications. Dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez les appels Android et appuyez sur **Autoriser l’accès au journal d’appels**. L’application vous indique où vont les données, puis Android vous demande l’autorisation d’accéder au journal d’appels. Un téléphone qui transmet uniquement ses appels affiche ses notifications comme désactivées, et votre Machine ne vous demande pas de les activer.

Les appels des 30 derniers jours sont transmis en premier, puis les nouveaux appels en arrière-plan. Ils apparaissent dans la chronologie et sont associés aux personnes à partir de leur numéro. Ils sont envoyés uniquement à votre Machine, jamais au Network.

Les appels apparaissent sur la fiche de votre téléphone dans **Connexions**, séparément de ses notifications. La mention Appels Android indique Connecté, avec le nom du téléphone, tant que celui-ci transmet ses appels. **Ouvrir sa carte** ouvre cette fiche. Si vous désactivez l’accès au journal d’appels, la mention Connecté disparaît dès que le téléphone se reconnecte.

Pour arrêter la transmission, désactivez l’accès au journal d’appels de l’application The Machine dans les paramètres Android, ou supprimez le téléphone. Les appels déjà reçus restent.

## Ce qu’elle peut faire

Elle lit les notifications et, après votre accord, vos appels. Elle n’ouvre ni ne masque jamais une notification.

### Chats Messenger et Instagram

Cette fonctionnalité est en phase de test et n’est pas encore disponible pour tout le monde. Si elle est disponible, ouvrez **Connexions**, puis Android dans l’application de votre téléphone, et appuyez sur **Activer** à côté des chats Messenger et Instagram. L’application vous indique d’abord où vont les données.

- Ce qui est transmis : les messages contenus dans les notifications Messenger ou Instagram, avec le nom de leur auteur et l’heure, y compris vos propres réponses. Les anciens messages, photos et fichiers ne sont pas transmis.
- Répondre : une réponse que vous approuvez est envoyée depuis votre propre compte, via la notification du chat sur votre téléphone. Le texte uniquement.
- Si l’envoi est impossible : si la notification a disparu parce que vous avez lu le chat ou l’avez balayée, vous ne pouvez pas envoyer de réponse depuis ici. Votre Machine vous indique alors que rien n’a été envoyé et vous propose d’ouvrir Messenger ou Instagram. C’est aussi le cas si votre téléphone est éteint ou hors de portée. Une Machine que vous hébergez vous-même sans notre relais ne peut pas réveiller votre téléphone. Gardez l’application ouverte sur celui-ci au moment de l’envoi, sinon rien ne sera envoyé et la tâche vous l’indiquera.

Appuyez sur **Désactiver** au même endroit pour arrêter. Les messages déjà reçus restent. Cela désactive la fonctionnalité uniquement sur ce téléphone. La fiche indique le nom de tout autre téléphone qui continue à transmettre ses chats.

## Connecter le téléphone

1. Installez l’application The Machine depuis Google Play et connectez-vous.
2. Dans l’application, ouvrez **Connexions**, puis **Autres**, choisissez Notifications Android et appuyez sur **Autoriser l’accès aux notifications**.
3. Activez The Machine dans l’écran d’accès aux notifications d’Android, puis revenez dans l’application. La page indique alors Connectée.

Les notifications sont ensuite transmises dès leur arrivée. Si le téléphone est hors ligne, l’application les conserve et les envoie plus tard. La fiche porte le nom du modèle du téléphone et indique **En attente du téléphone** jusqu’à sa première transmission.

Si une montre Wear OS est associée au même téléphone Android, installez aussi The Machine sur la montre pour enregistrer des commandes vocales, consulter vos tâches et prendre des notes de réunion. Consultez [Application pour montre Wear OS](wear-os.md).

### Ou via l’application OpenClaw

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, choisissez Notifications Android, appuyez sur **Utilisez plutôt l’application OpenClaw**, puis sur **Afficher un code de configuration**.
3. Dans l’application OpenClaw, ajoutez une Gateway et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’application vous le demande. Activez ensuite l’option Forward Notification Events dans les paramètres de l’application pour que les notifications soient transmises dès leur arrivée, et pas uniquement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’application OpenClaw, puis exécutez `assistant connect android`.

## Supprimer un téléphone

Dans le tableau de bord, ouvrez **Connexions**, puis Android, et appuyez sur **Retirer** à côté du téléphone. La transmission s’arrête immédiatement, et les données qu’il avait envoyées mais qui n’avaient pas encore été lues sont également supprimées. Les données déjà reçues restent. Pour le reconnecter, ouvrez **Notifications Android** sous **En ajouter un autre** dans l’application The Machine sur le téléphone. Tant que la page indique **En attente du téléphone**, appuyez sur **Réessayer** pour tout reconfigurer.

## Téléphone non connecté

Ouvrez l’application The Machine sur le téléphone. La fiche indique **En attente du téléphone** jusqu’à sa prochaine connexion, généralement au bout de quelques minutes. Si elle indique que l’accès aux notifications est désactivé, appuyez de nouveau sur **Autoriser l’accès aux notifications** dans l’application.

Pour un téléphone associé via l’application OpenClaw, ouvrez cette application sur le téléphone. Il faut d’abord associer un nouveau téléphone :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration** et scannez-le dans l’application OpenClaw, comme indiqué dans la section Connecter le téléphone.
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’application OpenClaw.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails**, et appuyez sur **Déconnecter**. Tous les téléphones cessent d’envoyer des données.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du téléphone sur votre page de configuration.

## Supprimer la connexion sur le téléphone

Désactivez l’accès aux notifications de l’application The Machine dans les paramètres Android. Si vous avez associé le téléphone via l’application OpenClaw, désactivez l’accès pour cette application ou dissociez le téléphone depuis celle-ci. Pour les appels, désactivez l’accès au journal d’appels de l’application The Machine.
