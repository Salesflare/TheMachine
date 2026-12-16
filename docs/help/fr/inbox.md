---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des e-mails et des messages, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 8f0dfdabe12c4744
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle regroupe les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est programmée pour plus tard. Une tâche dans **En attente des autres** porte son propre libellé, sauf si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, sa date, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même une fois celle-ci clôturée.

Les e-mails Salesflare apparaissent sous le nom du client, avec l’objet affiché comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a donné lieu à une tâche marquée comme terminée ou comme non nécessaire, sa ligne renvoie toujours à cette tâche et affiche son libellé. Les autres sources masquent les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours avec une tâche ou une promesse que vous devez suivre.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou passer à l’étape suivante.
- **Mise en attente**, **Fait** et **Tout** se trouvent dans le bouton **⋯** à la fin de la ligne. Une fois une option sélectionnée, le bouton affiche son nom. Sur un écran étroit, **En attente des autres** peut aussi s’y trouver. La liste **Mise en attente** indique sous chaque aperçu quand la conversation réapparaîtra, de la plus proche à la plus lointaine.

Les vues **Tâche** et **En attente** dépendent de ce qui reste à faire, quelle que soit la dernière personne à avoir écrit. Le sélecteur de canal permet de filtrer chaque vue. **Tout** comprend les conversations en cours, en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur téléphone, balayez une ligne vers la droite pour la marquer comme terminée, ou vers la gauche pour la mettre en attente. Balayez au-delà du point où l’icône s’agrandit, ou faites un balayage rapide, puis relâchez. Un balayage plus court remet la ligne à sa place. L’action de mise en attente ouvre le sélecteur d’heure. Si vous le fermez sans choisir d’heure, la ligne réapparaît. Dans une conversation en attente ou terminée, un balayage vers la gauche la rétablit.

Sur ordinateur, placez le pointeur sur une ligne ou sélectionnez-la, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme terminée ou la mettre en attente fait de même pour les [tâches](cards.md) ouvertes qui y sont liées. La dernière tâche liée terminée marque aussi une conversation par e-mail comme terminée. Un chat, comme WhatsApp, Signal, Telegram ou Slack, reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé.

Mettre une tâche en attente ne met en attente que cette tâche, quel que soit l’endroit où vous le faites : dans les tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place, selon ses messages, avec une ligne comme « Tâche en attente jusqu’au lun. 09:00 · Envoyer la présentation » en dessous. Une tâche en attente n’est pas comptabilisée dans **Tâche** ni dans **En attente** avant son retour.

À la fin du délai de mise en attente, la conversation revient près du haut de la boîte de réception. Elle est placée selon l’heure de son retour, qui est affichée. Tant que vous ne l’avez pas ouverte, elle ressort comme nouvelle et indique depuis quand elle était en attente, par exemple « En attente depuis 3 jours ».

Si quelqu’un d’autre écrit dans une conversation en attente, elle revient immédiatement en haut de la liste, selon l’heure de ce message, et reste marquée comme nouvelle jusqu’à ce que vous l’ouvriez. Les tâches de la conversation restent en attente jusqu’à leur échéance. Vos propres messages, réactions et notifications automatiques ne la font pas réapparaître.

Une conversation ouverte indique entre ses messages les actions que vous avez effectuées, avec leur heure : « Conversation mise en attente jusqu’au mer. 15:11 », « Fin de la mise en attente », « Mise en attente annulée », « Marquée comme fait », « Rouverte » et « Pas nécessaire ». Cela concerne aussi les tâches, quel que soit l’endroit où vous avez choisi l’action (« Terminée dans Todoist », « Tâche en attente jusqu’au lun. 09:00 »). Si votre application de tâches répète une modification, celle-ci ne s’affiche qu’une fois.

Une tâche terminée le reste, sauf si un nouveau message vous demande de vous en occuper à nouveau.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive la conversation dans Gmail et **Mettre en attente** la retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, la modification s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si l’option est disponible.

Si un message LinkedIn, X ou Teams a d’abord été reçu par le biais des [Notifications Android](android.md), un aperçu avec un libellé peut apparaître en bas de la conversation. Votre Machine ne l’affiche que si elle peut déterminer à quel chat il appartient. Le message complet le remplace lorsque la connexion est rétablie.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne passe à la ligne suivante sans ajouter d’espace. L’espacement peut mettre un certain temps à s’afficher dans les anciens e-mails enregistrés : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans le champ en bas. Votre réponse est envoyée dans la même conversation lorsque vous appuyez sur **Envoyer**, même si vous avez écrit en dernier. Dans un message privé Slack, elle répond au message lui-même et non à un fil. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche une fois que le service l’a confirmée. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’une réponse. Celle-ci disparaît du fil et son texte revient dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Quand vous saisissez un message dans une conversation WhatsApp ou Signal, il est envoyé comme un message simple, sans citation d’un message précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeurs trop longs sont raccourcis pour laisser de la place aux commandes. Sur ordinateur, placez le pointeur sur l’un d’eux pour le voir en entier.

Un bord estompé sur un tableau d’e-mail indique que d’autres colonnes sont hors champ. Faites défiler le tableau horizontalement pour les afficher.

Pour joindre un fichier à une réponse par e-mail ou sur WhatsApp, appuyez sur le trombone, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers dans la conversation. Dans l’application mobile, appuyez sur l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Au clavier, tabulez jusqu’au bouton de suppression et appuyez sur Entrée.

Lorsque vous collez du texte avec une image, le texte est inséré dans la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches mises en évidence qu’il a été lu. Si son statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées d’un cercle, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour indiquer l’envoi et deux pour la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur si le dernier message en comporte un.

## Réagir à un message

Placez le pointeur sur un message, maintenez-le appuyé sur téléphone, ou tabulez jusqu’à **Réagir au message** et appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez à nouveau une de vos réactions pour la retirer lorsque l’application le permet. Gmail envoie la réaction par e-mail et ne permet pas de la retirer une fois qu’elle a été distribuée. Si le sélecteur n’apparaît pas, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Infos sur la conversation et participants

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les participants ainsi que les tâches, photos, fichiers et liens associés. Si l’écran est assez large, cette section reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que la boîte de réception. La section **Personnes** répertorie les autres participants, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture.
