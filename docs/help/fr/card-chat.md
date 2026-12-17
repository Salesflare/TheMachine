---
title: Chat d’une tâche
area: cards
summary: Posez une question sur une tâche ou modifiez son brouillon dans le chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: e4ef3ed5d4f91f78
---
## Ouvrir le chat

Appuyez sur **Chat** dans la tâche, ou sélectionnez-la dans la liste de la barre latérale. Appuyez ou cliquez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail n’affiche que ce qu’il contient de nouveau. Les messages précédents qu’il cite sont repliés sous **Messages précédents**. **Lire le fil** ouvre les e-mails en entier.

## Ce qu’elle a fait

Pendant qu’elle travaille, **Je m’en occupe…** apparaît au-dessus de la zone de message, et des points de saisie s’affichent dans le chat. Lorsqu’elle utilise le navigateur, un aperçu de la page s’affiche aussi.

Chaque exécution s’affiche sur une seule ligne discrète, qui indique sa progression, comme « 12 éléments vérifiés ». Ouvrez-la pour voir chaque type d’étape une seule fois, avec le nombre de répétitions : « Navigateur utilisé sur example.com · 7 ». La ligne indique le site, jamais l’adresse, une commande ou un fichier.

Avec Claude Code, les étapes n’apparaissent pas dans le chat pendant le travail. La dernière étape s’affiche plutôt au-dessus des points de saisie, par exemple « Lecture des e-mails », sans rien afficher au-dessus de la zone de message.

Lorsqu’elle s’arrête pour vous poser une question, celle-ci s’affiche aussi sur une ligne discrète, par exemple « Question posée : envoyer aujourd’hui ou lundi ? ». Votre message en dessous ne montre que votre réponse.

Les mises en attente consécutives provenant de Todoist, TickTick, Microsoft To Do ou Google Tasks apparaissent sur une seule ligne dans le chat. Ouvrez-la pour voir l’heure et la source de chacune.

## Quoi demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions à partir de cette tâche, comme « Proposer mardi à 10 h à la place ». Appuyez sur une suggestion pour l’insérer dans la zone de message, puis envoyez-la ou modifiez-la. S’il n’y a rien de pertinent, aucune suggestion n’est proposée.

- À propos du fil, des personnes ou du contexte : « Qu’ont-ils demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse sans modifier le brouillon. L’envoi se fait depuis les boutons de la tâche : le chat n’envoie jamais un brouillon dans la même réponse que celle où il l’a rédigé. Une modification que vous demandez et qui ne concerne personne d’autre, comme une correction dans un document, est appliquée tout de suite, sans confirmation supplémentaire. Toute action qui dépasse votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte jusqu’à ce qu’elles soient toutes terminées.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’un message approuvé. Le message reste dans la tâche sous forme de brouillon. Choisissez **Modifier** pour le rouvrir. Une fois que le message affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous répondez à un fil Outlook et le mettez en attente, la tâche affiche **Envoi…** et **Vérification de l’envoi…** pendant qu’Outlook confirme la réponse. Vous ne pouvez pas modifier la réponse pendant cette vérification. Si Outlook ne peut pas la confirmer, le fil n’est pas mis en attente. Vérifiez dans Outlook avant de réessayer.

Sur un ordinateur, appuyez sur Entrée ou Ctrl+Entrée (Cmd+Entrée sur Mac) pour envoyer, et sur Maj+Entrée pour passer à la ligne. Sur un téléphone, utilisez le bouton d’envoi.

## En cas de problème

Signalez-le dans le chat, par exemple : « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un rôle, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle qu’elle a apprise. Le chat indique ce qui a changé, par exemple : « Correction : Sam est responsable des ventes, d’après sa signature d’e-mail », avec **Annuler**. Cette action rétablit l’ancienne valeur, sauf si elle a changé depuis.

Les autres brouillons basés sur la mauvaise valeur sont rédigés à nouveau, un à la fois. Leur chat affiche **Nouveau brouillon après une correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, restent tels quels. La réponse indique combien il y en a dans chaque catégorie.

Sur une page GBrain, seule la section de The Machine change. Ce que vous y avez écrit reste inchangé. Si elle ne peut pas déterminer d’où vient une information, elle s’appuie plutôt sur votre note.

## Modèle et réflexion

Sous la zone de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Appuyez sur l’un ou l’autre pour en choisir un autre pour ce chat uniquement. Les nouveaux chats utilisent les réglages définis dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

**Rapide**, en bas du menu des modèles, permet aux chats de tâches de répondre plus vite, pour environ deux fois le coût (ou deux fois plus de votre forfait). Cette option concerne les messages que vous envoyez et **Faire**, dans tous vos chats de tâches, mais pas le travail en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la prennent pas en charge.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. Arrêter interrompt la rédaction immédiatement et conserve le texte déjà écrit, marqué **Arrêté**. Écrivez un nouveau message pour continuer, ou appuyez sur **Réessayer**.

Si le service d’IA est surchargé ou cesse brièvement de répondre, le chat vous en explique la raison et reprend automatiquement. Vous pouvez quand même appuyer sur **Arrêter** si vous ne voulez plus qu’il continue.

## Ajouter des fichiers

Appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier apparaît au-dessus de la zone de message. Appuyez sur × pour le retirer. Un message peut contenir uniquement des fichiers.

- Les images (PNG, JPEG, GIF, WebP) jusqu’à 5 Mo sont envoyées au modèle sous forme d’images.
- Pour les PDF, fichiers texte, tableurs (CSV) et fichiers Office jusqu’à 10 Mo, The Machine les lit et peut les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine, chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés après un jour. Une nouvelle tâche peut aussi contenir des fichiers, depuis **Nouvelle tâche** (voir [Créer une tâche vous-même](cards.md#make-one-yourself)).
