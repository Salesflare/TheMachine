---
title: Chat d’une tâche
area: cards
summary: Posez des questions sur une tâche ou modifiez son brouillon dans le chat qui lui est associé.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, machine/learning/corrections.py
order: 4
translated: c108c2e81deb587d
---
## Ouvrir le chat

Sélectionnez **Chat** sur la tâche ou choisissez-la dans la liste de la barre latérale. Cliquez ou appuyez sur le titre pour le modifier.

Une tâche qui propose un choix pour chaque élément, comme **Garder** ou **Résilier** pour chaque abonnement, affiche aussi ces choix dans son chat.

## E-mails dans le chat

Chaque e-mail n’affiche que son nouveau contenu. Les messages précédents qu’il cite sont repliés sous **Messages précédents**. **Lire le fil** ouvre les e-mails en entier.

## Ce qu’elle a fait

Pendant qu’elle travaille, des points de saisie s’affichent dans le chat et **Arrêter** remplace le bouton d’envoi. Si la réponse prend du temps, la durée écoulée s’affiche à côté des points, ainsi que la raison de l’attente lorsque l’IA est occupée. Quand elle utilise le navigateur, une petite capture de la page s’affiche aussi.

Les actions de chaque exécution s’affichent sur une seule ligne discrète, avec un compteur, par exemple « 12 éléments vérifiés ». Ouvrez la ligne pour voir chaque type d’étape une seule fois, avec son nombre d’occurrences : « Navigation sur example.com · 7 ». Le nom du site s’affiche, jamais l’adresse, une commande ou un fichier.

Avec Claude Code, les étapes ne s’affichent pas dans le chat pendant qu’elle travaille. La dernière étape s’affiche plutôt à côté des points de saisie, par exemple « Lecture des e-mails ».

Quand elle s’est arrêtée pour vous poser une question, celle-ci s’affiche aussi sur une ligne discrète, par exemple « Question : l’envoyer aujourd’hui ou lundi ? ». Votre message en dessous n’affiche que votre réponse.

Les mises en attente successives provenant de Todoist, TickTick, Microsoft To Do ou Google Tasks s’affichent sur une seule ligne dans le chat. Ouvrez-la pour voir l’heure et la source de chacune.

## Que demander

Avant que vous écriviez, le chat peut proposer jusqu’à trois suggestions inspirées de cette tâche, comme « Proposer mardi à 10 h à la place ». Touchez-en une pour l’ajouter au champ de message, puis envoyez-la ou modifiez-la. Si aucune suggestion ne convient, le chat n’en propose pas.

- Pour parler du fil, des personnes ou du contexte : « Qu’ont-ils demandé la dernière fois ? »
- Pour modifier le brouillon : « Raccourcis-le » ou « Mentionne la nouvelle date ».

Une question reçoit une réponse sans modifier le brouillon. Pour envoyer un message, utilisez les boutons de la tâche : le chat n’envoie jamais de brouillon dans la même réponse que celle qui l’a rédigé. Une modification demandée qui ne touche personne d’autre, comme la mise au propre d’un document, est effectuée tout de suite, sans confirmation supplémentaire. Tout ce qui dépasse votre demande attend votre accord. Une tâche comportant plusieurs étapes reste ouverte tant qu’elles ne sont pas toutes terminées.

Si votre Machine a déjà répondu au même e-mail depuis le même compte aux mêmes personnes, y compris en Cc et Cci, **Déjà répondu** indique quand la réponse a été envoyée. Ouvrez le lien pour consulter la tâche précédente. Vous pouvez toujours envoyer un suivi. Une simple correspondance d’objet ne déclenche jamais cette note.

Choisissez **Annuler** à côté de **En attente d’envoi** pour arrêter l’envoi d’un message approuvé. Il reste dans la tâche sous forme de brouillon. Choisissez **Modifier** pour le rouvrir. Une fois que le message affiche **Envoi…**, il est trop tard pour l’annuler ici.

