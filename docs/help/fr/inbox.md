---
title: Boîte de réception
area: getting-started
summary: Lisez et envoyez des e-mails et des messages, et voyez qui attend une réponse de qui.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ea473693a2d8c289
---
## Ce que montre la boîte de réception

Ouvrez **Boîte de réception** dans la barre latérale. Sur un téléphone, ouvrez d’abord le menu. La boîte de réception est activée par défaut et vous seul pouvez la voir. Elle regroupe les conversations de vos comptes de messagerie et de chat connectés, de la plus récente à la plus ancienne.

Chaque ligne renvoie à la tâche correspondante dans **Pour vous**, même si sa notification est prévue plus tard. Une tâche dans **En attente des autres** porte sa propre étiquette, sauf si son titre commence déjà par « En attente de ». Une promesse en cours indique qui a promis quoi et, le cas échéant, à quelle date, avec un lien vers la promesse. Les tâches **Semble fait** n’apparaissent pas sous la conversation, même une fois celle-ci terminée.

Les e-mails Salesflare sont répertoriés sous le nom du client, et leur objet s’affiche comme dans Gmail. Une conversation interne affiche le nom de l’autre personne. Si le dernier e-mail a entraîné une tâche marquée comme faite ou comme pas nécessaire, la ligne renvoie toujours à cette tâche avec son étiquette. Les autres sources n’affichent pas les tâches terminées.

- **Boîte de réception** affiche toutes les conversations en cours, de la plus récente à la plus ancienne.
- **Tâche** affiche les conversations en cours associées à une tâche ou à une promesse que vous devez honorer.
- **En attente** affiche les conversations en cours où quelqu’un vous doit une réponse ou une prochaine étape.
- **Mise en attente**, **Fait** et **Tout** se trouvent derrière le bouton **⋯** à la fin de la ligne. Une fois l’une de ces options sélectionnée, le bouton affiche son nom. Sur un écran étroit, **En attente** peut aussi se trouver dans ce menu. Dans la liste **Mise en attente**, chaque conversation indique sous son aperçu la date de son retour, de la plus proche à la plus éloignée.

Les vues **Tâche** et **En attente** dépendent de ce qui reste à faire, quel que soit le dernier expéditeur. Le filtre de canal s’applique à toutes les vues. **Tout** inclut les conversations en cours, mises en attente et terminées.

## Rechercher

Sélectionnez la loupe dans l’en-tête de la boîte de réception et commencez à saisir un nom, un canal ou un objet. Vous pouvez ne saisir que le début de chaque mot. La recherche trouve aussi les mots dans les messages et affiche le dernier message correspondant de chaque conversation. Ouvrez un résultat, puis revenez à la recherche pour la reprendre là où vous l’aviez laissée.

La recherche inclut les conversations en cours, mises en attente et terminées. Les filtres de canal et Travail ou Personnel restent appliqués. Si des résultats se trouvent hors de ces filtres, sélectionnez **Rechercher partout** pour les effacer.

## Marquer comme fait ou mettre en attente

Sur un téléphone, balayez une ligne vers la droite pour la marquer comme faite, ou vers la gauche pour la mettre en attente. Balayez au-delà du point où l’icône s’agrandit, ou faites un balayage rapide, puis relâchez. Un balayage plus court remet la ligne à sa place. La sélection de la durée d’attente s’ouvre. Si vous la fermez sans choisir de durée, la ligne réapparaît. Dans une conversation mise en attente ou terminée, balayez vers la gauche pour la rétablir.

Sur un ordinateur, survolez une ligne ou placez-y le focus, puis sélectionnez **Marquer comme fait** ou **Mettre en attente**. Dans une conversation ouverte, les deux actions se trouvent dans l’en-tête, à côté du menu **⋮** lorsqu’il est affiché. Sélectionnez **Annuler** après l’une ou l’autre action, ou **Rouvrir** dans une conversation terminée.

Marquer une conversation comme terminée ou la mettre en attente fait de même pour les [tâches](cards.md) en cours qui y sont associées. Terminer la dernière tâche associée marque aussi une conversation par e-mail comme terminée. Un chat, comme WhatsApp, Signal, Telegram ou Slack, reste dans la boîte de réception jusqu’à ce que vous le marquiez comme terminé.

