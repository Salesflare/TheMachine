---
title: The Machine: Tasks
area: connections
summary: Une extension de navigateur qui ajoute The Machine à vos tâches dans Todoist, Microsoft To Do et Google Tasks sur le Web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 73d63f0fbdb08c83
---
## Fonctionnement

Dans Todoist, Microsoft To Do et Google Tasks sur le Web, un petit bouton s’ajoute à vos tâches :

- **The Machine** sur une tâche qui est une tâche de votre Machine. Le bouton ouvre cette tâche, avec son brouillon, les éléments trouvés et **Faire**.
- **Transmettre à The Machine** sur l’une de vos tâches qui n’est pas encore une tâche. Votre Machine la prend en charge, la transforme en tâche et la prépare, comme une tâche qui arrive à échéance.

Rien n’est envoyé ni fait automatiquement. Vous approuvez toujours chaque étape dans votre Machine.

La tâche ouverte affiche aussi un bouton en bas à droite. Dans Microsoft To Do, seul ce bouton est disponible.

L’extension fonctionne avec les applications de gestion des tâches que vous avez connectées : [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou Google Tasks. Une tâche que votre Machine n’a pas encore importée n’affiche aucun bouton. Réessayez quelques minutes après l’avoir ajoutée.

## Données consultées

L’extension consulte uniquement les identifiants des tâches sur ces pages et l’adresse de la tâche ouverte. Elle ne consulte jamais le titre d’une tâche, ses notes ni aucun autre élément de la page. Elle envoie les identifiants uniquement à votre Machine et ne conserve que l’identité de la Machine à laquelle elle est connectée.

C’est une extension distincte de [Historique de navigation](browser.md), et elle ne demande pas l’accès à votre historique.

## Connecter l’extension

1. Ajoutez [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) depuis le Chrome Web Store. Edge, Brave et Arc l’installent également depuis le Chrome Web Store. La page des paramètres de l’extension s’ouvre.
2. Connectez-vous à votre Machine dans le même navigateur.
3. Saisissez l’adresse de votre Machine, puis cliquez sur **Connecter**.

Une Machine installée sur votre ordinateur nécessite une adresse `https`. L’extension demande l’autorisation d’accéder à cette adresse lors de la connexion.

Pour arrêter, cliquez sur **Déconnecter** dans les paramètres de l’extension ou supprimez l’extension.

Vous l’avez installée manuellement depuis un fichier ZIP avant sa mise en ligne sur le Store ? Supprimez cette copie et installez celle du Store : seule cette dernière se met à jour automatiquement.
