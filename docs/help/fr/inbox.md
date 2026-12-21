---
title: Boîte de réception
area: getting-started
summary: Lisez et répondez à vos e-mails et chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 3a37945628e129f1
---
## Contenu de la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue pour plus tard. Une tâche dans **En attente des autres** porte son propre libellé, sauf si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, la date, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même une fois celle-ci terminée.

Les e-mails Salesflare sont affichés sous le nom du client, avec l’objet présenté comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a entraîné une tâche marquée comme faite ou comme non nécessaire, la ligne renvoie quand même à cette tâche avec son libellé. Les autres sources masquent les tâches terminées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours avec une tâche ou une promesse que vous devez suivre.
- **En attente** affiche les conversations en cours où quelqu’un d’autre vous doit une réponse ou une prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent dans le bouton **⋯** à la fin de la ligne. Une fois votre choix fait, le bouton affiche son nom. Sur un écran étroit, **En attente** peut aussi s’y trouver. La liste **Mise en attente** indique sous l’aperçu quand chaque conversation réapparaîtra, de la plus proche à la plus éloignée.

**Tâche** et **En attente** dépendent de ce qui reste à faire, peu importe qui a écrit en dernier. Le sélecteur de canal permet de filtrer chaque vue. **Tout** comprend les conversations en cours, en attente et terminées.

Le choix **Travail** ou **Perso** dans la barre latérale filtre aussi la boîte de réception. Lorsqu’un filtre est actif, une ligne au-dessus des conversations l’indique, par exemple **Travail uniquement**. Touchez **Tout afficher** pour revoir toutes les conversations.

Chaque conversation est classée dans Travail ou Perso selon son sujet, pas seulement selon le compte utilisé. Un chat WhatsApp avec un collègue au sujet d’une affaire s’affiche dans Travail, tandis qu’un chat familial reste dans Perso. The Machine se base sur la catégorie des tâches de la conversation et sur les personnes qui y participent. Un groupe mixte, ou un chat qu’elle ne peut pas classer, reste associé à son compte. Les e-mails d’un compte professionnel sont toujours classés dans Travail.

Pour modifier la catégorie, ouvrez la conversation et choisissez **Déplacer vers Travail** ou **Déplacer vers Perso** dans le menu **⋮**. La boîte de réception conserve votre choix. Cela change uniquement l’endroit où la conversation s’affiche : ses tâches gardent leur propre catégorie et ce que votre équipe voit ne change pas.

## Rechercher

Sélectionnez la loupe dans l’en-tête de la boîte de réception et commencez à saisir un nom, un canal ou un objet. Vous pouvez saisir uniquement le début de chaque mot. La recherche trouve aussi les mots dans les messages et affiche le message correspondant le plus récent de chaque conversation. Ouvrez un résultat, puis revenez à la recherche pour la reprendre là où vous en étiez.

La recherche inclut les conversations en cours, en attente et terminées. Les filtres de canal et Travail ou Perso restent actifs. Si des résultats se trouvent en dehors de ces filtres, choisissez **Rechercher partout** pour les supprimer.

## Marquer comme fait ou mettre en attente

Sur un téléphone, balayez une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Continuez à balayer jusqu’à ce que l’icône s’agrandisse, ou balayez rapidement, puis relâchez. Un balayage plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur d’heure. Si vous le fermez sans choisir d’heure, la ligne réapparaît. Dans une conversation en attente ou terminée, un balayage vers la gauche la fait réapparaître.

Sur un ordinateur, survolez une ligne ou placez-y le focus, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour ses [tâches](cards.md) ouvertes associées. Terminer la dernière tâche associée marque aussi une conversation par e-mail comme terminée. Un chat, comme WhatsApp, Signal, Telegram ou Slack, reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé.

Mettre une tâche en attente ne met en attente que cette tâche, peu importe où vous le faites : dans les tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place, selon ses messages, avec une ligne comme « Tâche en attente jusqu’au lun. 09:00 · Envoyer la présentation » en dessous. Une tâche en attente n’est pas prise en compte dans **Tâche** ou **En attente** avant sa réapparition.

