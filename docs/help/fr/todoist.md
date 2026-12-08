---
title: Todoist
area: connections
summary: Vos tâches Todoist qui comptent maintenant deviennent des tâches à faire, et vos tâches à faire apparaissent dans Todoist. Une tâche terminée dans l’un ou l’autre est terminée dans les deux.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: e96272ef8c814986
---
## Ce que Todoist transmet

Vos propres tâches dans Todoist. Une tâche devient une tâche à faire quand elle compte maintenant :

- Son échéance est aujourd’hui ou remonte aux deux dernières semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre aux questions et à compléter votre [Graph](graph.md), sans devenir une tâche à faire. Une tâche devient une tâche à faire à son échéance.

Son titre reste le vôtre, tout comme son échéance. The Machine complète le reste, comme pour toute tâche à faire que vous ajoutez.

Les projets partagés restent à l’écart, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous sont attribuées.

Todoist regroupe le travail et les tâches personnelles : chaque tâche est classée dans Travail ou Personnel selon son sujet, comme une tâche à faire que vous ajoutez. Une tâche que vous placez dans **Travail - The Machine** ou **Personnel - The Machine** est classée dans la catégorie correspondante. Déplacez-la dans l’autre projet et sa tâche à faire suivra. Todoist n’est jamais partagé avec une Fleet Travail.

## Terminer d’un côté ou de l’autre

- Terminée dans Todoist : sa tâche à faire est clôturée automatiquement. **Annuler** la rouvre. Si une tâche récurrente est terminée dans Todoist, sa tâche à faire est clôturée pour cette occurrence. Si vous la déplacez à un autre jour, sa tâche à faire est simplement déplacée aussi.
- Rouverte dans Todoist : sa tâche à faire est rouverte.
- Nouveau titre ou nouvelle échéance dans Todoist : sa tâche à faire est mise à jour.
- Déplacée à un jour ultérieur dans Todoist : sa tâche à faire est mise en attente jusqu’à cette date. Si elle est déplacée à aujourd’hui ou à une date antérieure, la tâche à faire en attente réapparaît. Une tâche à faire avec l’option Envoyer plus tard conserve son heure.
- Supprimée dans Todoist : sa tâche à faire reste ici, mais n’est plus liée à la tâche.

## Vos tâches à faire dans Todoist

Vos tâches à faire ouvertes apparaissent aussi dans Todoist, y compris celles en attente et celles qui attendent une réponse, avec le libellé **Machine** et leur échéance : les tâches personnelles dans un projet nommé **Personnel - The Machine**, les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces projets. Une tâche à faire dont la catégorie n’est pas encore certaine est classée dans Travail, puis déplacée une fois sa catégorie connue.

Avec l’offre gratuite de Todoist, s’il n’y a plus de place pour un autre projet, les tâches vont dans votre boîte de réception. C’est aussi le cas si vous partagez ce projet. Chacune renvoie à sa tâche à faire et à son chat.

Quand vous mettez une tâche à faire en attente, sa copie reste ouverte et est déplacée au jour où elle réapparaît. Quand elle attend une réponse, sa copie reçoit le libellé **en attente** et est déplacée à la date prévue pour reprendre contact. L’échéance de la tâche à faire reste la date limite de la tâche (avec Todoist Pro et Business, sauf si elle a déjà une de vos échéances) ou apparaît sur une ligne « Échéance » dans sa description. De retour dans **Pour vous**, seules les tâches ajoutées par votre Machine apparaissent.

Une tâche à faire qui semble terminée est cochée dans Todoist et est rouverte si elle réapparaît. Un nouveau titre ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Todoist entre-temps : dans ce cas, votre titre est conservé.

Les messages de la tâche à faire restent ici. Un ancien projet nommé **The Machine** devient **Travail - The Machine**, avec ses tâches.

- Copie déplacée à un jour ultérieur dans Todoist : sa tâche à faire est mise en attente jusqu’à cette date, et son échéance ne change pas.
- Terminée ou marquée Pas nécessaire ici : sa tâche est aussi terminée dans Todoist, même s’il s’agit de l’une de vos propres tâches. **Annuler** la rouvre dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : sa tâche à faire est clôturée comme Pas nécessaire, avec l’option **Annuler**.
- Tâche déplacée dans un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Terminée dans Todoist : sa tâche à faire est clôturée ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Todoist et Microsoft To Do, ou deux comptes Todoist), chacune reçoit toutes les tâches à faire. Lorsqu’une tâche est terminée dans une application, elle est clôturée ici, ainsi que ses copies dans les autres applications.

Pour arrêter cela, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisirez à partir de ce moment seront envoyées à Todoist.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Todoist. Ou sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Todoist. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Cliquez sur **Se connecter avec Todoist** et autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et votre compte Todoist s’affiche.

Vous n’avez pas à choisir entre Travail et Personnel : la carte affiche **Professionnel et personnel**.

## Coller un jeton d’API

Sous **Ou collez un jeton d’API**, cliquez sur **Obtenir votre jeton**. Todoist ouvre **Paramètres**, **Intégrations**, **Développeur** : copiez votre jeton d’API, collez-le, puis cliquez sur **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Retirer Todoist

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et cliquez sur **Déconnecter**. Les éléments déjà importés restent, et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi cliquer sur **Retirer** à côté de Todoist sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Pour un jeton collé, réinitialisez-le sous **Développeur**.
