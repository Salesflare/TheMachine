---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des e-mails et des messages de chat, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 99972ec6f64bcb36
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue pour plus tard. Une tâche dans **En attente des autres** a son propre libellé, tout comme une promesse en cours. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare apparaissent sous le nom du client, avec l’objet présenté comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a créé une tâche marquée comme faite ou comme pas nécessaire, la ligne renvoie quand même à cette tâche avec ce libellé. Les autres sources n’affichent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours qui contiennent une tâche ou une promesse que vous devez suivre.
- **En attente** affiche les conversations en cours où quelqu’un d’autre vous doit une réponse ou une prochaine étape.
- **Mise en attente**, **Fait** et **Tout** suivent sur la même ligne. Sur un écran étroit, faites glisser la ligne sur le côté pour y accéder. La liste **Mise en attente** indique sous l’aperçu quand chaque conversation reviendra, de la plus proche à la plus lointaine.

**Tâche** et **En attente** dépendent de ce qui reste à faire, quelle que soit la personne qui a écrit en dernier. Le sélecteur de canal filtre chaque vue. **Tout** inclut les conversations en cours, mises en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur un téléphone, faites glisser une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Faites glisser au-delà du point où l’icône s’agrandit, ou faites un glissement rapide, puis relâchez. Un glissement plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur d’heure. Fermez-le sans choisir d’heure et la ligne réapparaît. Dans une conversation mise en attente ou terminée, un glissement vers la gauche la rétablit.

Sur un ordinateur, survolez une ligne ou placez-y le focus, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** quand il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour ses [tâches](cards.md) ouvertes associées. **Marquer comme fait** clôt la conversation lorsqu’il ne reste plus de tâche associée ouverte.

La **Mise en attente** d’une tâche met aussi sa conversation en attente. Lorsque toutes les tâches ouvertes d’une conversation sont dans **Plus tard**, quel que soit l’endroit où elles ont été mises en attente, la conversation apparaît dans **Mise en attente**, et non dans **Tâche** ou **En attente**. Rouvrir la tâche ou la sortir de la mise en attente rétablit la conversation.

À la fin de la mise en attente, la conversation et sa tâche mise en attente remontent près du haut de leurs listes. Un nouveau message entrant rétablit la conversation et toutes les tâches associées mises en attente, sans attendre une vérification. Une tâche terminée reste terminée, sauf si le nouveau message vous demande d’agir de nouveau.

Si votre connexion Gmail est déjà autorisée à déplacer des messages, **Marquer comme fait** archive le fil de discussion dans Gmail, et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, le changement s’applique uniquement dans The Machine.

## Ouvrir une conversation et y répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne commence une nouvelle ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher ces espacements. The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire son historique cité lorsqu’il est réduit.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans le champ en bas. En appuyant sur **Envoyer**, votre réponse est envoyée dans la même conversation. Si vous ne pouvez pas répondre, la conversation vous en explique la raison.

L’envoi de la réponse commence dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche une fois que le service l’a confirmée. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’une réponse. La réponse est retirée du fil et son texte revient dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Quand la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous écrivez dans une conversation WhatsApp ou Signal, un message standard est envoyé sans citer le précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les longs titres de conversation et les noms d’expéditeurs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez l’un ou l’autre pour l’afficher en entier.

Un bord estompé sur un tableau d’e-mail indique que d’autres colonnes sont masquées. Faites défiler le tableau sur le côté pour les afficher.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur un Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant d’envoyer.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui sont pleines lorsque le message a été lu. [Telegram](telegram-chats.md) utilise une coche pour indiquer qu’un message a été envoyé, et deux pour indiquer qu’il a été lu. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur lorsque son dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone ou placez le focus sur **Réagir au message**, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur avec le clavier.

Sélectionnez de nouveau l’une de vos réactions pour la retirer lorsque l’application le permet. Gmail envoie la réaction sous forme d’e-mail, que vous ne pouvez pas retirer après son envoi. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Informations sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les participants, ainsi que les tâches, photos, fichiers et liens associés. Sur un écran assez large, ce panneau reste ouvert à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que la boîte de réception. La section **Personnes** répertorie les autres participants, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms lorsqu’ils sont connus, et leurs adresses dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture.
