---
title: Chat d’une tâche
area: cards
summary: Posez une question sur une tâche ou modifiez son brouillon dans le chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 9a467eebc7f4d2ec
---
## Ouvrir le chat

Appuyez sur **Chat** dans la tâche ou sélectionnez-la dans la liste de la barre latérale. Appuyez ou cliquez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail n’affiche que les nouveautés. Les messages précédents qu’il cite sont masqués sous **Messages précédents**. **Lire le fil** ouvre les e-mails dans leur intégralité.

## Ce qui s’est passé

Pendant le traitement, **Je m’en occupe…** s’affiche au-dessus de la zone de message, avec des points de saisie dans le chat. Si le navigateur est utilisé, une petite image de la page s’affiche aussi.

Les actions de chaque exécution s’affichent sur une seule ligne discrète qui se met à jour, par exemple « 12 éléments vérifiés ». Ouvrez-la pour voir chaque type d’étape une seule fois, avec son nombre d’occurrences : « A utilisé le navigateur sur example.com · 7 ». Le nom du site s’affiche, jamais l’adresse, une commande ou un fichier.

Avec Claude Code, les étapes n’apparaissent pas dans le chat pendant le traitement. La dernière étape s’affiche plutôt au-dessus des points de saisie, par exemple « Lecture des e-mails », et rien ne s’affiche au-dessus de la zone de message.

Quand la Machine s’arrête pour vous poser une question, celle-ci s’affiche aussi sur une ligne discrète, par exemple « Question posée : Vous l’envoyez aujourd’hui ou lundi ? ». Votre message en dessous ne contient que votre réponse.

## Que demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions liées à cette tâche, comme « Proposer mardi à 10 h à la place ». Appuyez sur l’une d’elles pour l’ajouter à la zone de message, où vous pourrez l’envoyer ou la modifier. Si aucune suggestion ne convient, rien ne s’affiche.

- À propos du fil, des personnes ou du contexte : « Qu’ont-ils demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse et ne modifie pas le brouillon. L’envoi se fait toujours avec les boutons de la tâche : le chat n’envoie jamais un brouillon dans la même réponse que celle où il l’a rédigé. Une modification demandée qui ne touche personne d’autre, comme un nettoyage dans un document, est effectuée tout de suite, sans demande de confirmation supplémentaire. Toute action qui dépasse votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte tant qu’elles ne sont pas toutes terminées.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’un message approuvé. Il reste dans la tâche sous forme de brouillon. Choisissez **Modifier** pour le rouvrir. Une fois que le message affiche **Envoi…**, il est trop tard pour l’annuler ici.

Sur ordinateur, appuyez sur Entrée ou Ctrl+Entrée (Cmd+Entrée sur Mac) pour envoyer, et sur Maj+Entrée pour passer à la ligne. Sur téléphone, utilisez le bouton d’envoi.

## En cas de problème

Signalez-le dans le chat, par exemple : « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». La Machine corrige l’information à la source : un poste, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle apprise. Le chat indique ce qui a changé, par exemple « Corrigé : le poste de Sam est responsable des ventes, d’après sa signature e-mail », avec **Annuler**. Annuler rétablit l’ancienne valeur, sauf si elle a changé depuis.

Les autres brouillons qui reposent sur la mauvaise valeur sont rédigés à nouveau, un par un. Leur chat affiche **Brouillon en cours de réécriture après une correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, restent tels quels. La réponse indique combien il y en a dans chaque cas.

Sur une page GBrain, seule la section de The Machine est modifiée. Ce que vous y avez écrit reste inchangé. Quand la Machine ne peut pas déterminer l’origine d’une information, elle l’apprend plutôt à partir de votre remarque.

## Modèle et réflexion

Sous la zone de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Appuyez sur l’un ou l’autre pour en choisir un autre pour ce chat uniquement. Les nouveaux chats utilisent les options définies dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

**Rapide**, en bas du menu des modèles, accélère les réponses dans les chats de tâches, pour environ deux fois le coût (ou deux fois plus de votre forfait). Cette option concerne les messages que vous envoyez et l’action Faire, dans tous vos chats de tâches, jamais le travail en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la proposent pas.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. Appuyez dessus pour interrompre la rédaction immédiatement et conserver le texte déjà écrit, marqué **Arrêté**. Envoyez un nouveau message pour continuer ou appuyez sur **Réessayer**.

## Ajouter des fichiers

Appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier s’affiche au-dessus de la zone de message. Appuyez sur × pour le retirer. Un message peut ne contenir que des fichiers.

- Les images (PNG, JPEG, GIF, WebP) de 5 Mo maximum sont envoyées au modèle sous forme d’images.
- Les PDF, fichiers texte, feuilles de calcul (CSV) et fichiers Office de 10 Mo maximum sont lus par The Machine et peuvent être joints à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine, chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés au bout d’un jour. Une nouvelle tâche peut aussi contenir des fichiers, depuis **Nouvelle tâche** (voir [Créer une tâche vous-même](cards.md#make-one-yourself)).
