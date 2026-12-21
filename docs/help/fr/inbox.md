---
title: Boîte de réception
area: getting-started
summary: Lisez et rédigez des e-mails et des messages, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: a95102850cf64b17
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle regroupe les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne mène à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** porte son propre libellé, sauf si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, la date, avec un lien vers la promesse. Les tâches **Semble fait** ne s’affichent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare sont répertoriés sous le nom du client, et leur objet s’affiche comme pour Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a donné lieu à une tâche marquée comme faite ou pas nécessaire, la ligne y mène toujours et indique son statut. Les autres sources masquent les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours associées à une tâche ou à une promesse que vous devez honorer.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou faire la prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent derrière le bouton **⋯** au bout de la ligne. Après en avoir sélectionné un, le bouton affiche son nom. Sur un écran étroit, **En attente** peut aussi se trouver dans ce menu. La liste **Mise en attente** indique sous chaque aperçu la date de retour de la conversation, de la plus proche à la plus éloignée.

Les vues **Tâche** et **En attente** dépendent de ce qui reste à faire, quel que soit l’auteur du dernier message. Le sélecteur de canal permet de filtrer chaque vue. **Tout** inclut les conversations en cours, mises en attente et terminées.

Le choix **Travail** ou **Perso** dans la barre latérale filtre aussi la boîte de réception. Lorsqu’un filtre est activé, une ligne l’indique au-dessus des conversations, par exemple **Travail uniquement**. Touchez **Tout afficher** pour revoir toutes les conversations.

## Recherche

Sélectionnez la loupe dans l’en-tête de la boîte de réception et saisissez le nom d’une personne, un canal ou un objet. Vous pouvez saisir uniquement le début de chaque mot. La recherche porte aussi sur les mots des messages et affiche le message correspondant le plus récent de chaque conversation. Ouvrez un résultat, puis revenez à la recherche pour la reprendre là où vous en étiez.

La recherche inclut les conversations en cours, mises en attente et terminées. Les filtres de canal et de Travail ou Perso restent actifs. Si des résultats ne correspondent pas à ces filtres, sélectionnez **Rechercher partout** pour les supprimer.

## Marquer comme fait ou mettre en attente

Sur un téléphone, balayez une ligne vers la droite pour la marquer comme terminée, ou vers la gauche pour la mettre en attente. Balayez au-delà du point où l’icône s’agrandit, ou balayez rapidement, puis relâchez. Un balayage plus court rétablit la ligne. Le sélecteur d’heure s’ouvre pour la mise en attente. Si vous le fermez sans choisir d’heure, la ligne revient. Dans une conversation mise en attente ou terminée, un balayage vers la gauche la rétablit.

Sur un ordinateur, pointez sur une ligne ou placez-y le focus, puis sélectionnez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, ces deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme terminée ou la mettre en attente fait de même pour ses [tâches](cards.md) associées encore en cours. Terminer la dernière tâche associée marque aussi une conversation par e-mail comme terminée. Un chat, par exemple sur WhatsApp, Signal, Telegram ou Slack, reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé.

Mettre une tâche en attente ne concerne que cette tâche, quelle que soit l’endroit où vous le faites : dans les tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place selon l’ordre de ses messages, avec une ligne comme « Tâche mise en attente jusqu’au lun. 09:00 · Envoyer la présentation ». Une tâche mise en attente n’est pas prise en compte dans **Tâche** ou **En attente** avant son retour.

À la fin de la mise en attente d’une conversation, elle revient près du haut de la boîte de réception. Elle est placée selon l’heure de son retour, qui s’affiche. Tant que vous ne l’avez pas ouverte, elle se distingue comme nouvelle et une ligne indique depuis quand elle était en attente, par exemple « Mise en attente il y a 3 jours ».

Si quelqu’un écrit dans une conversation mise en attente, elle revient immédiatement en haut, à l’heure de ce message, et reste marquée comme nouvelle jusqu’à ce que vous l’ouvriez. Les tâches de cette conversation restent en attente jusqu’à leur échéance. Vos propres messages et réactions, ainsi que les notifications automatiques, ne la font pas revenir.

