---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des réponses à vos e-mails et chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, waiting on me, waiting on them, threads, delivery status, read receipts
translated: 56524b238add61aa
---
## Contenu de la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle regroupe les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** porte son propre libellé, tout comme une promesse en cours. Les tâches **Semble fait** ne s’affichent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare apparaissent sous le nom du client, et leur objet s’affiche comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a créé une tâche marquée comme faite ou pas nécessaire, la ligne renvoie toujours à cette tâche avec ce libellé. Les autres sources n’affichent pas les tâches clôturées.

- **En attente de votre réponse** affiche les conversations qui comportent une tâche ou une promesse en cours dont vous devez vous occuper.
- **En attente de leur réponse** affiche les conversations qui comportent une tâche ou une promesse en cours, en attente d’une autre personne.

Ces filtres tiennent compte de ce qui reste à faire, quelle que soit la personne qui a écrit en dernier. **Tout** affiche à nouveau la liste complète.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, sélectionnez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si l’option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un seul saut de ligne passe à la ligne suivante sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher cet espacement. The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, sélectionnez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans la zone en bas. Votre réponse est envoyée dans la même conversation lorsque vous appuyez sur **Envoyer**. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

L’envoi de la réponse commence dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche une fois que le service l’a confirmée. Certains services espacent l’envoi de messages successifs ou vous demandent d’attendre.

Sélectionnez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’une réponse. La réponse est retirée du fil et son texte revient dans la zone de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, sélectionnez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Quand vous saisissez un message dans une conversation WhatsApp ou Signal, il est envoyé comme un message ordinaire, sans citation d’un message précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les longs titres de conversation et les noms d’expéditeurs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez-les pour les afficher en entier.

Un bord estompé dans un tableau d’e-mail indique que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les afficher.

Dans les réponses par e-mail et WhatsApp, appuyez sur le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers dans la conversation. Dans l’application mobile, appuyez sur l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** s’affiche au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, tabulez jusqu’au bouton de suppression et appuyez sur Entrée.

Quand vous collez du texte avec une image, le texte est inséré dans la réponse. Une image est jointe uniquement si elle figure dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches mises en évidence qu’il a été lu. Si son état est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) affiche des coches entourées, pleines lorsque le message est lu. [Telegram](telegram-chats.md) affiche une coche pour un message envoyé et deux pour un message lu. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur lorsque le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou tabulez jusqu’à **Réagir au message** et appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur avec le clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction par e-mail et ne permet pas de la retirer une fois distribuée. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Informations sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Cette section indique qui participe à la conversation et affiche les tâches, photos, fichiers et liens associés. Sur un écran assez large, elle reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. La section **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans la zone de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture.
