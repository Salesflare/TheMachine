---
title: Microsoft To Do
area: connections
summary: Importez dans The Machine vos tâches ouvertes de Microsoft To Do et consultez aussi vos tâches dans Microsoft To Do. Une tâche terminée dans l’une des deux applications l’est aussi dans l’autre.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: d709207efdc0024c
---
## Importer vos tâches

Connectez Microsoft To Do pour importer les tâches ouvertes de vos propres listes. Vous n’avez pas besoin de les exporter avant. Leurs titres et leurs échéances sont importés avec elles. Les listes partagées ne sont pas importées. Chaque tâche est attribuée à Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** est attribuée à ce domaine. Les tâches terminées récemment sont conservées pour référence et ne deviennent pas des tâches à faire.

Déplacez une tâche d’une de ces deux listes à l’autre, et la tâche correspondante est déplacée aussi. Microsoft To Do n’est jamais partagé avec un Fleet Travail.

Les grandes listes peuvent nécessiter plusieurs cycles d’importation. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles dont l’échéance est aujourd’hui ou qui sont récemment en retard sont importées lorsqu’elles deviennent pertinentes. Un e-mail marqué d’un indicateur renvoie vers Outlook. Si la même conversation contient déjà une tâche ouverte provenant de votre boîte Outlook connectée, la tâche s’y ajoute.

## Ce qui reste synchronisé

- Une tâche terminée dans Microsoft To Do clôt la tâche correspondante ici. **Annuler** la rétablit.
- Rouvrir une tâche dans Microsoft To Do peut aussi rouvrir la tâche correspondante ici. Les modifications du titre ou de l’échéance d’une tâche ouverte sont également répercutées ici.
- Reporter une tâche à un jour ultérieur met sa tâche correspondante en attente jusque-là. La déplacer à aujourd’hui ou à une date antérieure réactive une tâche en attente. Une tâche avec un envoi différé conserve son heure.
- Supprimer l’une de vos tâches dans Microsoft To Do rompt le lien et laisse la tâche correspondante ici.

## Vos tâches dans Microsoft To Do

Vos tâches ouvertes apparaissent aussi dans Microsoft To Do, y compris celles en attente et celles qui attendent une réponse, avec leur échéance et un lien vers la tâche correspondante : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont le domaine n’est pas encore déterminé est attribuée à Travail, puis déplacée une fois son domaine connu.

Le contenu des messages de la tâche reste ici. Une liste appelée **The Machine** qui existait déjà devient **Travail - The Machine**, avec ses tâches.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée au jour où elle revient. Quand elle attend une réponse, sa copie reçoit la catégorie **En attente** et est déplacée au moment du suivi. La propre échéance de la tâche reste une ligne « Échéance » dans les notes de la tâche, sauf si les notes sont mises en forme : dans ce cas, elles ne sont jamais modifiées. Dans **Pour vous**, seules les tâches ajoutées par votre Machine sont envoyées.

Une tâche qui semble terminée est cochée dans Microsoft To Do et rouverte si elle revient. Un nouveau titre défini ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Microsoft To Do entre-temps : votre version est alors conservée.

Si l’une de ces listes est partagée, aucune copie n’y est envoyée. Déplacer une copie vers une autre de vos listes non partagées conserve le lien. Déplacer une tâche vers une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- La marquer comme faite ou comme pas nécessaire ici termine la tâche dans Microsoft To Do, y compris vos propres tâches quand vous les clôturez vous-même. **Annuler** la rouvre là-bas. Vos propres tâches ne sont jamais supprimées dans Microsoft To Do. Microsoft To Do ne peut pas déplacer une tâche d’une liste à l’autre, alors une copie dont le domaine change est créée dans l’autre liste et l’ancienne copie est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste à son emplacement.
- Supprimer une copie dans Microsoft To Do clôt sa tâche correspondante ici en la marquant comme pas nécessaire, avec **Annuler**.
- Une tâche terminée dans Microsoft To Do clôt sa tâche correspondante ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches. Terminer une tâche dans une application clôt la tâche ici et ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment sont envoyées dans Microsoft To Do.

## Connecter Microsoft To Do

Dans **Connexions**, sélectionnez **+ Ajouter**, choisissez Microsoft To Do, puis **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. L’application ne vous demande pas de choisir Travail ou Personnel : sa carte affiche **Professionnel et personnel**. Sur une Machine hébergée, vous pouvez aussi la trouver sous **Autres sources** sur la page de configuration. Si vous gérez vous-même The Machine, associez-la d’abord à votre compte.

## Déconnecter Microsoft To Do

Dans **Connexions**, ouvrez Microsoft To Do, puis **Détails** et **Déconnecter**. Sur une Machine hébergée, utilisez **Retirer** sur la page de configuration. Les tâches déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