Une conversation ouverte indique entre ses messages les actions que vous avez effectuées et leur heure : « Conversation mise en attente jusqu’au mer. 15:11 », « Fin de la mise en attente », « Mise en attente annulée », « Marquée comme terminée », « Rouverte » et « Pas nécessaire ». Cela concerne aussi ses tâches, quel que soit l’endroit où vous avez choisi leur statut (« Terminée dans Todoist », « Tâche mise en attente jusqu’au lun. 09:00 »). Si votre application de tâches répète un changement, il ne s’affiche qu’une fois.

Une tâche terminée le reste, sauf si un nouveau message nécessite une nouvelle action de votre part.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive la conversation dans Gmail et **Mettre en attente** la retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, le changement s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, sélectionnez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si l’option est disponible.

Si un message LinkedIn, X ou Teams est d’abord arrivé par les [Notifications Android](android.md), un aperçu avec son libellé peut apparaître en bas de la conversation. Votre Machine ne l’affiche que si elle peut déterminer à quel chat il appartient. Le message complet le remplace lorsque la connexion est à jour.

Les pièces jointes d’un message [LinkedIn](linkedin.md) s’affichent sous son texte. Sélectionnez-en une pour ouvrir la conversation dans LinkedIn. Si le dernier message est uniquement une photo, un GIF, une vidéo ou un message vocal, l’aperçu de la boîte de réception indique le type de pièce jointe.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne passe à la ligne suivante sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à s’afficher ainsi : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, sélectionnez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans le champ en bas. Lorsque vous appuyez sur **Envoyer**, la réponse est envoyée dans la même conversation, même si vous avez écrit le dernier message. Dans un message privé Slack, elle est envoyée dans le message lui-même, et non dans un fil de discussion. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

L’envoi de la réponse commence lorsque vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. Fermez puis rouvrez la conversation pour voir la réponse et vérifier si elle est toujours en cours d’envoi. L’heure de la réponse s’affiche lorsque le service la confirme. Certains services imposent un délai entre les messages ou vous demandent d’attendre.

Si vous avez ouvert la conversation depuis une tâche, une réponse envoyée est prise en compte pour cette tâche. Depuis la boîte de réception, elle peut aussi être prise en compte si une seule tâche clairement associée à la conversation existe. L’option **Ouvrir** dans la notification d’envoi mène à cette tâche, le cas échéant.

Sélectionnez **Annuler** à côté de **En attente d’envoi** pour interrompre une réponse. Celle-ci disparaît du fil et son texte revient dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, sélectionnez **Modifier** pour rouvrir le brouillon annulé. Dès que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous saisissez un message dans une conversation WhatsApp ou Signal, il est envoyé sans citer de message précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les longs titres de conversation et noms d’expéditeurs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, pointez sur l’un d’eux pour l’afficher en entier.

Dans un e-mail, un bord estompé sur un tableau signifie que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et sur WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur un Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. L’image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Sur vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été remis et deux coches en surbrillance qu’il a été lu. Si son statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées d’un cercle, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour les messages envoyés et deux pour les messages lus. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche la même marque lorsqu’elle figure sur le dernier message.

## Réagir à un message

Pointez sur un message, maintenez le doigt appuyé dessus sur un téléphone, ou utilisez Tab pour sélectionner **Réagir au message**, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez de nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail, et il est impossible de la retirer une fois remise. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message si elle est disponible.

## Informations sur la conversation et contacts

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Cette section indique qui participe à la conversation et présente les tâches, photos, fichiers et liens associés. Sur un écran assez large, elle reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que la boîte de réception. **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leur nom lorsqu’il est connu et leur adresse dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour voir son [profil](people.md) ou ses coordonnées. Revenez à la conversation pour reprendre votre lecture.
