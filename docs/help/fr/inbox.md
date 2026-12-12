---
title: Boîte de réception
area: getting-started
summary: Consultez et répondez aux e-mails et aux chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, threads, delivery status, read receipts
translated: f8d8e37a01fd0b98
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne mène à la tâche correspondante dans **Pour vous**, même si sa notification est prévue pour plus tard. Une tâche dans **En attente des autres** a son propre libellé, tout comme une promesse en cours. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare apparaissent sous le nom du client, et leur objet s’affiche comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a créé une tâche marquée comme faite ou **Pas nécessaire**, la ligne mène toujours à cette tâche et affiche son libellé. Les autres sources n’affichent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours qui contiennent une tâche ou une promesse à laquelle vous devez donner suite.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou passer à l’étape suivante.
- Ouvrez **…** pour afficher **Mise en attente**, **Fait** et **Tout**. La liste **Mise en attente** indique sous chaque aperçu quand la conversation réapparaîtra, de la plus proche à la plus lointaine.

Les vues **Tâche** et **En attente** dépendent de ce qui reste à faire, quel que soit le dernier expéditeur. Le sélecteur de canal permet de filtrer chaque vue. **Tout** inclut les conversations en cours, mises en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur ordinateur, survolez une ligne ou placez le curseur dessus. Sur téléphone, balayez vers la gauche ou maintenez le doigt appuyé. Choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, ces deux actions se trouvent dans l’en-tête, à côté du menu **⋮**, lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** pour une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour ses [tâches](cards.md) associées encore ouvertes. L’action **Mettre en attente** d’une tâche met aussi sa conversation en attente. **Marquer comme fait** clôt la conversation lorsqu’il ne reste aucune tâche associée ouverte. Rouvrir ou sortir la tâche de la mise en attente fait réapparaître la conversation.

À la fin de la mise en attente, la conversation et sa tâche mise en attente réapparaissent près du haut de leurs listes. Un nouveau message entrant fait réapparaître la conversation et toutes les tâches associées mises en attente, sans attendre une vérification. Une tâche terminée reste terminée, sauf si le nouveau message vous demande d’agir à nouveau.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive le fil dans Gmail, et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, le changement s’applique uniquement dans The Machine.

## Ouvrir une conversation et y répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un seul saut de ligne passe à la ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher cet espacement : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, saisissez votre réponse dans le champ en bas. Elle sera envoyée dans la même conversation lorsque vous appuierez sur **Envoyer**. Si vous ne pouvez pas répondre, la conversation vous en indique la raison.

L’envoi d’une réponse commence dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche lorsque le service en confirme l’envoi. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’une réponse. Celle-ci est retirée du fil et son texte revient dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Dès que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Dans une conversation WhatsApp ou Signal, la saisie envoie un message simple, sans citer de message précédent, que vous ouvriez le chat depuis la boîte de réception ou une tâche.

Les titres de conversation et les noms d’expéditeur trop longs sont raccourcis pour laisser de la place aux commandes. Sur ordinateur, survolez l’un ou l’autre pour les afficher en entier.

Un bord estompé sur un tableau d’e-mail indique que d’autres colonnes ne sont pas visibles. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, appuyez sur le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac) ou déposez des fichiers sur la conversation. Dans l’application mobile, appuyez sur l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Déposez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour retirer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, appuyez sur Tab jusqu’au bouton de suppression, puis sur Entrée.

Lorsque vous collez du texte avec une image, le texte est ajouté à la réponse. Une image est jointe uniquement si elle se trouve dans le presse-papiers sous forme de fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Pour vos messages WhatsApp, une coche grise signifie que le message est envoyé, deux coches grises qu’il est distribué et deux coches mises en évidence qu’il est lu. Si son état est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées d’un cercle, qui se remplissent lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour indiquer l’envoi et deux pour indiquer la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche le même symbole lorsque le dernier message en comporte un.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone ou placez le curseur sur **Réagir au message** avec la touche Tab, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur avec le clavier.

Sélectionnez de nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail, qui ne peut pas être retiré une fois distribué. Si aucun sélecteur n’apparaît, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine n’est pas affiché, une courte ligne indique qui a réagi et cite une partie du message, si disponible.

## Informations sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Cette section indique qui participe à la conversation et répertorie les tâches, photos, fichiers et liens associés. Sur un écran assez large, elle reste ouverte à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. La section **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui la recevra.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms s’ils sont connus, et leurs adresses sinon. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez en arrière pour reprendre votre lecture.
