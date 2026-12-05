---
title: Todoist
area: connections
summary: Vos tâches Todoist qui comptent maintenant deviennent des tâches, et vos tâches apparaissent aussi dans Todoist. Une tâche terminée d’un côté l’est aussi de l’autre.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 8c4c8b693b463b2e
---
## Ce qu’elle lit

Vos propres tâches dans Todoist. Une tâche devient une tâche à faire quand elle compte maintenant :

- Elle arrive à échéance aujourd’hui ou est arrivée à échéance au cours des deux dernières semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre aux questions et à compléter votre [Graph](graph.md), sans créer de tâche à faire. Une tâche devient une tâche à faire à son échéance.

Son titre reste le vôtre, tout comme sa date d’échéance. The Machine complète le reste, comme pour toute tâche que vous ajoutez.

Les projets partagés sont exclus, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous ont été attribuées.

## Fait des deux côtés

- Tâche terminée dans Todoist : la tâche à faire associée est automatiquement marquée comme terminée. **Annuler** la rouvre. Si vous terminez une tâche récurrente dans Todoist, la tâche à faire associée est terminée pour cette occurrence. Si vous la déplacez à un autre jour, la tâche à faire est également déplacée.
- Tâche rouverte dans Todoist : la tâche à faire associée est rouverte.
- Nouveau titre ou nouvelle date d’échéance dans Todoist : la tâche à faire est mise à jour.
- Tâche supprimée dans Todoist : la tâche à faire reste ici, mais n’est plus liée à cette tâche.

## Vos tâches à faire dans Todoist

Vos tâches à faire dans **Pour vous** apparaissent aussi dans Todoist, avec l’étiquette **machine** et leur date d’échéance : les tâches Perso dans un projet appelé **Perso - The Machine**, celles du Travail dans **Travail - The Machine**. Vous pouvez renommer ces projets. Une tâche à faire dont la zone n’est pas encore déterminée est ajoutée à Travail, puis déplacée une fois sa zone connue.

Avec l’offre gratuite de Todoist, s’il n’y a plus de place pour un autre projet, les tâches sont ajoutées à votre boîte de réception. C’est aussi le cas si vous partagez ce projet. Chaque tâche renvoie à la tâche à faire et à son chat.

Quand une tâche à faire quitte **Pour vous** (elle est en attente d’autres personnes ou vous la mettez en attente), sa copie est marquée comme terminée dans Todoist. Elle est rouverte quand la tâche à faire revient. Les messages de la tâche à faire restent ici. Un projet appelé **The Machine** devient **Travail - The Machine**, avec ses tâches.

- Tâche marquée comme terminée ou Pas nécessaire ici : elle est aussi marquée comme terminée dans Todoist, même s’il s’agit de l’une de vos propres tâches. **Annuler** la rouvre dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : la tâche à faire est marquée comme Pas nécessaire, avec **Annuler**.
- Tâche déplacée vers un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Tâche terminée dans Todoist : la tâche à faire est marquée comme terminée ici, comme pour vos propres tâches.

Pour arrêter la synchronisation, désactivez **Peut agir** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez l’option, seules les tâches que vous décidez d’ajouter à partir de ce moment sont envoyées à Todoist. Si une seule application de tâches est connectée, elle reçoit toutes vos tâches à faire. Si plusieurs applications sont connectées (Todoist et Microsoft To Do, ou deux comptes Todoist), chacune reçoit celles de sa zone. Si deux applications sont connectées à la même zone, c’est la première qui les reçoit.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, puis Todoist. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, puis Todoist. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Todoist**, puis autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et votre compte Todoist s’affiche.

Choisissez **Travail** ou **Perso**, comme pour n’importe quelle connexion. Les tâches deviennent des tâches à faire dans cette zone.

## Coller plutôt un jeton d’API

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Dans Todoist, ouvrez **Paramètres**, **Intégrations**, **Développeur**, puis copiez votre jeton d’API, collez-le et appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent ici et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Todoist sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Si vous avez collé un jeton, réinitialisez-le sous **Développeur**.
