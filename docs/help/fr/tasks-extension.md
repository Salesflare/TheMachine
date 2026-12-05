---
title: The Machine: Tasks
area: connections
summary: Une extension de navigateur qui ajoute The Machine à vos tâches dans Todoist, Microsoft To Do et Google Tasks sur le Web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: a869d7ef654eb330
---
## Ce qu’elle fait

Dans Todoist, Microsoft To Do et Google Tasks sur le Web, elle ajoute un petit bouton à vos tâches :

- **The Machine** sur une tâche qui est une tâche de votre Machine. Le bouton ouvre cette tâche, avec son brouillon, les éléments trouvés et **Faire**.
- **Confier à The Machine** sur l’une de vos tâches qui n’est pas encore une tâche. Votre Machine l’ajoute comme tâche et la prépare, comme une tâche dont l’échéance approche.

Rien n’est envoyé ni fait automatiquement. Vous approuvez toujours chaque étape dans votre Machine.

La tâche ouverte comporte aussi un bouton en bas à droite. Dans Microsoft To Do, c’est le seul bouton ajouté.

L’extension fonctionne avec les applications de tâches auxquelles vous l’avez connectée : [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou Google Tasks. Aucune tâche que votre Machine n’a pas encore importée n’a de bouton. Réessayez quelques minutes après l’avoir ajoutée.

## Ce qu’elle lit

Uniquement les identifiants des tâches affichées sur ces pages et l’adresse de la tâche ouverte. Elle ne lit jamais le titre d’une tâche, ses notes ni aucun autre élément de la page. Elle envoie les identifiants uniquement à votre Machine et mémorise seulement à quelle Machine elle est connectée.

C’est une extension distincte de [Historique de navigation](browser.md) et elle ne demande aucun accès à votre historique.

## La connecter

1. Installez The Machine: Tasks dans Chrome ou Edge. La page des paramètres de l’extension s’ouvre.
2. Connectez-vous à votre Machine dans le même navigateur.
3. Saisissez l’adresse de votre Machine, puis cliquez sur **Connecter**.

Une Machine installée sur votre ordinateur doit avoir une adresse `https`. Lorsque vous la connectez, l’extension demande l’autorisation d’accéder à cette adresse.

Pour arrêter, cliquez sur **Déconnecter** dans les paramètres de l’extension ou supprimez l’extension.

## Avant sa mise en ligne dans la boutique

Téléchargez `the-machine-tasks-extension-<version>.zip` depuis la dernière version publiée sur [GitHub](https://github.com/Salesflare/TheMachine/releases), puis décompressez-le. Ouvrez `chrome://extensions` (dans Edge, `edge://extensions`), activez le mode développeur, cliquez sur « Charger l’extension non empaquetée », puis sélectionnez le dossier décompressé.
