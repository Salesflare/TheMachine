---
title: Transferts
area: fleet
summary: Partagez une tâche avec un collègue ou transmettez-la à sa Machine à l’aide de l’option Transférer… sur la tâche. Faites le point plus tard ou reprenez-la.
covers: handoffs
code: machine/fleet/requests.py, dashboard.html
order: 3
translated: efc4d69a7602820e
---
## Transférer une tâche

1. Sur la tâche, ouvrez **…**, puis **Transférer…**, et choisissez **Un collègue**.
2. Choisissez la personne, vérifiez les éléments inclus (× permet d’exclure une partie), puis ajoutez une note. Rien provenant d’un compte Perso ou d’une autre entreprise n’est transmis.
3. Envoyez la tâche. Sa Machine la lui présente comme une tâche.

Sa Machine lui envoie une notification sur son téléphone ou dans Telegram. Si aucune de ces options n’est configurée, elle lui envoie un seul e-mail indiquant qui lui a transféré la tâche, son titre et un lien. Consultez [Notifications](notifications.md).

Une conversation Intercom est également transmise. Si sa Machine lit le même espace de travail Intercom, **Lire le message** l’ouvre et sa réponse est renvoyée dans Intercom. Sinon, un lien vers la conversation est ajouté à sa tâche.

Pendant ce temps, la tâche indique ce que vous avez demandé et quand (« Demande envoyée à Pat le mar. 3 nov. : … »), uniquement si cela apporte une précision par rapport à son titre. Elle apparaît sous **Revient plus tard**, avec la mention « Avec Pat · en attente » et une date de relance. **Relancer maintenant** prépare un court rappel à envoyer à Pat. **Changer l’heure** modifie la date de relance.

Si la Machine de Pat ne peut pas lui envoyer de notification, la tâche indique « Pat ne recevra pas de notification. Prévenez la personne. » Prévenez Pat vous-même. Ce message disparaît quand Pat active les notifications.

La tâche revient en haut uniquement lorsqu’il y a une décision à prendre : Pat a répondu, refusé ou terminé la tâche, le transfert a échoué ou une échéance est arrivée. La date de relance dépend de l’échéance : quelques heures pour aujourd’hui, le jour ouvré précédent pour une échéance proche, le lendemain matin si c’est urgent, sinon dans 3 jours ouvrés.

Quand la tâche revient pour une relance, elle indique « Toujours chez Pat ». **Relancer maintenant** prépare un court rappel à envoyer à Pat dans la conversation où vous avez fait la demande (Slack, WhatsApp, Telegram ou e-mail), depuis la tâche. Rien n’est envoyé tant que vous n’avez pas choisi **Envoyer**. La tâche reste ensuite en attente de Pat. Si aucun des services que vous avez connectés ne permet d’envoyer un message à Pat, le chat s’ouvre et l’indique. **Reprendre** et **Transférer à quelqu’un d’autre** se trouvent dans **…**, puis **Transférer…**.

Le chat de la tâche indique quand elle a été transférée (« Transférée à la Machine de Pat · 14:02 ») et le résultat : acceptée, refusée (avec sa note) ou terminée. En l’absence de réponse, les options **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sont proposées. Pour relancer Pat ou reprendre la tâche, dites-le dans le chat.

Si le transfert n’a pas été envoyé, la tâche et son chat l’indiquent avec l’option **Réessayer**.

## Ce que la personne voit

Uniquement cette tâche : votre demande, votre note, son échéance et son contact, ainsi que des copies des messages transmis (trois au maximum, sans pièces jointes). Pas votre boîte mail ni vos autres tâches. La personne choisit **Accepter** ou **Refuser**.

Une fois la tâche acceptée, elle lui appartient. La vôtre est terminée, ou reste en attente de son résultat si elle comporte un **Terminé quand**. Vous ne travaillez pas tous les deux sur la même tâche. Pour demander à quelqu’un d’y jeter un œil sans qu’elle cesse de vous appartenir, utilisez [Demander une relecture](ask-to-review.md).

## La transférer à quelqu’un d’autre

Tant qu’un collègue s’en occupe, la tâche l’indique sur une ligne (« Avec Pat · en attente »). Les options **Reprendre** et **Transférer à quelqu’un d’autre** se trouvent dans **…**, puis **Transférer…**. **Reprendre** vous rend la tâche : la Machine de Pat en est informée et sa réponse ne la mettra plus à jour.

**Transférer à quelqu’un d’autre** ouvre le formulaire de transfert. Vous pouvez aussi le demander dans le chat de la tâche (« cette tâche devrait revenir à Kim »). La tâche indique alors « Toujours chez Pat jusqu’à ce que vous la transfériez à Kim », avec l’option **Vérifier le transfert à** Kim.

Une tâche ne peut être transférée qu’une fois à chaque collègue. Tant que Pat s’en occupe, si vous choisissez de nouveau Pat dans le formulaire de transfert, vous faites le point avec cette personne. **Faire le point** prépare le même rappel, avec une phrase de votre part si vous en ajoutez une.

**Reprendre à Pat** est activé par défaut. Désactivez cette option pour que la tâche reste chez vous deux. Rien n’est envoyé tant que vous n’avez pas choisi **Transférer**. La Machine de Pat en est informée et sa copie de la tâche est retirée.

## En cas de refus

La personne peut préciser pourquoi : la tâche ne lui revient pas, elle est déjà terminée ou elle n’a pas le temps cette semaine. Choisissez alors **Le faire moi-même**, **Mettre en attente** ou **Marquer comme fait**, ou l’option **Transférer à quelqu’un d’autre** dans **…**. Les mêmes options s’appliquent si la personne ne répond pas à temps. **Le faire moi-même** vous rend la tâche, qui apparaît sous Pour vous.

La tâche revient aussi vers vous si la personne l’a acceptée, puis choisit plus tard **Pas nécessaire**. Les nouvelles qui arrivent pendant la nuit vous sont communiquées au début de votre journée.

## Une personne en dehors du Network

Choisissez **Par e-mail** : votre Machine prépare un e-mail à envoyer. Pendant que vous saisissez le nom, elle vous suggère d’abord les personnes de votre Fleet, puis celles de votre entreprise. Ajoutez une page de tâche pour permettre à la personne de répondre en un clic. Consultez [Pages de tâche](task-pages.md).

Cette option est disponible uniquement pour les tâches Travail. Cochez les éléments à inclure : quelques lignes sur la tâche, son brouillon, ses liens et ses fichiers. Les contenus Perso et Vous seul ne sont pas inclus. **Préparer l’e-mail** ajoute le message à la tâche. Lisez-le, puis envoyez-le depuis votre propre boîte mail. Aucun suivi n’est effectué.

Une tâche provenant d’Intercom ou de Slack n’a pas sa propre boîte mail. L’e-mail est donc envoyé depuis votre boîte mail Travail.

La tâche suit alors la promesse jusqu’à ce que la personne réponde qu’elle est terminée ou que vous la marquiez comme faite. L’e-mail se termine par « Reprenez cette tâche dans votre propre Machine ». Si la personne s’inscrit à partir de ce lien, elle peut rejoindre votre Fleet et la tâche est transférée à sa Machine. Désactivez cette ligne dans **Paramètres**, sous Fleet.
