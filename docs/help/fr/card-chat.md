---
title: Chat d’une tâche
area: cards
summary: Posez une question sur une tâche ou modifiez son brouillon dans un chat associé à cette tâche.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: af7818c7086bc219
---
## Ouvrir le chat

Appuyez sur **Chat** dans la tâche ou sélectionnez-la dans la liste de la barre latérale. Appuyez ou cliquez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail n’affiche que les nouveaux éléments. Les messages précédents qu’il cite sont repliés sous **Messages précédents**. **Lire le fil** ouvre les e-mails dans leur intégralité.

## Ce que l’assistante a fait

Pendant qu’elle travaille, des points de saisie apparaissent dans le chat et **Arrêter** remplace le bouton d’envoi. Si la réponse prend du temps, la durée écoulée s’affiche à côté des points, ainsi que la raison de l’attente lorsque l’IA est occupée. Quand elle utilise le navigateur, une petite image de la page s’affiche aussi.

Les actions de chaque exécution s’affichent sur une seule ligne discrète, avec un compteur, comme « 12 éléments vérifiés ». Ouvrez-la pour voir chaque type d’étape une seule fois, avec son nombre d’occurrences : « Navigateur utilisé sur example.com · 7 ». Le nom du site s’affiche, jamais l’adresse, la commande ou le nom du fichier.

Avec Claude Code, les étapes ne s’affichent pas dans le chat pendant qu’elle travaille. La dernière étape apparaît plutôt à côté des points de saisie, par exemple « Lecture de l’e-mail ».

Quand elle s’arrête pour vous poser une question, celle-ci s’affiche aussi sur une ligne discrète, par exemple « Question posée : l’envoyer aujourd’hui ou lundi ? ». Votre message en dessous ne montre que votre réponse.

Les mises en attente successives provenant de Todoist, TickTick, Microsoft To Do ou Google Tasks s’affichent sur une seule ligne dans le chat. Ouvrez-la pour voir l’heure et la source de chacune.

## Questions à poser

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions tirées de cette tâche, comme « Proposer mardi à 10 h à la place ». Touchez-en une pour l’ajouter au champ de message, puis envoyez-la ou modifiez-la. Si aucune suggestion ne convient, le chat n’en propose pas.

- Sur le fil, les personnes ou le contexte : « Qu’est-ce qu’ils ont demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse sans modifier le brouillon. L’envoi se fait avec les boutons de la tâche : le chat n’envoie jamais de brouillon dans la même réponse que celle qui l’a rédigé. Une modification que vous demandez et qui n’est visible que par vous, comme un nettoyage dans un document, s’applique tout de suite, sans confirmation supplémentaire. Tout ce qui dépasse votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte tant qu’elles ne sont pas toutes terminées.

Si votre Machine a déjà répondu au même e-mail depuis le même compte et aux mêmes personnes, y compris en Cc et Cci, **Déjà répondu** indique quand. Ouvrez le lien pour consulter la tâche précédente. Vous pouvez toujours envoyer un suivi. Un objet identique à lui seul ne déclenche jamais cette indication.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’un message approuvé. Il reste sous forme de brouillon dans la tâche. Choisissez **Modifier** pour le rouvrir. Une fois que le message affiche **Envoi…**, il est trop tard pour l’annuler ici.

Quand vous répondez à un fil Outlook et le mettez en attente, la tâche affiche **Envoi…** et **Vérification de l’envoi…** pendant qu’Outlook confirme l’envoi de la réponse. Vous ne pouvez pas modifier la réponse pendant cette vérification. Si Outlook ne peut pas confirmer l’envoi, le fil n’est pas mis en attente. Vérifiez dans Outlook avant de réessayer.

Sur un ordinateur, appuyez sur Entrée ou Ctrl+Entrée (Cmd+Entrée sur Mac) pour envoyer, et sur Maj+Entrée pour passer à la ligne. Sur un téléphone, utilisez le bouton d’envoi.

## En cas de problème

Signalez-le dans le chat, par exemple : « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un rôle, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle apprise. Le chat indique ce qui a changé, par exemple « Corrigé : Sam est responsable des ventes, d’après sa signature d’e-mail », avec **Annuler**. Cette action rétablit l’ancienne valeur, sauf si elle a changé depuis.

Les autres brouillons fondés sur la valeur incorrecte sont rédigés à nouveau, un par un. Leur chat affiche **Nouveau brouillon après correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, ne changent pas. La réponse indique combien il y en a dans chaque catégorie.

Sur une page GBrain, seule la section de The Machine est modifiée. Ce que vous y avez écrit reste intact. Quand l’assistante ne peut pas déterminer la source d’une information, elle s’appuie plutôt sur votre note.

## Modèle et réflexion

Sous le champ de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Touchez l’un ou l’autre pour en choisir un autre, uniquement pour ce chat. Les nouveaux chats utilisent les paramètres définis dans **Paramètres**, **Modèle** (voir [Modèle](model.md)).

**Rapide**, en bas du menu des modèles, permet aux chats de tâches de répondre plus vite, pour un coût environ deux fois plus élevé (ou en consommant deux fois plus de votre forfait). Cette option concerne les messages que vous envoyez et l’action Faire, dans tous vos chats de tâches, jamais le travail en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la proposent pas.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. Cette action met fin immédiatement à la rédaction et conserve le texte déjà écrit, marqué **Arrêté**. Écrivez un nouveau message pour continuer ou touchez **Réessayer**.

Si le service d’IA est surchargé ou cesse brièvement de répondre, le chat en indique la raison et reprend tout seul. Vous pouvez toujours appuyer sur **Arrêter** si vous ne voulez plus qu’il continue.

## Ajouter des fichiers

Touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier apparaît au-dessus du champ de message et × permet de le retirer. Un message peut contenir uniquement des fichiers.

- Les images (PNG, JPEG, GIF, WebP) de 5 Mo maximum sont envoyées au modèle sous forme d’images.
- Les PDF, fichiers texte, feuilles de calcul (CSV) et fichiers Office de 10 Mo maximum : The Machine les lit et peut les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine, chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés après une journée. Une nouvelle tâche peut aussi contenir des fichiers, depuis **Nouvelle tâche** (voir [Créer une tâche soi-même](cards.md#make-one-yourself)).
