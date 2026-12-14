---
title: Google Tasks
area: connections
summary: Importez vos tâches ouvertes depuis Google Tasks et retrouvez aussi vos tâches dans The Machine. Une tâche terminée dans l’un ou l’autre est terminée dans les deux.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 2a81cd677571f29e
---
## Déplacer vos tâches

Connectez Google Tasks pour importer les tâches ouvertes de vos listes, avec leurs titres et leurs dates d’échéance. Chaque tâche est classée dans Professionnel ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche que vous placez dans **Professionnel - The Machine** ou **Personnel - The Machine** va dans l’espace correspondant, et sa fiche indique **Professionnel et personnel**. Les tâches terminées récemment sont conservées pour référence et ne deviennent pas des tâches.

Déplacez une tâche entre ces deux listes et sa tâche associée est déplacée aussi. Google Tasks n’est jamais partagé avec une Fleet Travail.

Les grandes listes peuvent nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches, celles dont l’échéance est aujourd’hui et celles en retard depuis peu sont importées au fur et à mesure. Une tâche créée à partir d’un message Gmail renvoie à ce message. Si cette conversation contient déjà une tâche ouverte provenant de la même adresse Gmail, la tâche s’y ajoute.

## Éléments synchronisés

- Une tâche marquée comme terminée dans Google Tasks clôt la tâche correspondante ici. **Annuler** la rétablit.
- La réouverture d’une tâche dans Google Tasks peut rouvrir la tâche correspondante ici. Les modifications apportées au titre ou à la date d’échéance d’une tâche ouverte sont aussi répercutées ici.
- Si vous déplacez une tâche à une date ultérieure, sa tâche associée est mise en attente jusqu’à cette date. Si vous la déplacez à aujourd’hui ou à une date antérieure, la tâche mise en attente réapparaît. Une tâche avec un Envoyer plus tard conserve son heure.
- Si vous supprimez l’une de vos tâches dans Google Tasks, le lien est rompu et la tâche reste ici.

## Vos tâches dans Google Tasks

Vos tâches ouvertes apparaissent aussi dans Google Tasks, y compris celles mises en attente et celles qui attendent une réponse, avec leur date d’échéance et un lien vers la tâche dans The Machine, dans les notes de la tâche : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Professionnel - The Machine**. Vous pouvez renommer ces listes. Une tâche dont l’espace n’est pas encore déterminé va dans Professionnel, puis est déplacée une fois son espace connu.

Les copies suivent le même ordre que vos tâches dans The Machine : d’abord celles qui demandent votre attention, puis celles en attente, puis celles mises en attente, chacune avec la date à laquelle elle réapparaît. Faites glisser une copie ailleurs et elle y reste jusqu’à ce que l’ordre change dans The Machine.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée à la date de son retour. Quand elle attend une réponse, sa copie est déplacée à la date du suivi. La date limite initiale reste indiquée sur la tâche dans The Machine. Les notes d’une copie contiennent une ligne **Ouvrir dans The Machine**, ainsi que tout ce que vous y avez ajouté.

Google Tasks ne conserve que le jour. Si vous déplacez vous-même une copie à une date ultérieure, la tâche et ses autres copies suivent. Une date définie par The Machine ne compte jamais comme une nouvelle mise en attente.

Une copie mise en attente pour une notification programmée reste ouverte et prend cette date jusqu’à la clôture de la tâche ou à la fin de la période de maintien. Sinon, une tâche qui semble terminée est cochée dans Google Tasks et rouverte si elle réapparaît. Un nouveau titre défini ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Google Tasks entre-temps : votre titre est alors conservé.

Le contenu des messages associés à la tâche reste ici. Si vous déplacez une copie dans une autre liste, le lien est conservé, tant que les notes de la copie contiennent ce lien.

- Si vous marquez une tâche comme Fait ou Pas nécessaire ici, elle est terminée dans Google Tasks, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre dans Google Tasks. Rien n’est supprimé dans Google Tasks.
- Si vous supprimez une copie dans Google Tasks, la tâche correspondante est marquée comme Pas nécessaire ici, avec **Annuler**.
- Une tâche marquée comme terminée dans Google Tasks clôt la tâche correspondante ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Google Tasks et Todoist, ou deux comptes Google Tasks), chacune reçoit toutes vos tâches. Une tâche terminée dans une application clôt la tâche ici et ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** sous **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment sont envoyées dans Google Tasks.

## Connecter le service

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Google Tasks, puis **Se connecter avec Google** et autorisez l’accès à vos tâches. Google vous le demande séparément, uniquement lorsque vous ajoutez Google Tasks. La première connexion à Google ne l’inclut jamais. Si vous refusez, rien d’autre ne change : Gmail et Calendar restent connectés comme avant. Si vous utilisez The Machine sur votre propre serveur, associez-le d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Google Tasks, puis **Détails** et **Déconnecter**. Seul l’accès à vos tâches est supprimé : Gmail et Calendar restent connectés. Les tâches déjà importées restent ici et vos listes Google Tasks ne changent pas.
