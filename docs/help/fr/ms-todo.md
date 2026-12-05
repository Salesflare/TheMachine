---
title: Microsoft To Do
area: connections
summary: Importez vos tâches Microsoft To Do en cours dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’une l’est aussi dans l’autre.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: db9c2aa2e6a13624
---
## Transférer vos tâches

Connectez Microsoft To Do pour importer les tâches en cours de vos propres listes. Pas besoin de les exporter au préalable. Leurs titres et leurs échéances sont importés aussi. Les listes partagées sont exclues. Chaque tâche est classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante. Les tâches terminées récemment sont conservées pour référence et ne deviennent pas des tâches.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche associée. Microsoft To Do n’est jamais partagé avec un Fleet Travail.

Les grandes listes peuvent nécessiter plusieurs importations. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles dont l’échéance est aujourd’hui ou qui sont en retard depuis peu sont importées au fur et à mesure. Un e-mail marqué d’un indicateur renvoie vers Outlook. Si une tâche en cours est déjà associée à la même conversation dans votre boîte Outlook connectée, la tâche s’y rattache.

## Ce qui reste synchronisé

- Une tâche terminée dans Microsoft To Do clôture la tâche ici. **Annuler** la rétablit.
- Rouvrir une tâche dans Microsoft To Do peut aussi rouvrir la tâche ici. Les changements de titre ou d’échéance d’une tâche en cours sont également répercutés ici.
- Reporter une tâche à un jour ultérieur met sa tâche associée en attente jusqu’à cette date. La ramener à aujourd’hui ou à une date antérieure réactive la tâche en attente. Une tâche associée avec l’option Envoyer plus tard conserve son heure.
- Supprimer l’une de vos tâches dans Microsoft To Do met fin au lien et laisse la tâche ici.

## Vos tâches dans Microsoft To Do

Vos tâches dans **Pour vous** apparaissent aussi dans Microsoft To Do, avec leur échéance et un lien vers la tâche associée : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore certaine est classée dans Travail, puis déplacée lorsque sa catégorie est connue.

Les messages de la tâche restent ici. Une liste appelée **The Machine** créée auparavant devient **Travail - The Machine**, avec ses tâches.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée au jour où elle réapparaît. Lorsqu’elle attend une réponse, sa copie reçoit la catégorie **En attente** et est déplacée à la date prévue pour la relance. L’échéance de la tâche reste indiquée par une ligne « Échéance » dans les notes de la tâche, sauf si les notes sont mises en forme : elles ne sont alors jamais modifiées. Dans **Pour vous**, seules les tâches ajoutées par votre Machine apparaissent.

Si l’une de ces listes est partagée, aucune copie n’y est envoyée. Déplacer une copie vers une autre de vos listes non partagées conserve le lien. Déplacer une tâche dans une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- La marquer comme Fait ou Pas nécessaire ici termine la tâche dans Microsoft To Do, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre dans Microsoft To Do. Vos propres tâches ne sont jamais supprimées de Microsoft To Do. Microsoft To Do ne peut pas déplacer une tâche d’une liste à une autre. Si une copie change de catégorie, elle est donc recréée dans l’autre liste et l’ancienne est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste où elle est.
- Supprimer une copie dans Microsoft To Do clôture la tâche associée ici en la marquant comme Pas nécessaire, avec **Annuler**.
- Terminer une tâche dans Microsoft To Do clôture la tâche associée ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches. Terminer une tâche dans une application clôture la tâche ici ainsi que ses copies dans les autres applications.

Pour arrêter cela, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment sont envoyées dans Microsoft To Do.

## Connecter l’application

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Microsoft To Do, puis **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. L’application ne vous demande pas de choisir entre Travail et Personnel : sa fiche affiche **Professionnel et personnel**. Sur une Machine hébergée, vous pouvez aussi la trouver dans **Plus de sources**, sur la page de configuration. Si vous gérez vous-même The Machine, associez-la d’abord à votre compte.

## Retirer l’application

Dans **Connexions**, ouvrez Microsoft To Do, puis **Détails** et **Déconnecter**. Sur une Machine hébergée, utilisez **Retirer** sur la page de configuration. Les tâches déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
