---
title: Chat d’une tâche
area: cards
summary: Posez une question sur une tâche ou modifiez son brouillon dans un chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: 2f93b2d5ac14559e
---
## Ouvrir

Appuyez sur **Chat** dans la tâche, ou sélectionnez-la dans la liste de la barre latérale. Appuyez ou cliquez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail n’affiche que les nouvelles informations qu’il contient. Les messages précédents qu’il cite sont regroupés sous **Messages précédents**. **Lire le fil** ouvre les e-mails dans leur intégralité.

## Ce qu’elle a fait

Pendant qu’elle travaille, des points de saisie s’affichent dans le chat et **Arrêter** apparaît à côté du bouton **Envoyer**, ou à sa place jusqu’à ce que vous commenciez à écrire. Si la réponse tarde, le temps écoulé s’affiche à côté des points, ainsi que la raison de l’attente lorsque l’IA est occupée. Lorsqu’elle utilise le navigateur, une petite image de la page s’affiche aussi.

Les actions de chaque exécution s’affichent sur une seule ligne discrète avec un compteur, par exemple « 12 éléments vérifiés ». Ouvrez-la pour voir chaque type d’étape une seule fois, avec le nombre d’occurrences : « Navigateur utilisé sur example.com · 7 ». Le nom du site s’affiche, jamais son adresse, ni une commande ou un fichier.

Avec Claude Code, les étapes ne s’affichent pas dans le chat pendant qu’elle travaille. La dernière étape apparaît plutôt à côté des points de saisie, par exemple « Lecture des e-mails ».

Lorsqu’elle s’arrête pour vous poser une question, celle-ci s’affiche aussi sur une ligne discrète, par exemple « Question : l’envoyer aujourd’hui ou lundi ? ». Votre message en dessous ne contient que votre réponse.

Les mises en attente successives provenant de Todoist, TickTick, Microsoft To Do ou Google Tasks s’affichent sur une seule ligne dans le chat. Ouvrez-la pour voir l’heure et la source de chacune.

## Que demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions tirées de cette tâche, comme « Proposer mardi à 10 h à la place ». Appuyez sur une suggestion pour l’ajouter à la zone de message, où vous pouvez l’envoyer ou la modifier. Si aucune suggestion ne convient, il n’y en a pas.

- À propos du fil, des personnes ou du contexte : « Qu’ont-ils demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse sans modifier le brouillon. La réponse s’affiche dans la langue dans laquelle vous écrivez, même si votre tableau de bord est dans une autre langue. Après quelques mots seulement, elle peut s’afficher dans la langue du tableau de bord.

Mettre la tâche en attente, la renommer ou en faire une routine ne modifie pas non plus le brouillon. Il reste là jusqu’à ce que vous l’envoyiez, indiquiez que vous n’en voulez pas ou que la tâche soit terminée. Si deux brouillons sont prêts, modifier l’un conserve l’autre, sauf si vous demandez de l’ignorer.

L’envoi se fait à l’aide des boutons de la tâche : le chat n’envoie jamais de brouillon dans la même réponse que celle qui l’a rédigé. Une modification que vous demandez et qui ne touche personne d’autre, comme un nettoyage dans un document, est effectuée tout de suite, sans confirmation supplémentaire. Tout ce qui dépasse votre demande attend votre accord. Une tâche qui comporte plusieurs étapes reste ouverte jusqu’à ce que toutes soient terminées.

Si votre Machine a déjà répondu au même e-mail depuis le même compte et aux mêmes personnes, y compris en Cc et Cci, **Déjà répondu** indique quand. Ouvrez le lien pour vérifier la tâche précédente. Vous pouvez quand même envoyer une réponse de suivi. Un objet identique ne déclenche jamais cette mention à lui seul.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’un message approuvé. Le message reste en brouillon dans la tâche. Choisissez **Modifier** pour le rouvrir. Lorsque **Envoi…** s’affiche, il est trop tard pour annuler ici.

Lorsque vous répondez à un fil Outlook et le mettez en attente, la tâche affiche **Envoi…** et **Vérification de l’envoi…** pendant qu’Outlook confirme la réponse. Vous ne pouvez pas modifier la réponse pendant la vérification. Si Outlook ne peut pas la confirmer, le fil n’est pas mis en attente. Vérifiez dans Outlook avant de renvoyer votre réponse.

Sur ordinateur, appuyez sur Entrée ou Ctrl+Entrée (Cmd+Entrée sur Mac) pour envoyer, et sur Maj+Entrée pour passer à la ligne. Sur téléphone, utilisez le bouton d’envoi.

