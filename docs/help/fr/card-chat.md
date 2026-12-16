---
title: Chat des tâches
area: cards
summary: Posez une question sur une tâche ou modifiez son brouillon dans le chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 8114d7232ea6409c
---
## Ouvrir le chat

Appuyez sur **Chat** dans la tâche, ou sélectionnez-la dans la liste de la barre latérale. Touchez ou cliquez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail affiche uniquement ce qu’il apporte de nouveau. Les messages précédents qu’il cite sont repliés sous **Messages précédents**. **Lire le fil** ouvre les e-mails en entier.

## Ce qu’elle a fait

Pendant qu’elle travaille, **Je m’en occupe…** s’affiche au-dessus de la zone de message, et des points de saisie apparaissent dans le chat. Lorsqu’elle utilise le navigateur, une petite image de la page s’affiche aussi.

Une seule ligne discrète résume chaque exécution et son décompte, par exemple « 12 éléments vérifiés ». Ouvrez-la pour voir chaque type d’étape une seule fois, avec son nombre d’occurrences : « Navigation sur example.com · 7 ». Elle indique le nom du site, jamais l’adresse, une commande ou un fichier.

Avec Claude Code, les étapes n’apparaissent pas dans le chat pendant qu’elle travaille. La dernière étape s’affiche plutôt au-dessus des points de saisie, par exemple « Lecture des e-mails », et rien ne s’affiche au-dessus de la zone de message.

Lorsqu’elle s’arrête pour vous poser une question, celle-ci apparaît aussi sur une ligne discrète, par exemple « Question : l’envoyer aujourd’hui ou lundi ? ». Votre message en dessous n’affiche que votre réponse.

Les mises en attente successives d’un fil dans Todoist, TickTick, Microsoft To Do ou Google Tasks apparaissent sur une seule ligne dans le chat. Ouvrez cette ligne pour voir l’heure et la source de chacune.

## Quoi demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions à toucher, formulées à partir de cette tâche, comme « Proposer mardi à 10 h à la place ». Touchez-en une pour l’insérer dans la zone de message, puis envoyez-la ou modifiez-la. Si aucune suggestion ne convient, il n’y en a pas.

- Pour parler du fil, des personnes ou du contexte : « Qu’ont-ils demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse sans modifier le brouillon. L’envoi se fait à l’aide des boutons de la tâche : le chat n’envoie jamais un brouillon dans la même réponse que celle où il l’a rédigé. Une modification que vous demandez et qui ne concerne personne d’autre, comme le nettoyage d’un document, est faite immédiatement, sans confirmation supplémentaire. Toute action qui dépasse votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte tant qu’elles ne sont pas toutes terminées.

Choisissez **Annuler** à côté de **En attente d’envoi** pour interrompre l’envoi d’un message approuvé. Il reste dans la tâche sous forme de brouillon. Choisissez **Modifier** pour le rouvrir. Une fois que le message affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous répondez à un fil Outlook et le mettez en attente, la tâche affiche **Envoi…** et **Vérification de l’envoi…** pendant qu’Outlook confirme la réponse. Vous ne pouvez pas modifier celle-ci pendant la vérification. Si Outlook ne peut pas la confirmer, le fil n’est pas mis en attente. Vérifiez dans Outlook avant de réessayer.

Sur un ordinateur, appuyez sur Entrée ou Ctrl+Entrée (Cmd+Entrée sur Mac) pour envoyer le message, et sur Maj+Entrée pour passer à la ligne. Sur un téléphone, utilisez le bouton d’envoi.

## En cas de problème

Dites-le dans le chat, par exemple « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un rôle, une entreprise, un poste, l’étape d’un projet, le projet associé à la tâche ou une règle apprise. Le chat indique ce qui a changé, par exemple « Correction : Sam est responsable des ventes, d’après sa signature d’e-mail », avec **Annuler**. Cette action rétablit l’ancienne valeur, sauf si elle a changé depuis.

Vos autres brouillons fondés sur la valeur erronée sont rédigés à nouveau, un à la fois. Leur chat affiche **Nouveau brouillon après correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, restent inchangés. La réponse indique combien il y en a dans chaque catégorie.

Sur une page GBrain, seule la section propre à The Machine est modifiée. Ce que vous y avez écrit reste tel quel. Si elle ne peut pas déterminer d’où vient une information, elle tient plutôt compte de votre note.

## Modèle et réflexion

Sous la zone de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Touchez l’un ou l’autre pour en choisir un autre pour ce chat uniquement. Les nouveaux chats utilisent les paramètres définis dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

L’option **Rapide**, en bas du menu des modèles, accélère les réponses dans les chats de tâches. Elle coûte environ deux fois plus cher, ou consomme environ deux fois plus de votre forfait. Elle s’applique aux messages que vous envoyez et à l’action Faire, dans tous vos chats de tâches, mais jamais aux tâches en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la prennent pas en charge.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. Appuyez dessus pour interrompre la rédaction immédiatement et conserver le texte déjà écrit, marqué **Arrêté**. Écrivez un nouveau message pour continuer, ou touchez **Réessayer**.

## Ajouter des fichiers

Touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier apparaît au-dessus de la zone de message. Touchez × pour le retirer. Un message peut contenir uniquement des fichiers.

- Les images (PNG, JPEG, GIF, WebP) jusqu’à 5 MB sont envoyées au modèle sous forme d’images.
- The Machine lit les PDF, les fichiers texte, les feuilles de calcul (CSV) et les fichiers Office jusqu’à 10 MB, et peut les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine et sont chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés au bout d’un jour. Une nouvelle tâche peut aussi contenir des fichiers, depuis **Nouvelle tâche** (voir [Créer une tâche vous-même](cards.md#make-one-yourself)).
