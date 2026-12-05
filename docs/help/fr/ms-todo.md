---
title: Microsoft To Do
area: connections
summary: Importez vos tâches ouvertes de Microsoft To Do dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’un ou l’autre est terminée dans les deux.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: a23d1220e4cd0fd7
---
## Importer vos tâches

Connectez Microsoft To Do pour importer les tâches ouvertes de vos propres listes. Pas besoin de les exporter au préalable. Leurs titres et leurs échéances sont importés avec elles. Les listes partagées ne sont pas importées. Les tâches terminées récemment sont conservées comme contexte, mais ne deviennent pas des tâches à faire.

Les grandes listes peuvent nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches ainsi que celles dont l’échéance est aujourd’hui ou qui sont en retard depuis peu sont importées au bon moment. Un e-mail marqué d’un indicateur renvoie vers Outlook. Si une tâche à faire ouverte est déjà associée à la même conversation dans votre boîte Outlook connectée, la tâche y est ajoutée.

## Ce qui reste synchronisé

- Une tâche terminée dans Microsoft To Do ferme la tâche à faire ici. **Annuler** la rétablit.
- Rouvrir une tâche dans Microsoft To Do peut aussi rouvrir la tâche à faire ici. Les modifications du titre ou de l’échéance d’une tâche ouverte sont également répercutées ici.
- Supprimer l’une de vos tâches dans Microsoft To Do met fin au lien, mais la tâche à faire reste ici.

## Vos tâches à faire dans Microsoft To Do

Vos tâches à faire dans **Pour vous** apparaissent aussi dans Microsoft To Do, avec leur échéance et un lien vers la tâche à faire : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche à faire dont le domaine n’est pas encore clair est ajoutée à Travail, puis déplacée quand son domaine est connu.

Les messages de la tâche à faire restent ici. Une liste appelée **The Machine** qui existait déjà devient **Travail - The Machine**, avec ses tâches.

Quand une tâche à faire quitte **Pour vous** (elle est en attente d’autres personnes ou vous la mettez en attente), sa copie est marquée comme terminée dans Microsoft To Do. Elle est rouverte quand la tâche à faire revient. Si l’une de ces listes est partagée, aucune copie n’y est ajoutée. Déplacer une copie vers une autre de vos listes non partagées conserve le lien. Déplacer une tâche vers une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- Marquer une tâche comme **Fait** ou **Pas nécessaire** ici la termine dans Microsoft To Do, y compris si vous terminez vous-même l’une de vos tâches. **Annuler** la rouvre là-bas. Vos propres tâches ne sont jamais supprimées dans Microsoft To Do. Microsoft To Do ne permet pas de déplacer une tâche d’une liste à une autre. Si son domaine change, une nouvelle copie est donc créée dans l’autre liste et l’ancienne est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste là où elle se trouve.
- Supprimer une copie dans Microsoft To Do ferme sa tâche à faire ici avec le statut Pas nécessaire. Vous pouvez l’annuler avec **Annuler**.
- Une tâche terminée dans Microsoft To Do ferme sa tâche à faire ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches à faire. Terminer une tâche dans l’une d’elles ferme la tâche à faire ici, ainsi que ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Peut agir** sous **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment seront envoyées vers Microsoft To Do.

## Connecter

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Microsoft To Do, puis **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. Sur une Machine hébergée, vous pouvez aussi le trouver sous **Autres sources** sur la page de configuration. Si vous gérez The Machine vous-même, associez-la d’abord à votre compte.

## Retirer

Dans **Connexions**, ouvrez Microsoft To Do, puis **Détails** et **Déconnecter**. Sur une Machine hébergée, utilisez **Retirer** sur la page de configuration. Les tâches à faire déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
