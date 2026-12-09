---
title: Envoyer plus tard
area: cards
summary: À côté de **Envoyer maintenant**, appuyez sur **Envoyer plus tard** pour programmer un e-mail ou un message. Vous le validez maintenant et choisissez quand l’envoyer. Si la personne vous écrit d’abord, il revient dans vos tâches.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: d4634c11f9165ca8
---
## Programmer un message

Dans la fenêtre où vous consultez un message, appuyez sur **Envoyer plus tard**, à côté de **Envoyer maintenant**. Choisissez **Dans 2 heures**, **Demain**, **lundi** ou **Choisir une date**, puis appuyez sur **Enregistrer l’heure**. Le message sera envoyé à l’heure choisie, exactement comme vous l’avez vu, selon votre fuseau horaire. Dans une fenêtre de réponse, appuyez sur la flèche à côté du bouton d’envoi.

Cette option fonctionne pour les e-mails, Slack, WhatsApp, Telegram, Signal, Teams et Intercom. Elle n’est pas disponible pour LinkedIn et X, car votre Machine ne peut pas vérifier si vous avez reçu un nouveau message juste avant l’envoi, ni pour les réponses dans un document.

L’option est aussi disponible dans **Nouvel e-mail**. Si vous vérifiez plusieurs messages à la fois, ils seront tous envoyés à l’heure choisie.

## Pendant l’attente

La tâche apparaît sous **Revient plus tard** et à la date prévue dans l’[Agenda](calendar.md), avec le message et son heure d’envoi : « Envoi jeu. 26 nov., 09:30 ». **Envoyer maintenant** l’envoie tout de suite, **Changer l’heure** permet d’en choisir une autre, et **Annuler** le remet en brouillon. La même chose apparaît dans son chat.

Si vous modifiez le brouillon, terminez ou écartez la tâche, ou la faites réapparaître, le message ne sera pas envoyé : vous devez le valider à nouveau.

## Si la personne vous écrit d’abord

Si la personne vous écrit avant l’envoi, votre Machine n’envoie pas le message. La tâche réapparaît avec son message, par exemple : « Non envoyé : Sam Lee a écrit en premier. » Vous recevez la même notification que pour une tâche mise en attente. Pour les e-mails, cela vaut pour toutes les adresses que votre Machine connaît pour cette personne, dans toutes les boîtes mail connectées. La réponse d’une autre personne dans la conversation compte aussi.

Une réponse automatique, comme un message d’absence, ne bloque pas l’envoi. Un message que vous avez vous-même envoyé ne le bloque pas non plus.

Juste avant l’envoi, votre Machine vérifie à nouveau la conversation. Si elle ne peut pas le faire, la tâche indique « Impossible de vérifier si un nouveau message est arrivé. » et votre Machine réessaie pendant une heure. Ensuite, elle vous demande quoi faire au lieu d’envoyer le message.

Sur WhatsApp, votre Machine vérifie les messages reçus jusque-là par votre propre compte WhatsApp associé.

## Si The Machine est désactivée

Si votre Machine est désactivée, en veille ou déconnectée à l’heure prévue, le message sera envoyé quand elle sera de nouveau disponible, avec au plus une heure de retard. Au-delà, la tâche réapparaît avec le message « Non envoyé : le retard a dépassé une heure. » et vous choisissez quoi faire.

Quand vous changez d’ordinateur, les messages programmés vous demandent à nouveau votre accord sur le nouvel ordinateur. Consultez [Changer d’ordinateur](moving.md).

## Qui peut programmer un message

Vous seule pouvez le faire, depuis le tableau de bord ou l’application. Votre Machine, son chat, une IA que vous avez connectée et les autres Machines ne peuvent pas programmer de message. L’[Activité](activity.md) indique quand un message a été programmé, modifié, annulé, envoyé ou non envoyé.
