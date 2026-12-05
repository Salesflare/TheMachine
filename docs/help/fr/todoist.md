---
title: Todoist
area: connections
summary: Les tâches Todoist qui comptent maintenant deviennent des tâches, et vos tâches apparaissent aussi dans Todoist. Une tâche terminée d’un côté l’est aussi de l’autre.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 9ce07ab0d6bc55cb
---
## Ce que l’intégration lit

Vos propres tâches dans Todoist. Une tâche devient une tâche à faire quand elle compte maintenant :

- Son échéance est aujourd’hui ou dans les deux dernières semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre aux questions et à compléter votre [Graph](graph.md), sans créer de tâche. Une tâche devient une tâche à faire quand son échéance arrive.

Son titre reste le vôtre, tout comme son échéance. The Machine complète le reste, comme pour toute tâche que vous ajoutez.

Les projets partagés sont exclus, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous ont été attribuées.

Todoist contient à la fois vos tâches professionnelles et personnelles. Chacune va dans Professionnel ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Work - The Machine** ou **Personal - The Machine** va dans la catégorie correspondante. Déplacez-la dans l’autre projet et sa tâche à faire y sera déplacée aussi. Todoist n’est jamais partagé avec un Fleet Travail.

## Une tâche terminée d’un côté l’est aussi de l’autre

- Tâche terminée dans Todoist : sa tâche à faire se clôture automatiquement. **Annuler** la rouvre. Si une tâche récurrente est terminée dans Todoist, sa tâche à faire se clôture pour cette occurrence. Si elle est déplacée à un autre jour, sa tâche à faire est simplement déplacée aussi.
- Tâche rouverte dans Todoist : sa tâche à faire est rouverte.
- Nouveau titre ou nouvelle échéance dans Todoist : sa tâche à faire est mise à jour.
- Tâche déplacée à une date ultérieure dans Todoist : sa tâche à faire est mise en attente jusqu’à cette date. Si elle est déplacée à aujourd’hui ou à une date antérieure, la tâche à faire mise en attente réapparaît. Une tâche à faire avec un envoi programmé conserve son heure.
- Tâche supprimée dans Todoist : sa tâche à faire reste ici, mais n’est plus liée à cette tâche.

## Vos tâches à faire dans Todoist

Vos tâches à faire dans **Pour vous** apparaissent aussi dans Todoist, avec le libellé **Machine** et leur échéance : celles de la catégorie Personnel dans un projet appelé **Personal - The Machine**, et celles de la catégorie Professionnel dans **Work - The Machine**. Vous pouvez renommer ces projets. Une tâche à faire dont la catégorie n’est pas encore déterminée va dans Professionnel, puis est déplacée une fois sa catégorie connue.

Avec l’offre gratuite de Todoist, si vous n’avez plus de place pour un autre projet, les tâches vont dans votre boîte de réception. C’est aussi le cas si vous partagez ce projet. Chacune renvoie à la tâche à faire correspondante et à son chat.

Quand vous mettez une tâche à faire en attente, sa copie reste ouverte et est déplacée au jour où elle réapparaît. Si elle attend une réponse, sa copie reçoit le libellé **en attente** et est déplacée à la date de relance. L’échéance de la tâche à faire reste la date limite de la tâche dans Todoist (avec Todoist Pro et Business, sauf si la tâche a déjà une échéance) ou apparaît sous la forme d’une ligne « Échéance » dans sa description. De retour dans **Pour vous**, seules les tâches ajoutées par votre Machine y apparaissent.

Les messages de la tâche à faire restent ici. Un projet appelé **The Machine** créé précédemment devient **Work - The Machine**, avec ses tâches.

- Copie déplacée à une date ultérieure dans Todoist : sa tâche à faire est mise en attente jusqu’à cette date, sans changer d’échéance.
- Tâche terminée ou marquée **Pas nécessaire** ici : la tâche correspondante est aussi terminée dans Todoist, même s’il s’agit d’une de vos propres tâches. **Annuler** la rouvre dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : sa tâche à faire est clôturée comme **Pas nécessaire**, avec l’option **Annuler**.
- Tâche déplacée dans un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Tâche terminée dans Todoist : sa tâche à faire est clôturée ici, comme pour vos propres tâches.

Si plusieurs applications de gestion des tâches sont connectées (Todoist et Microsoft To Do, ou deux comptes Todoist), chacune reçoit toutes les tâches à faire. Une tâche terminée dans une application clôture la tâche à faire ici et dans les autres applications.

Pour désactiver cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous décidez d’ajouter à partir de ce moment seront envoyées dans Todoist.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, puis Todoist. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, puis Todoist. Sur votre propre ordinateur, associez d’abord votre compte.
2. Sélectionnez **Se connecter avec Todoist** et autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et votre compte Todoist s’affiche.

Vous n’avez pas à choisir entre Professionnel et Personnel : la carte affiche **Professionnel et personnel**.

## Coller un jeton d’API

Sous **Ou collez un jeton d’API**, sélectionnez **Obtenir votre jeton**. Todoist ouvre **Paramètres**, **Intégrations**, puis **Développeur** : copiez votre jeton d’API, collez-le et sélectionnez **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les données déjà importées restent ici, et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi sélectionner **Retirer** à côté de Todoist sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Si vous avez collé un jeton, réinitialisez-le sous **Développeur**.
