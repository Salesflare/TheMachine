---
title: Boîte de réception
area: getting-started
summary: Lisez et répondez aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 0beaa69510b71300
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** porte son propre libellé, qui n’apparaît pas si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et sa date, le cas échéant, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails de Salesflare apparaissent sous le nom du client, avec l’objet affiché comme pour Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a entraîné une tâche marquée comme faite ou comme pas nécessaire, la ligne renvoie toujours à cette tâche avec son libellé. Les autres sources n’affichent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours associées à une tâche ou une promesse que vous devez respecter.
- **En attente** affiche les conversations en cours dans lesquelles quelqu’un vous doit une réponse ou la prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent dans le bouton **⋯** à la fin de la ligne. Une fois votre choix effectué, le bouton en affiche le nom. Sur un écran étroit, **En attente** peut aussi se trouver dans ce menu. La liste **Mise en attente** indique sous l’aperçu quand chaque conversation réapparaîtra, de la plus proche à la plus éloignée.

**Tâche** et **En attente** dépendent de ce qui reste à faire, peu importe qui a écrit en dernier. Le sélecteur de canal permet de filtrer n’importe quelle vue. **Tout** inclut les conversations en cours, en attente et terminées.

Le choix **Travail** ou **Perso** dans la barre latérale filtre aussi la boîte de réception. Quand l’un des deux est sélectionné, une ligne l’indique au-dessus des conversations, par exemple **Travail uniquement**. Touchez **Tout afficher** pour revoir toutes les conversations.

Chaque conversation est classée dans Travail ou Perso selon son sujet, et pas seulement selon le compte qui l’a reçue. Un chat WhatsApp avec un collègue au sujet d’une affaire apparaît dans Travail, tandis qu’un chat familial reste dans Perso. The Machine se base sur la catégorie des tâches de la conversation et sur les personnes qui y participent. Un groupe mixte, ou un chat qu’elle n’arrive pas à catégoriser, reste associé à son compte. Les e-mails d’un compte professionnel sont toujours classés dans Travail.

Pour modifier ce classement, ouvrez la conversation et choisissez **Déplacer vers Travail** ou **Déplacer vers Perso** dans le menu **⋮**. La boîte de réception mémorise votre choix. Cela change uniquement l’emplacement de la conversation : ses tâches conservent leur propre catégorie et ce que voit votre équipe ne change pas.

## Rechercher

Sélectionnez la loupe dans l’en-tête de la boîte de réception, puis commencez à saisir un nom, un canal ou un objet. Vous pouvez saisir uniquement le début de chaque mot. La recherche trouve aussi les mots dans les messages et affiche le message correspondant le plus récent de chaque conversation. Ouvrez un résultat, puis revenez à la recherche pour la reprendre là où vous en étiez.

La recherche inclut les conversations en cours, en attente et terminées. Les filtres de canal et de Travail ou Perso restent actifs. Si des résultats se trouvent en dehors de ces filtres, sélectionnez **Rechercher partout** pour les supprimer.

## Marquer comme terminé ou mettre en attente

Sur un téléphone, balayez une ligne vers la droite pour la marquer comme terminée, ou vers la gauche pour la mettre en attente. Continuez à balayer jusqu’à ce que l’icône s’agrandisse, ou balayez rapidement, puis relâchez. Un balayage plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur d’heure. Si vous le fermez sans choisir d’heure, la ligne réapparaît. Dans une conversation en attente ou terminée, balayez vers la gauche pour la réactiver.

Sur ordinateur, survolez une ligne ou sélectionnez-la, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme terminée ou la mettre en attente fait de même pour ses [tâches](cards.md) associées encore en cours. La dernière tâche associée terminée marque aussi une conversation par e-mail comme terminée. Un chat, comme WhatsApp, Signal, Telegram ou Slack, reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé.

Mettre une tâche en attente ne concerne que cette tâche, où que vous le fassiez : dans les tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place, déterminée par ses messages, avec une ligne comme « Tâche en attente jusqu’à lun. 09:00 · Envoyer la présentation » en dessous. Une tâche en attente n’est pas comptabilisée dans **Tâche** ou **En attente** tant qu’elle n’est pas de retour.

À la fin de la période d’attente d’une conversation, elle revient près du haut de la boîte de réception. Elle est placée selon l’heure de son retour et affiche cette heure. Tant que vous ne l’avez pas ouverte, elle se distingue comme nouvelle avec une ligne indiquant quand vous l’avez mise en attente, par exemple « En attente depuis 3 jours ».

