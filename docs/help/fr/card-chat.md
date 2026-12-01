---
title: Chat d’une tâche
area: cards
summary: Posez une question sur une tâche ou modifiez son brouillon dans un chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 6bd2543e277db31e
---
## Ouvrir le chat

Appuyez sur **Chat** sur la tâche, ou sélectionnez-la dans la liste de la barre latérale. Touchez ou cliquez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail affiche uniquement ce qu’il apporte de nouveau. Les messages précédents qu’il cite sont repliés sous **Messages précédents**. **Lire le fil** ouvre les e-mails dans leur intégralité.

## Ce que la Machine a fait

Pendant qu’elle travaille, **Je m’en occupe…** s’affiche au-dessus de la zone de message, avec des points de saisie dans le chat. Lorsqu’elle utilise le navigateur, une petite image de la page s’affiche aussi.

Les actions de chaque exécution apparaissent sur une seule ligne discrète, avec un compteur qui s’incrémente, par exemple « 12 éléments vérifiés ». Ouvrez-la pour voir chaque type d’action une seule fois, avec son nombre d’occurrences : « Navigateur utilisé sur example.com · 7 ». Le nom du site est affiché, jamais l’adresse, une commande ou un fichier.

Avec Claude Code, les étapes ne s’affichent pas dans le chat pendant qu’elle travaille. La dernière étape apparaît plutôt au-dessus des points de saisie, par exemple « Lecture des e-mails », et rien ne s’affiche au-dessus de la zone de message.

Lorsqu’elle s’arrête pour vous poser une question, celle-ci apparaît aussi sur une ligne discrète, par exemple « Question : l’envoyer aujourd’hui ou lundi ? ». Votre message juste en dessous ne contient que votre réponse.

## Que demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions adaptées à cette tâche, comme « Proposer mardi à 10 h à la place ». Appuyez sur une suggestion pour l’ajouter à la zone de message, puis envoyez-la ou modifiez-la. Si aucune suggestion ne convient, il n’y en a pas.

- À propos du fil, des personnes ou du contexte : « Qu’ont-ils demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse et ne modifie pas le brouillon. Pour envoyer, utilisez les boutons de la tâche : le chat n’envoie jamais de brouillon dans la même réponse que celle où il l’a rédigé. Une modification demandée qui n’atteint personne d’autre, comme le nettoyage d’un document, est effectuée immédiatement, sans confirmation supplémentaire. Toute action qui dépasse votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte tant que toutes ne sont pas terminées.

Sur ordinateur, Entrée ou Ctrl+Entrée (Cmd+Entrée sur Mac) envoie le message, et Maj+Entrée crée une nouvelle ligne. Sur téléphone, utilisez le bouton d’envoi.

## En cas d’erreur

Signalez-le dans le chat, par exemple : « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un rôle, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle qu’elle a apprise. Le chat indique ce qui a changé, par exemple « Corrigé : le rôle de Sam est responsable des ventes, d’après sa signature d’e-mail », avec **Annuler**. L’annulation rétablit l’ancienne valeur, sauf si celle-ci a changé depuis.

Vos autres brouillons qui reposent sur la valeur erronée sont à nouveau rédigés, un par un. Leur chat indique **Nouveau brouillon après une correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, restent inchangés. La réponse indique combien il y en a de chaque type.

Sur une page GBrain, seule la section de The Machine est modifiée. Ce que vous y avez écrit reste inchangé. Si elle ne peut pas déterminer la source d’une information, elle apprend plutôt de votre remarque.

## Modèle et réflexion

Sous la zone de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Touchez l’un ou l’autre pour en choisir un autre, uniquement pour ce chat. Les nouveaux chats utilisent les paramètres définis dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

**Rapide**, en bas du menu des modèles, accélère les réponses dans les chats de tâches, pour un coût environ deux fois plus élevé (ou deux fois plus de votre forfait). Cette option concerne les messages que vous envoyez et **Faire**, dans tous vos chats de tâches, mais jamais le travail en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la prennent pas en charge.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. Arrêtez la réponse immédiatement pour conserver ce qui a déjà été rédigé, avec la mention **Arrêté**. Écrivez un nouveau message pour continuer, ou appuyez sur **Réessayer**.

## Ajouter des fichiers

Appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier s’affiche au-dessus de la zone de message. Appuyez sur × pour le retirer. Un message peut ne contenir que des fichiers.

- Les images (PNG, JPEG, GIF, WebP) de 5 Mo maximum sont envoyées au modèle en tant qu’images.
- Pour les PDF, fichiers texte, feuilles de calcul (CSV) et fichiers Office de 10 Mo maximum : The Machine les lit et peut les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine et sont chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés au bout d’un jour. Vous pouvez aussi joindre des fichiers à une nouvelle tâche depuis **Nouvelle tâche** (voir [Créer une tâche soi-même](cards.md#make-one-yourself)).
