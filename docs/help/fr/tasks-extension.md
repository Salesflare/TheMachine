---
title: The Machine: Tasks
area: connections
summary: Une extension de navigateur qui ajoute The Machine à vos tâches dans Todoist, Microsoft To Do et Google Tasks sur le Web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 9e3f0b449d2eed4e
---
## Ce qu’elle fait

Dans Todoist, Microsoft To Do et Google Tasks sur le Web, l’extension affiche le statut de votre Machine sur la ligne de la tâche, à côté de son échéance, et dans les détails de la tâche ouverte :

- Un statut comme **Brouillon prêt**, **Réponse attendue** ou **En attente de leur réponse**. Sélectionnez-le pour voir le brouillon, le résultat ou la question sans quitter la liste.
- **Transmettre à The Machine** sur l’une de vos tâches qui n’est pas encore une tâche à faire. Votre Machine l’ajoute comme tâche à faire et la prépare, comme une tâche arrivée à échéance.

Lisez le brouillon, jusqu’à la fin si nécessaire, pour activer **Envoyer**. Utilisez **Faire** pour commencer le travail quand cette option est proposée. **Modifier** ouvre la tâche à faire sur votre Machine, où vous pouvez répondre aux questions, modifier les brouillons et examiner les étapes qui nécessitent un affichage plus grand.

Utilisez **Mettre en attente** pour choisir quand elle réapparaît, ou **Pas nécessaire** pour l’écarter, avec **Annuler**. Appuyez sur Échap ou cliquez à l’extérieur pour fermer la fenêtre contextuelle.

Lorsque l’extension est connectée, le statut remplace la ligne **Ouvrir dans The Machine** dans les notes de la tâche. Sans l’extension, le lien ouvre toujours la tâche à faire. Les anciennes copies sont supprimées au fil de la synchronisation. Vos propres notes restent intactes.

L’extension fonctionne avec les applications de tâches que vous avez connectées : [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou [Google Tasks](google-tasks.md). Une tâche que votre Machine n’a pas encore ajoutée ne comporte aucun bouton. Réessayez quelques minutes après l’avoir ajoutée.

## Ce qu’elle lit

L’extension n’envoie que les ID des tâches à votre Machine. Elle repère le lien et l’ancien marqueur dans les notes affichées sur la page pour les masquer localement. Elle n’envoie ni vos notes ni les titres des tâches depuis ces sites, et conserve uniquement sa connexion à votre Machine.

C’est une extension distincte de [Historique de navigation](browser.md), et elle ne demande aucun accès à votre historique.

## La connecter

1. Ajoutez [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) depuis le Chrome Web Store. Edge, Brave et Arc l’installent aussi depuis cette page. La page des paramètres de l’extension s’ouvre.
2. Connectez-vous à votre Machine dans le même navigateur.
3. Saisissez l’adresse de votre Machine et cliquez sur **Connecter**.

Une Machine installée sur votre ordinateur a besoin d’une adresse `https`. L’extension demande l’autorisation d’accéder à cette adresse lors de la connexion.

Pour arrêter, cliquez sur **Déconnecter** dans la page des paramètres de l’extension, ou supprimez l’extension.

Vous l’avez installée manuellement depuis un fichier zip avant sa publication dans la boutique ? Supprimez cette copie et installez celle de la boutique. Seule la version de la boutique se met à jour automatiquement.
