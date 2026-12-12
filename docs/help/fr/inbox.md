---
title: Boîte de réception
area: getting-started
summary: Lisez et répondez aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 7c809a8d9f33cc34
---
## Ce que vous trouverez dans la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, des plus récentes aux plus anciennes.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** a son propre libellé, tout comme une promesse encore ouverte. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même une fois celle-ci fermée.

Les e-mails Salesflare apparaissent sous le nom du client, avec l’objet affiché comme dans Gmail. Dans une conversation interne, le nom de l’autre personne s’affiche. Si l’e-mail le plus récent a créé une tâche marquée comme faite ou pas nécessaire, la ligne renvoie quand même à cette tâche avec ce libellé. Les autres sources n’affichent pas les tâches fermées.

- **Boîte de réception** affiche toutes les conversations ouvertes, des plus récentes aux plus anciennes.
- **Tâche** affiche les conversations ouvertes associées à une tâche ou une promesse que vous devez traiter.
- **En attente** affiche les conversations ouvertes pour lesquelles quelqu’un d’autre vous doit une réponse ou une prochaine étape.
- **Mise en attente**, **Fait** et **Tout** apparaissent ensuite sur la même ligne. Sur un écran étroit, faites glisser la ligne sur le côté pour les afficher. La liste **Mise en attente** indique sous l’aperçu quand chaque conversation réapparaîtra, de la plus proche à la plus lointaine.

Les vues **Tâche** et **En attente** dépendent de ce qui reste à faire, quel que soit l’auteur du dernier message. Le sélecteur de canal permet de filtrer chaque vue. **Tout** inclut les conversations ouvertes, mises en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur un téléphone, faites glisser une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Faites glisser jusqu’à ce que l’icône s’agrandisse, ou faites un geste rapide, puis relâchez. Un geste plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur de durée. Fermez-le sans rien choisir pour faire réapparaître la ligne. Sur une conversation mise en attente ou terminée, faites glisser vers la gauche pour la réactiver.

Sur un ordinateur, survolez une ligne ou placez le focus dessus, puis choisissez **Marquer comme fait** ou **Mise en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour les [tâches](cards.md) ouvertes qui lui sont associées. L’action **Mise en attente** d’une tâche met aussi la conversation en attente. L’action **Marquer comme fait** ferme la conversation lorsqu’il ne reste aucune tâche associée ouverte. Rouvrir la tâche ou la sortir de la mise en attente fait réapparaître la conversation.

À la fin de la période de mise en attente, la conversation et la tâche correspondante réapparaissent en haut de leurs listes. Un nouveau message entrant fait réapparaître la conversation et toutes les tâches associées mises en attente, sans attendre leur réexamen. Une tâche terminée reste **Fait**, sauf si le nouveau message vous demande d’agir à nouveau.

Si votre connexion Gmail a déjà l’autorisation de déplacer des messages, l’action **Marquer comme fait** archive le fil de discussion dans Gmail, et l’action **Mise en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, le changement s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne passe à la ligne suivante sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher ces espacements. The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour les e-mails, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre réponse dans la zone en bas. Elle sera envoyée dans la même conversation lorsque vous appuierez sur **Envoyer**. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche lorsque le service confirme son envoi. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’une réponse. Celle-ci disparaît du fil de discussion et son texte revient dans la zone de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Dès que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Quand vous saisissez un message dans une conversation WhatsApp ou Signal, un message simple est envoyé sans citer de message précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les longs titres de conversation et les noms d’expéditeur sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez l’un ou l’autre pour voir le texte complet.

Le bord estompé d’un tableau d’e-mails indique que certaines colonnes sont masquées. Faites défiler le tableau sur le côté pour les afficher.

Dans les réponses par e-mail et sur WhatsApp, appuyez sur le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers dans la conversation. Dans l’application mobile, appuyez sur l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour retirer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches mises en évidence qu’il a été lu. Si son statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées d’un cercle, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour indiquer l’envoi et deux pour indiquer la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur lorsque le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou placez le focus sur **Réagir au message** et appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez de nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail et ne permet pas de la retirer une fois celui-ci distribué. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine n’est pas affiché, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Infos sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Cette section indique les participants à la conversation et affiche les tâches, photos, fichiers et liens associés. Sur un écran assez large, elle reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans la zone de réponse pour savoir qui recevra votre message.

Pour les autres e-mails auxquels participent plusieurs personnes, l’en-tête affiche leurs noms lorsqu’ils sont connus, et leurs adresses dans les autres cas. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture.
