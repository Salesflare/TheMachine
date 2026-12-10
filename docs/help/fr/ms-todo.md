---
title: Microsoft To Do
area: connections
summary: Importez vos tâches ouvertes depuis Microsoft To Do dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’une des deux applications l’est dans les deux.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9b0bfc5f6eb183b2
---
## Déplacer vos tâches

Connectez Microsoft To Do pour importer les tâches ouvertes de vos propres listes. Pas besoin de les exporter au préalable. Leurs titres et leurs échéances sont importés avec elles. Les listes partagées ne sont pas importées. Chaque tâche est classée dans Professionnel ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Professionnel - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante. Les tâches terminées récemment sont conservées pour référence et ne deviennent pas des tâches.

Déplacez une tâche entre ces deux listes pour déplacer aussi la tâche correspondante. Microsoft To Do n’est jamais partagé avec un Fleet Travail.

Les grandes listes peuvent nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles dont l’échéance est aujourd’hui ou qui sont récemment en retard sont importées au fur et à mesure. Un e-mail marqué d’un indicateur renvoie vers Outlook. Si une conversation contient déjà une tâche ouverte issue de votre boîte Outlook connectée, la tâche importée s’y ajoute.

## Ce qui reste synchronisé

- Une tâche terminée dans Microsoft To Do clôture la tâche ici. **Annuler** permet de la rétablir.
- Rouvrir une tâche dans Microsoft To Do peut aussi rouvrir la tâche ici. Les modifications du titre ou de l’échéance d’une tâche ouverte sont également répercutées ici.
- Déplacer une tâche à une date ultérieure met sa tâche en attente jusque-là. La déplacer à aujourd’hui ou à une date antérieure réactive une tâche en attente. Une tâche avec un envoi programmé conserve son heure.
- Supprimer l’une de vos tâches dans Microsoft To Do met fin au lien et laisse la tâche ici.

## Vos tâches dans Microsoft To Do

Vos tâches ouvertes apparaissent aussi dans Microsoft To Do, y compris celles en attente et celles qui patientent, avec leur échéance et un lien vers la tâche : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Professionnel - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore déterminée est classée dans Professionnel, puis déplacée une fois sa catégorie connue.

Le contenu des messages de la tâche reste ici. Une liste appelée **The Machine** devient **Professionnel - The Machine**, avec ses tâches.

Microsoft To Do ne peut pas recevoir de consignes d’autres applications. Les copies qui nécessitent votre attention sont donc marquées comme importantes, contrairement à celles qui patientent ou sont en attente. Triez une liste par importance pour les voir en haut. Si vous modifiez ce réglage vous-même, il reste ainsi jusqu’au déplacement de la tâche.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée au jour où elle revient. Quand elle attend d’autres personnes, sa copie reçoit la catégorie **En attente** et est déplacée à la date de suivi. L’échéance initiale reste sur la tâche dans The Machine. Vos notes personnelles restent telles que vous les avez écrites.

Une tâche qui semble terminée est cochée dans Microsoft To Do et est rouverte si elle revient. Un nouveau titre défini ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Microsoft To Do depuis : dans ce cas, votre titre est conservé.

Si l’une de ces listes est partagée, aucune copie n’y est envoyée. Déplacer une copie vers une autre de vos listes non partagées conserve le lien. Déplacer une tâche vers une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- La tâche est marquée **Fait** ou **Pas nécessaire** ici lorsqu’elle est terminée dans Microsoft To Do, y compris si vous terminez vous-même l’une de vos tâches. **Annuler** la rouvre dans Microsoft To Do. Vos propres tâches ne sont jamais supprimées dans Microsoft To Do. Microsoft To Do ne peut pas déplacer une tâche d’une liste à une autre. Si une copie change de catégorie, elle est recréée dans l’autre liste et l’ancienne copie est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste où elle est.
- Supprimer une copie dans Microsoft To Do clôture sa tâche ici comme **Pas nécessaire**, avec l’option **Annuler**.
- Terminer une tâche dans Microsoft To Do clôture sa tâche ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches. Terminer une tâche dans l’une des applications clôture la tâche ici, ainsi que ses copies dans les autres applications.

Pour arrêter cela, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches sont toujours importées. Si vous réactivez l’option, seules les tâches que vous choisissez à partir de ce moment sont envoyées à Microsoft To Do.

## Connecter Microsoft To Do

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Microsoft To Do, puis sélectionnez **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. Aucune catégorie Professionnel ou Personnel ne vous est demandée : sa fiche affiche **Professionnel et personnel**. Sur une Machine hébergée, vous pouvez aussi trouver Microsoft To Do sous **Autres sources**, sur la page de configuration. Si vous utilisez The Machine vous-même, associez-la d’abord à votre compte.

## Déconnecter Microsoft To Do

Dans **Connexions**, ouvrez Microsoft To Do, puis sélectionnez **Détails** et **Déconnecter**. Sur une Machine hébergée, sélectionnez **Retirer** sur la page de configuration. Les tâches déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
