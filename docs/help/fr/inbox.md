---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des e-mails et des messages, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, machine/app/archive_on_done.py, dashboard/todos-archive.js, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ad5e6e4d283846f0
---
## Ce que contient la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne mène à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** porte son propre libellé, qui n’apparaît pas si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, la date, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails de Salesflare apparaissent sous le nom du client, avec l’objet affiché comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a créé une tâche marquée comme faite ou pas nécessaire, la ligne y mène toujours et indique ce statut. Les autres sources n’affichent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **À faire** affiche les conversations en cours avec une tâche ou une promesse que vous devez honorer.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou faire la prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent derrière le bouton **⋯** à la fin de la ligne. Après avoir choisi une option, le bouton affiche son nom. Sur un écran étroit, **En attente** peut aussi se trouver dans ce menu. La liste **Mise en attente** indique sous chaque aperçu quand la conversation reviendra, de la plus proche à la plus éloignée.

Les vues **À faire** et **En attente** dépendent de ce qui reste à faire, quel que soit le dernier expéditeur. Le sélecteur de canal filtre toutes les vues. **Tout** inclut les conversations en cours, en attente et terminées.

Le choix **Travail** ou **Perso** dans la barre latérale filtre aussi la boîte de réception. Lorsqu’un filtre est actif, une ligne l’indique au-dessus des conversations, par exemple **Travail uniquement**. Touchez **Tout afficher** pour revoir toutes les conversations.

Chaque conversation est classée dans Travail ou Perso selon son sujet, pas seulement selon le compte utilisé. Un chat WhatsApp avec un collègue au sujet d’une affaire apparaît dans Travail, tandis qu’une conversation familiale reste dans Perso. The Machine se base sur l’espace des tâches de la conversation et sur ses participants. Un groupe mixte, ou un chat qu’elle ne peut pas identifier, reste associé à son compte. Les e-mails d’un compte professionnel sont toujours classés dans Travail.

Pour modifier ce classement, ouvrez la conversation et choisissez **Déplacer vers Travail** ou **Déplacer vers Perso** dans le menu **⋮**. La boîte de réception mémorise votre choix. Cela change uniquement l’emplacement de la conversation. Ses tâches gardent leur propre espace, et ce que voit votre équipe ne change pas.

## Recherche

Sélectionnez la loupe dans l’en-tête de la boîte de réception, puis commencez à saisir un nom, un canal ou un objet. Vous pouvez saisir uniquement le début de chaque mot. La recherche porte aussi sur les messages et affiche le message correspondant le plus récent de chaque conversation. Ouvrez un résultat, puis revenez à la recherche pour la reprendre là où vous l’aviez laissée.

La recherche inclut les conversations en cours, en attente et terminées. Les filtres de canal et Travail ou Perso restent appliqués. Si des résultats se trouvent en dehors de ces filtres, choisissez **Rechercher partout** pour les supprimer.

## Marquer comme fait ou mettre en attente

Sur un téléphone, balayez une ligne vers la droite pour la marquer comme terminée, ou vers la gauche pour la mettre en attente. Continuez jusqu’à ce que l’icône s’agrandisse, ou balayez rapidement, puis relâchez. Un balayage plus court remet la ligne à sa place. Le sélecteur de durée s’ouvre pour la mise en attente. Fermez-le sans rien choisir pour rétablir la ligne. Dans une conversation en attente ou terminée, un balayage vers la gauche la réactive.

Sur un ordinateur, survolez une ligne ou placez le focus dessus, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme terminée ou la mettre en attente fait de même pour les [tâches](cards.md) ouvertes qui y sont associées. Lorsque vous terminez la dernière tâche associée, une conversation par e-mail est aussi marquée comme terminée, sauf si un message plus récent de la conversation attend encore d’être examiné. Un chat, comme WhatsApp, Signal, Telegram ou Slack, reste dans la boîte de réception tant que vous ne l’avez pas marqué comme terminé.

Mettre une tâche en attente ne concerne que cette tâche, quel que soit l’endroit où vous le faites : Tâches, Telegram, votre application de gestion des tâches ou un chat. La conversation reste à sa place selon ses messages, avec une ligne telle que « Tâche en attente jusqu’à lun. 09:00 · Envoyer la présentation ». Une tâche en attente n’est pas comptabilisée dans **À faire** ou **En attente** avant son retour.

À la fin de la mise en attente d’une conversation, elle revient près du haut de la boîte de réception. Elle est placée selon l’heure de son retour, qui est affichée. Tant que vous ne l’avez pas ouverte, elle se distingue comme nouvelle et indique quand vous l’avez mise en attente, par exemple « En attente depuis 3 jours ».

Si quelqu’un d’autre écrit dans une conversation en attente, elle revient immédiatement en haut de la liste, selon l’heure de ce message, et apparaît comme nouvelle jusqu’à ce que vous l’ouvriez. Les tâches en attente de cette conversation le restent jusqu’à l’heure prévue. Vos propres messages, les réactions et les notifications automatiques ne la font pas revenir.

Une conversation ouverte indique entre ses messages ce que vous en avez fait et à quel moment : « Conversation en attente jusqu’à mer. 15:11 », « De retour après la mise en attente », « Mise en attente annulée », « Marquée comme terminée », « Rouverte » et « Pas nécessaire ». Cela inclut aussi ses tâches, quel que soit l’endroit où vous avez fait votre choix (« Terminée dans Todoist », « Tâche en attente jusqu’à lun. 09:00 »). Une modification signalée à nouveau par votre application de gestion des tâches n’apparaît qu’une fois.

