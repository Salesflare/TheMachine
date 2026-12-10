---
title: Google Tasks
area: connections
summary: Importez vos tâches Google Tasks en cours dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée d’un côté l’est des deux côtés.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 1f99fc56da4a1429
---
## Importer vos tâches

Connectez Google Tasks pour importer les tâches en cours de vos listes. Leurs titres et leurs échéances sont conservés. Chaque tâche est classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante, et sa fiche affiche **Professionnel et personnel**. Les tâches terminées récemment sont conservées pour référence, mais ne deviennent pas des tâches.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche correspondante ici. Google Tasks n’est jamais partagé avec un Fleet Travail.

L’importation des grandes listes peut nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles dont l’échéance est aujourd’hui ou qui sont en retard depuis peu sont importées au moment opportun. Une tâche créée à partir d’un e-mail Gmail renvoie vers celui-ci. Si la conversation contient déjà une tâche en cours associée à la même adresse Gmail, la tâche y est ajoutée.

## Ce qui reste synchronisé

- Une tâche terminée dans Google Tasks clôt la tâche ici. **Annuler** permet de la rétablir.
- La réouverture d’une tâche dans Google Tasks peut aussi rouvrir la tâche ici. Les modifications apportées au titre ou à l’échéance d’une tâche en cours sont également répercutées ici.
- Le report d’une tâche à un jour ultérieur met sa tâche en attente jusqu’à cette date. Si vous la déplacez à aujourd’hui ou à une date antérieure, la tâche en attente est réactivée. Une tâche avec un envoi différé conserve son horaire.
- La suppression d’une de vos tâches dans Google Tasks met fin au lien, mais la tâche reste ici.

## Vos tâches dans Google Tasks

Vos tâches en cours apparaissent aussi dans Google Tasks, y compris celles en attente et celles mises en attente, avec leur échéance et un lien vers la tâche ici dans les notes de la tâche : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore déterminée est classée dans Travail, puis déplacée une fois sa catégorie connue.

Les copies suivent le même ordre que vos tâches dans The Machine : d’abord celles qui nécessitent votre attention, puis celles en attente, puis celles mises en attente, avec pour chacune la date à laquelle elle revient. Déplacez-en une ailleurs et elle y reste jusqu’à ce que l’ordre change dans The Machine.

Quand vous mettez une tâche en attente, sa copie reste ouverte et passe au jour où elle revient. Quand elle est en attente d’autres personnes, sa copie passe à la date à laquelle vous devez faire le point. L’échéance initiale reste sur la tâche dans The Machine. Les notes d’une copie contiennent une ligne **Ouvrir dans The Machine**, ainsi que tout ce que vous y avez ajouté.

Une tâche qui semble terminée est cochée dans Google Tasks, puis rouverte si elle revient. Un nouveau titre donné ici est aussi répercuté sur sa copie, sauf si vous avez modifié le titre dans Google Tasks depuis : dans ce cas, votre titre est conservé.

Les messages associés à la tâche restent ici. Déplacer une copie dans une autre liste ne rompt pas le lien, tant que ses notes le conservent.

- Terminer une tâche ou la marquer **Pas nécessaire** ici la termine dans Google Tasks, y compris vos propres tâches lorsque vous les clôturez. **Annuler** la rouvre là-bas. Rien n’est supprimé dans Google Tasks.
- La suppression d’une copie dans Google Tasks clôt sa tâche ici en la marquant comme non nécessaire, avec **Annuler**.
- Terminer une tâche dans Google Tasks clôt sa tâche ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Google Tasks et Todoist, ou deux comptes Google Tasks), chacune reçoit toutes vos tâches. Terminer une tâche dans l’une des applications clôt la tâche ici et ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** sous **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisirez à partir de ce moment seront envoyées dans Google Tasks.

## Connecter le service

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Google Tasks, puis **Se connecter avec Google** et autorisez l’accès à vos tâches. Google vous le demande séparément, uniquement lorsque vous ajoutez Google Tasks. Cette autorisation n’est jamais incluse lors de votre première connexion à Google. Si vous refusez, rien d’autre ne change : Gmail et Agenda restent connectés comme avant. Si vous hébergez The Machine vous-même, associez-la d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Google Tasks, puis **Détails** et **Déconnecter**. Seul l’accès à vos tâches est supprimé : Gmail et Agenda restent connectés. Les tâches déjà importées restent ici et vos listes Google Tasks ne changent pas.
