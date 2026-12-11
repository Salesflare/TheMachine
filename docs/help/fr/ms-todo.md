---
title: Microsoft To Do
area: connections
summary: Importez vos tâches Microsoft To Do en cours dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’une des deux applications l’est aussi dans l’autre.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 1ad6df7af223a3bb
---
## Déplacer vos tâches

Connectez Microsoft To Do pour importer les tâches en cours de vos propres listes. Pas besoin de les exporter au préalable. Leurs titres et leurs dates d’échéance sont aussi importés. Les listes partagées ne sont pas importées. Chaque tâche est classée dans Travail ou Personnel selon son sujet, comme une tâche que vous ajoutez. Une tâche que vous placez dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans cette catégorie. Les tâches récemment terminées sont conservées comme contexte et ne deviennent pas des tâches.

Déplacez une tâche entre ces deux listes et sa tâche associée est déplacée aussi. Microsoft To Do n’est jamais partagé avec un Fleet Travail.

L’importation des grandes listes peut prendre plusieurs étapes. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches et celles dont l’échéance est aujourd’hui ou récemment dépassée sont importées au fur et à mesure. Un e-mail marqué d’un drapeau renvoie vers Outlook. Si une tâche en cours est déjà associée à la même conversation depuis votre boîte Outlook connectée, la tâche la rejoint.

## Ce qui reste synchronisé

- Une tâche terminée dans Microsoft To Do clôt la tâche ici. **Annuler** la rétablit.
- La réouverture d’une tâche dans Microsoft To Do peut aussi la rouvrir ici. Les modifications apportées au titre ou à l’échéance d’une tâche en cours sont également répercutées ici.
- Reporter une tâche à un jour ultérieur met sa tâche associée en attente jusqu’à cette date. La ramener à aujourd’hui ou à une date antérieure réactive une tâche en attente. Une tâche avec un envoi programmé conserve son heure.
- Si vous supprimez l’une de vos tâches dans Microsoft To Do, le lien est rompu et la tâche reste ici.

## Vos tâches dans Microsoft To Do

Vos tâches en cours apparaissent aussi dans Microsoft To Do, y compris celles mises en attente ou en attente d’une réponse, avec leur échéance et un lien vers la tâche : les tâches personnelles dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore certaine est classée dans Travail, puis déplacée une fois sa catégorie connue.

Les messages de la tâche restent ici. Une liste appelée **The Machine** qui existait déjà devient **Travail - The Machine**, avec ses tâches.

Microsoft To Do ne peut pas recevoir d’instructions d’autres applications. Les copies qui nécessitent votre attention sont donc marquées comme importantes, contrairement à celles en attente ou mises en attente. Triez une liste par importance pour les afficher en haut. Si vous modifiez ce réglage, il reste tel quel jusqu’au déplacement de la tâche.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée au jour où elle revient. Quand elle attend une réponse, sa copie reçoit la catégorie **En attente** et est déplacée à la date prévue pour faire le point. L’échéance initiale reste sur la tâche dans The Machine. Vos notes personnelles restent telles que vous les avez écrites.

Une copie conservée pour une notification programmée reste ouverte et prend cette date jusqu’à ce que sa tâche soit clôturée ou que la période de conservation prenne fin. Sinon, une tâche qui semble terminée est cochée dans Microsoft To Do et rouverte si elle revient. Un nouveau titre saisi ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Microsoft To Do depuis. Dans ce cas, votre titre est conservé.

Si l’une de ces listes est partagée, aucune copie n’y est ajoutée. Déplacer une copie vers une autre de vos listes non partagées conserve le lien. Déplacer une tâche vers une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- La commande Fait ou Pas nécessaire ici termine la tâche dans Microsoft To Do, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre dans Microsoft To Do. Vos propres tâches ne sont jamais supprimées dans Microsoft To Do. Microsoft To Do ne peut pas déplacer une tâche d’une liste à l’autre. Une copie dont la catégorie change est donc créée dans l’autre liste, et l’ancienne copie est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste à sa place.
- Supprimer une copie dans Microsoft To Do clôt sa tâche ici avec le statut Pas nécessaire. Vous pouvez **Annuler** cette action.
- Une tâche terminée dans Microsoft To Do clôt sa tâche ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches. Terminer une tâche dans une application la clôt ici et clôt aussi ses copies dans les autres applications.

Pour désactiver cette fonction, désactivez **Ajouter et clôturer des tâches** sous **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous déciderez d’envoyer à partir de ce moment seront transmises à Microsoft To Do.

## Connecter le service

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Microsoft To Do, puis **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. L’application ne vous demande pas de choisir entre Travail et Personnel : sa fiche affiche **Professionnel et personnel**. Sur une Machine hébergée, vous pouvez aussi trouver le service sous **Autres sources** dans la page de configuration. Si vous gérez The Machine vous-même, associez d’abord votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Microsoft To Do, puis **Détails** et **Déconnecter**. Sur une Machine hébergée, utilisez **Retirer** dans la page de configuration. Les tâches déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
