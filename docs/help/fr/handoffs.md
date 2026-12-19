---
title: Transferts
area: fleet
summary: Partagez une tâche avec un collègue ou transférez-la sur sa Machine avec **Transférer…**. Faites le point plus tard ou reprenez-la.
covers: handoffs
code: fleet_requests.py, dashboard.html
order: 3
translated: 39a578de6d90a75f
---
## Transférer une tâche

1. Sur la tâche, ouvrez **…**, puis **Transférer…**, et choisissez **Un coéquipier**.
2. Choisissez la personne, vérifiez les éléments à transmettre (× permet d’en exclure un) et ajoutez une note. Aucun contenu d’un compte Personnel ni d’une autre entreprise n’est transmis.
3. Envoyez la tâche. Sa Machine la lui présente comme une tâche.

Sa Machine lui envoie une notification sur son téléphone ou dans Telegram. Si aucune des deux options n’est configurée, elle lui envoie un seul e-mail indiquant qui lui a transféré la tâche, son titre et un lien. Consultez [Notifications](notifications.md).

Une conversation Intercom est également transmise. Si sa Machine peut accéder au même espace de travail Intercom, **Lire le message** ouvre la conversation et sa réponse est envoyée dans Intercom. Sinon, la tâche contient un lien vers la conversation.

En attendant, la tâche indique ce que vous avez demandé et quand ("Demande envoyée à Pat le mar. 3 nov. : …"), uniquement si cela apporte une précision par rapport à son titre. Elle apparaît dans **Revient plus tard**, sous la mention "Avec Pat · en attente", avec une date de relance. **Relancer maintenant** prépare un bref rappel à envoyer à Pat. **Changer l’heure** modifie la date de relance.

Si la Machine de Pat ne peut pas lui envoyer de notification, la tâche indique "Pat ne recevra pas de notification. Prévenez cette personne." Prévenez Pat vous-même. Ce message disparaît dès que Pat active les notifications.

La tâche revient en haut de la liste uniquement s’il y a quelque chose à décider : Pat a répondu, refusé ou terminé la tâche, le transfert a échoué ou une échéance approche. La date de relance dépend de l’échéance : quelques heures avant si elle est aujourd’hui, le jour ouvré précédent si elle approche, le lendemain matin si c’est urgent, sinon 3 jours ouvrés.

Lorsqu’elle revient pour une relance, la tâche indique "Toujours avec Pat". **Relancer maintenant** prépare un bref rappel à envoyer à Pat dans le canal utilisé pour votre demande (Slack, WhatsApp, Telegram ou e-mail), depuis la tâche. Rien n’est envoyé avant que vous choisissiez **Envoyer**. La tâche reste alors en attente de Pat. Si aucun des services connectés ne permet de lui envoyer un message, le chat s’ouvre et vous l’indique. **Reprendre** et **Transférer à quelqu’un d’autre** se trouvent sous **…**, puis **Transférer…**.

Le chat de la tâche indique quand elle a été transférée ("Transférée sur la Machine de Pat · 14:02") et ce qui s’est passé ensuite : acceptée, refusée (avec sa note) ou terminée. Si Pat n’a pas encore répondu, les options **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** s’affichent. Pour lui envoyer un rappel ou reprendre la tâche, dites-le dans le chat.

Si le transfert n’a pas été envoyé, la tâche et son chat l’indiquent, avec **Réessayer**.

## Ce que la personne voit

Uniquement cette tâche : votre demande, votre note, son échéance et le contact, ainsi que des copies des messages transmis (jusqu’à trois, sans pièces jointes). Pas votre boîte mail ni vos autres tâches. La personne choisit **Accepter** ou **Refuser**.

Une fois la tâche acceptée, elle lui appartient. La vôtre est marquée comme faite, ou reste en attente de son résultat si elle comporte un champ **Terminé quand**. Vous ne travaillez pas tous les deux sur la même tâche. Pour demander à quelqu’un de la relire tout en la gardant, utilisez [Demander une relecture](ask-to-review.md).

## La transférer à quelqu’un d’autre

Lorsqu’un collègue a la tâche, une ligne l’indique ("Avec Pat · en attente"). Les options **Reprendre** et **Transférer à quelqu’un d’autre** se trouvent sous **…**, puis **Transférer…**. **Reprendre** vous rend la tâche : la Machine de Pat en est informée et sa réponse ne la modifie plus.

**Transférer à quelqu’un d’autre** ouvre le formulaire de transfert. Vous pouvez aussi le demander dans le chat de la tâche ("cette tâche devrait aller à Kim"). La tâche indique alors "Toujours avec Pat jusqu’à ce que vous l’envoyiez à Kim", avec **Vérifier le transfert à** Kim.

Une tâche n’est transférée qu’une fois à chaque collègue. Tant que Pat l’a, choisir Pat à nouveau dans le formulaire de transfert permet de faire le point. **Faire le point** prépare le même rappel, avec une phrase de votre choix si vous en ajoutez une.

L’option **Reprendre à Pat** est activée par défaut. Désactivez-la pour que les deux personnes gardent la tâche. Rien n’est envoyé avant que vous choisissiez **Transférer**. La Machine de Pat en est informée et sa copie de la tâche est supprimée.

## Si la personne refuse

Elle peut préciser pourquoi : la tâche ne lui revient pas, elle est déjà terminée ou elle n’a pas le temps cette semaine. Vous pouvez alors choisir **Le faire moi-même**, **Mettre en attente** ou **Marquer comme fait**, ou **Transférer à quelqu’un d’autre** sous **…**. La même chose s’applique si la personne ne répond pas à temps. **Le faire moi-même** vous rend la tâche, qui réapparaît sous Pour vous.

## Une personne en dehors du Network

Choisissez **Par e-mail** : votre Machine prépare un e-mail à envoyer. À mesure que vous saisissez du texte, elle vous suggère d’abord les membres de votre Fleet, puis les personnes de votre entreprise. Ajoutez une page de tâche pour que la personne puisse répondre en un clic : consultez [Pages de tâche](task-pages.md).

Cette option est réservée aux tâches professionnelles. Cochez les éléments à inclure : quelques lignes sur la tâche, son brouillon, des liens et des fichiers. Les contenus personnels et ceux réservés à vous restent exclus. **Préparer l’e-mail** ajoute l’e-mail à la tâche. Lisez-le, puis envoyez-le depuis votre propre boîte mail. Aucun suivi n’est effectué.

Une tâche provenant d’Intercom ou de Slack n’a pas de boîte mail propre. L’e-mail est donc envoyé depuis votre boîte mail professionnelle.

La tâche suit alors l’engagement jusqu’à ce que la personne réponde qu’elle a terminé, ou que vous marquiez la tâche comme faite. L’e-mail se termine par "Prenez cette tâche en charge dans votre propre Machine". Si la personne s’inscrit depuis ce lien, elle peut rejoindre votre Fleet et la tâche est transférée sur sa Machine. Désactivez cette phrase dans **Paramètres**, sous Fleet.
