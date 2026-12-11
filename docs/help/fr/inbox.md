---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des e-mails et des messages, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, waiting on me, waiting on them, threads, delivery status, read receipts
translated: c6c55dac11862320
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur téléphone, ouvrez d'abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue pour plus tard. Une tâche dans **En attente des autres** a son propre libellé, tout comme une promesse en cours. Les tâches **Semble fait** n'apparaissent pas sous la conversation, même après leur clôture.

Les e-mails de Salesflare sont affichés sous le nom du client, avec l'objet présenté comme dans Gmail. Une conversation interne affiche le nom de l'autre personne. Si le dernier e-mail a donné lieu à une tâche marquée comme faite ou pas nécessaire, la ligne renvoie tout de même à cette tâche avec son libellé. Les autres sources n'affichent pas les tâches clôturées.

- **En attente de votre réponse** affiche les conversations qui comportent une tâche ou une promesse en cours que vous devez suivre.
- **En attente de leur réponse** affiche les conversations qui comportent une tâche ou une promesse en cours, en attente d'une autre personne.

Ces filtres dépendent de ce qui reste à faire, quelle que soit la personne qui a écrit en dernier. **Tout** réaffiche la liste complète.

## Ouvrir une conversation et y répondre

Sélectionnez une conversation pour l'ouvrir. Sur grand écran, la liste reste à gauche. Sur téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne passe à la ligne suivante sans ajouter d'espace. Les anciens e-mails enregistrés peuvent mettre du temps à s'afficher avec cet espacement. The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l'historique cité lorsqu'il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat, si vous pouvez répondre, saisissez votre message dans le champ en bas. Votre réponse est envoyée dans la même conversation lorsque vous appuyez sur **Envoyer**. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

L'envoi d'une réponse commence lorsque vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L'heure de la réponse s'affiche une fois confirmée par le service. Certains services espacent les messages successifs ou vous demandent d'attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter l'envoi d'une réponse. Elle est retirée du fil de discussion et son texte revient dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l'annuler ici.

Lorsque vous saisissez un message dans une conversation WhatsApp ou Signal, il est envoyé comme message simple, sans citer de message précédent, que vous ouvriez le chat depuis la boîte de réception ou depuis une tâche.

Les longs titres de conversation et les noms d'expéditeur sont raccourcis pour laisser de la place aux commandes. Sur ordinateur, survolez l'un ou l'autre pour l'afficher en entier.

Un bord estompé sur un tableau d'e-mail indique que d'autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et sur WhatsApp, appuyez sur le trombone pour choisir un fichier, collez une capture d'écran dans votre réponse avec Ctrl+V (Cmd+V sur Mac) ou déposez des fichiers dans la conversation. Dans l'app mobile, appuyez sur l'appareil photo pour prendre une photo. Vérifiez l'aperçu de la pièce jointe avant l'envoi.

Quand vous collez du texte avec une image, le texte est inséré dans la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu'il a été remis et deux coches en surbrillance qu'il a été lu. Si le statut est inconnu, seule l'heure s'affiche. Ouvrir le chat ici n'envoie pas de confirmation de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui sont pleines lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour indiquer l'envoi et deux pour indiquer la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu'il indique comme lu. L'aperçu de la boîte de réception affiche le même signe lorsque le dernier message en comporte un.

## Informations sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l'en-tête ou le menu **⋮**. Vous y trouverez les participants à la conversation ainsi que les tâches, photos, fichiers et liens associés. Sur un écran assez large, cette section reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l'en-tête de la conversation et **Infos sur la conversation** affichent le même client que la boîte de réception. La section **Personnes** liste les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l'en-tête de la conversation affiche leurs noms s'ils sont connus, et leurs adresses sinon. **Infos sur la conversation** affiche l'adresse de chaque participant.

Sélectionnez le nom ou la photo d'une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture où vous en étiez.
