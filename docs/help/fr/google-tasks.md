---
title: Google Tasks
area: connections
summary: Importez vos tâches ouvertes de Google Tasks dans The Machine et retrouvez aussi vos tâches à faire dans Google Tasks. Une tâche terminée dans l’un des deux services est terminée dans l’autre.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b095632d297baaa2
---
## Transférer vos tâches

Connectez Google Tasks pour importer les tâches ouvertes de vos listes. Leurs titres et leurs échéances sont également importés. Chaque tâche est classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans cette catégorie, et sa carte affiche **Professionnel et personnel**. Les tâches terminées récemment sont conservées pour le contexte, mais ne deviennent pas des tâches à faire.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche à faire correspondante. Google Tasks n’est jamais partagé avec une Fleet Travail.

Les grandes listes peuvent nécessiter plusieurs passages. **Activité** indique le nombre de tâches à faire importées une fois l’importation terminée. Ensuite, les nouvelles tâches ainsi que celles qui arrivent à échéance aujourd’hui ou dont l’échéance est récemment dépassée sont importées au moment opportun. Une tâche créée à partir d’un message Gmail renvoie vers celui-ci. Si la conversation contient déjà une tâche à faire ouverte provenant de la même adresse Gmail, la tâche s’y ajoute.

## Ce qui reste synchronisé

- Une tâche terminée dans Google Tasks clôture la tâche à faire ici. **Annuler** la rétablit.
- La réouverture d’une tâche dans Google Tasks peut aussi rouvrir la tâche à faire ici. Les modifications du titre ou de l’échéance d’une tâche ouverte sont également répercutées ici.
- Si vous déplacez une tâche à un jour ultérieur, sa tâche à faire est mise en attente jusqu’à cette date. Si vous la déplacez à aujourd’hui ou à une date antérieure, la tâche à faire mise en attente réapparaît. Une tâche à faire avec un envoi programmé conserve son heure.
- Si vous supprimez l’une de vos tâches dans Google Tasks, le lien est rompu et la tâche à faire reste ici.

## Vos tâches à faire dans Google Tasks

Vos tâches à faire ouvertes apparaissent aussi dans Google Tasks, y compris celles mises en attente ou qui attendent une réponse. Elles sont accompagnées de leur échéance et d’un lien vers la tâche à faire dans les notes de la tâche : les tâches personnelles dans une liste appelée **Personnel - The Machine**, les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche à faire dont la catégorie n’est pas encore déterminée est classée dans Travail, puis déplacée une fois sa catégorie connue.

Les copies suivent le même ordre que vos tâches à faire dans The Machine : celles qui nécessitent votre attention d’abord, puis celles en attente d’une réponse, puis celles mises en attente, avec la date à laquelle elles réapparaissent. Si vous faites glisser une copie ailleurs, elle y reste jusqu’à ce que l’ordre change dans The Machine.

Quand vous mettez une tâche à faire en attente, sa copie reste ouverte et est déplacée au jour de son retour. Quand elle attend une réponse, une ligne « En attente d’une réponse » est ajoutée à ses notes et sa copie est déplacée à la date prévue pour la relance. L’échéance de la tâche à faire reste indiquée sur une ligne « Échéance » dans les notes. Dans **Pour vous**, seules les tâches ajoutées par votre Machine apparaissent.

Une tâche à faire qui semble terminée est cochée dans Google Tasks et est rouverte si elle réapparaît. Un nouveau titre défini ici est également appliqué à sa copie, sauf si vous avez modifié le titre dans Google Tasks entre-temps : dans ce cas, votre titre est conservé.

Les messages associés à la tâche à faire restent ici. Déplacer une copie dans une autre liste conserve le lien, à condition que ses notes le contiennent toujours.

- Terminer une tâche ici ou la marquer **Pas nécessaire** la termine dans Google Tasks, y compris si c’est l’une de vos propres tâches que vous clôturez. **Annuler** la rouvre dans Google Tasks. Rien n’est supprimé dans Google Tasks.
- Supprimer une copie dans Google Tasks clôture la tâche à faire correspondante ici comme **Pas nécessaire**, avec **Annuler**.
- Terminer une tâche dans Google Tasks clôture la tâche à faire correspondante ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées, comme Google Tasks et Todoist, ou deux comptes Google Tasks, chacune reçoit toutes vos tâches à faire. Une tâche terminée dans l’une des applications clôture la tâche à faire ici, ainsi que ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** sous **Détails**. Vos tâches sont toujours importées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment seront envoyées à Google Tasks.

## Connecter le service

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Google Tasks, puis **Se connecter avec Google** et autorisez l’accès à vos tâches. Google vous le demande directement, uniquement lorsque vous ajoutez Google Tasks. Cette autorisation n’est jamais incluse lors de votre première connexion à Google. Si vous refusez, rien d’autre ne change : Gmail et Agenda restent connectés comme avant. Si vous gérez The Machine vous-même, associez-la d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Google Tasks, puis **Détails** et **Déconnecter**. Seul l’accès à vos tâches est supprimé : Gmail et Agenda restent connectés. Les tâches à faire déjà importées restent ici et vos listes Google Tasks ne changent pas.
