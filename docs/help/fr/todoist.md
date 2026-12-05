---
title: Todoist
area: connections
summary: Vos tâches Todoist importantes maintenant apparaissent dans The Machine, et vos tâches dans The Machine apparaissent dans Todoist. Une tâche terminée dans l’un apparaît comme terminée dans l’autre.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 81f036bf9ce3e83f
---
## Ce que The Machine lit

Vos propres tâches dans Todoist. Une tâche devient une tâche dans The Machine quand elle compte maintenant :

- Elle arrive à échéance aujourd’hui, ou est arrivée à échéance au cours des deux dernières semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre aux questions et à compléter votre [Graph](graph.md), sans créer de tâche. Une tâche devient une tâche dans The Machine quand elle arrive à échéance.

Son titre reste le vôtre, tout comme sa date d’échéance. The Machine complète le reste, comme pour toute tâche que vous ajoutez.

Les projets partagés restent de côté, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous ont été attribuées.

## Une tâche terminée d’un côté l’est aussi de l’autre

- Tâche terminée dans Todoist : la tâche correspondante se clôture automatiquement. **Annuler** la rouvre. Une tâche récurrente terminée dans Todoist clôture la tâche correspondante pour cette occurrence. Si elle est déplacée à un autre jour, la tâche correspondante est aussi déplacée.
- Tâche rouverte dans Todoist : la tâche correspondante est rouverte.
- Nouveau titre ou nouvelle date d’échéance dans Todoist : la tâche correspondante est mise à jour.
- Tâche supprimée dans Todoist : la tâche correspondante reste ici, sans être liée à la tâche Todoist.

## Vos tâches dans Todoist

Vos tâches dans **Pour vous** apparaissent aussi dans Todoist, avec l’étiquette **machine** et leur date d’échéance : celles de la catégorie Perso dans un projet appelé **Perso - The Machine**, celles de la catégorie Travail dans **Travail - The Machine**. Vous pouvez renommer ces projets. Une tâche dont la catégorie n’est pas encore certaine est ajoutée à Travail, puis déplacée une fois sa catégorie connue.

Avec l’offre gratuite de Todoist, si vous ne pouvez pas ajouter de projet, les tâches sont placées dans votre boîte de réception. Elles y sont aussi si vous partagez le projet. Chaque tâche renvoie à la tâche correspondante dans The Machine et à son chat.

Quand une tâche quitte **Pour vous** (parce qu’elle attend une réponse ou que vous la mettez en attente), sa copie est marquée comme terminée dans Todoist. Elle est rouverte quand la tâche revient dans **Pour vous**. Les messages de la tâche restent ici. Un projet précédemment appelé **The Machine** devient **Travail - The Machine**, avec ses tâches.

- Tâche terminée ou marquée comme **Pas nécessaire** ici : la tâche correspondante est aussi terminée dans Todoist, même s’il s’agit de l’une de vos propres tâches. **Annuler** la rouvre dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : la tâche correspondante est clôturée comme **Pas nécessaire**, avec **Annuler**.
- Tâche déplacée dans un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Tâche terminée dans Todoist : la tâche correspondante est clôturée ici, comme vos propres tâches.

Si plusieurs applications de tâches sont connectées (Todoist et Microsoft To Do, ou deux comptes Todoist), chacune reçoit toutes vos tâches. Terminer une tâche dans une application la clôture ici et clôture aussi ses copies dans les autres applications.

Pour arrêter cela, désactivez **Peut agir** dans **Détails**. Vos tâches continuent d’être importées. Une fois l’option réactivée, seules les tâches que vous choisirez à partir de ce moment seront envoyées à Todoist.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Todoist. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Todoist. Sur votre propre ordinateur, associez d’abord votre compte à votre Machine.
2. Appuyez sur **Se connecter avec Todoist** et autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et votre compte Todoist s’affiche.

Choisissez **Travail** ou **Perso**, comme pour n’importe quelle connexion. Les tâches sont ajoutées dans cette catégorie.

## Coller un jeton d’API à la place

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Dans Todoist, ouvrez **Paramètres**, **Intégrations**, **Développeur**, copiez votre jeton d’API, collez-le, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent ici, et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Todoist sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Si vous avez collé un jeton, réinitialisez-le sous **Développeur**.
