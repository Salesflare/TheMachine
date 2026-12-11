---
title: Google Tasks
area: connections
summary: Importez vos tâches Google Tasks en cours dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’un des deux outils l’est dans l’autre.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: a959c08df30d0958
---
## Importer vos tâches

Connectez Google Tasks pour importer les tâches en cours de vos listes. Leurs titres et leurs échéances sont également importés. Chaque tâche est classée dans Travail ou Personnel selon son sujet, comme une tâche que vous ajoutez. Une tâche que vous placez dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante, et sa fiche affiche **Professionnel et personnel**. Les tâches terminées récemment sont conservées pour référence et ne deviennent pas des tâches.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche correspondante. Google Tasks n’est jamais partagé avec une Fleet Travail.

Les longues listes peuvent nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches, celles dont l’échéance est aujourd’hui et celles dont l’échéance est récemment dépassée sont importées au fur et à mesure. Une tâche créée à partir d’un message Gmail renvoie vers ce message. Si la conversation contient déjà une tâche en cours provenant de la même adresse Gmail, la nouvelle tâche s’y ajoute.

## Synchronisation

- Une tâche terminée dans Google Tasks clôt la tâche ici. **Annuler** la rétablit.
- La réouverture d’une tâche dans Google Tasks peut aussi la rouvrir ici. Les modifications du titre ou de l’échéance d’une tâche en cours sont également répercutées ici.
- Si vous déplacez une tâche à un jour ultérieur, sa tâche correspondante est mise en attente jusque-là. Si vous la déplacez à aujourd’hui ou à une date antérieure, une tâche en attente est réactivée. Une tâche avec l’option Envoyer plus tard conserve son heure.
- Si vous supprimez l’une de vos tâches dans Google Tasks, le lien est rompu et la tâche reste ici.

## Vos tâches dans Google Tasks

Vos tâches en cours apparaissent aussi dans Google Tasks, y compris celles en attente et celles qui attendent une réponse, avec leur échéance et un lien vers la tâche dans The Machine, dans les notes de la tâche : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore déterminée est classée dans Travail, puis déplacée une fois sa catégorie connue.

Les copies suivent le même ordre que vos tâches dans The Machine : d’abord celles qui nécessitent votre attention, puis celles en attente, puis celles mises en attente, chacune avec la date à laquelle elle réapparaît. Faites glisser une copie ailleurs pour qu’elle y reste jusqu’à ce que l’ordre change dans The Machine.

Quand vous mettez une tâche en attente, sa copie reste ouverte et passe à la date de son retour. Quand elle attend une réponse, sa copie passe à la date prévue pour la relance. L’échéance initiale reste indiquée sur la tâche dans The Machine. Les notes d’une copie contiennent une ligne **Ouvrir dans The Machine**, en plus du contenu que vous avez ajouté.

Une copie retenue pour une notification programmée reste ouverte et prend cette date jusqu’à la clôture de la tâche ou jusqu’à la fin de la période de retenue. Sinon, une tâche qui semble terminée est cochée dans Google Tasks et est rouverte si elle revient. Un nouveau titre modifié ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Google Tasks depuis : votre version est alors conservée.

Les messages de la tâche restent ici. Déplacer une copie dans une autre liste conserve le lien, à condition que ses notes contiennent toujours ce lien.

- Marquer une tâche comme faite ou pas nécessaire ici la termine dans Google Tasks, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre dans Google Tasks. Rien n’est supprimé dans Google Tasks.
- Supprimer une copie dans Google Tasks clôt la tâche correspondante ici comme « pas nécessaire », avec la possibilité d’**Annuler**.
- Une tâche terminée dans Google Tasks clôt la tâche correspondante ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées, par exemple Google Tasks et Todoist, ou deux comptes Google Tasks, chacune reçoit toutes vos tâches. Une tâche terminée dans l’une des applications est clôturée ici, ainsi que ses copies dans les autres applications.

Pour désactiver cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment seront envoyées dans Google Tasks.

## Connecter Google Tasks

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Google Tasks, puis **Se connecter avec Google** et autorisez l’accès à vos tâches. Google vous le demande séparément, uniquement lorsque vous ajoutez Google Tasks. Votre première connexion à Google ne comprend jamais cette autorisation. Si vous refusez, rien d’autre ne change : Gmail et Agenda restent connectés comme avant. Si vous utilisez The Machine sur votre propre serveur, associez-la d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Google Tasks, puis **Détails** et **Déconnecter**. Seul l’accès à vos tâches est supprimé : Gmail et Agenda restent connectés. Les tâches déjà importées restent ici et vos listes Google Tasks ne changent pas.
