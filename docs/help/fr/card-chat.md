---
title: Chat d’une tâche
area: cards
summary: Posez une question sur une tâche ou modifiez son brouillon dans un chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: b11640313619593c
---
## Ouvrir le chat

Cliquez sur **Chat** dans la tâche, ou sélectionnez-la dans la liste de la barre latérale. Touchez ou cliquez sur son titre pour le modifier.

Pour une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, ces choix apparaissent aussi dans son chat.

## E-mails dans le chat

Chaque e-mail n’affiche que les nouveautés. Les messages précédents qu’il cite sont repliés sous **Messages précédents**. **Lire le fil** ouvre les e-mails en entier.

## Ce qu’elle a fait

Pendant qu’elle travaille, **Je m’en occupe…** s’affiche au-dessus de la zone de message, et des points de saisie apparaissent dans le chat. Lorsqu’elle utilise le navigateur, une petite image de la page s’affiche aussi.

Chaque exécution apparaît sur une seule ligne discrète, avec un compteur, par exemple « 12 éléments vérifiés ». Ouvrez-la pour voir chaque type d’étape une seule fois, avec le nombre d’occurrences : « Navigateur utilisé sur example.com · 7 ». Le nom du site est indiqué, jamais l’adresse, une commande ou un fichier.

Avec Claude Code, les étapes n’apparaissent pas dans le chat pendant le travail. L’étape la plus récente s’affiche plutôt au-dessus des points de saisie, par exemple « Lecture de l’e-mail », et rien ne s’affiche au-dessus de la zone de message.

Lorsqu’elle s’arrête pour vous poser une question, celle-ci apparaît aussi sur une ligne discrète, par exemple « Question posée : l’envoyer aujourd’hui ou lundi ? ». Votre message en dessous ne montre que votre réponse.

Les mises en attente successives d’un fil dans Todoist, TickTick, Microsoft To Do ou Google Tasks apparaissent sur une seule ligne dans le chat. Ouvrez cette ligne pour voir l’heure et la source de chacune.

## Que demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions à toucher, adaptées à cette tâche, comme « Proposer mardi à 10 h à la place ». Touchez une suggestion pour l’ajouter à la zone de message, puis envoyez-la ou modifiez-la. Si aucune suggestion ne convient, le chat n’en propose pas.

- À propos du fil, des personnes ou du contexte : « Qu’est-ce qu’ils ont demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse et ne modifie pas le brouillon. Pour envoyer, utilisez les boutons de la tâche : le chat n’envoie jamais un brouillon dans la même réponse où il l’a rédigé. Une modification demandée qui ne concerne personne d’autre, comme un nettoyage dans un document, est effectuée tout de suite, sans confirmation supplémentaire. Tout ce qui dépasse votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte tant qu’elles ne sont pas toutes terminées.

Si votre Machine a déjà envoyé une réponse au même e-mail depuis le même compte aux mêmes personnes, y compris en Cc et en Cci, **Déjà répondu** indique quand. Ouvrez le lien pour consulter la tâche précédente. Vous pouvez toujours envoyer un suivi. Un objet identique ne suffit jamais à déclencher cette notification.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter un message approuvé. Il reste en brouillon dans la tâche. Choisissez **Modifier** pour le rouvrir. Une fois que le message affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous répondez à un fil Outlook et le mettez en attente, la tâche affiche **Envoi…** puis **Vérification de l’envoi…** pendant qu’Outlook confirme la réponse. Vous ne pouvez pas modifier la réponse pendant cette vérification. Si Outlook ne peut pas la confirmer, le fil n’est pas mis en attente. Vérifiez dans Outlook avant de réessayer.

Sur ordinateur, appuyez sur Entrée ou Ctrl+Entrée (Cmd+Entrée sur Mac) pour envoyer, et sur Maj+Entrée pour passer à la ligne. Sur téléphone, utilisez le bouton d’envoi.

## En cas de problème

Dites-le dans le chat, par exemple : « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un poste, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle qu’elle a apprise. Le chat indique ce qui a changé, par exemple : « Corrigé : Sam est responsable des ventes, d’après sa signature d’e-mail », avec **Annuler**. Annuler rétablit l’ancienne valeur, sauf si elle a changé entre-temps.

Les autres brouillons basés sur la mauvaise valeur sont recréés, un par un. Leur chat affiche **Nouvelle version du brouillon après correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, restent inchangés. La réponse indique combien il y en a dans chaque catégorie.

Sur une page GBrain, seule la section propre à The Machine est modifiée. Ce que vous avez écrit reste tel quel. Si elle ne peut pas déterminer d’où vient une information, elle apprend plutôt de votre remarque.

## Modèle et réflexion

Sous la zone de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Touchez l’un ou l’autre pour en choisir un autre, uniquement pour ce chat. Les nouveaux chats utilisent les options définies dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

**Rapide**, au bas du menu des modèles, permet aux chats de tâches de répondre plus vite, pour un coût environ deux fois plus élevé (ou deux fois plus de votre forfait). Cette option concerne les messages que vous envoyez et l’action Faire, dans tous vos chats de tâches, jamais les tâches en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la prennent pas en charge.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. Arrêter interrompt la rédaction immédiatement et conserve le texte produit jusque-là, marqué **Arrêté**. Écrivez un nouveau message pour continuer, ou touchez **Réessayer**.

Si le service d’IA est surchargé ou cesse brièvement de répondre, le chat indique pourquoi et reprend de lui-même. Vous pouvez toujours appuyer sur **Arrêter** si vous ne souhaitez plus qu’il continue.

## Ajouter des fichiers

Touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier apparaît au-dessus de la zone de message ; × permet de le retirer. Un message peut contenir uniquement des fichiers.

- Les images (PNG, JPEG, GIF, WebP) de 5 Mo maximum sont envoyées au modèle comme images.
- Les PDF, fichiers texte, feuilles de calcul (CSV) et fichiers Office de 10 Mo maximum sont lus par The Machine, qui peut aussi les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine et sont chiffrés comme vos messages. Les fichiers ajoutés mais jamais envoyés sont supprimés au bout d’un jour. Une nouvelle tâche peut aussi inclure des fichiers, depuis **Nouvelle tâche** (voir [Créer une tâche vous-même](cards.md#make-one-yourself)).
