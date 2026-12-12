---
title: Chat d’une tâche
area: cards
summary: Posez des questions sur une tâche ou modifiez son brouillon dans un chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: da64992ae7aec8b6
---
## Ouvrir le chat

Appuyez sur **Chat** dans la tâche ou sélectionnez-la dans la liste de la barre latérale. Appuyez ou cliquez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail n’affiche que les nouveautés qu’il contient. Les messages précédents qu’il cite sont regroupés sous **Messages précédents**. **Lire le fil** ouvre les e-mails en entier.

## Ce qui s’est passé

Pendant que l’assistante travaille, **Je m’en occupe…** s’affiche au-dessus de la zone de message, et des points de saisie apparaissent dans le chat. Lorsqu’elle utilise le navigateur, une petite image de la page s’affiche aussi.

Les actions de chaque exécution apparaissent sur une seule ligne discrète, avec un compteur qui s’incrémente, comme « Vérification de 12 éléments ». Ouvrez cette ligne pour voir chaque type d’étape une seule fois, avec le nombre d’occurrences : « Utilisation du navigateur sur example.com · 7 ». Le nom du site s’affiche, jamais son adresse, une commande ou un fichier.

Avec Claude Code, les étapes n’apparaissent pas dans le chat pendant le travail. La dernière étape s’affiche plutôt au-dessus des points de saisie, par exemple « Lecture de l’e-mail », et rien ne s’affiche au-dessus de la zone de message.

Quand l’assistante s’arrête pour vous poser une question, celle-ci apparaît aussi sur une ligne discrète, par exemple « Question : l’envoyer aujourd’hui ou lundi ? ». Votre message en dessous ne contient que votre réponse.

## Quoi demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions liées à cette tâche, comme « Proposer mardi à 10 h à la place ». Appuyez sur une suggestion pour l’ajouter à la zone de message, puis envoyez-la ou modifiez-la. Si aucune suggestion ne convient, il n’y en a pas.

- À propos du fil, des personnes ou du contexte : « Qu’ont-ils demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question obtient une réponse sans modifier le brouillon. Pour envoyer un message, utilisez les boutons de la tâche : le chat n’envoie jamais de brouillon dans la même réponse que celle où il l’a rédigé. Une modification que vous demandez et qui n’a d’effet sur personne d’autre, comme le nettoyage d’un document, est effectuée immédiatement, sans confirmation supplémentaire. Toute action qui dépasse votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte tant qu’elles ne sont pas toutes terminées.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’un message approuvé. Il reste dans la tâche sous forme de brouillon. Choisissez **Modifier** pour le rouvrir. Dès que le message affiche **Envoi…**, il est trop tard pour l’annuler ici.

Lorsque vous répondez à un fil Outlook et le mettez en attente, la tâche affiche **Envoi…** et **Vérification de l’envoi…** pendant qu’Outlook confirme la réponse. Vous ne pouvez pas modifier la réponse pendant cette vérification. Si Outlook ne peut pas la confirmer, le fil n’est pas mis en attente. Vérifiez dans Outlook avant de réessayer.

Sur un ordinateur, appuyez sur Entrée ou Ctrl+Entrée (Cmd+Entrée sur Mac) pour envoyer le message, et sur Maj+Entrée pour passer à la ligne. Sur un téléphone, utilisez le bouton d’envoi.

## En cas de problème

Dites-le dans le chat, par exemple : « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un rôle, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle apprise. Le chat indique ce qui a changé, par exemple : « Correction : Sam est responsable des ventes, d’après sa signature e-mail », avec **Annuler**. Annuler rétablit l’ancienne valeur, sauf si elle a changé depuis.

Les autres brouillons qui reposaient sur la mauvaise valeur sont rédigés à nouveau, un par un. Leur chat affiche **Nouvelle version du brouillon après correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, restent inchangés. La réponse indique combien il y en a de chaque type.

Sur une page GBrain, seule la section de The Machine est modifiée. Ce que vous y avez écrit reste inchangé. Si l’assistante ne peut pas déterminer l’origine d’une information, elle apprend plutôt à partir de votre remarque.

## Modèle et réflexion

Sous la zone de message, le chat affiche le modèle et le niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Appuyez sur l’un ou l’autre pour en choisir un autre pour ce chat uniquement. Les nouveaux chats utilisent les paramètres définis dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

**Rapide**, en bas du menu des modèles, permet aux chats des tâches de répondre plus vite, pour environ deux fois le coût (ou deux fois la consommation de votre forfait). Cette option s’applique aux messages que vous envoyez et à **Faire**, dans tous vos chats de tâches, mais jamais au travail en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la prennent pas en charge.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. Appuyez dessus pour arrêter immédiatement la rédaction et conserver le texte déjà écrit, marqué **Arrêté**. Écrivez un nouveau message pour continuer ou appuyez sur **Réessayer**.

## Ajouter des fichiers

Appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier s’affiche au-dessus de la zone de message. Appuyez sur × pour le retirer. Un message peut ne contenir que des fichiers.

- Les images (PNG, JPEG, GIF, WebP) jusqu’à 5 Mo sont envoyées au modèle sous forme d’images.
- Pour les PDF, les fichiers texte, les feuilles de calcul (CSV) et les fichiers Office jusqu’à 10 Mo, The Machine les lit et peut les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine, chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés au bout d’un jour. Une nouvelle tâche peut aussi contenir des fichiers, depuis **Nouvelle tâche** (voir [Créer une tâche vous-même](cards.md#make-one-yourself)).
