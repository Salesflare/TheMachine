---
title: Chat
area: cards
summary: Un chat continu avec The Machine pour tout demander ou lui confier du travail, sur toutes vos tâches.
covers: main-chat
code: dashboard/main-chat.js, dashboard/main-chat-rows.js, machine/app/ask_connect.py, machine/app/answer_shown.py, machine/app/main_chat.py, machine/app/answer_parts.py, machine/app/chat_reactions.py, machine/app/main_chat_voice.py, machine/app/owner_turn.py, machine/store/main_chat.py
order: 4
translated: e45df4197fc0f9f5
---
## Ouvrir le chat

Choisissez **Chat** dans le menu. Le chat s’ouvre là où vous en étiez, sur votre téléphone comme sur votre ordinateur. Pour parler d’une seule tâche, utilisez [le chat de la tâche](card-chat.md).

## Que demander

Écrivez votre message ou appuyez sur le micro pour le dicter. Vous pouvez ajouter des photos et des fichiers : consultez [Ajouter des fichiers](card-chat.md#add-files). Si vous envoyez une photo pendant une conversation vocale, la réponse s’affiche par écrit et la conversation continue.

- « Qu’est-ce que je devrais faire ensuite ? » ou « Qui attend encore une réponse de ma part ? » : la réponse s’appuie sur vos tâches, vos messages et votre agenda.
- « Quand a lieu la vérification de la chaudière ? » permet aussi de trouver des tâches, des affaires dans votre CRM, des commentaires sur des documents et des événements dans votre agenda. « Qu’est-ce que Kim m’a écrit dans Teams ? » lance une recherche dans Teams. C’est pareil avec iMessage.
- « Mets-la en attente jusqu’à vendredi » ou « marque la deuxième comme faite » : c’est fait immédiatement, avec **Annuler** juste en dessous.
- « Écris à Sam que vendredi me convient » : cela crée une tâche et The Machine s’en charge. Le résultat apparaît dans le chat.

Pendant qu’elle prépare une réponse, vous voyez ce qu’elle fait, par exemple « Vérification de vos tâches » ou « Lecture de 14 messages », ainsi que depuis combien de temps elle s’y emploie.

Envoyez uniquement un emoji, comme ❤️, 😂 ou 🎉, et The Machine vous renvoie un autocollant. Si elle attend une réponse ou qu’un brouillon est prêt, votre emoji compte comme une réponse, comme si vous l’aviez écrite. Vous pouvez aussi demander : « Envoie-moi un autocollant », « Un autre » ou « Un sur le thème de la fête ».

The Machine se souvient de ce que vous avez dit avant, vous pouvez donc poursuivre la conversation. Si deux tâches correspondent, elle vous demande laquelle vous voulez dire.

## Modifier une réponse

Cette fonctionnalité est en test auprès de certaines personnes. Demandez « Quand puis-je voir Sam la semaine prochaine ? », « Qu’est-ce que je devrais faire en premier aujourd’hui ? » ou « Compare ces trois devis », et la réponse s’affiche sous forme d’une courte liste de lignes.

- Dites ou écrivez ce que vous voulez changer : « retire la deuxième », « seulement le matin », « mets la dernière en premier », « remets-la ». Vous pouvez aussi appuyer sur **Modifier** au-dessus des lignes et utiliser la flèche et **×**.
- Chaque ligne garde son numéro, même si d’autres disparaissent.
- Appuyez sur **Choisir**, ou dites « choisis la première ». The Machine crée une tâche correspondante. Rien n’est réservé, envoyé ni commandé tant que vous ne le confirmez pas dans cette tâche. Pour une réunion, elle vous indique si l’autre personne recevra une invitation par e-mail, ou vous demande si elle doit lui écrire.
- **Annuler** annule la dernière modification, ainsi qu’un choix tant qu’aucune action n’a été effectuée pour la tâche correspondante.

Demandez « Comment ont évolué nos frais d’hébergement cette année ? » pour afficher un graphique, puis modifiez la période au-dessus ou dites « les six derniers mois ». Touchez une barre pour voir le montant exact. Vous pouvez poursuivre avec « Mets-les dans un graphique », « fais-en un tableau » ou « en euros ». Demandez « Où Sam a-t-il dit ça ? » pour afficher le message avec les mots concernés en surbrillance, ou « Qu’est-ce qui a changé dans le bail ? » pour voir ce qui a été supprimé et ce qui a été ajouté.

Les créneaux disponibles sont calculés à partir de votre agenda, dans votre fuseau horaire. The Machine ne sait pas quand l’autre personne est disponible. Dans Telegram et Slack, les lignes s’affichent sous forme de texte et vous pouvez les modifier avec des mots.

## Connecter les sources nécessaires à une réponse

Cette fonctionnalité est en test auprès de certaines personnes. Demandez « Quand est-ce que je vois Pieter la prochaine fois ? » sans avoir connecté d’agenda. La réponse tient en une phrase et comporte un bouton, par exemple **Connecter Google Calendar**. Une fois la connexion établie, votre question reçoit directement une réponse. Pas besoin de la poser à nouveau.

- Le principe est le même si vous êtes déconnecté d’une source (**Se reconnecter**) ou si elle est désactivée (**Activer**).
- Pour une app que The Machine ne connaît pas encore, une Machine hébergée peut vous proposer de créer la connexion.
- La première lecture peut prendre quelques minutes. The Machine vous le signale et répond avec les informations dont elle dispose.
- Appuyez sur **Pas maintenant** pour ne plus voir cette proposition pendant un mois. Un petit lien reste affiché sous la réponse.
- Une tâche ou une routine qui nécessite une source affiche le même bouton, puis reprend automatiquement.
- Dans Telegram et Slack, un lien vers l’app s’affiche. La réponse apparaît là où vous avez posé votre question.

La connexion permet uniquement à The Machine de lire cette source ou de l’utiliser. Tout ce qui est envoyé reste en attente de votre accord.

## Réagir avec un emoji

Cette fonctionnalité est en test auprès de certaines personnes. Cliquez sur un message de The Machine, ou touchez-le sur votre téléphone, puis choisissez un emoji. Pour retirer votre réaction, touchez l’emoji sous le message, puis appuyez sur **Supprimer la réaction**. Si ce message vous posait une question, votre réaction compte une fois comme réponse. La modifier ensuite n’annule rien. Elle n’envoie jamais de message.

The Machine réagit aussi à vos messages, parfois au lieu de répondre par écrit, par exemple avec un cœur quand vous la remerciez. Pas pendant une conversation vocale.

## Parler avec The Machine

Appuyez sur l’onde dans la zone de message et autorisez l’accès au micro si vous y êtes invité. Quand le micro et **×** apparaissent à côté de la zone de message, parlez comme au téléphone. Vous pouvez l’interrompre en parlant. Vos paroles et celles de The Machine apparaissent dans le chat. Consultez [Parler en direct](talk-live.md) pour en savoir plus.

- Elle reprend là où vous en étiez dans vos messages écrits, et vous pouvez continuer à écrire : elle répond à voix haute.
- La tâche en cours apparaît dans le chat avec son brouillon. Pour l’envoyer à l’oral, écoutez-le puis dites oui à voix haute.
- Sur votre montre ou avec [Parler depuis n’importe quelle app](mobile-app.md#talk-from-any-app-android) sur Android, vous retrouvez le même chat.
- Les échanges précédents avec **Parler** s’affichent en haut.
- Vous pouvez consulter d’autres pages pendant ce temps : une petite barre reste en bas de l’écran et **Chat** vous ramène ici. **×** arrête la conversation vocale, mais pas le chat.

Sur votre propre ordinateur, la conversation vocale peut utiliser votre forfait ChatGPT : consultez [Parler avec votre forfait ChatGPT](talk-live.md#talk-on-your-chatgpt-plan).

Pas d’onde ? Votre Machine n’a pas encore de voix. La saisie et le micro fonctionnent de la même façon, même une fois les minutes mensuelles de **Parler** épuisées.

## Aussi dans Telegram et Slack

Si vous utilisez The Machine dans [Telegram](telegram.md) ou lui écrivez directement dans [Slack](slack.md#the-machine-in-slack), vous retrouvez le même chat. Posez une question à un endroit et poursuivez la conversation dans l’autre. L’app affiche tout, avec un petit indicateur sur les messages écrits ailleurs. Telegram et Slack n’affichent que ce que vous y avez dit, et les réponses apparaissent là où vous avez posé votre question. Les messages envoyés dans un canal Slack n’apparaissent pas dans ce chat.

Les administrateurs Slack de votre entreprise peuvent éventuellement exporter les messages directs.

## Brouillons

Une tâche mentionnée apparaît sous forme de carte, avec son brouillon et son propre bouton. Lisez le brouillon, puis appuyez sur le bouton ou répondez « envoie-le ». Un oui ne vaut que pour un brouillon qui était affiché à l’écran avant votre réponse. Si le brouillon a changé depuis, The Machine vous montre d’abord la nouvelle version.

Le chat de la tâche affiche une courte note, par exemple « Raccourci, comme demandé dans Chat ». Vos échanges vocaux restent ici : appuyez sur **En a parlé dans le chat** dans la tâche pour les consulter.

## Ce qui est conservé

Votre chat est conservé jusqu’à ce que vous le supprimiez. Il est stocké de façon chiffrée sur votre Machine et fait partie d’une [exportation](knowledge-export.md).

- Pour copier un message, touchez-le ou cliquez dessus, puis appuyez sur **Copier**.
- Pour supprimer un message, touchez-le ou cliquez dessus, puis appuyez sur **Supprimer**. Vous pouvez aussi supprimer ce que vous avez dit à voix haute.
- Pour tout supprimer, appuyez sur **Supprimer ce chat** en haut du chat. Les modifications apportées à vos tâches sont conservées, tout comme les messages dans Telegram et Slack.
