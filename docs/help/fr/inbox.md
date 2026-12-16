---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des réponses à vos e-mails et chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e425b920e653a40e
---
## Ce que contient la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle regroupe les conversations de vos comptes de messagerie et de chat connectés, des plus récentes aux plus anciennes.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** porte son propre libellé, qui n’apparaît pas si le titre de la tâche commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, sa date, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare sont répertoriés sous le nom du client, avec l’objet affiché comme pour Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a créé une tâche marquée comme faite ou non nécessaire, sa ligne renvoie toujours vers la tâche avec ce libellé. Les autres sources n’affichent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, des plus récentes aux plus anciennes.
- **Tâche** affiche les conversations en cours associées à une tâche ou à une promesse que vous devez suivre.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou effectuer la prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent derrière le bouton **⋯** à la fin de la ligne. Après avoir choisi une option, le bouton affiche son nom. Sur un écran étroit, **En attente** peut aussi se trouver à cet endroit. La liste **Mise en attente** indique sous chaque aperçu quand la conversation réapparaîtra, en commençant par la plus proche.

Les vues **Tâche** et **En attente** tiennent compte de ce qui reste à faire, quelle que soit la personne qui a écrit en dernier. Le filtre de canal permet de restreindre n’importe quelle vue. **Tout** inclut les conversations en cours, en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur téléphone, balayez une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Continuez à balayer jusqu’à ce que l’icône s’agrandisse, ou balayez rapidement, puis relâchez. Un balayage plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur de durée. Fermez-le sans choisir d’option pour faire réapparaître la ligne. Dans une conversation en attente ou terminée, balayez vers la gauche pour la réactiver.

Sur ordinateur, survolez une ligne ou placez-y le focus, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour les [tâches](cards.md) en cours qui lui sont associées. **Marquer comme fait** clôt la conversation lorsqu’il ne reste plus aucune tâche associée en cours.

Mettre une tâche en attente ne met en attente que cette tâche, où que vous le fassiez : dans Tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place, déterminée par ses messages, avec une ligne comme « Tâche mise en attente jusqu’à lun. 09:00 » en dessous. Une tâche en attente n’est pas prise en compte dans **Tâche** ou **En attente** avant de réapparaître.

À la fin de la mise en attente d’une conversation, elle revient près du haut de la boîte de réception. Elle est placée selon l’heure de son retour et affiche cette heure. Tant que vous ne l’avez pas ouverte, elle se distingue comme nouvelle et indique quand vous l’avez mise en attente, par exemple « Mise en attente il y a 3 jours ».

Si quelqu’un d’autre écrit dans une conversation en attente, elle réapparaît immédiatement en haut, à l’heure de ce message, et reste marquée comme nouvelle jusqu’à ce que vous l’ouvriez. Les tâches en attente qui lui sont associées le restent jusqu’à leur échéance. Vos propres messages, réactions et notifications automatiques ne la font pas réapparaître.

Une conversation ouverte indique entre ses messages les actions que vous avez effectuées et l’heure à laquelle elles ont eu lieu : « Conversation mise en attente jusqu’à mer. 15:11 », « De retour après la mise en attente », « Mise en attente annulée », « Marquée comme faite », « Rouverte » et « Pas nécessaire ». Cela s’applique aussi à ses tâches, où que vous ayez effectué l’action (« Fait dans Todoist », « Tâche mise en attente jusqu’à lun. 09:00 »). Une modification répétée par votre application de tâches ne s’affiche qu’une fois.

Une tâche terminée reste terminée, sauf si un nouveau message vous demande d’agir à nouveau.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive le fil de discussion dans Gmail et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, la modification s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si l’option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne crée une nouvelle ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher cet espacement. The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est masqué.

Pour les e-mails, choisissez **Répondre** ou **Répondre à tous**. Dans un chat où vous pouvez répondre, saisissez votre message dans le champ en bas. Votre réponse est envoyée dans la même conversation lorsque vous appuyez sur **Envoyer**, même si vous avez écrit en dernier. Dans un message privé Slack, elle est envoyée en réponse au message lui-même, et non dans un fil de discussion. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche dès que le service la confirme. Certains services imposent un délai entre les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’une réponse. Elle disparaît du fil de discussion et son texte revient dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Lorsque la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous saisissez un message dans une conversation WhatsApp ou Signal, il est envoyé comme un message ordinaire, sans citer de message précédent, que vous ouvriez le chat depuis la boîte de réception ou depuis une tâche.

Les titres de conversation et les noms d’expéditeur trop longs sont raccourcis pour laisser de la place aux commandes. Sur ordinateur, survolez l’un ou l’autre pour l’afficher en entier.

Le bord estompé d’un tableau d’e-mail indique que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les afficher.

Dans les réponses par e-mail et WhatsApp, appuyez sur le trombone pour choisir un fichier, collez une capture d’écran dans votre réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers dans la conversation. Dans l’application mobile, appuyez sur l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab pour accéder au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées d’un cercle, qui sont pleines lorsque le message a été lu. [Telegram](telegram-chats.md) utilise une coche pour indiquer l’envoi et deux pour indiquer la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même symbole lorsque le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur téléphone, ou utilisez Tab pour accéder à **Réagir au message**, puis appuyez sur Entrée. Choisissez un émoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur avec le clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail et ne permet pas de la retirer après sa livraison. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si disponible.

## Infos sur la conversation et les personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les participants à la conversation ainsi que les tâches, photos, fichiers et liens associés. Sur un écran assez large, cette section reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Personnes** répertorie les autres participants, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui la recevra.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms lorsqu’ils sont connus et leurs adresses dans les autres cas. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez à la conversation pour reprendre votre lecture.
