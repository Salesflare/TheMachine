---
title: Envoyer plus tard
area: cards
summary: Appuyez sur **Envoyer plus tard**, à côté de **Envoyer maintenant**, pour programmer l’envoi d’un e-mail ou d’un message. Vous l’approuvez maintenant et choisissez l’heure d’envoi. Si la personne vous écrit d’abord, le message attend à nouveau votre approbation.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: ff9d89389a6a2a1d
---
## Programmer l’envoi d’un message

Dans la fenêtre où vous consultez un message, appuyez sur **Envoyer plus tard**, à côté de **Envoyer maintenant**. Choisissez **Dans 2 heures**, **Demain**, **lundi** ou **Choisir une date**, puis appuyez sur **Enregistrer l’heure**. Le message sera envoyé exactement comme vous l’avez vu, à l’heure choisie dans votre fuseau horaire. Dans une fenêtre de réponse, appuyez sur la flèche à côté du bouton d’envoi.

Une réponse programmée dans la [conversation d’une tâche](cards.md) ne compte pour cette tâche qu’une fois envoyée.

Cette fonctionnalité est disponible pour les e-mails, Slack, WhatsApp, Telegram, Signal, Teams et Intercom. Elle n’est pas disponible pour LinkedIn et X, car votre Machine ne peut pas vérifier si vous avez reçu un nouveau message juste avant l’envoi, ni pour les réponses dans un document.

L’option est aussi disponible dans **Nouvel e-mail**. Si vous consultez plusieurs messages ensemble, ils seront tous envoyés à l’heure choisie.

## Pendant l’attente

La tâche apparaît sous **Revient plus tard** et à sa date dans l’[Agenda](calendar.md), avec le message et son heure d’envoi : « Envoi jeu. 26 nov. à 09:30 ». **Envoyer maintenant** envoie le message immédiatement, **Changer l’heure** permet de choisir une autre heure et **Annuler** le remet dans les brouillons. Le chat affiche la même chose.

Si vous modifiez le brouillon, terminez ou écartez la tâche, ou la faites revenir, le message ne sera pas envoyé : vous devrez l’approuver à nouveau.

## Si la personne vous écrit d’abord

Si la personne vous écrit avant l’envoi, votre Machine n’envoie pas le message. La tâche réapparaît avec son message, par exemple : « Non envoyé : Sam Lee vous a écrit en premier. », et vous recevez la notification habituelle d’une tâche mise en attente. Pour un e-mail, cela s’applique à toutes les adresses que votre Machine connaît pour cette personne, dans toutes les boîtes mail que vous avez connectées. La réponse d’une autre personne dans la conversation compte aussi.

Une réponse automatique, comme un message d’absence, ne bloque pas l’envoi. Vos propres messages ne le bloquent pas non plus.

Juste avant l’envoi, votre Machine relit la conversation. Si elle n’y arrive pas, la tâche indique « Impossible de vérifier s’il y a un nouveau message pour le moment. » et votre Machine réessaie pendant une heure. Ensuite, elle vous demande quoi faire au lieu d’envoyer le message.

Sur WhatsApp, votre Machine vérifie les messages reçus jusqu’alors par votre propre compte WhatsApp associé.

## Si The Machine est éteinte

Si votre Machine est éteinte, en veille ou déconnectée à l’heure prévue, le message sera envoyé à son retour, avec un retard maximal d’une heure. Au-delà, la tâche réapparaît avec le message « Non envoyé : le retard dépassait une heure. » et vous décidez quoi faire.

Quand vous passez à un autre ordinateur, les messages programmés vous demandent à nouveau votre approbation sur cet ordinateur. Consultez [Changer d’ordinateur](moving.md).

## Qui peut programmer un envoi

Vous seule pouvez le faire, dans le tableau de bord ou l’application. Votre Machine, son chat, une IA que vous avez connectée et les autres Machines ne peuvent pas programmer l’envoi d’un message. [Activité](activity.md) indique quand un message a été programmé, modifié, annulé, envoyé ou non envoyé.
