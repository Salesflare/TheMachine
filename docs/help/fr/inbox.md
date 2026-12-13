---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des e-mails et des chats, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 1974470f66f820ed
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle rassemble les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne mène à la tâche correspondante dans **Pour vous**, même si sa notification est prévue pour plus tard. Une tâche dans **En attente des autres** porte son propre libellé, sauf si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, si elle en a une, sa date, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même après leur clôture.

Les e-mails Salesflare apparaissent sous le nom du client, et leur objet s’affiche comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a entraîné une tâche marquée comme faite ou comme non nécessaire, sa ligne mène toujours à cette tâche avec le libellé correspondant. Les autres sources n’affichent pas les tâches clôturées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours associées à une tâche ou à une promesse que vous devez suivre.
- **En attente** affiche les conversations en cours où quelqu’un doit vous répondre ou passer à l’étape suivante.
- **Mise en attente**, **Fait** et **Tout** suivent sur la même ligne. Sur un écran étroit, faites glisser la ligne sur le côté pour y accéder. La liste **Mise en attente** indique sous l’aperçu quand chaque conversation réapparaîtra, de la plus proche à la plus éloignée.

**Tâche** et **En attente** dépendent de ce qui reste à faire, quelle que soit la personne qui a écrit en dernier. Le sélecteur de canal permet de filtrer chaque vue. **Tout** inclut les conversations en cours, mises en attente et terminées.

## Marquer comme fait ou mettre en attente

Sur un téléphone, faites glisser une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Faites glisser jusqu’à ce que l’icône s’agrandisse, ou faites un geste rapide, puis relâchez. Un geste plus court remet la ligne à sa place. La mise en attente ouvre le sélecteur d’heure. Fermez-le sans choisir d’heure et la ligne réapparaîtra. Dans une conversation mise en attente ou terminée, un geste vers la gauche la fait réapparaître.

Sur un ordinateur, survolez une ligne ou placez-y le focus, puis choisissez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Utilisez **Annuler** après l’une ou l’autre action, ou **Rouvrir** dans une conversation terminée.

Marquer une conversation comme faite ou la mettre en attente fait de même pour ses [tâches](cards.md) associées encore ouvertes. **Marquer comme fait** clôt la conversation lorsqu’aucune tâche associée n’est encore ouverte.

La **Mise en attente** d’une tâche met aussi sa conversation en attente. Lorsque toutes les tâches ouvertes d’une conversation sont dans **Plus tard**, quelle que soit la durée de leur mise en attente, la conversation figure dans **Mise en attente**, et non dans **Tâche** ou **En attente**. Rouvrir la tâche ou mettre fin à sa mise en attente fait réapparaître la conversation.

À la fin de la mise en attente, la conversation et la tâche mise en attente reviennent près du haut de leurs listes. Dans la boîte de réception, la conversation est classée selon l’heure de son retour, qui est affichée. Tant que vous ne l’avez pas ouverte, elle se distingue des autres comme une nouveauté, avec une ligne indiquant quand vous l’avez mise en attente, par exemple « Mise en attente il y a 3 jours ».

Une conversation ouverte indique entre ses messages les actions que vous avez effectuées et leur heure : « Mise en attente jusqu’à mer. 15:11 », « De retour après la mise en attente », « Mise en attente terminée », « Marquée comme faite », « Rouverte » et « Pas nécessaire ». Cela inclut aussi ses tâches, quel que soit l’endroit où vous avez choisi l’action : le tableau de bord, Telegram, une IA connectée ou votre application de tâches (« Terminée dans Todoist »). Une modification répétée par votre application de tâches ne s’affiche qu’une fois.

Un nouveau message entrant fait réapparaître la conversation et toutes les tâches associées mises en attente, sans attendre une vérification. Une tâche terminée reste terminée, sauf si le nouveau message vous demande d’agir à nouveau.

Si votre connexion Gmail a déjà l’autorisation de déplacer des messages, **Marquer comme fait** archive le fil de discussion dans Gmail, et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, la modification s’applique uniquement dans The Machine.

## Ouvrir une conversation et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, choisissez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne commence une nouvelle ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à s’afficher ainsi : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, choisissez **Répondre** ou **Répondre à tous**. Dans un chat auquel vous pouvez répondre, écrivez dans la zone en bas. Votre réponse est envoyée dans la même conversation lorsque vous appuyez sur **Envoyer**, même si vous avez écrit en dernier. Dans un message direct Slack, elle est envoyée dans le message lui-même et non dans un fil de discussion. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

L’envoi de la réponse commence dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. L’heure de la réponse s’affiche une fois que le service l’a confirmée. Certains services espacent les messages successifs ou vous demandent d’attendre.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre une réponse. Elle disparaît du fil de discussion et son texte revient dans la zone de rédaction vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, choisissez **Modifier** pour rouvrir le brouillon annulé. Une fois que la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous écrivez dans une conversation WhatsApp ou Signal, votre message est envoyé sans citer le précédent, que vous ouvriez le chat depuis la boîte de réception ou depuis une tâche.

Les longs titres de conversation et noms d’expéditeur sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez-les pour les afficher en entier.

Un bord estompé dans un tableau d’e-mail indique que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac) ou déposez des fichiers dans la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, utilisez Tab pour accéder au bouton de suppression, puis appuyez sur Entrée.

Lorsque vous collez du texte avec une image, le texte est inséré dans la réponse. L’image est jointe uniquement si elle figure dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Dans vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches mises en évidence qu’il a été lu. Si son état est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez l’article sur [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées d’un cercle, remplies lorsque le message est lu. [Telegram](telegram-chats.md) utilise une coche pour les messages envoyés et deux pour ceux qui ont été lus. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu de la boîte de réception affiche la même coche lorsque le dernier message en comporte une.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou accédez à **Réagir au message** avec la touche Tab et appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez à nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail et ne permet pas de la retirer une fois qu’elle a été distribuée. Si le sélecteur ne s’affiche pas, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine ne s’affiche pas, une courte ligne indique qui a réagi et cite une partie du message, si possible.

## Informations sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les participants, ainsi que les tâches, photos, fichiers et liens associés. Sur un écran suffisamment large, ce panneau reste ouvert à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Personnes** répertorie les autres participants, y compris vos collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans la zone de réponse pour savoir qui recevra votre message.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leur nom s’il est connu, ou leur adresse dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez à la conversation pour reprendre votre lecture.
