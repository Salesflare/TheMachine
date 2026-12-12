---
title: Boîte de réception
area: getting-started
summary: Lisez et répondez aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 41059f2b9651a951
---
## Ce que contient la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle regroupe les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue pour plus tard. Une tâche dans **En attente des autres** a son propre libellé, tout comme une promesse en cours. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même une fois celle-ci clôturée.

Les e-mails Salesflare sont affichés sous le nom du client, avec l’objet présenté comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a donné lieu à une tâche marquée comme faite ou pas nécessaire, la ligne renvoie tout de même à cette tâche avec ce libellé. Les autres sources masquent les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours qui comportent une tâche ou une promesse à suivre de votre côté.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou faire la prochaine étape.
- Ouvrez **…** pour accéder à **Mise en attente**, **Fait** et **Tout**. La liste **Mise en attente** indique sous l’aperçu la date de retour de chaque conversation, de la plus proche à la plus éloignée.

Les vues **Tâche** et **En attente** dépendent de ce qui reste à faire, quelle que soit la personne qui a écrit en dernier. Le sélecteur de canal permet de filtrer n’importe quelle vue. **Tout** inclut les conversations en cours, mises en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur téléphone, balayez une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Balayez jusqu’à ce que l’icône s’agrandisse, ou faites un balayage rapide, puis relâchez. Un balayage plus court remet la ligne à sa place. L’option de mise en attente ouvre le sélecteur d’heure. Si vous le fermez sans choisir d’heure, la ligne réapparaît. Dans une conversation mise en attente ou terminée, un balayage vers la gauche la réactive.

Sur ordinateur, survolez une ligne ou placez le focus dessus, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Choisissez **Annuler** après l’une de ces actions, ou **Rouvrir** dans une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour les [tâches](cards.md) ouvertes qui y sont liées. L’action **Mettre en attente** d’une tâche met aussi sa conversation en attente. **Marquer comme fait** clôt la conversation dès qu’il ne reste plus de tâche liée ouverte. Rouvrir la tâche ou la retirer de la mise en attente réactive la conversation.

À la fin de la période de mise en attente, la conversation et sa tâche mise en attente réapparaissent près du haut de leurs listes. Un nouveau message entrant réactive la conversation et les tâches liées mises en attente, sans attendre une vérification. Une tâche terminée reste marquée comme faite, sauf si le nouveau message nécessite une nouvelle action de votre part.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive le fil de discussion dans Gmail, et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, le changement s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne passe à la ligne suivante sans ajouter d’espace. Cet espacement peut mettre du temps à apparaître dans les anciens e-mails enregistrés. The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans le champ en bas. Votre réponse sera envoyée dans la même conversation lorsque vous appuierez sur **Envoyer**. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche dès que le service la confirme. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre une réponse. Elle disparaît du fil de discussion et son texte revient dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous écrivez dans une conversation WhatsApp ou Signal, le message est envoyé sans citer le précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeur trop longs sont raccourcis pour laisser de la place aux commandes. Sur ordinateur, survolez l’un ou l’autre pour les afficher en entier.

Un bord estompé dans un tableau d’e-mail indique que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Au clavier, utilisez Tab pour accéder au bouton de suppression, puis appuyez sur Entrée.

Si vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers sous forme de fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées d’un cercle, qui sont remplies lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour l’envoi et deux pour la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur lorsque le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur téléphone, ou utilisez la touche Tab pour accéder à **Réagir au message**, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction par e-mail et ne permet pas de la retirer une fois livrée. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine n’est pas affiché, une courte ligne indique qui a réagi et cite une partie du message si elle est disponible.

## Informations sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Cette section indique les participants à la conversation ainsi que les tâches, photos, fichiers et liens associés. Sur un écran assez large, elle reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses sinon. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour voir son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture là où vous en étiez.
