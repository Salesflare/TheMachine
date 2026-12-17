---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des e-mails et des messages, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 6a30f9ad87314bf6
---
## Ce que vous voyez dans la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est programmée plus tard. Une tâche dans **En attente des autres** porte son propre libellé, sauf si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, sa date, avec un lien vers la promesse. Les tâches **Semble fait** ne s’affichent pas sous la conversation, même après leur clôture.

Les e-mails de Salesflare sont affichés sous le nom du client, avec l’objet, comme pour Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a donné lieu à une tâche marquée comme faite ou comme pas nécessaire, la ligne renvoie toujours à cette tâche avec son libellé. Les autres sources n’affichent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours avec une tâche ou une promesse que vous devez traiter.
- **En attente** affiche les conversations en cours pour lesquelles quelqu’un doit vous répondre ou faire la prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent derrière le bouton **⋯**, à la fin de la ligne. Après en avoir sélectionné un, le bouton affiche son nom. Sur un écran étroit, **En attente** peut aussi s’y trouver. La liste **Mise en attente** indique sous chaque aperçu quand la conversation réapparaîtra, de la plus proche à la plus lointaine.

Les vues **Tâche** et **En attente** tiennent compte de ce qui reste à faire, peu importe qui a écrit en dernier. Le sélecteur de canal permet de filtrer chaque vue. **Tout** inclut les conversations en cours, mises en attente et terminées.

## Recherche

Sélectionnez la loupe dans l’en-tête de la boîte de réception, puis saisissez un nom, un canal ou un objet. Vous pouvez saisir uniquement le début de chaque mot. La recherche trouve aussi les mots dans les messages et affiche le résultat le plus récent par conversation. Ouvrez un résultat, puis revenez à la recherche pour la reprendre là où vous l’avez laissée.

La recherche inclut les conversations en cours, mises en attente et terminées. Les filtres de canal et Travail ou Personnel restent appliqués. Si des résultats se trouvent en dehors de ces filtres, choisissez **Rechercher partout** pour les supprimer.

## Marquer comme fait ou mettre en attente

Sur un téléphone, faites glisser une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Faites glisser jusqu’à ce que l’icône s’agrandisse, ou faites un geste rapide, puis relâchez. Un geste plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur d’heure. Fermez-le sans choisir d’heure pour faire réapparaître la ligne. Dans une conversation mise en attente ou terminée, un balayage vers la gauche la fait réapparaître.

Sur un ordinateur, survolez une ligne ou placez-y le focus, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour les [tâches](cards.md) en cours qui y sont liées. Terminer la dernière tâche liée marque aussi une conversation par e-mail comme terminée. Un chat, comme WhatsApp, Signal, Telegram ou Slack, reste dans la boîte de réception jusqu’à ce que vous le marquiez comme terminé.

Mettre une tâche en attente ne met que la tâche en attente, quel que soit l’endroit où vous le faites : Tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place, déterminée par ses messages, avec une ligne comme « Tâche mise en attente jusqu’à lun. 09:00 · Envoyer la présentation » en dessous. Une tâche mise en attente n’est pas comptabilisée dans **Tâche** ou **En attente** avant sa réapparition.

À la fin de la mise en attente d’une conversation, elle revient près du haut de la boîte de réception. Elle est placée selon l’heure de son retour, qui est indiquée. Tant que vous ne l’avez pas ouverte, elle ressort comme nouvelle, avec une ligne indiquant quand vous l’avez mise en attente, par exemple « Mise en attente il y a 3 jours ».

Si quelqu’un écrit dans une conversation mise en attente, elle réapparaît immédiatement en haut de la liste, à l’heure du message, et reste nouvelle jusqu’à ce que vous l’ouvriez. Les tâches mises en attente restent en attente jusqu’à l’heure prévue. Vos propres messages, réactions et notifications automatiques ne la font pas réapparaître.

Une conversation ouverte indique entre ses messages les actions que vous avez effectuées et leur heure : « Conversation mise en attente jusqu’à mer. 15:11 », « Fin de la mise en attente », « Remise en attente », « Marquée comme faite », « Rouverte » et « Pas nécessaire ». Cela inclut aussi ses tâches, quel que soit l’endroit où vous avez fait votre choix (« Terminée dans Todoist », « Tâche mise en attente jusqu’à lun. 09:00 »). Une modification répétée par votre application de tâches ne s’affiche qu’une fois.

Une tâche terminée reste terminée, sauf si un nouveau message vous demande à nouveau d’agir.

Si votre connexion Gmail est déjà autorisée à déplacer des messages, **Marquer comme fait** archive le fil dans Gmail, et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, la modification ne s’applique que dans The Machine.

## Ouvrir et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Si un message LinkedIn, X ou Teams est d’abord arrivé par les [Notifications Android](android.md), un aperçu avec son libellé peut s’afficher en bas de la conversation. Votre Machine ne l’affiche que si elle peut déterminer à quel chat il appartient. Le message complet le remplace dès que la connexion est à jour.

Les pièces jointes d’un message [LinkedIn](linkedin.md) s’affichent sous son texte. Sélectionnez-en une pour ouvrir la conversation dans LinkedIn. Si le dernier message est uniquement une photo, un GIF, une vidéo ou un message vocal, l’aperçu de la boîte de réception indique ce qui a été joint.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne commence une nouvelle ligne sans ajouter d’espace. L’affichage de cet espacement peut prendre du temps pour les anciens e-mails enregistrés : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans le champ en bas. Quand vous appuyez sur **Envoyer**, la réponse est envoyée dans la même conversation, même si vous avez écrit en dernier. Dans un message direct Slack, elle est envoyée au message lui-même, et non dans un fil. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. Fermez puis rouvrez la conversation pour voir la réponse et vérifier si elle est toujours en cours d’envoi. L’heure de la réponse s’affiche lorsque le service confirme son envoi. Certains services espacent les messages successifs ou vous demandent d’attendre.

Si vous avez ouvert la conversation depuis une tâche, une réponse envoyée est prise en compte pour cette tâche. Depuis la boîte de réception, elle peut aussi l’être si une seule tâche est clairement liée à la conversation. **Ouvrir** dans la notification d’envoi vous mène à cette tâche, le cas échéant.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’une réponse. Celle-ci est retirée du fil et son texte réapparaît dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Quand vous écrivez dans une conversation WhatsApp ou Signal, vous envoyez un simple message, sans citer de message précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeur trop longs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez l’un ou l’autre pour les afficher en entier.

Un bord estompé dans un tableau d’e-mail indique que d’autres colonnes sont hors champ. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu de la pièce jointe avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier.

Pour vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches mises en évidence qu’il a été lu. Si son état est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas de confirmation de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour indiquer l’envoi et deux pour indiquer la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même symbole si le dernier message en a un.

## Réagir à un message

Survolez un message, maintenez le doigt dessus sur un téléphone, ou placez le focus sur **Réagir au message** et appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur à l’aide du clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction par e-mail et ne permet pas de la retirer après sa livraison. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine n’est pas affiché, une courte ligne indique qui a réagi et cite une partie du message, si possible.

## Infos sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Cette section indique les participants à la conversation et les tâches, photos, fichiers et liens associés. Sur un écran suffisamment large, elle reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que la boîte de réception. **Personnes** répertorie les autres participants, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre réponse.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez à la conversation pour reprendre votre lecture.