Si quelqu’un d’autre écrit dans une conversation en attente, elle réapparaît immédiatement en haut, à l’heure de ce message, et reste marquée comme nouvelle jusqu’à ce que vous l’ouvriez. Ses tâches en attente le restent jusqu’à leur échéance. Vos propres messages, réactions et notifications automatisées ne la font pas réapparaître.

Une conversation ouverte affiche ce que vous avez fait entre ses messages et à quel moment : « Conversation en attente jusqu’à mer. 15:11 », « De retour après la mise en attente », « Remise en attente », « Marquée comme terminée », « Rouverte » et « Pas nécessaire ». Cela concerne aussi ses tâches, où que vous ayez fait votre choix (« Terminée dans Todoist », « Tâche en attente jusqu’à lun. 09:00 »). Une modification signalée à nouveau par votre application de tâches n’apparaît qu’une fois.

Une tâche terminée le reste, sauf si un nouveau message nécessite une nouvelle action de votre part.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive le fil de discussion dans Gmail et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, et pour Outlook et les autres comptes de messagerie, la modification s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, sélectionnez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Si un message LinkedIn, X ou Teams est d’abord arrivé par les [Notifications Android](android.md), un aperçu avec un libellé peut apparaître en bas de sa conversation. Votre Machine ne l’affiche que si elle arrive à déterminer à quel chat il appartient. Le message complet remplace l’aperçu lorsque la connexion est à jour.

Les pièces jointes d’un message [LinkedIn](linkedin.md) apparaissent sous son texte. Sélectionnez-en une pour ouvrir la conversation dans LinkedIn. Si le dernier message est uniquement une photo, un GIF, une vidéo ou un message vocal, l’aperçu de la boîte de réception indique le type de pièce jointe.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne passe à la ligne suivante sans ajouter d’espace. L’affichage des anciens e-mails enregistrés peut prendre du temps : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour les e-mails, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans la zone en bas. Quand vous appuyez sur **Envoyer**, votre réponse est envoyée dans la même conversation, même si vous avez écrit en dernier. Dans un message direct Slack, elle est envoyée au message lui-même, et non dans un fil de discussion. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. Fermez et rouvrez la conversation pour voir la réponse et vérifier si elle est toujours en cours d’envoi. L’heure de la réponse s’affiche quand le service confirme son envoi. Certains services imposent un délai entre les messages ou vous demandent d’attendre.

Si vous avez ouvert la conversation depuis une tâche, une réponse envoyée est comptabilisée pour cette tâche. Depuis la boîte de réception, elle peut aussi être comptabilisée si une seule tâche claire est associée à la conversation. L’option **Ouvrir** dans la notification d’envoi vous mène à cette tâche, le cas échéant.

Sélectionnez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’une réponse. Elle disparaît du fil et son texte est remis dans la zone de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Quand vous écrivez dans une conversation WhatsApp ou Signal, un message simple est envoyé sans citation d’un message précédent, que vous ayez ouvert le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeurs trop longs sont raccourcis pour laisser de la place aux commandes. Sur ordinateur, survolez-les pour les afficher en entier.

Le bord estompé d’un tableau dans un e-mail indique que certaines colonnes ne sont pas visibles. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans votre réponse avec Ctrl+V (Cmd+V sur Mac) ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Quand vous collez du texte avec une image, le texte est inséré dans la réponse. L’image est jointe uniquement si elle se trouve dans le presse-papiers sous forme de fichier. Un lien vers une image ne joint pas de fichier.

Dans vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches en surbrillance qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées d’un cercle, qui sont remplies quand le message est lu. [Telegram](telegram-chats.md) utilise une coche pour les messages envoyés et deux pour les messages lus. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même symbole si le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou placez le focus sur **Réagir au message** avec la touche Tab et appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail et ne permet pas de la retirer une fois envoyée. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Une réaction apparaît sous la forme d’un petit emoji dans un coin du message concerné, y compris pour les anciennes réactions WhatsApp. Si ce message ne s’affiche pas encore, la réaction apparaît dès que vous chargez les messages précédents.

## Infos sur la conversation et participants

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les participants à la conversation, ainsi que les tâches, photos, fichiers et liens associés. Si l’écran est assez large, ce panneau reste ouvert à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. La section **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans la zone de réponse pour savoir qui la recevra.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leur nom s’il est connu, et leur adresse sinon. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture là où vous en étiez.