À la fin de la mise en attente d’une conversation, elle réapparaît près du haut de la boîte de réception, à l’endroit correspondant à son heure de retour, qui est également affichée. Tant que vous ne l’ouvrez pas, elle ressort comme nouvelle et indique quand vous l’avez mise en attente, par exemple « Mise en attente il y a 3 jours ».

Si quelqu’un d’autre écrit dans une conversation en attente, elle réapparaît immédiatement en haut, à l’heure du message, et reste marquée comme nouvelle jusqu’à ce que vous l’ouvriez. Ses tâches en attente le restent jusqu’à l’heure prévue. Vos propres messages, réactions et notifications automatisées ne la font pas réapparaître.

Une conversation ouverte affiche entre ses messages les actions que vous avez effectuées, avec leur heure : « Conversation mise en attente jusqu’au mer. 15:11 », « De retour après la mise en attente », « Mise en attente annulée », « Marquée comme faite », « Rouverte » et « Pas nécessaire ». Cela inclut aussi ses tâches, peu importe où vous avez fait votre choix (« Fait dans Todoist », « Tâche en attente jusqu’au lun. 09:00 »). Une modification répétée par votre application de tâches n’apparaît qu’une fois.

Une tâche terminée le reste, sauf si un nouveau message nécessite que vous vous en occupiez à nouveau.

Si votre connexion Gmail a déjà l’autorisation de déplacer des messages, **Marquer comme fait** archive le fil de discussion dans Gmail et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à sa réapparition. Sans cette autorisation, et pour Outlook ou d’autres comptes de messagerie, la modification s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Si un message LinkedIn, X ou Teams est d’abord arrivé par le biais des [Notifications Android](android.md), un aperçu avec une étiquette peut apparaître en bas de la conversation. Votre Machine ne l’affiche que si elle peut déterminer à quel chat il appartient. Le message complet le remplace lorsque la connexion est à jour.

Les pièces jointes d’un message [LinkedIn](linkedin.md) s’affichent sous son texte. Sélectionnez-en une pour ouvrir la conversation dans LinkedIn. Si le dernier message est uniquement une photo, un GIF, une vidéo ou un message vocal, l’aperçu de la boîte de réception indique le type de pièce jointe.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un seul saut de ligne passe à la ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher cet espacement : The Machine les actualise en arrière-plan, en commençant par les messages récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre réponse dans le champ en bas. Elle est envoyée dans la même conversation lorsque vous appuyez sur **Envoyer**, même si vous avez écrit en dernier. Dans un message privé Slack, elle est envoyée au message lui-même, et non dans un fil de discussion. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. Fermez puis rouvrez la conversation pour voir la réponse et vérifier si elle est toujours en cours d’envoi. L’heure de la réponse s’affiche une fois qu’elle a été confirmée par le service. Certains services espacent les envois successifs ou vous demandent d’attendre.

Si vous avez ouvert la conversation depuis une tâche, une réponse envoyée est prise en compte pour cette tâche. Depuis la boîte de réception, elle peut aussi l’être lorsqu’une seule tâche claire est associée à la conversation. **Ouvrir** dans la notification d’envoi vous mène à cette tâche, s’il y en a une.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’une réponse. Celle-ci est retirée du fil et son texte réapparaît dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous saisissez un message dans une conversation WhatsApp ou Signal, il est envoyé sans citer de message précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeur longs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez l’un ou l’autre pour les afficher en entier.

Le bord estompé d’un tableau dans un e-mail indique que d’autres colonnes sont hors champ. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers sur la conversation. Dans l’application pour téléphone, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu de la pièce jointe avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, utilisez Tab pour atteindre le bouton de suppression, puis appuyez sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour indiquer l’envoi et deux pour indiquer la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même signe lorsque le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou utilisez Tab pour atteindre **Réagir au message**, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer si l’application le permet. Gmail envoie la réaction par e-mail et ne permet pas de la retirer une fois livrée. Si le sélecteur n’apparaît pas, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine n’est pas affiché, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Informations sur la conversation et participants

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les participants à la conversation ainsi que les tâches, photos, fichiers et liens associés. Sur un écran suffisamment large, cette section reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Participants** répertorie les autres personnes, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour afficher son [profil](people.md) ou ses coordonnées. Revenez à la conversation pour reprendre votre lecture.
