---
title: Boîte de réception
area: getting-started
summary: Lisez et répondez aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: f8c8450d70a47abd
---
## Contenu de la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** porte son propre libellé, sauf si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, pour quelle date, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même une fois celle-ci close.

Les e-mails Salesflare sont affichés sous le nom du client, avec l’objet présenté comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a créé une tâche marquée comme faite ou non nécessaire, sa ligne renvoie toujours à celle-ci avec le libellé correspondant. Les autres sources masquent les tâches closes.

- **Boîte de réception** affiche toutes les conversations ouvertes, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations ouvertes qui contiennent une tâche ou une promesse que vous devez suivre.
- **En attente** affiche les conversations ouvertes dans lesquelles quelqu’un doit vous répondre ou faire la prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent dans le bouton **⋯**, à la fin de la ligne. Après avoir choisi une option, son nom s’affiche sur le bouton. Sur un écran étroit, **En attente** peut aussi se trouver dans ce menu. La liste **Mise en attente** indique sous l’aperçu quand chaque conversation réapparaîtra, de la plus proche à la plus éloignée.

Les vues **Tâche** et **En attente** se basent sur ce qu’il reste à faire, quel que soit le dernier expéditeur. Le sélecteur de canal permet de filtrer chaque vue. **Tout** inclut les conversations ouvertes, mises en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur téléphone, balayez une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Balayez au-delà du point où l’icône s’agrandit, ou faites un balayage rapide, puis relâchez. Un balayage plus court remet la ligne à sa place. L’option de mise en attente ouvre le sélecteur d’heure. Fermez-le sans choisir d’heure pour faire réapparaître la ligne. Dans une conversation mise en attente ou terminée, balayez vers la gauche pour la réafficher.

Sur ordinateur, survolez une ligne ou sélectionnez-la, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, ces deux actions se trouvent dans l’en-tête, à côté du menu **⋮**, lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour les [tâches](cards.md) ouvertes qui lui sont associées. **Marquer comme fait** ferme la conversation dès qu’il ne reste aucune tâche associée ouverte.

Mettre une tâche en attente ne concerne que cette tâche, quel que soit l’endroit où vous le faites : dans Tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place, déterminée par ses messages, avec une ligne telle que « Tâche mise en attente jusqu’au lun. 09:00 · Envoyer la présentation » en dessous. Une tâche mise en attente ne compte pas dans **Tâche** ou **En attente** tant qu’elle n’est pas réactivée.

Quand la période de mise en attente d’une conversation prend fin, elle réapparaît près du haut de la boîte de réception. Elle est classée selon l’heure de son retour et affiche cette heure. Tant que vous ne l’avez pas ouverte, elle se distingue comme nouvelle et indique quand vous l’avez mise en attente, par exemple « Mise en attente il y a 3 jours ».

Si quelqu’un écrit dans une conversation mise en attente, elle réapparaît aussitôt en haut de la liste, classée selon l’heure de ce message et signalée comme nouvelle jusqu’à ce que vous l’ouvriez. Les tâches mises en attente qui lui sont associées le restent jusqu’à l’heure prévue. Vos propres messages, réactions et notifications automatisées ne la font pas réapparaître.

Une conversation ouverte indique entre ses messages ce que vous avez fait et à quel moment : « Conversation mise en attente jusqu’au mer. 15:11 », « De retour après la mise en attente », « Mise en attente annulée », « Marquée comme faite », « Rouverte » et « Pas nécessaire ». Cela concerne aussi ses tâches, quel que soit l’endroit où vous avez choisi l’action (« Terminée dans Todoist », « Tâche mise en attente jusqu’au lun. 09:00 »). Une modification répétée par votre application de tâches ne s’affiche qu’une fois.

Une tâche terminée reste faite, sauf si un nouveau message nécessite à nouveau votre intervention.

Si votre connexion Gmail est déjà autorisée à déplacer les messages, **Marquer comme fait** archive le fil de discussion dans Gmail et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à sa réapparition. Sans cette autorisation, la modification s’applique uniquement dans The Machine.

## Ouvrir une conversation et y répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si l’option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne commence une nouvelle ligne sans ajouter d’espace. L’affichage de cet espacement peut prendre du temps pour les anciens e-mails enregistrés : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour afficher l’historique cité lorsqu’il est réduit.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat, vous pouvez répondre en écrivant dans la zone en bas. Votre réponse est envoyée dans la même conversation lorsque vous appuyez sur **Envoyer**, même si vous avez envoyé le dernier message. Dans un message direct Slack, elle est envoyée en réponse au message lui-même, et non dans un fil de discussion. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

L’envoi de la réponse commence dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche dès que le service la confirme. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter une réponse. Elle est retirée du fil et son texte revient dans la zone de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois **Envoi…** affiché, il est trop tard pour annuler ici.

Quand vous écrivez dans une conversation WhatsApp ou Signal, le message est envoyé sans citer de message précédent, que vous ayez ouvert le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeur trop longs sont raccourcis pour laisser de la place aux commandes. Sur ordinateur, survolez-les pour les afficher en entier.

Le bord estompé d’un tableau dans un e-mail indique que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans votre réponse avec Ctrl+V (Cmd+V sur Mac) ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, utilisez Tab pour aller au bouton de suppression, puis appuyez sur Entrée.

Quand vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers sous forme de fichier. Un lien vers une image ne joint pas de fichier.

Pour vos messages WhatsApp, une coche grise signifie que le message est envoyé, deux coches grises qu’il est distribué et deux coches mises en évidence qu’il a été lu. Si son état est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour signaler l’envoi et deux pour signaler la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur lorsque le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur téléphone, ou placez-vous sur **Réagir au message** avec la touche Tab et appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail et ne permet pas de la retirer une fois livrée. Si le sélecteur ne s’affiche pas, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Informations sur la conversation et contacts

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les personnes présentes dans la conversation et les tâches, photos, fichiers et liens associés. Sur un écran suffisamment large, ce panneau reste ouvert à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que la boîte de réception. La section **Personnes** répertorie les autres participants, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans la zone de réponse pour savoir qui recevra votre réponse.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses sinon. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture.
