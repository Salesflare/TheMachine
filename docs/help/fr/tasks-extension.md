---
title: The Machine: Tasks
area: connections
summary: Une extension de navigateur qui ajoute The Machine à vos tâches dans Todoist, Microsoft To Do et Google Tasks sur le Web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: c1d81dfe47bea020
---
## Fonctionnement

Dans Todoist, Microsoft To Do et Google Tasks sur le Web, l’extension ajoute un petit bouton à vos tâches :

- **The Machine** sur une tâche qui figure déjà parmi les tâches de votre Machine. Le bouton ouvre cette tâche avec son brouillon, les éléments trouvés et **Faire**.
- **Confier à The Machine** sur l’une de vos tâches qui n’est pas encore une tâche de votre Machine. Votre Machine l’ajoute comme tâche et la prépare, comme une tâche arrivée à échéance.

Rien n’est envoyé ni effectué automatiquement. Vous validez toujours chaque étape sur votre Machine.

Dans Microsoft To Do, le bouton s’affiche pour la tâche ouverte.

L’extension fonctionne avec les applications de tâches que vous avez connectées : [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou Google Tasks. Une tâche que votre Machine n’a pas encore importée n’affiche aucun bouton. Réessayez quelques minutes après l’avoir ajoutée.

## Données consultées

L’extension consulte uniquement les identifiants des tâches sur ces pages et l’adresse de la tâche ouverte. Elle ne consulte jamais le titre d’une tâche, ses notes ni aucun autre élément de la page. Elle envoie les identifiants uniquement à votre Machine et ne conserve que l’identité de la Machine à laquelle elle est connectée.

C’est une extension distincte de [Historique de navigation](browser.md), et elle ne demande aucun accès à votre historique.

## Connexion

1. Installez The Machine: Tasks dans Chrome ou Edge. Sa page de paramètres s’ouvre.
2. Connectez-vous à votre Machine dans le même navigateur.
3. Saisissez l’adresse de votre Machine et cliquez sur **Connecter**.

Une Machine installée sur votre ordinateur nécessite une adresse `https`. L’extension demande l’autorisation d’accéder à cette adresse lors de la connexion.

Pour arrêter l’extension, cliquez sur **Déconnecter** dans sa page de paramètres, ou supprimez-la.

## Avant sa disponibilité dans la boutique

Téléchargez `the-machine-tasks-extension-<version>.zip` depuis la dernière version publiée sur [GitHub](https://github.com/Salesflare/TheMachine/releases), puis décompressez le fichier. Ouvrez `chrome://extensions` (dans Edge, `edge://extensions`), activez le mode développeur, cliquez sur Charger l’extension non empaquetée, puis sélectionnez le dossier décompressé.
