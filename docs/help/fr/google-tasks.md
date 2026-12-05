---
title: Google Tasks
area: connections
summary: Importez vos tâches Google Tasks en cours dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée d’un côté l’est aussi de l’autre.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 9f64aef6d942ab94
---
## Déplacer vos tâches

Connectez Google Tasks pour importer les tâches en cours de vos listes, avec leur titre et leur date d’échéance. Chaque tâche est classée dans Travail ou Personnel selon son sujet, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante, et sa fiche affiche **Professionnel et personnel**. Les tâches terminées récemment sont conservées pour fournir du contexte et ne deviennent pas des tâches.

Déplacez une tâche d’une liste à l’autre, et la tâche associée change aussi de catégorie. Google Tasks n’est jamais partagé avec un Fleet Travail.

L’importation de listes volumineuses peut nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles qui sont à échéance aujourd’hui ou en retard depuis peu sont importées au moment opportun. Une tâche créée à partir d’un message Gmail renvoie vers ce message. Si la conversation contient déjà une tâche en cours associée à la même adresse Gmail, la tâche vient s’y ajouter.

## Synchronisation

- Une tâche marquée comme terminée dans Google Tasks clôt la tâche correspondante ici. **Annuler** la rétablit.
- La réouverture d’une tâche dans Google Tasks peut aussi rouvrir la tâche correspondante ici. Les modifications du titre ou de la date d’échéance d’une tâche en cours sont également répercutées ici.
- Si vous déplacez une tâche à une date ultérieure, sa tâche correspondante est mise en attente jusqu’à cette date. Si vous la déplacez à aujourd’hui ou à une date antérieure, la tâche mise en attente réapparaît. Une tâche avec un envoi programmé conserve son heure d’envoi.
- Si vous supprimez l’une de vos tâches dans Google Tasks, le lien est supprimé et la tâche reste ici.

## Vos tâches dans Google Tasks

Vos tâches dans **Pour vous** apparaissent aussi dans Google Tasks, avec leur date d’échéance et un lien vers la tâche dans les notes : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore déterminée est classée dans Travail, puis déplacée une fois sa catégorie connue.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée à la date à laquelle elle réapparaît. Quand elle attend une réponse, sa copie reçoit la mention « En attente d’une réponse » dans ses notes et est déplacée à la date de la relance. La date d’échéance de la tâche reste indiquée dans les notes sous « Échéance ». Dans **Pour vous**, seules les tâches ajoutées par votre Machine sont synchronisées.

Le contenu des messages de la tâche reste ici. Si vous déplacez une copie dans une autre liste, le lien est conservé tant que les notes contiennent ce lien.

- Marquer une tâche comme terminée ou comme pas nécessaire ici la termine dans Google Tasks, y compris si vous la terminez vous-même. **Annuler** la rouvre dans Google Tasks. Rien n’est supprimé dans Google Tasks.
- Si vous supprimez une copie dans Google Tasks, la tâche correspondante est marquée comme pas nécessaire ici. Vous pouvez **Annuler** cette action.
- Une tâche terminée dans Google Tasks clôt la tâche correspondante ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Google Tasks et Todoist, ou deux comptes Google Tasks), chacune reçoit toutes les tâches. Terminer une tâche dans une application la clôt ici, ainsi que ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continueront d’être importées. Si vous réactivez l’option, seules les tâches que vous choisirez à partir de ce moment seront envoyées dans Google Tasks.

## Connecter Google Tasks

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Google Tasks, puis **Se connecter avec Google** et autorisez l’accès à vos tâches. Google vous le demande séparément, uniquement lorsque vous ajoutez Google Tasks. Votre première connexion à Google n’inclut jamais cette autorisation. Si vous refusez, rien d’autre ne change : Gmail et Agenda restent connectés comme avant. Si vous hébergez The Machine vous-même, associez-la d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Google Tasks, puis **Détails** et **Déconnecter**. Seul l’accès à vos tâches est supprimé : Gmail et Agenda restent connectés. Les tâches déjà importées restent ici, et vos listes Google Tasks ne changent pas.