Mettre une tâche en attente ne met en attente que la tâche, où que vous le fassiez : dans les tâches, Telegram, votre application de tâches ou un chat. La conversation reste à sa place selon ses messages, avec une ligne comme « Tâche en attente jusqu’à lun. 09:00 · Envoyer la présentation ». Une tâche mise en attente n’est pas comptabilisée dans **Tâche** ou **En attente** avant son retour.

À la fin de la mise en attente d’une conversation, celle-ci revient près du haut de la boîte de réception. Elle est classée selon l’heure de son retour et affiche cette heure. Tant que vous ne l’avez pas ouverte, elle ressort comme nouvelle et indique quand vous l’avez mise en attente, par exemple « Mise en attente il y a 3 jours ».

Si quelqu’un d’autre écrit dans une conversation mise en attente, celle-ci revient immédiatement en haut de la liste, classée selon l’heure du message, et reste marquée comme nouvelle jusqu’à ce que vous l’ouvriez. Ses tâches mises en attente le restent jusqu’à leur échéance. Vos propres messages, réactions et notifications automatiques ne la font pas revenir.

Une conversation ouverte indique entre ses messages les actions que vous avez effectuées et leur heure : « Conversation mise en attente jusqu’au mer. 15:11 », « De retour après la mise en attente », « Fin de la mise en attente », « Marquée comme faite », « Rouverte » et « Pas nécessaire ». Cela inclut aussi les actions sur ses tâches, où que vous les ayez effectuées (« Terminée dans Todoist », « Tâche en attente jusqu’à lun. 09:00 »). Si votre application de tâches répète une modification, elle ne s’affiche qu’une fois.

Une tâche terminée le reste, sauf si un nouveau message vous demande d’agir à nouveau.

Si votre connexion Gmail dispose déjà de l’autorisation de déplacer des messages, **Marquer comme fait** archive le fil dans Gmail et **Mettre en attente** le retire de la boîte de réception Gmail jusqu’à son retour. Sans cette autorisation, la modification ne s’applique que dans The Machine.

## Ouvrir et répondre

Sélectionnez une conversation pour l’ouvrir. Sur un grand écran, la liste reste à gauche. Sur un téléphone, utilisez la flèche de retour pour revenir à la liste. Si vous avez ouvert une conversation depuis un autre endroit, sélectionnez **Ouvrir dans la boîte de réception** dans son menu **⋮**, si cette option est disponible.

Si un message LinkedIn, X ou Teams est d’abord arrivé par [Notifications Android](android.md), un aperçu avec une étiquette peut s’afficher en bas de la conversation. Votre Machine ne l’affiche que si elle peut déterminer à quel chat il appartient. Le message complet remplace l’aperçu lorsque la connexion est à jour.

Les bulles de chat et les e-mails laissent un espace entre les paragraphes. Un simple saut de ligne commence une nouvelle ligne sans ajouter d’espace. Les anciens e-mails enregistrés peuvent mettre du temps à afficher cet espacement : The Machine les actualise en arrière-plan, en commençant par les plus récents. Dans un e-mail, sélectionnez les trois points sous une réponse pour lire l’historique cité lorsqu’il est replié.

Pour un e-mail, sélectionnez **Répondre** ou **Répondre à tous**. Dans un chat où vous pouvez répondre, saisissez votre message dans le champ en bas. Lorsque vous appuyez sur **Envoyer**, la réponse est ajoutée à la même conversation, même si vous étiez la dernière personne à écrire. Dans un message direct Slack, elle répond au message lui-même, et non dans un fil. Si les réponses ne sont pas disponibles, la conversation vous en indique la raison.

Les réponses partent dès que vous appuyez sur **Envoyer**, sans attendre la prochaine synchronisation de la boîte de réception. Fermez puis rouvrez la conversation pour voir la réponse et vérifier si elle est toujours en cours d’envoi. L’heure de la réponse s’affiche lorsque le service confirme son envoi. Certains services espacent les messages successifs ou vous demandent d’attendre.

Si vous avez ouvert la conversation depuis une tâche, une réponse envoyée est comptabilisée pour cette tâche. Depuis la boîte de réception, elle peut aussi l’être lorsqu’une seule tâche est clairement associée à la conversation. **Ouvrir**, dans la notification d’envoi, vous mène à cette tâche, s’il y en a une.

