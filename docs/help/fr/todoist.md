---
title: Todoist
area: connections
summary: Les tâches Todoist qui comptent maintenant sont ajoutées à vos tâches à faire, qui apparaissent aussi dans Todoist. Une tâche terminée dans l’un ou l’autre l’est dans les deux.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76846a55ac5e2b7
---
## Données lues

Vos tâches personnelles dans Todoist. Une tâche est ajoutée à vos tâches à faire quand elle compte maintenant :

- Elle arrive à échéance aujourd’hui ou est arrivée à échéance au cours des deux dernières semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre aux questions et à compléter votre [Graph](graph.md), sans devenir une tâche à faire. Une tâche devient une tâche à faire quand son échéance arrive.

Son titre reste le vôtre, tout comme sa date d’échéance. The Machine complète le reste, comme pour toute tâche à faire que vous ajoutez.

Les projets partagés sont exclus, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous ont été attribuées.

## Fait des deux côtés

- Tâche terminée dans Todoist : la tâche à faire correspondante se clôt automatiquement. **Annuler** la rouvre. Une tâche récurrente terminée dans Todoist clôt sa tâche à faire pour cette occurrence. Si elle est déplacée à un autre jour, sa tâche à faire est également déplacée.
- Tâche rouverte dans Todoist : sa tâche à faire est rouverte.
- Nouveau titre ou nouvelle date d’échéance dans Todoist : la tâche à faire est mise à jour.
- Tâche supprimée dans Todoist : sa tâche à faire reste ici, sans être liée à la tâche.

## Vos tâches à faire dans Todoist

Les nouvelles tâches à faire dans la zone de la connexion (**Travail** ou **Perso**) apparaissent aussi dans Todoist, dans un projet appelé **The Machine**, avec l’étiquette **machine** et leur date d’échéance. Avec l’offre gratuite de Todoist, s’il n’y a plus de place pour un autre projet, elles sont ajoutées à votre boîte de réception. C’est aussi le cas si vous partagez ce projet. Chaque tâche à faire renvoie à sa fiche et à son chat.

Les messages de la tâche à faire restent ici. Une tâche à faire dont la zone n’est pas certaine n’est pas ajoutée.

- Tâche marquée comme **Fait** ou **Pas nécessaire** ici : la tâche correspondante est aussi terminée dans Todoist, même s’il s’agit d’une de vos propres tâches. **Annuler** la rouvre dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : la tâche à faire est clôturée avec le statut **Pas nécessaire**. Vous pouvez la rouvrir avec **Annuler**.
- Tâche déplacée vers un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Tâche terminée dans Todoist : la tâche à faire est clôturée ici, comme pour vos propres tâches.

Pour arrêter cela, désactivez **Peut agir** dans **Détails**. Vos tâches continueront d’être ajoutées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment seront envoyées dans Todoist. Si deux connexions Todoist se trouvent dans la même zone, les copies sont envoyées à la première.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Todoist. Ou, sur la page de configuration d’une Machine hébergée à l’adresse app.themachine.computer/setup : **Autres sources**, Todoist. Sur votre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Todoist** et autorisez l’accès.
3. De retour dans The Machine, elle vérifie immédiatement la connexion et affiche votre compte Todoist.

Choisissez **Travail** ou **Perso**, comme pour n’importe quelle connexion. Les tâches correspondantes deviennent des tâches à faire dans cette zone.

## Coller un jeton API à la place

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Dans Todoist, ouvrez **Paramètres**, **Intégrations**, **Développeur**. Copiez votre jeton API, collez-le, puis appuyez sur **Connecter**. Sur votre ordinateur, `assistant connect todoist` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent ici, et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Todoist dans la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist, ouvrez **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Si vous avez collé un jeton, réinitialisez-le dans **Développeur**.
