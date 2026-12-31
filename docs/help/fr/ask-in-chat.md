---
title: Demander à The Machine dans Slack et Telegram
area: connections
summary: Posez-lui des questions sur vos messages, vos réunions et les personnes que vous connaissez, ou confiez-lui des tâches dans un chat Slack ou Telegram.
code: machine/bot/run.py, machine/owner_tools.py, machine/app/telegram_chat.py
translated: 0478c5f8f9055e20
---
## Ce que vous pouvez lui demander

Écrivez comme vous le feriez à une assistante qui connaît vos messages, vos réunions, vos notes et vos contacts :

- « Qu’est-ce que j’ai sur ma liste ? » vous indique combien de tâches figurent dans **Pour vous**, et les cinq plus importantes.
- « Qu’est-ce que ma sœur m’a demandé en dernier ? » ou « Qui est Kim ? » : la réponse s’appuie sur vos propres messages.
- « Crée une tâche pour ça », « mets-la en attente jusqu’à vendredi » ou « marque la deuxième comme faite » : c’est fait immédiatement.
- « Écris à Sam pour lui dire que vendredi me va » devient une tâche, et The Machine s’en charge. Le brouillon s’affiche dans le chat.

Elle se souvient des derniers messages, vous pouvez donc poursuivre simplement : « et c’est pour quand ? » Demandez-lui « comment tu le sais ? » et elle vous explique sur quoi repose sa réponse, par exemple un e-mail de décembre ou quelque chose que vous lui avez dit un jour à ChatGPT.

## Où écrire

Dans Slack, écrivez directement à The Machine ou mentionnez-la dans un canal. Tant que vous êtes seulement deux à écrire dans un fil, vous n’avez pas besoin de la mentionner à nouveau. Elle est accessible à certaines équipes pendant la période d’essai : [Slack](slack.md#the-machine-in-slack) explique comment l’ajouter.

Dans Telegram, écrivez au [bot de The Machine ou au vôtre](telegram.md#ask-it-anything). Elle s’appuie uniquement sur votre Machine pour répondre, et ne répond qu’à vous.

## Qui peut lire la réponse

Dans un canal Slack, la réponse apparaît là où vous avez posé votre question. Elle s’appuie sur tout ce à quoi vous avez accès, et tous les membres du canal peuvent la lire. Ajoutez « réponds-moi en privé » pour recevoir la réponse par message privé.

Chaque personne reçoit des réponses uniquement de sa propre Machine. Les administrateurs Slack de votre entreprise peuvent éventuellement exporter les messages privés.

## Ce qu’elle fait sans demander

Elle répond et modifie vos tâches quand vous le lui demandez. Rien n’est envoyé à qui que ce soit sans votre accord : elle vous montre d’abord le brouillon complet, et vous validez l’envoi.

## L’arrêter

Dans Slack, appuyez sur **Arrêter** sous **Je m’en occupe**, ou ouvrez la tâche dans l’application et arrêtez-la là. Dans Telegram, envoyez /new pour recommencer.

Pour retirer le bot d’un espace de travail Slack, le propriétaire ou un administrateur de la Fleet le supprime dans les paramètres de la Fleet, sur la page de votre compte. Pour Telegram, consultez [Le supprimer](telegram.md#remove-it).

## Bon à savoir

- Si une réponse prend du temps, The Machine vous indique qu’elle cherche encore. Si votre Machine redémarre, la réponse arrive ensuite.
- Ajoutez une image, un PDF, un scan ou un fichier Office ou texte à votre message : elle le lit aussi. Dans un long tableau, elle parcourt chaque ligne et fait les calculs pour vous. Dans Slack, cela fonctionne uniquement si votre espace de travail autorise le bot à lire les fichiers. Sinon, si votre propre Slack est connecté, elle vous propose une tâche avec un lien vers votre message.
- Pour un résultat long, elle affiche le début et un lien vers la tâche contenant la suite.