Sélectionnez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’une réponse. Celle-ci disparaît du fil et son texte revient dans le champ de message vide. Si vous avez déjà commencé un autre brouillon ou si la réponse contient des fichiers, sélectionnez **Modifier** pour rouvrir le brouillon annulé. Lorsque la réponse affiche **Envoi…**, il est trop tard pour l’annuler ici.

Dans une conversation WhatsApp ou Signal, si vous saisissez un message, celui-ci est envoyé comme un message simple, sans citation d’un message précédent, que vous ouvriez le chat depuis la boîte de réception ou depuis une tâche.

Les titres de conversation et les noms d’expéditeur trop longs sont raccourcis pour laisser de la place aux commandes. Sur un ordinateur, survolez-les pour les afficher en entier.

Un bord estompé dans un tableau d’e-mail indique que d’autres colonnes sont masquées. Faites défiler le tableau horizontalement pour les voir.

Dans les réponses par e-mail et sur WhatsApp, touchez le trombone pour choisir un fichier, collez une capture d’écran dans la réponse avec Ctrl+V (Cmd+V sur Mac), ou déposez des fichiers sur la conversation. Dans l’application mobile, touchez l’appareil photo pour prendre une photo. Vérifiez l’aperçu des pièces jointes avant l’envoi.

Relâchez les fichiers lorsque **Déposez pour joindre** apparaît au centre de la conversation. Pour supprimer une pièce jointe, utilisez le × en haut à droite. Avec un clavier, utilisez Tab pour accéder au bouton de suppression, puis appuyez sur Entrée.

Lorsque vous collez du texte avec une image, le texte est inséré dans la réponse. Une image n’est jointe que si elle se trouve dans le presse-papiers en tant que fichier. Un lien vers une image ne joint pas de fichier à lui seul.

Dans vos messages WhatsApp, une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été remis, et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche. Ouvrir le chat ici n’envoie pas d’accusé de lecture. Consultez [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) utilise des coches entourées, qui sont pleines lorsque le message a été lu. [Telegram](telegram-chats.md) utilise une coche pour l’envoi et deux pour la lecture. [LinkedIn](linkedin.md) affiche **Vu** sous le dernier message qu’il indique comme lu. L’aperçu dans la boîte de réception affiche la même coche si le dernier message en comporte une.

## Réagir à un message

Survolez un message, maintenez-le appuyé sur un téléphone, ou sélectionnez **Réagir au message** avec la touche Tab, puis appuyez sur Entrée. Choisissez un emoji ou ouvrez **Plus de réactions**. Appuyez sur Échap pour fermer le sélecteur au clavier.

Sélectionnez de nouveau l’une de vos réactions pour la retirer, si l’application le permet. Gmail envoie la réaction sous forme d’e-mail, et vous ne pouvez pas la retirer une fois l’e-mail remis. Si aucun sélecteur ne s’affiche, le message ou la connexion ne permet pas d’envoyer des réactions ici.

Si le message d’origine n’est pas affiché, une courte ligne indique qui a réagi et cite une partie du message, si elle est disponible.

## Informations sur la conversation et personnes

Ouvrez **Infos sur la conversation** depuis l’en-tête ou le menu **⋮**. Vous y trouverez les personnes dans la conversation et les tâches, photos, fichiers et liens associés. Sur un écran assez large, ce panneau reste ouvert à droite de la conversation.

Pour les e-mails Salesflare, l’en-tête de la conversation et **Infos sur la conversation** affichent le même client que dans la boîte de réception. **Personnes** répertorie les autres participants, y compris les collègues, mais pas vous ni la personne déjà affichée en haut. Vérifiez les destinataires dans le champ de réponse pour savoir qui la recevra.

Pour les autres e-mails avec plusieurs participants, l’en-tête de la conversation affiche leurs noms lorsqu’ils sont connus, et leurs adresses dans le cas contraire. **Infos sur la conversation** affiche l’adresse de chaque participant.

Sélectionnez le nom ou la photo d’une personne dans un message ou dans **Infos sur la conversation** pour consulter son [profil](people.md) ou ses coordonnées. Revenez à la conversation pour reprendre votre lecture.
