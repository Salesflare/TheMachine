---
title: Chat d’une tâche
area: cards
summary: Posez une question sur une tâche ou modifiez son brouillon dans le chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2999742c9ce20389
---
## Ouvrir le chat

Appuyez sur **Chat** sur la tâche ou sélectionnez-la dans la liste de la barre latérale. Appuyez ou cliquez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail n’affiche que les nouveautés. Les messages précédents qu’il cite sont repliés sous **Messages précédents**. **Lire le fil** ouvre les e-mails en entier.

## Ce qu’elle a fait

Pendant que la tâche est en cours, **Je m’en occupe…** s’affiche au-dessus de la zone de message, et des points animés apparaissent dans le chat. Quand elle utilise le navigateur, une petite image de la page s’affiche aussi.

Chaque exécution est résumée dans une ligne discrète qui indique le nombre d’actions, comme « 12 éléments vérifiés ». Ouvrez-la pour voir chaque type d’étape une fois, avec son nombre d’occurrences : « Navigateur utilisé sur example.com · 7 ». Le nom du site s’affiche, jamais son adresse, une commande ou un fichier.

Avec Claude Code, les étapes n’apparaissent pas dans le chat pendant l’exécution. La dernière étape s’affiche plutôt au-dessus des points animés, par exemple « Lecture des e-mails », et rien ne s’affiche au-dessus de la zone de message.

Si la tâche s’est arrêtée pour vous poser une question, celle-ci apparaît aussi sous forme de ligne discrète, par exemple « Question posée : l’envoyer aujourd’hui ou lundi ? ». Votre message en dessous affiche uniquement votre réponse.

Les mises en attente successives d’un fil venant de Todoist, Microsoft To Do ou Google Tasks sont regroupées sur une seule ligne dans le chat. Ouvrez cette ligne pour voir l’heure et la source de chacune.

## Que demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions à partir de la tâche, comme « Proposer mardi à 10 h à la place ». Appuyez sur une suggestion pour l’ajouter à la zone de message, puis envoyez-la ou modifiez-la. Si aucune suggestion ne convient, le chat n’en propose pas.

- Pour parler du fil, des personnes ou du contexte : « Qu’ont-ils demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse sans modifier le brouillon. Pour envoyer un message, utilisez les boutons de la tâche. Le chat n’envoie jamais un brouillon dans la même réponse que celle qui l’a rédigé. Une modification demandée qui ne concerne personne d’autre, comme le nettoyage d’un document, est appliquée tout de suite, sans confirmation supplémentaire. Tout ce qui dépasse votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte jusqu’à ce qu’elles soient toutes terminées.

Sélectionnez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’un message approuvé. Le message reste dans la tâche sous forme de brouillon. Sélectionnez **Modifier** pour le rouvrir. Une fois que **Envoi…** s’affiche, il est trop tard pour annuler ici.

Quand vous répondez à un fil Outlook et le mettez en attente, la tâche affiche **Envoi…** et **Vérification de l’envoi…** pendant qu’Outlook confirme la réponse. Vous ne pouvez pas modifier la réponse pendant cette vérification. Si Outlook ne peut pas la confirmer, le fil n’est pas mis en attente. Vérifiez dans Outlook avant de réessayer.

Sur ordinateur, appuyez sur Entrée ou Ctrl+Enter (Cmd+Enter sur Mac) pour envoyer, et sur Shift+Enter pour passer à la ligne. Sur téléphone, utilisez le bouton d’envoi.

## En cas de problème

Signalez-le dans le chat, par exemple : « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un rôle, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle qu’elle a apprise. Le chat indique ce qui a changé, par exemple « Correction : le poste de Sam est responsable des ventes, d’après sa signature d’e-mail », avec **Annuler**. Annuler rétablit l’ancienne valeur, sauf si elle a changé depuis.

Les autres brouillons basés sur la mauvaise valeur sont rédigés à nouveau, un à la fois. Leur chat affiche **Nouveau brouillon après une correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, ne changent pas. La réponse indique combien il y en a dans chaque cas.

Sur une page GBrain, seule la section de The Machine est modifiée. Ce que vous y avez écrit reste tel quel. Si elle ne peut pas savoir d’où vient une information, elle apprend plutôt à partir de votre note.

## Modèle et réflexion

Sous la zone de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Appuyez sur l’un ou l’autre pour en choisir un autre, uniquement pour ce chat. Les nouveaux chats utilisent les options définies dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

**Rapide**, à la fin du menu des modèles, accélère les réponses dans les chats de tâches, pour un coût environ deux fois plus élevé (ou deux fois plus de votre forfait). Cette option s’applique aux messages que vous envoyez et à l’action Faire, dans tous vos chats de tâches, jamais aux tâches de fond. Elle est désactivée par défaut et grisée pour les modèles qui ne la prennent pas en charge.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. L’arrêt met fin à la rédaction immédiatement et conserve le texte déjà écrit, marqué **Arrêté**. Écrivez un nouveau message pour continuer ou appuyez sur **Réessayer**.

## Ajouter des fichiers

Appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier s’affiche au-dessus de la zone de message. Appuyez sur × pour le retirer. Un message peut contenir uniquement des fichiers.

- Les images (PNG, JPEG, GIF, WebP) jusqu’à 5 MB sont envoyées au modèle sous forme d’images.
- Pour les PDF, fichiers texte, feuilles de calcul (CSV) et fichiers Office jusqu’à 10 MB : The Machine les lit et peut les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine, chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés après un jour. Une nouvelle tâche peut aussi contenir des fichiers, depuis **Nouvelle tâche** (voir [Créer une tâche](cards.md#make-one-yourself)).
