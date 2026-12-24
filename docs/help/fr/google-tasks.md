---
title: Google Tasks
area: connections
summary: Importez vos tâches Google Tasks en cours dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’une l’est aussi dans l’autre.
covers: connector:google_tasks
code: connectors/google_tasks.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 67d671646ed82eba
---
## Déplacer vos tâches

Connectez Google Tasks pour importer les tâches en cours de vos listes. Leurs titres et leurs échéances sont importés aussi. Chaque tâche est classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** va dans la catégorie correspondante, et sa fiche affiche **Professionnel et personnel**. Les tâches terminées récemment sont conservées pour donner du contexte, mais ne deviennent pas des tâches à faire.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche à faire correspondante. Google Tasks n’est jamais partagé avec une Fleet Travail.

Les grandes listes peuvent nécessiter plusieurs cycles d’importation. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles qui arrivent à échéance aujourd’hui ou qui sont en retard depuis peu sont importées au fur et à mesure. Une tâche créée à partir d’un e-mail Gmail renvoie vers celui-ci. Si cette conversation contient déjà une tâche à faire en cours associée à la même adresse Gmail, la tâche s’y ajoute.

## Synchronisation

- Une tâche terminée dans Google Tasks clôture la tâche à faire ici. **Annuler** la rétablit.
- Si vous rouvrez une tâche dans Google Tasks, la tâche à faire peut aussi être rouverte ici. Les changements de titre ou d’échéance d’une tâche en cours sont également répercutés ici.
- Si vous déplacez une tâche à un jour ultérieur, sa tâche à faire est mise en attente jusqu’à cette date. Si vous la déplacez à aujourd’hui ou à une date antérieure, la tâche à faire mise en attente est réactivée. Une tâche à faire avec un envoi programmé conserve son heure.
- Si vous supprimez l’une de vos tâches dans Google Tasks, le lien est rompu, mais la tâche à faire reste ici.

## Vos tâches à faire dans Google Tasks

Vos tâches à faire en cours apparaissent aussi dans Google Tasks, y compris celles mises en attente et celles en attente d’une réponse, avec leur échéance et un lien vers la tâche à faire dans les notes de la tâche : celles de la catégorie Personnel dans une liste nommée **Personnel - The Machine**, et celles de la catégorie Travail dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore connue va dans Travail, puis est déplacée une fois sa catégorie déterminée.

Les copies suivent le même ordre que vos tâches à faire dans The Machine : d’abord celles qui nécessitent votre attention, puis celles en attente d’une réponse, puis celles mises en attente, avec pour chacune la date à laquelle elle réapparaît. Faites glisser une copie ailleurs et elle y reste jusqu’à ce que l’ordre change dans The Machine.

Quand vous mettez une tâche à faire en attente, sa copie reste ouverte et passe au jour où elle réapparaît. Quand elle est en attente d’une réponse, sa copie passe à la date à laquelle vous devez faire le point. L’échéance d’origine reste sur la tâche à faire dans The Machine. Les notes d’une copie contiennent une ligne **Ouvrir dans The Machine**, ainsi que tout ce que vous y avez ajouté.

Google Tasks ne conserve que le jour. Si vous déplacez vous-même une copie à un jour ultérieur, la tâche à faire suit, ainsi que ses autres copies. Une date définie par The Machine ne déclenche jamais une nouvelle mise en attente.

Une copie conservée pour une notification programmée reste ouverte et adopte cette date jusqu’à la clôture de sa tâche à faire ou à la fin de cette période. Sinon, une tâche à faire qui semble terminée est cochée dans Google Tasks et est rouverte si elle réapparaît. Un nouveau titre défini ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Google Tasks entre-temps : c’est alors votre titre qui est conservé.

Le contenu des messages associés à la tâche à faire reste ici. Déplacer une copie vers une autre liste conserve le lien, tant que ses notes contiennent toujours ce lien.

- Une tâche marquée Fait ou Pas nécessaire ici est terminée dans Google Tasks, y compris si vous clôturez vous-même l’une de vos tâches. **Annuler** la rouvre dans Google Tasks. Rien n’est supprimé dans Google Tasks.
- Si vous supprimez une copie dans Google Tasks, sa tâche à faire est clôturée ici avec le statut Pas nécessaire. Vous pouvez **Annuler** cette action.
- Une tâche terminée dans Google Tasks clôture sa tâche à faire ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées, par exemple Google Tasks et Todoist, ou deux comptes Google Tasks, chacune reçoit toutes vos tâches à faire. Une tâche terminée dans une application clôture la tâche à faire ici et ses copies dans les autres applications.

Pour désactiver cette option, désactivez **Ajouter et clôturer des tâches** sous **Détails**. Vos tâches continueront d’être importées. Si vous réactivez l’option, seules les tâches que vous choisirez à partir de ce moment seront envoyées dans Google Tasks.

## Connecter Google Tasks

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Google Tasks, puis **Se connecter avec Google** et autorisez l’accès à vos tâches. Google vous le demande directement, uniquement lorsque vous ajoutez Google Tasks. Votre première connexion à Google n’inclut jamais cette autorisation. Si vous refusez, rien d’autre ne change : Gmail et Agenda restent connectés comme avant. Si vous utilisez The Machine sur votre propre serveur, associez-le d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Google Tasks, puis **Détails** et **Déconnecter**. Seul l’accès à vos tâches est supprimé : Gmail et Agenda restent connectés. Les tâches à faire déjà importées restent ici, et vos listes Google Tasks ne changent pas.
