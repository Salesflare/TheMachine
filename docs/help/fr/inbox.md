---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des réponses aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 063b8cd0ccd2f0f1
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue pour plus tard. Une tâche dans **En attente des autres** porte son propre libellé. Une promesse en cours indique qui a promis quoi et, le cas échéant, pour quelle date, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare sont répertoriés sous le nom du client, avec l’objet affiché comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a généré une tâche marquée comme faite ou comme pas nécessaire, la ligne renvoie toujours à cette tâche avec son libellé. Les autres sources ne montrent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours avec une tâche ou une promesse que vous devez honorer.
- **En attente** affiche les conversations en cours où quelqu’un vous doit une réponse ou une prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent sur la même ligne. Sur un écran étroit, faites glisser la ligne latéralement pour y accéder. La liste **Mise en attente** indique sous chaque aperçu quand la conversation réapparaîtra, de la plus proche à la plus lointaine.

**Tâche** et **En attente** dépendent de ce qui reste à faire, peu importe qui a écrit en dernier. Le sélecteur de canal permet de filtrer n’importe quelle vue. **Tout** inclut les conversations en cours, mises en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur un téléphone, faites glisser une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Faites glisser au-delà du point où l’icône s’agrandit, ou faites glisser rapidement, puis relâchez. Un geste plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur de durée. Fermez-le sans choisir de durée pour que la ligne réapparaisse. Dans une conversation mise en attente ou terminée, un balayage vers la gauche la fait réapparaître.

Sur un ordinateur, survolez une ligne ou sélectionnez-la, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** dans une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour les [tâches](cards.md) en cours qui lui sont associées. **Marquer comme fait** clôt la conversation lorsqu’il ne reste aucune tâche associée en cours.

La mise en attente d’une tâche met aussi sa conversation en attente. Lorsque toutes les tâches en cours d’une conversation sont dans **Plus tard**, quel que soit l’endroit où elles ont été mises en attente, la conversation apparaît dans **Mise en attente**, et non dans **Tâche** ou **En attente**. Rouvrir la tâche ou la retirer de la mise en attente fait réapparaître la conversation.

À la fin d’une mise en attente, la conversation et sa tâche mise en attente réapparaissent près du haut de leurs listes. Un nouveau message reçu fait réapparaître la conversation et toutes les tâches associées mises en attente, sans attendre une vérification. Une tâche terminée reste terminée, sauf si le nouveau message vous demande d’agir à nouveau.

Si votre connexion Gmail est déjà autorisée à déplacer des messages, **Marquer comme fait** archive le fil de discussion dans Gmail, et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, le changement s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si l’option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne passe à la ligne sans ajouter d’espace. Il peut falloir un peu de temps pour que cet espacement s’affiche dans les anciens e-mails enregistrés. The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre réponse dans la zone en bas. Elle sera envoyée dans la même conversation lorsque vous appuierez sur **Envoyer**. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

Les réponses commencent à être envoyées lorsque vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche une fois que le service l’a confirmée. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter une réponse. Elle est retirée du fil, et son texte revient dans la zone de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Lorsque la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Quand vous saisissez un message dans une conversation WhatsApp ou Signal, un message simple est envoyé sans citer le précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeurs trop longs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez l’un ou l’autre pour l’afficher en entier.

Un bord estompé dans un tableau d’e-mail indique que d’autres colonnes ne sont pas visibles. Faites défiler le tableau latéralement pour les afficher.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans votre réponse avec Ctrl+V (Cmd+V sur un Mac), ou déposez des fichiers dans la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant d’envoyer votre réponse.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, utilisez Tab pour sélectionner le bouton de suppression, puis appuyez sur Entrée.

Lorsque vous collez du texte avec une image, le texte est inséré dans la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Dans vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches mises en évidence qu’il a été lu. Si son état est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) affiche des coches encerclées, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) affiche une coche pour un message envoyé et deux pour un message lu. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche la même coche lorsque le dernier message en comporte une.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou utilisez la touche Tab pour sélectionner **Réagir au message**, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer lorsque l’application le permet. Gmail envoie la réaction sous forme d’e-mail, et il est impossible de la retirer après sa livraison. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Infos sur la conversation et participants

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Cette section indique les participants à la conversation ainsi que les tâches, photos, fichiers et liens associés. Si l’écran est assez large, elle reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Participants** répertorie les autres personnes, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans la zone de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms lorsqu’ils sont connus, et leurs adresses dans les autres cas. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour afficher son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture là où vous en étiez.