Une tâche terminée le reste, sauf si un nouveau message vous demande d’agir à nouveau.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive la conversation dans Gmail, et **Mettre en attente** la retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, et avec Outlook ou un autre compte de messagerie, la modification s’applique uniquement dans The Machine.

## Archiver l’e-mail d’une tâche terminée

Cette fonctionnalité est d’abord testée sur quelques Machines. Pour ces Machines, lorsque vous marquez comme faite la dernière [tâche](cards.md) d’une conversation par e-mail, la question suivante s’affiche : **C’est fait. Archiver aussi l’e-mail ?** Choisissez **Archiver** pour retirer la conversation de votre boîte de réception Gmail ou Outlook. Si vous ignorez la question ou la balayez pour la fermer, le message reste dans votre boîte de réception.

Après deux archivages, The Machine vous propose une fois d’archiver les e-mails automatiquement. Si vous balayez la question deux fois de suite ou l’ignorez cinq fois, elle ne réapparaît pas pendant 30 jours. Vous pouvez modifier ce réglage dans **Paramètres**, **Général**, **Archiver les e-mails quand je les marque comme faits** : **Demander**, **Toujours** ou **Jamais**. Avec **Toujours**, marquer une tâche comme faite dans Telegram archive aussi l’e-mail.

Une conversation reste dans votre boîte de réception tant qu’un élément est en cours : une autre tâche, y compris une tâche en attente, une promesse, une réponse à l’état de brouillon, programmée ou en cours d’envoi, ou un message plus récent que vous n’avez pas lu. Votre Machine vérifie à nouveau la situation juste avant d’archiver quoi que ce soit. Si un nouvel élément apparaît après **Terminé et archivé.**, un message vous indique une fois que l’e-mail reste dans votre boîte de réception.

**Annuler** et **Rouvrir** rétablissent la tâche et la conversation. Les e-mails que vous avez déplacés ou supprimés entre-temps restent à l’endroit où vous les avez mis.

Cette fonctionnalité est disponible pour Outlook lorsque The Machine est autorisée à envoyer des e-mails depuis votre compte, et pour Gmail uniquement si votre connexion autorise déjà le déplacement des messages. Elle n’est pas proposée pour les autres services. **Marquer comme fait** dans une conversation de la boîte de réception est une action distincte : elle archive aussi l’e-mail dans Gmail, même si vous avez choisi **Jamais**.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Si un message LinkedIn, X ou Teams est d’abord arrivé par les [Notifications Android](android.md), un aperçu identifié comme tel peut apparaître en bas de la conversation. Votre Machine ne l’affiche que si elle peut déterminer à quel chat il appartient. Le message complet le remplace lorsque la connexion est actualisée.

Les pièces jointes d’un message [LinkedIn](linkedin.md) apparaissent sous son texte. Sélectionnez-en une pour ouvrir la conversation dans LinkedIn. Si le dernier message est uniquement une photo, un GIF, une vidéo ou un message vocal, l’aperçu de la boîte de réception indique ce qui a été joint.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un seul saut de ligne passe à la ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher cet espacement. The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans le champ en bas. La réponse est envoyée dans la même conversation lorsque vous appuyez sur **Envoyer**, même si vous avez envoyé le dernier message. Dans un message privé Slack, elle est envoyée dans la conversation elle-même, pas dans un fil. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

Dans une Fleet Travail, une ligne au-dessus du champ peut indiquer [qu’un collègue vient de communiquer](team-graph.md#before-you-write-to-someone) avec la personne à qui vous répondez.

L’envoi de la réponse commence dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. Fermez puis rouvrez la conversation pour voir la réponse et vérifier si son envoi est toujours en cours. L’heure de la réponse s’affiche une fois sa réception confirmée par le service. Certains services espacent les messages successifs ou vous demandent d’attendre.

Si vous avez ouvert la conversation depuis une tâche, une réponse envoyée est comptabilisée pour cette tâche. Depuis la boîte de réception, elle peut aussi l’être s’il n’y a qu’une seule tâche clairement associée à la conversation. Le bouton **Ouvrir** de la notification d’envoi mène à cette tâche, le cas échéant.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’une réponse. Celle-ci disparaît du fil et son texte réapparaît dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous saisissez un message dans une conversation WhatsApp ou Signal, il est envoyé sans citer de message précédent, que vous ayez ouvert le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeurs trop longs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez-les pour les afficher en entier.

Une bordure estompée sur un tableau dans un e-mail indique que d’autres colonnes sont hors champ. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Si vous collez du texte avec une image, le texte est inséré dans la réponse. L’image est jointe uniquement si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise indique que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches en surbrillance qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour l’envoi et deux pour la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur si le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou utilisez la touche Tab pour sélectionner **Réagir au message**, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Pour retirer votre réaction, ouvrez le même sélecteur et appuyez sur **Supprimer la réaction**, si l’application le permet. Gmail envoie la réaction par e-mail et ne permet pas de la retirer une fois distribuée. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer de réactions ici.

Une réaction apparaît sous forme de petit emoji dans le coin du message concerné, y compris pour les anciennes réactions WhatsApp. Si le message n’est pas encore affiché, la réaction apparaît lorsque vous chargez les messages précédents.

## Infos sur la conversation et participants

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les participants et les tâches, photos, fichiers et liens associés. Sur un écran suffisamment large, ce panneau reste ouvert à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que la boîte de réception. La section **Participants** répertorie les autres personnes, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, sinon leurs adresses. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez ensuite à votre lecture.
