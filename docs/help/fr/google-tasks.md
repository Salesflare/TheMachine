---
title: Google Tasks
area: connections
summary: Importez vos tâches Google Tasks ouvertes dans The Machine et retrouvez-y aussi vos tâches à faire. Une tâche terminée dans l’un ou l’autre est terminée dans les deux.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b02c4e22d47cc0d1
---
## Déplacer vos tâches

Connectez Google Tasks pour importer les tâches ouvertes de vos listes. Leurs titres et leurs échéances sont importés avec elles. Chaque tâche est classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche ajoutée dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante, et sa carte affiche **Professionnel et personnel**. Les tâches terminées récemment sont conservées pour référence, mais ne deviennent pas des tâches à faire.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche à faire correspondante. Google Tasks n’est jamais partagé avec une Fleet Travail.

L’importation des grandes listes peut nécessiter plusieurs passages. **Activité** indique le nombre de tâches à faire importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles dont l’échéance est aujourd’hui ou qui sont en retard depuis peu sont importées au fur et à mesure. Une tâche créée à partir d’un e-mail Gmail renvoie vers celui-ci. Si cette conversation comporte déjà une tâche à faire ouverte provenant de la même adresse Gmail, la tâche la rejoint.

## Éléments synchronisés

- Une tâche marquée comme terminée dans Google Tasks clôture la tâche à faire ici. **Annuler** la rétablit.
- La réouverture d’une tâche dans Google Tasks peut aussi rouvrir la tâche à faire ici. Les modifications apportées au titre ou à l’échéance d’une tâche ouverte sont également répercutées ici.
- La suppression d’une de vos tâches dans Google Tasks met fin au lien et conserve la tâche à faire ici.

## Vos tâches à faire dans Google Tasks

Vos tâches à faire dans **Pour vous** apparaissent aussi dans Google Tasks, avec leur échéance et un lien vers la tâche à faire dans les notes de la tâche : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche à faire dont la catégorie n’est pas encore certaine est classée dans Travail, puis déplacée lorsque sa catégorie est connue.

Le contenu des messages associés à la tâche à faire reste ici. Déplacer une copie dans une autre liste conserve le lien, tant que les notes de la copie le contiennent.

- Marquer une tâche comme **Fait** ou **Pas nécessaire** ici termine la tâche dans Google Tasks, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre là-bas. Rien n’est supprimé dans Google Tasks.
- Supprimer une copie dans Google Tasks clôture la tâche à faire ici en la marquant **Pas nécessaire**. Vous pouvez **Annuler** cette action.
- Marquer une tâche comme terminée dans Google Tasks clôture la tâche à faire correspondante ici, comme pour vos propres tâches.

Si plusieurs applications de gestion des tâches sont connectées (Google Tasks et Todoist, ou deux comptes Google Tasks), chacune reçoit toutes vos tâches à faire. Une tâche terminée dans une application clôture la tâche à faire ici, ainsi que ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continueront d’être importées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment seront envoyées dans Google Tasks.

## Connecter Google Tasks

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Google Tasks, puis **Se connecter avec Google** et autorisez l’accès à vos tâches. Google vous le demande directement, uniquement lorsque vous ajoutez Google Tasks. Cette autorisation n’est jamais incluse lors de votre première connexion à Google. Si vous refusez, rien d’autre ne change : Gmail et Agenda restent connectés comme avant. Si vous gérez The Machine vous-même, associez-la d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Google Tasks, puis **Détails** et **Déconnecter**. Seul l’accès à vos tâches est supprimé : Gmail et Agenda restent connectés. Les tâches à faire déjà importées restent ici et vos listes Google Tasks ne changent pas.
