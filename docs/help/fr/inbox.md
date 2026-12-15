---
title: Boîte de réception
area: getting-started
summary: Consultez vos e-mails et vos chats, répondez-y et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: eb30630a2d8ab3b5
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** porte son propre libellé, qui n’apparaît pas si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, la date prévue, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare apparaissent sous le nom du client, avec l’objet présenté comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a entraîné une tâche marquée comme faite ou pas nécessaire, sa ligne renvoie toujours à la tâche et affiche ce libellé. Les autres sources masquent les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours qui comportent une tâche ou une promesse dont vous devez assurer le suivi.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou effectuer la prochaine étape.
- **Mise en attente**, **Fait** et **Tout** apparaissent ensuite sur la même ligne. Sur un écran étroit, faites glisser la ligne sur le côté pour y accéder. La liste **Mise en attente** indique sous l’aperçu quand chaque conversation réapparaîtra, de la plus proche à la plus lointaine.

**Tâche** et **En attente** se basent sur ce qui reste à faire, peu importe qui a écrit en dernier. Le sélecteur de canal permet de filtrer n’importe quelle vue. **Tout** inclut les conversations en cours, mises en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur un téléphone, faites glisser une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Faites glisser jusqu’à ce que l’icône s’agrandisse, ou faites un mouvement rapide, puis relâchez. Un mouvement plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur de délai. Fermez-le sans choisir de délai et la ligne réapparaît. Dans une conversation mise en attente ou terminée, faites glisser vers la gauche pour la rétablir.

Sur un ordinateur, placez le pointeur sur une ligne ou sélectionnez-la, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, ces deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** dans une conversation terminée.

Marquer une conversation comme terminée ou la mettre en attente fait de même pour les [tâches](cards.md) ouvertes qui y sont associées. **Marquer comme fait** clôt la conversation lorsqu’il ne reste aucune tâche associée ouverte.

Mettre une tâche en attente ne met en attente que cette tâche, où que vous le fassiez : dans les tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place, selon l’ordre de ses messages, avec une ligne telle que « Tâche mise en attente jusqu’à lun. 9 h ». Une tâche mise en attente n’est pas comptabilisée dans **Tâche** ou **En attente** avant sa réapparition.

À la fin du délai de mise en attente d’une conversation, elle revient près du haut de la boîte de réception. Elle est classée selon l’heure de son retour, qui est affichée. Tant que vous ne l’ouvrez pas, elle se distingue des autres comme nouvelle, avec une ligne indiquant quand vous l’avez mise en attente, par exemple « Mise en attente il y a 3 jours ».

Si quelqu’un d’autre écrit dans une conversation mise en attente, elle réapparaît immédiatement en haut de la liste, classée selon l’heure du message et marquée comme nouvelle jusqu’à ce que vous l’ouvriez. Les tâches mises en attente qui y sont associées le restent jusqu’à leur échéance. Vos propres messages, réactions et notifications automatiques ne la font pas réapparaître.

Une conversation ouverte indique entre ses messages les actions que vous avez effectuées, avec leur heure : « Conversation mise en attente jusqu’à mer. 15 h 11 », « De retour après la mise en attente », « Mise en attente annulée », « Marquée comme terminée », « Rouverte » et « Pas nécessaire ». Cela concerne aussi ses tâches, quel que soit l’endroit où vous avez choisi leur statut (« Terminée dans Todoist », « Tâche mise en attente jusqu’à lun. 9 h »). Une modification répétée par votre application de tâches n’apparaît qu’une fois.

Une tâche terminée reste terminée, sauf si un nouveau message vous demande d’agir à nouveau.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive le fil de discussion dans Gmail, et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, la modification ne s’applique que dans The Machine.

## Ouvrir une conversation et y répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne commence une nouvelle ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher cet espacement : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans le champ en bas. Lorsque vous appuyez sur **Envoyer**, la réponse rejoint la même conversation, même si vous avez écrit en dernier. Dans un message privé Slack, elle répond au message lui-même et non dans un fil de discussion. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche une fois que le service l’a confirmée. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour annuler une réponse. Celle-ci disparaît du fil de discussion et son texte revient dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous saisissez un message dans une conversation WhatsApp ou Signal, un message simple est envoyé, sans citation d’un message précédent, que vous ayez ouvert le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeur trop longs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, placez le pointeur sur l’un ou l’autre pour les voir en entier.

Un bord estompé dans un tableau d’e-mail signifie que d’autres colonnes sont masquées. Faites défiler le tableau sur le côté pour les afficher.

Dans les réponses par e-mail et WhatsApp, appuyez sur le trombone pour choisir un fichier, collez une capture d’écran dans votre réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, appuyez sur l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est inséré dans la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers sous forme de fichier. Un lien vers une image ne joint pas de fichier.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été remis, et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées d’un cercle, qui se remplit lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour les messages envoyés et deux pour les messages lus. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même symbole si le dernier message en comporte un.

## Réagir à un message

Placez le pointeur sur un message, maintenez-le appuyé sur un téléphone, ou appuyez sur Tab jusqu’à **Réagir au message**, puis sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail, et vous ne pouvez pas la retirer après sa livraison. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Informations sur la conversation et les personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Cette section indique qui participe à la conversation et affiche les tâches, photos, fichiers et liens associés. Sur un écran assez large, elle reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails comportant plusieurs participants, l’en-tête de la conversation affiche leurs noms lorsqu’ils sont connus, et leurs adresses dans les autres cas. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.
