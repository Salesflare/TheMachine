---
title: Chat d’une tâche
area: cards
summary: Posez une question sur une tâche ou modifiez son brouillon dans le chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2aee521cba03c5e8
---
## Ouvrir le chat

Appuyez sur **Chat** sur la tâche, ou sélectionnez-la dans la liste de la barre latérale. Touchez ou cliquez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail n’affiche que les nouveautés. Les messages précédents qu’il cite sont repliés sous **Messages précédents**. **Lire le fil** ouvre les e-mails en entier.

## Ce qu’elle a fait

Pendant qu’elle travaille, des points de saisie s’affichent dans le chat et **Arrêter** remplace le bouton d’envoi. Si la réponse tarde, le temps écoulé s’affiche à côté des points, ainsi que la raison de l’attente lorsque l’IA est occupée. Quand elle utilise le navigateur, une petite image de la page s’affiche aussi.

Chaque exécution est résumée sur une seule ligne discrète qui indique le nombre d’actions, par exemple « 12 éléments vérifiés ». Ouvrez-la pour voir chaque type d’étape une seule fois, avec son nombre d’occurrences : « Navigateur utilisé sur example.com · 7 ». Le résumé indique le nom du site, jamais l’adresse, une commande ou un fichier.

Avec Claude Code, les étapes n’apparaissent pas dans le chat pendant qu’elle travaille. La dernière étape s’affiche plutôt à côté des points de saisie, par exemple « Lecture de l’e-mail ».

Lorsqu’elle s’interrompt pour vous poser une question, celle-ci s’affiche aussi sur une ligne discrète, par exemple « Question posée : L’envoyer aujourd’hui ou lundi ? ». Votre message en dessous ne contient que votre réponse.

Les mises en attente successives provenant de Todoist, TickTick, Microsoft To Do ou Google Tasks sont regroupées sur une seule ligne dans le chat. Ouvrez-la pour voir l’heure et la source de chacune.

## Que demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions à partir de cette tâche, par exemple « Proposer mardi à 10 h à la place ». Appuyez sur l’une d’elles pour l’ajouter à la zone de message, puis envoyez-la ou modifiez-la. Si aucune suggestion pertinente ne s’applique, le chat n’en propose pas.

- Pour parler du fil, des personnes ou du contexte : « Qu’ont-ils demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse sans modifier le brouillon. Pour envoyer le message, utilisez les boutons de la tâche. Le chat n’envoie jamais de brouillon dans la même réponse que celle qui l’a rédigé. Une modification que vous demandez et qui ne concerne personne d’autre, comme une retouche dans un document, est appliquée tout de suite, sans confirmation supplémentaire. Toute action qui va au-delà de votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte tant qu’elles ne sont pas toutes terminées.

Si votre Machine a déjà envoyé une réponse au même e-mail depuis le même compte aux mêmes personnes, y compris en Cc et en Cci, **Réponse déjà envoyée** indique quand. Ouvrez le lien pour consulter la tâche précédente. Vous pouvez toujours envoyer un suivi. Un objet identique ne déclenche jamais cette notification à lui seul.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’un message approuvé. Il reste dans la tâche sous forme de brouillon. Choisissez **Modifier** pour le rouvrir. Quand le message affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous répondez à un fil Outlook et le mettez en attente, la tâche affiche **Envoi…** et **Vérification de l’envoi…** pendant qu’Outlook confirme l’envoi. Vous ne pouvez pas modifier la réponse pendant cette vérification. Si Outlook ne peut pas la confirmer, le fil n’est pas mis en attente. Vérifiez dans Outlook avant de renvoyer le message.

Sur un ordinateur, appuyez sur Enter ou Ctrl+Enter (Cmd+Enter sur Mac) pour envoyer le message, et sur Shift+Enter pour passer à la ligne. Sur un téléphone, utilisez le bouton d’envoi.

## En cas de problème

Dites-le dans le chat, par exemple « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un rôle, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle apprise. Le chat indique ce qui a changé, par exemple « Correction : Sam est responsable des ventes, d’après sa signature d’e-mail », avec **Annuler**. Cette action rétablit l’ancienne valeur, sauf si elle a changé depuis.

Les autres brouillons basés sur la valeur incorrecte sont recréés un par un. Leur chat affiche **Nouveau brouillon après une correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, restent inchangés. La réponse indique combien il y en a dans chaque cas.

Sur une page GBrain, seule la section de The Machine est modifiée. Le contenu que vous y avez écrit reste intact. Si elle ne parvient pas à déterminer la source d’une information, elle l’apprend à partir de votre note.

## Modèle et réflexion

Sous la zone de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Appuyez sur l’un ou l’autre pour en choisir un autre pour ce chat uniquement. Les nouveaux chats utilisent les réglages définis dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

**Rapide**, en bas du menu des modèles, accélère les réponses dans les chats de tâches, pour un coût environ deux fois plus élevé (ou deux fois plus de votre forfait). Cette option concerne les messages que vous envoyez et l’action Faire, dans tous vos chats de tâches, mais jamais le travail en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la prennent pas en charge.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. Appuyez dessus pour interrompre immédiatement la réponse et conserver le texte déjà rédigé, qui sera marqué **Arrêté**. Écrivez un nouveau message pour continuer, ou appuyez sur **Réessayer**.

Si le service d’IA est surchargé ou cesse brièvement de répondre, le chat vous en indique la raison et reprend tout seul. Vous pouvez toujours appuyer sur **Arrêter** si vous ne voulez plus qu’il continue.

## Ajouter des fichiers

Appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier s’affiche au-dessus de la zone de message. Appuyez sur × pour le retirer. Un message peut contenir uniquement des fichiers.

- Les images (PNG, JPEG, GIF, WebP) de 5 Mo maximum sont envoyées au modèle sous forme d’images.
- Pour les PDF, les fichiers texte, les feuilles de calcul (CSV) et les fichiers Office de 10 Mo maximum, The Machine lit leur contenu et peut les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine, chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés au bout d’un jour. Vous pouvez aussi joindre des fichiers à une nouvelle tâche depuis **Nouvelle tâche** (voir [Créer une tâche soi-même](cards.md#make-one-yourself)).
