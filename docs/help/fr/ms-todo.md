---
title: Microsoft To Do
area: connections
summary: Importez vos tâches en cours de Microsoft To Do dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’un ou l’autre est terminée dans les deux.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9e501138245af7ea
---
## Déplacer vos tâches

Connectez Microsoft To Do pour importer les tâches en cours de vos propres listes. Pas besoin de les exporter au préalable. Leurs titres et leurs échéances sont conservés. Les listes partagées ne sont pas importées. Chaque tâche est classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante. Les tâches terminées récemment sont conservées pour référence et ne deviennent pas des tâches.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche correspondante ici. Microsoft To Do n’est jamais partagé avec une Fleet Travail.

L’importation de grandes listes peut nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches, celles à échéance aujourd’hui et celles récemment en retard sont importées au besoin. Un e-mail signalé renvoie vers Outlook. Si la même conversation comporte déjà une tâche en cours provenant de votre boîte Outlook connectée, la tâche s’y ajoute.

## Synchronisation

- Une tâche marquée comme terminée dans Microsoft To Do est clôturée ici. **Annuler** la rétablit.
- Rouvrir une tâche dans Microsoft To Do peut aussi la rouvrir ici. Les modifications du titre ou de l’échéance d’une tâche en cours sont également répercutées ici.
- Repousser une tâche à un jour ultérieur la met en attente jusqu’à cette date. La déplacer à aujourd’hui ou à une date antérieure réactive une tâche en attente. L’heure d’une tâche avec un envoi programmé est conservée.
- Supprimer l’une de vos tâches dans Microsoft To Do met fin à la synchronisation, mais la tâche reste ici.

## Vos tâches dans Microsoft To Do

Vos tâches en cours apparaissent aussi dans Microsoft To Do, y compris celles en attente et celles qui attendent une réponse, avec leur échéance et un lien vers la tâche correspondante : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore déterminée est ajoutée à Travail, puis déplacée une fois sa catégorie connue.

Les messages de la tâche restent ici. Une liste appelée **The Machine** qui existait déjà est renommée **Travail - The Machine**, ainsi que ses tâches.

Microsoft To Do ne peut pas recevoir d’instructions d’autres applications. Les copies qui nécessitent votre attention sont donc marquées comme importantes, contrairement aux tâches en attente ou qui attendent une réponse. Triez une liste par importance pour les afficher en haut. Si vous modifiez cette importance vous-même, elle reste inchangée jusqu’au déplacement de la tâche.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée à la date de son retour. Quand elle attend une réponse, sa copie reçoit la catégorie **En attente** et est déplacée à la date de la relance. L’échéance initiale reste sur la tâche dans The Machine. Vos notes restent telles quelles.

Déplacez vous-même une copie à un jour ultérieur pour déplacer aussi la tâche et ses autres copies. Une date définie par The Machine ne compte jamais comme une nouvelle mise en attente.

Une copie mise en attente pour une notification programmée reste ouverte et conserve cette date jusqu’à la clôture de la tâche ou la fin de la mise en attente. Sinon, une tâche qui semble terminée est cochée dans Microsoft To Do et rouverte si elle revient. Un nouveau titre ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Microsoft To Do entre-temps : dans ce cas, votre titre est conservé.

Si l’une de ces listes est partagée, aucune copie n’y est ajoutée. Déplacer une copie vers une autre de vos listes non partagées maintient la synchronisation. Déplacer une tâche vers une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- Marquer une tâche comme Fait ou Pas nécessaire ici la termine dans Microsoft To Do, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre dans Microsoft To Do. Vos propres tâches ne sont jamais supprimées dans Microsoft To Do. Microsoft To Do ne peut pas déplacer une tâche entre les listes : si une copie change de catégorie, elle est recréée dans l’autre liste et l’ancienne copie est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste à sa place.
- Supprimer une copie dans Microsoft To Do clôture la tâche correspondante ici comme Pas nécessaire, avec **Annuler**.
- Marquer une tâche comme terminée dans Microsoft To Do clôture la tâche correspondante ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches. Une tâche terminée dans une application est clôturée ici, ainsi que ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez l’option, seules les tâches que vous choisirez à partir de ce moment seront envoyées à Microsoft To Do.

## Connecter Microsoft To Do

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Microsoft To Do, puis **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. Aucun choix entre Travail et Personnel n’est demandé : la fiche affiche **Professionnel et personnel**. Sur une Machine hébergée, vous pouvez aussi le trouver dans **Autres sources** sur la page de configuration. Si vous hébergez The Machine vous-même, associez-la d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Microsoft To Do, puis **Détails** et **Déconnecter**. Sur une Machine hébergée, utilisez **Retirer** sur la page de configuration. Les tâches déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
