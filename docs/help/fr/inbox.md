---
title: Boîte de réception
area: getting-started
summary: Lisez et répondez aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e75b80f0b2ccfa7b
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle regroupe les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** a son propre libellé, qui n’apparaît pas si le titre de la tâche commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi, et sa date, si elle en a une, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même une fois celle-ci fermée.

Les e-mails de Salesflare sont répertoriés sous le nom du client, avec l’objet affiché comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a créé une tâche marquée comme faite ou pas nécessaire, sa ligne renvoie tout de même à la tâche avec ce libellé. Les autres sources omettent les tâches fermées.

- **Boîte de réception** affiche toutes les conversations ouvertes, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations ouvertes associées à une tâche ou à une promesse que vous devez traiter.
- **En attente** affiche les conversations ouvertes où quelqu’un d’autre vous doit une réponse ou une prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent derrière le bouton **⋯** au bout de la ligne. Une fois votre choix fait, le bouton affiche son nom. Sur un écran étroit, **En attente** peut aussi s’y trouver. La liste **Mise en attente** indique sous l’aperçu quand chaque conversation réapparaîtra, de la plus proche à la plus lointaine.

**Tâche** et **En attente** dépendent de ce qui reste à faire, quel que soit le dernier expéditeur. Le sélecteur de canal filtre toutes les vues. **Tout** inclut les conversations ouvertes, mises en attente et terminées.

Le choix **Travail** ou **Perso** dans la barre latérale filtre aussi la boîte de réception. Lorsqu’un filtre est activé, une ligne l’indique au-dessus des conversations, par exemple **Travail uniquement**. Touchez **Tout afficher** sur cette ligne pour revoir toutes les conversations.

## Recherche

Sélectionnez la loupe dans l’en-tête de la boîte de réception et commencez à saisir un nom, un canal ou un objet. Vous pouvez saisir uniquement le début de chaque mot. La recherche trouve aussi des mots dans les messages et affiche le dernier message correspondant de chaque conversation. Ouvrez un résultat, puis revenez à la recherche pour la reprendre là où vous l’aviez laissée.

La recherche inclut les conversations ouvertes, mises en attente et terminées. Les filtres de canal et de **Travail** ou **Perso** restent appliqués. Si des résultats ne correspondent pas à ces filtres, choisissez **Rechercher partout** pour les désactiver.

## Marquer comme fait ou mettre en attente

Sur un téléphone, balayez une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Balayez au-delà du point où l’icône s’agrandit, ou balayez rapidement, puis relâchez. Un balayage plus court remet la ligne à sa place. L’action de mise en attente ouvre le sélecteur d’heure. Si vous le fermez sans choisir d’heure, la ligne réapparaît. Dans une conversation mise en attente ou terminée, un balayage vers la gauche la réactive.

Sur un ordinateur, survolez une ligne ou placez-y le focus, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour ses [tâches](cards.md) ouvertes associées. Terminer la dernière tâche associée marque aussi une conversation par e-mail comme terminée. Un chat, par exemple sur WhatsApp, Signal, Telegram ou Slack, reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé.

Mettre une tâche en attente ne concerne que cette tâche, où que vous le fassiez : dans Tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place, selon ses messages, avec une ligne telle que « Tâche mise en attente jusqu’à lun. 09:00 · Envoyer la présentation » en dessous. Une tâche mise en attente n’est pas prise en compte dans **Tâche** ou **En attente** avant sa réactivation.

À la fin de la mise en attente d’une conversation, elle revient près du haut de la boîte de réception. Elle est placée selon l’heure de sa réapparition, qui est affichée. Tant que vous ne l’ouvrez pas, elle se distingue comme nouvelle et indique quand vous l’avez mise en attente, par exemple « Mise en attente il y a 3 jours ».

Si quelqu’un écrit dans une conversation mise en attente, elle réapparaît immédiatement, en haut de la liste, à l’heure de ce message, et reste nouvelle jusqu’à ce que vous l’ouvriez. Les tâches mises en attente qui lui sont associées le restent jusqu’à leur échéance. Vos propres messages, réactions et notifications automatiques ne la font pas réapparaître.

Une conversation ouverte indique entre ses messages les actions que vous avez effectuées et leur heure : « Conversation mise en attente jusqu’à mer. 15:11 », « Fin de la mise en attente », « Mise en attente annulée », « Marquée comme faite », « Rouverte » et « Pas nécessaire ». Cela inclut aussi ses tâches, quel que soit l’endroit où vous avez effectué l’action (« Terminée dans Todoist », « Tâche mise en attente jusqu’à lun. 09:00 »). Une modification répétée par votre application de tâches n’apparaît qu’une fois.

Une tâche terminée reste terminée, sauf si un nouveau message nécessite de nouveau une action de votre part.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive le fil dans Gmail, et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à sa réapparition. Sans cette autorisation, et pour Outlook ou les autres comptes de messagerie, le changement s’applique uniquement dans The Machine.

## Ouvrir et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Si un message LinkedIn, X ou Teams est d’abord arrivé via les [Notifications Android](android.md), un aperçu identifié comme tel peut apparaître en bas de la conversation. Votre Machine ne l’affiche que si elle peut déterminer à quel chat il appartient. Le message complet le remplace lorsque la connexion se met à jour.

Les pièces jointes d’un message [LinkedIn](linkedin.md) apparaissent sous son texte. Sélectionnez-en une pour ouvrir la conversation dans LinkedIn. Si le dernier message est uniquement une photo, un GIF, une vidéo ou un message vocal, l’aperçu de la boîte de réception indique la pièce jointe.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne commence une nouvelle ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher cet espacement : The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire son historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans la zone en bas. Lorsque vous appuyez sur **Envoyer**, la réponse est envoyée dans la même conversation, même si vous avez écrit le dernier message. Dans un message direct Slack, elle répond au message lui-même et non à un fil. Si les réponses ne sont pas disponibles, la conversation vous en explique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. Fermez puis rouvrez la conversation pour voir la réponse et savoir si elle est toujours en cours d’envoi. L’heure de la réponse s’affiche dès que le service confirme son envoi. Certains services espacent les messages successifs ou vous demandent d’attendre.

Si vous avez ouvert la conversation depuis une tâche, une réponse envoyée est prise en compte pour cette tâche. Depuis la boîte de réception, elle peut aussi être prise en compte si une seule tâche clairement associée à la conversation existe. Le bouton **Ouvrir** de la notification d’envoi vous mène à cette tâche, si elle existe.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’une réponse. La réponse est retirée du fil et son texte revient dans la zone de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Dans une conversation WhatsApp ou Signal, votre message est envoyé sans citer de message précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les longs titres de conversation et noms d’expéditeur sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez l’un ou l’autre pour l’afficher en entier.

Un bord estompé dans un tableau d’e-mail indique que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers dans la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu de la pièce jointe avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. L’image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches en surbrillance qu’il a été lu. Si son état est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui se remplissent quand le message est lu. [Telegram](telegram-chats.md) utilise une coche pour l’envoi et deux pour la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur si le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou utilisez la touche Tab pour sélectionner **Réagir au message**, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez de nouveau l’une de vos réactions pour la retirer si l’application le permet. Gmail envoie la réaction sous forme d’e-mail, qu’il est impossible de retirer une fois livré. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Informations sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Cette section indique les participants à la conversation et affiche les tâches, photos, fichiers et liens associés. Sur un écran assez large, elle reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que la boîte de réception. **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans la zone de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms lorsqu’ils sont connus et leurs adresses dans les autres cas. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.
