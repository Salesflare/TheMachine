---
title: The Machine: Tasks
area: connections
summary: Une extension de navigateur qui ajoute The Machine à vos tâches dans Todoist, Microsoft To Do et Google Tasks sur le Web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 5675de61e08da0d6
---
## Fonctionnement

Dans Todoist, Microsoft To Do et Google Tasks sur le Web, l’extension affiche le statut de votre Machine sur la ligne de la tâche, à côté de sa date, ainsi que dans les détails de la tâche ouverte :

- Un statut comme **Brouillon prêt**, **Attend votre réponse** ou **En attente de leur réponse**. Sélectionnez-le pour consulter le brouillon, le résultat ou la question sans quitter la liste.
- **Transmettre à The Machine** sur l’une de vos tâches personnelles qui n’est pas encore une tâche à faire. Votre Machine l’ajoute comme tâche et la prépare, comme une tâche avec une échéance.

Lisez le brouillon jusqu’au bout, en faisant défiler la page si nécessaire, pour activer **Envoyer**. Sélectionnez **Faire** pour commencer le travail lorsque l’option est proposée. **Modifier** ouvre la tâche sur votre Machine, où vous pouvez répondre aux questions, modifier les brouillons et consulter les étapes qui nécessitent plus d’espace.

Sélectionnez **Mettre en attente** pour choisir quand la tâche réapparaîtra, ou **Pas nécessaire** pour l’écarter, avec **Annuler**. Appuyez sur Échap ou cliquez à l’extérieur pour fermer la fenêtre contextuelle.

Lorsque l’extension est connectée, le statut remplace la ligne **Ouvrir dans The Machine** dans les notes de la tâche. Sans l’extension, le lien ouvre toujours la tâche. Les anciennes copies sont supprimées lors de la synchronisation. Vos notes personnelles restent intactes.

L’extension fonctionne avec les applications de tâches auxquelles vous vous êtes connecté : [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou [Google Tasks](google-tasks.md). Une tâche que votre Machine n’a pas encore importée n’a pas de bouton. Réessayez quelques minutes après l’avoir ajoutée.

## Données consultées

L’extension envoie uniquement les identifiants des tâches à votre Machine. Elle repère le lien et l’ancien marqueur dans les notes affichées sur la page pour les masquer localement. Elle n’envoie ni vos notes ni les titres de vos tâches depuis ces sites, et ne conserve que la connexion à votre Machine.

C’est une extension distincte de [Historique de navigation](browser.md), et elle ne demande aucun accès à votre historique.

## Connexion

1. Ajoutez [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) depuis le Chrome Web Store. Edge, Brave et Arc permettent aussi de l’installer depuis cette boutique. La page des paramètres de l’extension s’ouvre.
2. Connectez-vous à votre Machine dans le même navigateur.
3. Saisissez l’adresse de votre Machine et sélectionnez **Connecter**.

Une Machine installée sur votre propre ordinateur nécessite une adresse `https`. L’extension demande l’autorisation d’accéder à cette adresse lors de la connexion.

Pour arrêter, sélectionnez **Déconnecter** sur la page des paramètres de l’extension ou supprimez l’extension.

Vous l’avez installée manuellement depuis un fichier zip avant qu’elle soit disponible dans la boutique ? Supprimez cette copie et installez celle de la boutique. Seule cette dernière se met à jour automatiquement.
