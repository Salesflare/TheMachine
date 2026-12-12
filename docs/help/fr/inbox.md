---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des réponses aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 6ad2d9a3831ecfae
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seule pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue pour plus tard. Une tâche dans **En attente des autres** porte son propre libellé. Pour une promesse en cours, vous voyez qui a promis quoi et, le cas échéant, la date prévue, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare apparaissent sous le nom du client, avec l’objet affiché comme pour Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a donné lieu à une tâche marquée comme faite ou pas nécessaire, la ligne renvoie toujours à cette tâche avec son libellé. Les autres sources n’affichent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours associées à une tâche ou à une promesse que vous devez suivre.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou effectuer la prochaine étape.
- **Mise en attente**, **Fait** et **Tout** suivent sur la même ligne. Sur un écran étroit, faites glisser la ligne horizontalement pour y accéder. La liste **Mise en attente** indique, sous l’aperçu, quand chaque conversation réapparaîtra, en commençant par la plus proche.

**Tâche** et **En attente** dépendent de ce qui reste à faire, peu importe qui a écrit en dernier. Le sélecteur de canal permet de filtrer chaque vue. **Tout** inclut les conversations en cours, en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur un téléphone, faites glisser une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Faites glisser jusqu’à ce que l’icône s’agrandisse, ou faites un geste rapide, puis relâchez. Un geste plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur d’heure. Si vous le fermez sans choisir d’heure, la ligne réapparaît. Dans une conversation en attente ou terminée, un glissement vers la gauche la réactive.

Sur un ordinateur, survolez une ligne ou placez-y le curseur, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, ces deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Choisissez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente applique la même action aux [tâches](cards.md) ouvertes associées. **Marquer comme fait** clôt la conversation dès qu’il ne reste plus aucune tâche associée ouverte.

L’action **Mettre en attente** d’une tâche met aussi sa conversation en attente. Lorsque toutes les tâches ouvertes d’une conversation sont dans **Plus tard**, quelle que soit la durée de leur mise en attente, la conversation apparaît dans **Mise en attente**, et non dans **Tâche** ou **En attente**. Rouvrir la tâche ou la sortir de la mise en attente réactive la conversation.

À la fin de la mise en attente, la conversation et sa tâche en attente réapparaissent vers le haut de leurs listes. Dans la boîte de réception, la conversation est classée selon l’heure de son retour, qui est également affichée. Tant que vous ne l’avez pas ouverte, elle ressort comme nouvelle et indique quand vous l’avez mise en attente, par exemple « Mise en attente depuis 3 jours ».

Un nouveau message reçu réactive la conversation et toutes les tâches associées en attente, sans attendre une vérification. Une tâche terminée reste terminée, sauf si le nouveau message vous demande d’agir à nouveau.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive la discussion dans Gmail et **Mettre en attente** la retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, le changement s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si l’option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne passe à la ligne sans ajouter d’espace. L’affichage de cet espacement peut prendre du temps pour les anciens e-mails enregistrés : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre réponse dans le champ en bas. Elle sera envoyée dans la même conversation lorsque vous appuierez sur **Envoyer**. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

L’envoi de la réponse commence dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche lorsque le service en confirme l’envoi. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour annuler une réponse. Elle est retirée de la discussion et son texte réapparaît dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Dès que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous écrivez dans une conversation WhatsApp ou Signal, votre message est envoyé sans citer le précédent, que vous ouvriez le chat depuis la boîte de réception ou depuis une tâche.

Les longs titres de conversation et les longs noms d’expéditeur sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez l’un d’eux pour l’afficher en entier.

Le bord estompé d’un tableau d’e-mail indique que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans votre réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour retirer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. L’image est jointe uniquement si elle se trouve dans le presse-papiers sous forme de fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été remis, et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez l’article [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui sont remplies lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour un message envoyé et deux pour un message lu. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur si le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou utilisez la touche Tab pour sélectionner **Réagir au message**, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez de nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail et ne permet pas de la retirer après sa réception. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine n’est pas affiché, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Informations sur la conversation et participants

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les participants et les tâches, photos, fichiers et liens associés. Sur un écran assez large, ce panneau reste ouvert à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Participants** liste les autres personnes, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.
