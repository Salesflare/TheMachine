---
title: Todoist
area: connections
summary: Les tâches Todoist qui comptent maintenant deviennent des tâches, et vos tâches apparaissent aussi dans Todoist. Une tâche terminée dans l’un ou l’autre est terminée dans les deux.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 145c570782bd4727
---
## Ce que l’intégration lit

Vos propres tâches dans Todoist. Une tâche devient une tâche ici quand elle compte maintenant :

- Elle arrive à échéance aujourd’hui ou est arrivée à échéance au cours des deux dernières semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre aux questions et à compléter votre [Graph](graph.md), sans devenir une tâche ici. Une tâche devient une tâche ici quand elle arrive à échéance.

Son titre reste le vôtre, tout comme sa date d’échéance. The Machine complète le reste, comme pour toute tâche que vous ajoutez.

Les projets partagés restent à l’écart, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous sont attribuées.

Todoist contient vos tâches professionnelles et personnelles. Chaque tâche est donc classée dans Professionnel ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche que vous placez dans **Professionnel - The Machine** ou **Personnel - The Machine** va dans la catégorie correspondante. Déplacez-la dans l’autre projet et la tâche correspondante sera déplacée aussi. Todoist n’est jamais partagé avec une Fleet Travail.

## Une tâche terminée dans l’un ou l’autre

- Tâche terminée dans Todoist : la tâche correspondante se clôt automatiquement. **Annuler** la rouvre. Une tâche récurrente terminée dans Todoist clôt la tâche correspondante pour cette occurrence. Si vous la déplacez à un autre jour, la tâche correspondante est également déplacée.
- Tâche rouverte dans Todoist : la tâche correspondante est rouverte.
- Nouveau titre ou nouvelle échéance dans Todoist : la tâche correspondante les reprend.
- Tâche déplacée à un jour ultérieur dans Todoist : la tâche correspondante est mise en attente jusqu’à ce jour. Si elle est déplacée à aujourd’hui ou à une date antérieure, la tâche mise en attente réapparaît. Une tâche avec un envoi programmé conserve son heure.
- Tâche supprimée dans Todoist : la tâche correspondante reste ici, sans être liée à la tâche Todoist.

## Vos tâches dans Todoist

Vos tâches ouvertes apparaissent aussi dans Todoist, y compris celles mises en attente et celles qui attendent une réponse, avec leur titre et leur échéance : les tâches personnelles dans un projet appelé **Personnel - The Machine**, les tâches professionnelles dans **Professionnel - The Machine**. Vous pouvez renommer ces projets. Une tâche dont la catégorie n’est pas encore certaine va dans Professionnel, puis est déplacée une fois sa catégorie connue.

Avec l’offre gratuite de Todoist, si vous n’avez plus de place pour un autre projet, les tâches vont dans votre boîte de réception. C’est aussi le cas si vous partagez le projet. Chacune comporte un lien **Ouvrir dans The Machine** dans sa description. Une copie créée sans ce lien porte plutôt l’étiquette **Machine**.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée au jour où elle réapparaît. Quand elle attend une réponse, sa copie est déplacée à la date de suivi. L’échéance de la tâche reste la date limite de la tâche dans Todoist (avec Todoist Pro et Business, sauf si elle a une de vos échéances) ou figure sur une ligne « Échéance » dans sa description. De retour dans **Pour vous**, seules les tâches ajoutées par votre Machine apparaissent.

Dans chaque projet, votre Machine ajoute trois sections, dans le même ordre que vos tâches dans The Machine : **Vous attend** en haut, puis **En attente**, puis **Plus tard** (pour les tâches mises en attente), chacune avec la date de réapparition. Elles sont créées une seule fois et ne sont jamais supprimées. Vos propres sections restent telles quelles. Si vous faites glisser une copie ailleurs, elle y reste jusqu’à ce que sa tâche soit déplacée dans une autre section.

Une tâche qui semble terminée est cochée dans Todoist, et est rouverte si elle réapparaît. Un nouveau titre donné ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Todoist depuis : votre version l’emporte alors.

Les messages de la tâche restent ici. Un projet appelé **The Machine** créé auparavant devient **Professionnel - The Machine**, avec ses tâches.

- Copie déplacée à un jour ultérieur dans Todoist : la tâche correspondante est mise en attente jusqu’à ce jour, et son échéance reste inchangée.
- Tâche marquée comme terminée ou **Pas nécessaire** ici : la tâche est aussi terminée dans Todoist, même s’il s’agit de l’une de vos propres tâches. **Annuler** la rouvre dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : la tâche correspondante est clôturée comme « Pas nécessaire », avec **Annuler**.
- Tâche déplacée dans un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Tâche terminée dans Todoist : la tâche correspondante est clôturée ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Todoist et Microsoft To Do, ou deux comptes Todoist), chacune reçoit toutes les tâches. Une tâche terminée dans une application est clôturée ici, ainsi que ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez l’option, seules les tâches que vous décidez d’envoyer à Todoist à partir de ce moment y apparaîtront.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Todoist. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Todoist. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Todoist**, puis autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et votre compte Todoist s’affiche.

L’intégration ne vous demande pas de choisir entre Professionnel et Personnel : sa fiche affiche **Professionnel et personnel**.

## Coller un jeton d’API

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Dans Todoist, ouvrez **Paramètres**, **Intégrations**, **Développeur**, puis copiez votre jeton d’API, collez-le et appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent ici et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Todoist sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Pour un jeton collé, réinitialisez-le dans **Développeur**.
