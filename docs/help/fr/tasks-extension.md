---
title: The Machine: Tasks
area: connections
summary: Une extension de navigateur qui ajoute The Machine à vos tâches dans Todoist, Microsoft To Do et Google Tasks sur le Web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: dbb692edd935ef3e
---
## Ce qu’elle fait

Dans Todoist, Microsoft To Do et Google Tasks sur le Web, elle ajoute un petit bouton à vos tâches :

- **The Machine** sur une tâche déjà enregistrée comme tâche dans votre Machine. Le bouton ouvre cette tâche avec son brouillon, les éléments trouvés et **Faire**.
- **Confier à The Machine** sur l’une de vos tâches qui n’est pas encore une tâche dans votre Machine. Votre Machine l’ajoute comme tâche et la prépare, comme une tâche arrivant à échéance.

Rien n’est envoyé ni exécuté automatiquement. Vous approuvez toujours chaque étape dans votre Machine.

La tâche ouverte affiche aussi un bouton en bas à droite. Dans Microsoft To Do, c’est le seul bouton.

L’extension fonctionne avec les applications de tâches que vous avez connectées : [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou [Google Tasks](google-tasks.md). Une tâche que votre Machine n’a pas encore importée n’a pas de bouton. Réessayez quelques minutes après l’avoir ajoutée.

## Ce qu’elle lit

Uniquement les identifiants des tâches sur ces pages et l’adresse de la tâche ouverte. Jamais le titre d’une tâche, ses notes ou tout autre élément de la page. Elle n’envoie les identifiants qu’à votre Machine et ne mémorise que la Machine à laquelle elle est connectée.

C’est une extension distincte de [Historique de navigation](browser.md), et elle ne demande pas l’accès à votre historique.

## Connecter l’extension

1. Ajoutez [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) depuis le Chrome Web Store. Edge, Brave et Arc l’installent également depuis cette page. Sa page de paramètres s’ouvre.
2. Connectez-vous à votre Machine dans le même navigateur.
3. Saisissez l’adresse de votre Machine et cliquez sur **Connecter**.

Pour une Machine installée sur votre ordinateur, l’adresse doit être de type `https`. L’extension demande l’autorisation d’accéder à cette adresse au moment de la connexion.

Pour arrêter, cliquez sur **Déconnecter** dans la page de paramètres de l’extension, ou supprimez l’extension.

Vous l’avez installée manuellement depuis un fichier zip avant sa publication dans le store ? Supprimez cette version et installez celle du store. Seule la version du store se met à jour automatiquement.
