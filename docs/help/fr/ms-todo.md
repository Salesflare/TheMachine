---
title: Microsoft To Do
area: connections
summary: Importez vos tâches Microsoft To Do ouvertes dans The Machine et retrouvez-y aussi vos tâches. Une tâche terminée dans l’un ou l’autre le sera dans les deux.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 59997092f0868d94
---
## Importer vos tâches

Connectez Microsoft To Do pour importer les tâches ouvertes de vos propres listes. Pas besoin de les exporter au préalable. Leurs titres et leurs dates d’échéance sont aussi importés. Les listes partagées ne sont pas importées. Chaque tâche est classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche que vous placez dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante. Les tâches récemment terminées sont conservées pour le contexte et ne deviennent pas des tâches.

Déplacez une tâche entre ces deux listes et la tâche correspondante est déplacée aussi. Microsoft To Do n’est jamais partagé avec une Fleet Travail.

Les grandes listes peuvent nécessiter plusieurs passages. **Activité** indique le nombre de tâches importées une fois l’importation terminée. Ensuite, les nouvelles tâches, celles à échéance aujourd’hui et celles dont l’échéance est récemment dépassée sont importées au fur et à mesure. Un e-mail signalé renvoie vers Outlook. Si la même conversation a déjà une tâche ouverte issue de votre boîte Outlook connectée, la tâche s’y rattache.

## Synchronisation

- Une tâche terminée dans Microsoft To Do clôture la tâche correspondante ici. **Annuler** la rétablit.
- Si vous rouvrez une tâche dans Microsoft To Do, la tâche correspondante peut aussi être rouverte ici. Les modifications du titre ou de la date d’échéance d’une tâche ouverte sont également répercutées ici.
- Si vous déplacez une tâche à un jour ultérieur, sa tâche correspondante est mise en attente jusque-là. Si vous la déplacez à aujourd’hui ou à une date antérieure, la tâche mise en attente réapparaît. Une tâche avec un envoi programmé conserve son heure.
- Si vous supprimez l’une de vos tâches dans Microsoft To Do, le lien est rompu et la tâche correspondante reste ici.

## Vos tâches dans Microsoft To Do

Vos tâches ouvertes apparaissent aussi dans Microsoft To Do, y compris celles en attente et celles qui attendent une réponse, avec leur date d’échéance et un lien vers la tâche correspondante : les tâches personnelles dans une liste appelée **Personnel - The Machine**, celles du travail dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche dont la catégorie n’est pas encore certaine est classée dans Travail, puis déplacée lorsque sa catégorie est connue.

Les messages de la tâche restent ici. Une liste appelée **The Machine** qui existait déjà devient **Travail - The Machine**, avec ses tâches.

Microsoft To Do ne peut pas recevoir de consignes d’autres applications. Les copies qui nécessitent votre attention sont donc marquées comme importantes, contrairement à celles en attente ou mises en attente. Triez une liste par importance pour les voir en haut. Si vous modifiez ce réglage vous-même, il reste en place jusqu’au déplacement de la tâche.

Lorsque vous mettez une tâche en attente, sa copie reste ouverte et est déplacée au jour où elle revient. Lorsqu’elle attend une réponse, sa copie reçoit la catégorie **En attente** et est déplacée à la date de la prochaine vérification. La date limite initiale reste sur la tâche dans The Machine. Vos notes personnelles restent telles quelles.

Déplacez vous-même une copie à un jour ultérieur et la tâche correspondante est déplacée aussi, ainsi que ses autres copies. Une date définie par The Machine ne compte jamais comme une nouvelle mise en attente.

Une copie conservée pour une notification programmée reste ouverte et prend cette date jusqu’à la clôture de la tâche correspondante ou jusqu’à la fin de la période de conservation. Sinon, une tâche qui semble terminée est cochée dans Microsoft To Do, puis rouverte si elle réapparaît. Si vous modifiez son titre ici, la modification est également répercutée sur sa copie, sauf si vous avez changé le titre dans Microsoft To Do entre-temps. Dans ce cas, votre titre est conservé.

Si l’une de ces listes est partagée, aucune copie n’y est envoyée. Déplacer une copie vers une autre de vos listes non partagées conserve le lien. Déplacer une tâche vers une liste partagée, ou partager sa liste, empêche votre Machine de la modifier.

- Marquer une tâche comme **Fait** ou **Pas nécessaire** ici la termine dans Microsoft To Do, y compris les tâches que vous avez créées vous-même et que vous clôturez. **Annuler** la rouvre dans Microsoft To Do. Vos propres tâches ne sont jamais supprimées dans Microsoft To Do. Comme Microsoft To Do ne peut pas déplacer une tâche d’une liste à l’autre, une copie dont la catégorie change est recréée dans l’autre liste, puis l’ancienne copie est supprimée. Une copie à laquelle vous avez ajouté des notes, un rappel ou un fichier reste où elle est.
- Supprimer une copie dans Microsoft To Do clôture la tâche correspondante ici comme **Pas nécessaire**, avec **Annuler**.
- Une tâche terminée dans Microsoft To Do clôture la tâche correspondante ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Microsoft To Do et Todoist, ou deux comptes Microsoft To Do), chacune reçoit toutes les tâches. Une tâche terminée dans une application clôture la tâche correspondante ici, ainsi que ses copies dans les autres applications.

Pour désactiver cette fonction, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continueront d’être importées. Si vous réactivez l’option, seules les tâches que vous choisirez à partir de ce moment seront envoyées à Microsoft To Do.

## Connecter l’application

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Microsoft To Do, puis **Se connecter avec Microsoft** et autorisez l’accès. Vous pouvez utiliser un compte personnel, professionnel ou scolaire. L’application ne vous demande pas de choisir entre Travail et Personnel : sa fiche affiche **Professionnel et personnel**. Sur une Machine hébergée, vous pouvez aussi la trouver dans **Autres sources** sur la page de configuration. Si vous hébergez The Machine vous-même, associez-la d’abord à votre compte.

## Supprimer la connexion

Dans **Connexions**, ouvrez Microsoft To Do, puis **Détails** et **Déconnecter**. Sur une Machine hébergée, **Retirer ↗** ouvre l’application sur votre page de configuration : appuyez sur **Retirer** à cet endroit. Les tâches déjà importées restent ici et vos listes Microsoft To Do ne changent pas.
