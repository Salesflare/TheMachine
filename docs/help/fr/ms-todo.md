---
title: Microsoft To Do
area: connections
summary: Importez vos tâches ouvertes de Microsoft To Do dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’un ou l’autre est terminée dans les deux.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 7a80dc33cae356d7
---
## Déplacer vos tâches

Connectez Microsoft To Do pour importer les tâches ouvertes de vos propres listes. Pas besoin de les exporter au préalable. Leurs titres et leurs échéances sont importés aussi. Les listes partagées ne sont pas importées. Chaque tâche est classée dans Professionnel ou Personnel selon son sujet, comme une tâche que vous ajoutez. Une tâche placée dans **Professionnel - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante. Les tâches terminées récemment sont conservées pour le contexte et ne deviennent pas des tâches à faire.

Déplacez une tâche entre ces deux listes et la tâche à faire correspondante est déplacée aussi. Microsoft To Do n’est jamais partagé avec un Fleet Travail.

L’importation des grandes listes peut nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles qui arrivent à échéance aujourd’hui ou sont en retard depuis peu sont importées au fur et à mesure. Un e-mail marqué d’un indicateur renvoie à Outlook. Si la même conversation contient déjà une tâche à faire ouverte provenant de votre boîte Outlook connectée, la tâche s’y ajoute.

## Éléments synchronisés

- Une tâche terminée dans Microsoft To Do clôt la tâche à faire ici. **Annuler** la rétablit.
- Rouvrir une tâche dans Microsoft To Do peut rouvrir la tâche à faire ici. Les modifications du titre ou de l’échéance d’une tâche ouverte sont également répercutées ici.
- Déplacer une tâche à une date ultérieure met sa tâche à faire en attente jusqu’à cette date. La déplacer à aujourd’hui ou à une date antérieure réactive une tâche à faire en attente. Une tâche à faire avec un envoi programmé conserve son heure.
- Supprimer l’une de vos tâches dans Microsoft To Do met fin au lien et conserve la tâche à faire ici.

## Vos tâches à faire dans Microsoft To Do

Vos tâches à faire ouvertes apparaissent aussi dans Microsoft To Do, y compris celles en attente ou mises en attente, avec leur échéance et un lien vers la tâche à faire : les tâches personnelles dans une liste appelée **Personnel - The Machine**, les tâches professionnelles dans **Professionnel - The Machine**. Vous pouvez renommer ces listes. Une tâche à faire dont la catégorie n’est pas encore déterminée est classée dans Professionnel, puis déplacée une fois sa catégorie connue.

Le contenu des messages de la tâche à faire reste ici. Une liste appelée **The Machine** devient **Professionnel - The Machine**, avec ses tâches.

Microsoft To Do ne peut pas recevoir de commande d’autres applications. Les copies qui nécessitent votre attention sont donc marquées comme importantes, contrairement à celles en attente ou mises en attente. Triez une liste par importance pour les afficher en haut. Si vous modifiez ce réglage, il reste ainsi jusqu’à ce que la tâche à faire soit déplacée.

Quand vous mettez une tâche à faire en attente, sa copie reste ouverte et est déplacée au jour où elle revient. Quand elle est en attente d’autres personnes, sa copie reçoit la catégorie **En attente** et est déplacée à la date de suivi. L’échéance de la tâche à faire reste indiquée sur une ligne « Échéance » dans les notes de la tâche, sauf si les notes sont mises en forme : dans ce cas, elles ne sont jamais modifiées. De retour dans **Pour vous**, seules les tâches ajoutées par votre Machine sont envoyées.

Une tâche à faire qui semble terminée est cochée dans Microsoft To Do et est rouverte si elle revient. Un nouveau titre ici est également appliqué à sa copie, sauf si vous avez modifié le titre dans Microsoft To Do entre-temps : votre titre est alors conservé.

Si l’une de ces listes est partagée, aucune copie n’y est envoyée. Déplacer une copie vers une autre de vos listes non partagées conserve le lien. Déplacer une tâche vers une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- Marquer une tâche comme faite ou pas nécessaire ici la termine dans Microsoft To Do, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre dans Microsoft To Do. Vos propres tâches ne sont jamais supprimées dans Microsoft To Do. Microsoft To Do ne peut pas déplacer une tâche d’une liste à l’autre. Une copie dont la catégorie change est donc recréée dans l’autre liste et l’ancienne est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste où elle est.
- Supprimer une copie dans Microsoft To Do clôt sa tâche à faire ici comme pas nécessaire, avec **Annuler**.
- Une tâche terminée dans Microsoft To Do clôt sa tâche à faire ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches à faire. Une tâche terminée dans une application clôt la tâche à faire ici et ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisirez à partir de ce moment seront envoyées à Microsoft To Do.

## Connecter Microsoft To Do

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Microsoft To Do, puis **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. L’application ne vous demande pas de choisir entre Professionnel et Personnel : sa fiche affiche **Professionnel et personnel**. Sur une Machine hébergée, vous pouvez aussi la trouver dans **Autres sources** sur la page de configuration. Si vous hébergez The Machine vous-même, associez-la d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Microsoft To Do, puis **Détails** et **Déconnecter**. Sur une Machine hébergée, utilisez **Retirer** sur la page de configuration. Les tâches à faire déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