Quand vous répondez à un fil Outlook et le mettez en attente, la tâche affiche **Envoi…** et **Vérification de l’envoi…** pendant qu’Outlook confirme la réponse. Vous ne pouvez pas modifier la réponse pendant la vérification. Si Outlook ne peut pas la confirmer, le fil n’est pas mis en attente. Vérifiez dans Outlook avant de réessayer.

Sur ordinateur, appuyez sur Entrée ou Ctrl+Entrée (Cmd+Entrée sur Mac) pour envoyer le message, et sur Maj+Entrée pour passer à la ligne. Sur téléphone, utilisez le bouton d’envoi.

## En cas de problème

Signalez-le dans le chat, par exemple : « Ce n’est pas le PDG » ou « Cette personne a quitté l’entreprise ». The Machine corrige l’information à la source : un rôle, une entreprise, un titre, l’étape d’un projet, le projet de la tâche ou une règle qu’elle a apprise. Le chat indique ce qui a changé, par exemple : « Corrigé : le rôle de Sam est responsable des ventes, d’après sa signature d’e-mail », avec **Annuler**. L’action Annuler rétablit l’ancienne valeur, sauf si elle a changé entre-temps.

Les autres brouillons fondés sur la mauvaise valeur sont de nouveau rédigés, un par un. Leur chat affiche **Nouvelle rédaction du brouillon après une correction**. Les brouillons que vous avez modifiés ou approuvés, ainsi que ceux en cours d’envoi, restent inchangés. La réponse indique combien il y en a dans chaque cas.

Sur une page GBrain, seule la section de The Machine est modifiée. Ce que vous avez écrit reste tel quel. Quand elle ne peut pas déterminer la source d’une information, elle apprend plutôt à partir de votre note.

## Modèle et réflexion

Sous le champ de message, le chat affiche son modèle et son niveau de réflexion, par exemple « GPT-6.2 Sol » et « Réflexion faible ». Touchez l’un ou l’autre pour en choisir un autre pour ce chat uniquement. Les nouveaux chats utilisent les paramètres définis dans **Paramètres**, sous **Modèle** (voir [Modèle](model.md)).

**Rapide**, à la fin du menu des modèles, permet aux chats de tâches de répondre plus vite, pour environ deux fois le coût (ou deux fois la consommation de votre forfait). Cette option concerne les messages que vous envoyez et l’action Faire, dans tous vos chats de tâches, jamais le travail en arrière-plan. Elle est désactivée par défaut et grisée pour les modèles qui ne la prennent pas en charge.

## Arrêter une réponse

Pendant la rédaction d’une réponse, le bouton d’envoi devient **Arrêter**. Cette action met immédiatement fin à la rédaction et conserve le texte écrit jusque-là, marqué **Arrêté**. Envoyez un nouveau message pour continuer ou touchez **Réessayer**.

Si le service d’IA est surchargé ou cesse brièvement de répondre, le chat indique pourquoi, puis reprend tout seul. Vous pouvez toujours appuyer sur **Arrêter** si vous ne voulez plus qu’il continue.

## Ajouter des fichiers

Touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le chat. Chaque fichier s’affiche au-dessus du champ de message. Touchez × pour le retirer. Un message peut contenir uniquement des fichiers.

- Les images (PNG, JPEG, GIF, WebP) de 5 Mo maximum sont transmises au modèle sous forme d’images.
- Les PDF, fichiers texte, tableurs (CSV) et fichiers Office de 10 Mo maximum : The Machine les lit et peut les joindre à un brouillon.
- Jusqu’à 5 fichiers par message.

Les fichiers restent sur votre Machine, chiffrés comme vos messages. Les fichiers que vous ajoutez sans jamais les envoyer sont supprimés au bout d’un jour. Vous pouvez aussi joindre des fichiers à une nouvelle tâche depuis **Nouvelle tâche** (voir [Créer une tâche vous-même](cards.md#make-one-yourself)).