## En cas de problème

Signalez-le dans le chat, par exemple : « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un rôle, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle qu’elle a apprise. Le chat indique ce qui a changé, par exemple « Corrigé : Sam est responsable des ventes, d’après sa signature e-mail », avec **Annuler**. Annuler rétablit l’ancienne valeur, sauf si elle a changé depuis.

Les autres brouillons fondés sur l’information erronée sont rédigés à nouveau, un par un. Leur chat affiche **Nouveau brouillon après correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, restent inchangés. La réponse indique combien il y en a de chaque type.

Sur une page GBrain, seule la section de The Machine est modifiée. Ce que vous avez écrit reste tel quel. Si elle ne peut pas déterminer l’origine d’une information, elle apprend plutôt de votre note.

## Modèle et réflexion

Sous la zone de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Appuyez sur l’un ou l’autre pour en choisir un autre, uniquement pour ce chat. Les nouveaux chats utilisent les paramètres définis dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

L’option **Rapide**, en bas du menu des modèles, accélère les réponses dans les chats de tâches, pour un coût environ deux fois plus élevé (ou deux fois plus de votre forfait). Elle s’applique aux messages que vous envoyez et à l’action Faire, dans tous vos chats de tâches, mais jamais au travail en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la prennent pas en charge.

## Arrêter une réponse

Pendant qu’elle rédige une réponse, **Arrêter** apparaît à côté du bouton d’envoi, ou à sa place jusqu’à ce que vous commenciez à écrire. Appuyez sur **Arrêter** pour interrompre la réponse immédiatement et conserver ce qu’elle a écrit jusque-là, avec la mention **Arrêté**. Un message qu’elle n’a pas encore lu reste dans le chat et sera pris en compte avec le suivant. Envoyez un nouveau message pour continuer, ou appuyez sur **Réessayer**.

Si le service d’IA est surchargé ou cesse brièvement de répondre, le chat en indique la raison et reprend tout seul. Vous pouvez toujours appuyer sur **Arrêter** si vous ne voulez plus qu’il continue.

## Ajouter une précision pendant qu’elle travaille

Une idée vous vient pendant que votre Machine traite une tâche ? Écrivez-la dans le chat et envoyez-la, par exemple : « Uniquement les personnes qui peuvent commencer avant mars ». Avec GPT-6.1 Terra et GPT-6.2 Sol, elle ne recommence pas depuis le début : elle lit votre message avant l’étape suivante et poursuit en tenant compte de ce qu’elle a déjà.

En attendant, votre message reste en bas du chat, avec la mention **Pas encore lu**. Vous pouvez en envoyer plusieurs : elle les lit dans l’ordre. Si elle était sur le point de terminer, elle reprend toute seule en tenant compte de votre message.

Avec une autre IA, comme Claude ou GPT-6 Luna, ou pendant qu’OpenClaw travaille, votre message interrompt le travail. Elle recommence aussitôt en tenant compte de votre message et de ce qu’elle avait déjà trouvé.

Un message ne vaut jamais autorisation d’envoyer. Si un brouillon est modifié à la suite de votre message, il attend à nouveau votre accord. Si quelque chose a déjà été envoyé, le chat vous le signale.

## Ajouter des fichiers

Sur ordinateur, cliquez sur le trombone, collez une capture d’écran ou faites glisser des fichiers dans le chat. Sur téléphone ou tablette, appuyez sur **+** à côté de la zone de message :

- **Appareil photo** ouvre l’appareil photo dans l’application. Prenez une ou plusieurs photos, puis appuyez sur la coche. Si l’appareil photo ne peut pas s’ouvrir dans l’application, celui de votre téléphone s’ouvre.
- **Photos** ouvre vos photos.
- **Fichiers** ouvre vos fichiers.

Chaque fichier s’affiche au-dessus de la zone de message. Appuyez sur × pour le retirer. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Un message peut contenir uniquement des fichiers.

- Les images (PNG, JPEG, GIF, WebP) jusqu’à 5 Mo sont envoyées au modèle sous forme d’images.
- Les PDF, fichiers texte, feuilles de calcul (CSV) et fichiers Office jusqu’à 10 Mo : The Machine les lit et peut les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine, chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés au bout d’un jour. Une nouvelle tâche peut aussi contenir des fichiers, depuis **Nouvelle tâche** (voir [Créer une tâche vous-même](cards.md#make-one-yourself)).
