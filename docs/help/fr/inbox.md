---
title: Boîte de réception
area: getting-started
summary: Lisez et répondez aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 0b7f719fcb17cd1c
---
## Ce que la boîte de réception affiche

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** porte son propre libellé, sauf si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, la date prévue, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare sont affichés sous le nom du client, avec leur objet comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a donné lieu à une tâche marquée comme faite ou pas nécessaire, sa ligne renvoie toujours à cette tâche avec ce libellé. Les autres sources n’affichent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours associées à une tâche ou une promesse que vous devez mener à bien.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou effectuer la prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent derrière le bouton **⋯**, à la fin de la ligne. Après votre sélection, le bouton affiche le nom de la vue. Sur un écran étroit, **En attente** peut aussi s’y trouver. La liste **Mise en attente** indique, sous l’aperçu, quand chaque conversation réapparaîtra, de la plus proche à la plus lointaine.

Les vues **Tâche** et **En attente** dépendent de ce qui reste à faire, quelle que soit la personne qui a écrit en dernier. Le sélecteur de canal permet de filtrer chaque vue. **Tout** inclut les conversations en cours, en attente et terminées.

## Rechercher

Sélectionnez la loupe dans l’en-tête de la boîte de réception, puis commencez à saisir un nom, un canal ou un objet. Vous pouvez saisir seulement le début de chaque mot. La recherche trouve aussi les mots dans les messages et affiche le résultat le plus récent par conversation. Ouvrez un résultat, puis revenez à la recherche pour la reprendre là où vous l’aviez laissée.

La recherche inclut les conversations en cours, en attente et terminées. Les filtres de canal et Travail ou Personnel restent appliqués. Si des résultats se trouvent en dehors de ces filtres, choisissez **Rechercher partout** pour les effacer.

## Marquer comme fait ou mettre en attente

Sur un téléphone, faites glisser une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Faites glisser jusqu’à ce que l’icône s’agrandisse, ou faites un geste rapide, puis relâchez. Un geste plus court remet la ligne en place. Le sélecteur d’heure s’ouvre pour la mise en attente. Fermez-le sans choisir d’heure pour faire réapparaître la ligne. Dans une conversation en attente ou terminée, faites-la glisser vers la gauche pour la faire réapparaître.

Sur un ordinateur, survolez une ligne ou placez-y le focus, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** dans une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour ses [tâches](cards.md) associées encore ouvertes. Terminer la dernière tâche associée marque aussi une conversation par e-mail comme terminée. Un chat, comme WhatsApp, Signal, Telegram ou Slack, reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé.

Mettre une tâche en attente ne met en attente que cette tâche, quel que soit l’endroit où vous le faites : dans les tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place, déterminée par ses messages. Une ligne comme « Tâche mise en attente jusqu’à lun. 09:00 · Envoyer la présentation » s’affiche dessous. Une tâche en attente n’est pas prise en compte dans **Tâche** ou **En attente** avant sa réapparition.

À la fin de la mise en attente d’une conversation, elle revient près du haut de la boîte de réception. Elle est placée en fonction de l’heure de son retour et affiche cette heure. Tant que vous ne l’avez pas ouverte, elle se distingue comme nouvelle et indique quand vous l’avez mise en attente, par exemple « En attente depuis 3 jours ».

Si quelqu’un écrit dans une conversation en attente, elle réapparaît tout de suite : en haut de la liste, à l’heure du message et comme nouvelle jusqu’à ce que vous l’ouvriez. Les tâches en attente qui y sont associées le restent jusqu’à l’heure prévue. Vos propres messages, réactions et notifications automatiques ne la font pas réapparaître.

Une conversation ouverte affiche entre ses messages les actions que vous avez effectuées, à l’heure où elles ont eu lieu : « Conversation mise en attente jusqu’à mer. 15:11 », « De retour après la mise en attente », « Mise en attente annulée », « Marquée comme faite », « Rouverte » et « Pas nécessaire ». Cela concerne aussi ses tâches, quel que soit l’endroit où vous avez fait votre choix (« Terminée dans Todoist », « Tâche mise en attente jusqu’à lun. 09:00 »). Une modification répétée par votre application de tâches ne s’affiche qu’une fois.

Une tâche terminée reste marquée comme telle, sauf si un nouveau message vous demande de vous en occuper à nouveau.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive la conversation dans Gmail et **Mettre en attente** la retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, la modification s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Si un message LinkedIn, X ou Teams est d’abord arrivé par les [Notifications Android](android.md), un aperçu avec son libellé peut s’afficher au bas de la conversation. Votre Machine ne l’affiche que si elle peut déterminer à quel chat il appartient. Le message complet le remplace une fois la connexion mise à jour.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne commence une nouvelle ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher cet espacement : The Machine les actualise en arrière-plan, en commençant par les e-mails récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre message dans le champ en bas. En appuyant sur **Envoyer**, votre réponse est ajoutée à la même conversation, même si vous avez écrit en dernier. Dans un message direct Slack, elle est envoyée dans le message lui-même, et non dans un fil de discussion. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

Les réponses sont envoyées dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche une fois l’envoi confirmé par le service. Certains services espacent les messages successifs ou vous demandent d’attendre.

Si vous avez ouvert la conversation depuis une tâche, une réponse envoyée est prise en compte dans cette tâche. Depuis la boîte de réception, une réponse peut aussi être prise en compte lorsqu’une seule tâche en attente est clairement associée au message ou au fil d’e-mails. **Ouvrir** dans la notification d’envoi vous mène à cette tâche, s’il y en a une.

Choisissez **Annuler** à côté de **En attente d’envoi** pour annuler une réponse. Elle est retirée du fil et son texte réapparaît dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous écrivez dans une conversation WhatsApp ou Signal, un message simple est envoyé sans citer de message précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeurs trop longs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez l’un d’eux pour l’afficher en entier.

Un bord estompé dans un tableau d’e-mail indique que d’autres colonnes ne sont pas visibles. Faites défiler le tableau horizontalement pour les afficher.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour sélectionner un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur un Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** s’affiche au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers sous forme de fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Dans vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches en surbrillance qu’il a été lu. Si son statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez l’article [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour les messages envoyés et deux pour ceux qui sont lus. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même indicateur si le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou placez le focus sur **Réagir au message** avec la touche Tab et appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur avec le clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail : il est impossible de la retirer après sa livraison. Si le sélecteur ne s’affiche pas, c’est que le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Infos sur la conversation et participants

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les participants à la conversation ainsi que les tâches, photos, fichiers et liens associés. Sur un écran suffisamment large, ce panneau reste ouvert à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. La section **Personnes** répertorie les autres participants, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses sinon. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez ensuite à votre lecture.
