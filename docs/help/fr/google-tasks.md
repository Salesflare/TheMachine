---
title: Google Tasks
area: connections
summary: Importez vos tâches ouvertes de Google Tasks dans The Machine et retrouvez-les aussi ici. Une tâche terminée dans l’un ou l’autre est terminée dans les deux.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 56311b234b9af683
---
## Déplacer vos tâches

Connectez Google Tasks pour importer les tâches ouvertes de vos listes. Leurs titres et dates d’échéance sont conservés. Chaque tâche est classée dans Professionnel ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Professionnel - The Machine** ou **Personnel - The Machine** va dans la catégorie correspondante et sa carte affiche **Professionnel et personnel**. Les tâches terminées récemment sont conservées pour référence, mais ne deviennent pas des tâches à faire.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche à faire correspondante. Google Tasks n’est jamais partagé avec une Fleet Travail.

Les grandes listes peuvent nécessiter plusieurs cycles d’importation. **Activité** indique le nombre de tâches à faire importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles dont l’échéance est aujourd’hui ou dépassée depuis peu sont importées au fur et à mesure. Une tâche créée à partir d’un e-mail Gmail renvoie vers celui-ci. Si cette conversation contient déjà une tâche à faire ouverte provenant de la même adresse Gmail, la tâche s’y ajoute.

## Ce qui reste synchronisé

- Terminer une tâche dans Google Tasks clôture la tâche à faire ici. **Annuler** la rétablit.
- Rouvrir une tâche dans Google Tasks peut aussi rouvrir la tâche à faire ici. Les changements de titre ou de date d’échéance d’une tâche ouverte sont également répercutés ici.
- Déplacer une tâche à une date ultérieure met sa tâche à faire en attente jusqu’à cette date. La déplacer à aujourd’hui ou à une date antérieure réactive une tâche à faire en attente. Une tâche à faire avec un Envoyer plus tard conserve son heure.
- Supprimer l’une de vos tâches dans Google Tasks met fin au lien, mais laisse la tâche à faire ici.

## Vos tâches à faire dans Google Tasks

Vos tâches à faire ouvertes apparaissent aussi dans Google Tasks, y compris celles en attente et celles qui attendent une réponse, avec leur date d’échéance et un lien vers la tâche à faire dans les notes de la tâche : les tâches Personnel dans une liste appelée **Personnel - The Machine**, et les tâches Professionnel dans **Professionnel - The Machine**. Vous pouvez renommer ces listes. Une tâche à faire dont la catégorie n’est pas encore certaine va dans Professionnel, puis est déplacée une fois sa catégorie connue.

Quand vous mettez une tâche à faire en attente, sa copie reste ouverte et est déplacée à la date de sa réactivation. Quand elle attend une réponse, la copie reçoit la mention « En attente d’autres personnes » dans ses notes et est déplacée à la date prévue pour le suivi. La date d’échéance de la tâche à faire reste indiquée dans les notes sous « Échéance ». Dans **Pour vous**, seules les tâches ajoutées par votre Machine apparaissent.

Une tâche à faire qui semble terminée est cochée dans Google Tasks et rouverte si elle revient. Un nouveau titre modifié ici est aussi appliqué à sa copie, sauf si vous avez changé le titre dans Google Tasks entre-temps. Dans ce cas, votre titre est conservé.

Les messages associés à la tâche à faire restent ici. Déplacer une copie vers une autre liste conserve le lien, à condition que ses notes le contiennent toujours.

- Marquer une tâche à faire comme terminée ou Pas nécessaire ici termine la tâche dans Google Tasks, y compris vos propres tâches quand vous les clôturez vous-même. **Annuler** la rouvre dans Google Tasks. Aucune tâche n’est supprimée dans Google Tasks.
- Supprimer une copie dans Google Tasks clôture sa tâche à faire ici avec le statut Pas nécessaire, et **Annuler** permet de la rétablir.
- Terminer une tâche dans Google Tasks clôture sa tâche à faire ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées, comme Google Tasks et Todoist ou deux comptes Google Tasks, chacune reçoit toutes vos tâches à faire. Terminer une tâche dans une application clôture la tâche à faire ici et ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez l’option, seules les tâches que vous choisissez à partir de ce moment seront envoyées à Google Tasks.

## Connecter Google Tasks

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Google Tasks, puis **Se connecter avec Google** et autorisez l’accès à vos tâches. Google vous demande cette autorisation séparément, uniquement lorsque vous ajoutez Google Tasks. Elle n’est jamais incluse lors de votre première connexion à Google. Si vous refusez, rien d’autre ne change : Gmail et Agenda restent connectés comme avant. Si vous utilisez The Machine vous-même, associez-la d’abord à votre compte.

## Supprimer Google Tasks

Dans **Connexions**, ouvrez Google Tasks, puis **Détails** et **Déconnecter**. Seul l’accès à vos tâches est supprimé : Gmail et Agenda restent connectés. Les tâches à faire déjà importées restent ici et vos listes Google Tasks ne changent pas.
