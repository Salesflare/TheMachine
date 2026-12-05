---
title: Microsoft To Do
area: connections
summary: Importez vos tâches ouvertes depuis Microsoft To Do et consultez-les aussi dans The Machine. Une tâche terminée d’un côté l’est des deux côtés.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 150a0831ddb3d939
---
## Déplacer vos tâches

Connectez Microsoft To Do pour importer les tâches ouvertes de vos propres listes. Pas besoin de les exporter au préalable. Leurs titres et leurs échéances sont aussi importés. Les listes partagées ne sont pas importées. Chaque tâche est classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** est affectée à cette catégorie. Les tâches terminées récemment sont conservées à titre de contexte, mais ne deviennent pas des tâches.

Déplacez une tâche entre ces deux listes pour que la tâche correspondante soit déplacée aussi. Microsoft To Do n’est jamais partagé avec un Fleet Travail.

Les grandes listes peuvent nécessiter plusieurs cycles d’importation. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches, celles dont l’échéance est aujourd’hui et celles en retard depuis peu sont importées au fur et à mesure. Un e-mail marqué d’un indicateur renvoie à Outlook. Si la même conversation a déjà une tâche ouverte provenant de votre boîte Outlook connectée, la tâche vient s’y ajouter.

## Ce qui reste synchronisé

- Une tâche terminée dans Microsoft To Do clôture la tâche ici. **Annuler** la rétablit.
- Rouvrir une tâche dans Microsoft To Do peut aussi la rouvrir ici. Les modifications du titre ou de l’échéance d’une tâche ouverte sont également répercutées ici.
- La suppression de l’une de vos tâches dans Microsoft To Do met fin au lien, mais la tâche reste ici.

## Vos tâches dans Microsoft To Do

Vos tâches dans **Pour vous** apparaissent aussi dans Microsoft To Do, avec leur échéance et un lien vers la tâche : les tâches personnelles dans une liste appelée **Personnel - The Machine**, les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore certaine est classée dans Travail, puis déplacée une fois sa catégorie connue.

Les messages de la tâche restent ici. Une liste appelée **The Machine** auparavant devient **Travail - The Machine**, avec ses tâches.

Quand une tâche quitte **Pour vous** (parce qu’elle attend une réponse ou que vous la mettez en attente), sa copie est marquée comme terminée dans Microsoft To Do. Elle est rouverte lorsque la tâche revient. Si l’une de ces listes est partagée, aucune copie n’y est ajoutée. Déplacer une copie vers une autre de vos listes non partagées conserve le lien. Déplacer une tâche vers une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- La marquer comme Fait ou Pas nécessaire ici termine la tâche dans Microsoft To Do, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre dans Microsoft To Do. Vos propres tâches ne sont jamais supprimées dans Microsoft To Do. Microsoft To Do ne peut pas déplacer une tâche entre des listes. Si la catégorie d’une copie change, une nouvelle copie est créée dans l’autre liste et l’ancienne est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste où elle est.
- Supprimer une copie dans Microsoft To Do clôture la tâche ici comme Pas nécessaire, avec **Annuler**.
- Une tâche terminée dans Microsoft To Do clôture la tâche ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches. Terminer une tâche dans une application la clôture ici, ainsi que ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continueront d’être importées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment seront envoyées à Microsoft To Do.

## Connecter le service

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Microsoft To Do, puis **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. Aucun choix entre Travail et Personnel n’est demandé : sa fiche affiche **Professionnel et personnel**. Sur une Machine hébergée, vous pouvez aussi trouver le service dans **Autres sources**, sur la page de configuration. Si vous hébergez The Machine vous-même, associez-la d’abord à votre compte.

## Retirer le service

Dans **Connexions**, ouvrez Microsoft To Do, puis **Détails** et **Déconnecter**. Sur une Machine hébergée, utilisez **Retirer** sur la page de configuration. Les tâches déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
