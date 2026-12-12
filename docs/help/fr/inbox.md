---
title: Boîte de réception
area: getting-started
summary: Lisez et répondez aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, waiting on me, waiting on them, threads, delivery status, read receipts
translated: 260fd6c90ce9e49f
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, des plus récentes aux plus anciennes.

Chaque ligne renvoie à sa tâche dans **Pour vous**, même si sa notification est prévue pour plus tard. Une tâche dans **En attente des autres** a son propre libellé, tout comme une promesse ouverte. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même une fois terminées.

Les e-mails de Salesflare apparaissent sous le nom du client, avec l’objet affiché comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a généré une tâche marquée comme faite ou comme pas nécessaire, sa ligne renvoie toujours à cette tâche avec ce libellé. Les autres sources n’affichent pas les tâches terminées.

- **En attente de votre réponse** affiche les conversations avec une tâche ou une promesse ouverte que vous devez suivre.
- **En attente de leur réponse** affiche les conversations avec une tâche ou une promesse ouverte en attente d’une autre personne.

Ces filtres dépendent de ce qui reste à faire, quelle que soit la personne qui a écrit en dernier. **Tout** rétablit la liste complète.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, sélectionnez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne passe à la ligne suivante sans ajouter d’espace. Cet espacement peut mettre du temps à apparaître dans les anciens e-mails enregistrés. The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre réponse dans le champ en bas. Elle sera envoyée dans la même conversation lorsque vous appuierez sur **Envoyer**. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

L’envoi commence dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche une fois que le service l’a confirmée. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour annuler une réponse. Elle est retirée du fil et son texte réapparaît dans le champ de saisie vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Dès que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous saisissez un message dans une conversation WhatsApp ou Signal, il est envoyé comme un simple message, sans citation d’un message précédent, que vous ouvriez le chat depuis la boîte de réception ou depuis une tâche.

Les titres de conversation et les noms d’expéditeur trop longs sont raccourcis pour laisser de la place aux commandes. Sur ordinateur, survolez l’un ou l’autre pour l’afficher en entier.

Un bord estompé dans un tableau d’e-mails indique que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans votre réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers sous forme de fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches en surbrillance qu’il a été lu. Si son état est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour indiquer que le message a été envoyé et deux pour indiquer qu’il a été lu. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même symbole lorsque le dernier message en comporte un.

## Infos sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les personnes dans la conversation et les tâches, photos, fichiers et liens associés. Sur un écran suffisamment large, ce panneau reste ouvert à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour voir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez à la conversation pour reprendre votre lecture là où vous en étiez.
