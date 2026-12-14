---
title: Microsoft To Do
area: connections
summary: Importez vos tâches ouvertes de Microsoft To Do dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’une des deux applications l’est dans l’autre.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 33d930e60f0cf7a8
---
## Déplacer vos tâches

Connectez Microsoft To Do pour importer les tâches ouvertes de vos propres listes. Vous n’avez pas besoin de les exporter au préalable. Leurs titres et leurs dates d’échéance sont importés aussi. Les listes partagées ne sont pas importées. Chaque tâche est classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante. Les tâches terminées récemment sont conservées pour référence, mais ne deviennent pas des tâches à faire.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche correspondante. Microsoft To Do n’est jamais partagé avec un Fleet Travail.

L’importation de longues listes peut nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles dont l’échéance est aujourd’hui ou dépassée depuis peu sont importées au fur et à mesure. Un e-mail marqué d’un indicateur renvoie à Outlook. Si la même conversation a déjà une tâche ouverte issue de votre boîte Outlook connectée, la tâche vient s’y ajouter.

## Ce qui reste synchronisé

- Une tâche terminée dans Microsoft To Do clôture la tâche correspondante ici. **Annuler** la rétablit.
- Rouvrir une tâche dans Microsoft To Do peut aussi rouvrir la tâche correspondante ici. Les modifications du titre ou de la date d’échéance d’une tâche ouverte sont également répercutées ici.
- Reporter une tâche à un jour ultérieur met sa tâche correspondante en attente jusque-là. La déplacer à aujourd’hui ou à une date antérieure réactive une tâche en attente. Une tâche avec un **Envoyer plus tard** conserve son heure.
- Supprimer l’une de vos tâches dans Microsoft To Do met fin à la liaison et laisse la tâche correspondante ici.

## Vos tâches dans Microsoft To Do

Vos tâches ouvertes apparaissent aussi dans Microsoft To Do, y compris celles en attente et celles qui attendent une réponse, avec leur date d’échéance et un lien vers la tâche correspondante : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore déterminée est classée dans Travail, puis déplacée une fois sa catégorie connue.

Les messages associés à la tâche restent ici. Une liste appelée **The Machine** existant déjà est renommée **Travail - The Machine**, avec ses tâches.

Microsoft To Do ne peut pas recevoir d’instructions d’autres applications. Les copies qui nécessitent votre attention sont donc marquées comme importantes, contrairement à celles en attente ou mises en attente. Triez une liste par importance pour les afficher en haut. Si vous modifiez ce réglage, il reste en place jusqu’au déplacement de la tâche correspondante.

Lorsque vous mettez une tâche en attente, sa copie reste ouverte et est déplacée au jour où elle réapparaît. Lorsqu’elle attend une réponse, sa copie reçoit la catégorie **En attente** et est déplacée à la date à laquelle vous devez faire le suivi. La date limite initiale reste sur la tâche dans The Machine. Vos notes personnelles restent telles que vous les avez écrites.

Déplacez vous-même une copie à une date ultérieure pour déplacer aussi la tâche correspondante et ses autres copies. Une date définie par The Machine ne compte jamais comme une nouvelle mise en attente.

Une copie mise en attente pour une notification programmée reste ouverte et prend cette date jusqu’à la clôture de la tâche correspondante ou jusqu’à la fin de la mise en attente. Sinon, une tâche qui semble terminée est cochée dans Microsoft To Do et rouverte si elle réapparaît. Un nouveau titre défini ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Microsoft To Do entre-temps. Dans ce cas, votre titre est conservé.

Si l’une de ces listes est partagée, aucune copie n’y est ajoutée. Déplacer une copie vers une autre de vos listes non partagées conserve la liaison. Déplacer une tâche vers une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- La marquer comme **Fait** ou **Pas nécessaire** ici termine la tâche dans Microsoft To Do, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre dans Microsoft To Do. Vos propres tâches ne sont jamais supprimées de Microsoft To Do. Microsoft To Do ne peut pas déplacer une tâche d’une liste à une autre. Si une copie change de catégorie, elle est donc recréée dans l’autre liste et l’ancienne copie est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste à son emplacement.
- Supprimer une copie dans Microsoft To Do clôture la tâche correspondante ici avec le statut Pas nécessaire. Vous pouvez **Annuler** cette action.
- Une tâche terminée dans Microsoft To Do clôture la tâche correspondante ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches. Terminer une tâche dans une application clôture la tâche ici et ses copies dans les autres applications.

Pour désactiver cette option, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continueront d’être importées. Si vous réactivez l’option, seules les tâches que vous choisissez à partir de ce moment seront envoyées à Microsoft To Do.

## Connecter l’application

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Microsoft To Do, puis **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. L’application ne vous demande pas de choisir Travail ou Personnel : sa fiche affiche **Professionnel et personnel**. Sur une Machine hébergée, vous pouvez aussi la trouver sous **Autres sources** sur la page de configuration. Si vous hébergez vous-même The Machine, associez-la d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Microsoft To Do, puis **Détails** et **Déconnecter**. Sur une Machine hébergée, utilisez **Retirer** sur la page de configuration. Les tâches déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
