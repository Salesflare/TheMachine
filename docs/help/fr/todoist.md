---
title: Todoist
area: connections
summary: Vos tâches Todoist qui comptent maintenant deviennent des tâches dans The Machine, et vos tâches dans The Machine apparaissent dans Todoist. Une tâche terminée dans l’un ou l’autre l’est dans les deux.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 5ca0d2b87655fe23
---
## Ce que The Machine lit

Vos propres tâches dans Todoist. Une tâche devient une tâche dans The Machine quand elle compte maintenant :

- Elle arrive à échéance aujourd’hui ou est arrivée à échéance au cours des deux dernières semaines.
- Vous l’avez ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre aux questions et à compléter votre [Graph](graph.md), sans devenir une tâche dans The Machine. Une tâche devient une tâche dans The Machine quand elle arrive à échéance.

Son titre reste le vôtre, tout comme sa date d’échéance. The Machine complète le reste, comme pour toute tâche que vous ajoutez.

Les projets partagés restent à l’écart, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous sont attribuées.

Todoist regroupe vos tâches professionnelles et personnelles. Chaque tâche va dans la catégorie Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Work - The Machine** ou **Personal - The Machine** va dans la catégorie correspondante. Déplacez-la dans l’autre catégorie et sa tâche dans The Machine suit le mouvement. Todoist n’est jamais partagé avec un Fleet Travail.

## Terminé des deux côtés

- Tâche terminée dans Todoist : la tâche correspondante dans The Machine se clôture automatiquement. **Annuler** la rouvre. Si une tâche récurrente est terminée dans Todoist, la tâche correspondante dans The Machine se clôture pour cette occurrence. Si vous la déplacez à un autre jour, la tâche dans The Machine est également déplacée.
- Tâche rouverte dans Todoist : la tâche correspondante dans The Machine se rouvre.
- Nouveau titre ou nouvelle date d’échéance dans Todoist : la tâche correspondante dans The Machine est mise à jour.
- Tâche déplacée à un jour ultérieur dans Todoist : la tâche correspondante dans The Machine est mise en attente jusqu’à cette date. Si elle est déplacée à aujourd’hui ou à une date antérieure, la tâche en attente réapparaît. Une tâche avec un envoi programmé conserve son heure.
- Tâche supprimée dans Todoist : la tâche correspondante reste ici, sans être liée à cette tâche.

## Vos tâches dans Todoist

Vos tâches ouvertes apparaissent aussi dans Todoist, y compris celles en attente et celles en attente d’une réponse, avec leur titre et leur date d’échéance : les tâches personnelles dans un projet appelé **Personal - The Machine**, les tâches professionnelles dans **Work - The Machine**. Vous pouvez renommer ces projets. Une tâche dont la catégorie n’est pas encore déterminée est placée dans Travail, puis déplacée quand sa catégorie est connue.

Avec l’offre gratuite de Todoist, s’il n’y a plus de place pour un autre projet, les tâches sont placées dans votre boîte de réception. C’est aussi le cas si vous partagez ce projet. Chacune comporte un lien **Ouvrir dans The Machine** dans sa description. Une copie créée sans ce lien porte plutôt le libellé **machine**.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée au jour où elle réapparaît. Si elle attend une réponse, sa copie est déplacée à la date de la prochaine relance. La date d’échéance d’origine reste dans The Machine et dans le champ de date d’échéance de Todoist avec les offres Pro et Business, sauf si vous avez déjà défini une date d’échéance dans Todoist.

Dans chaque projet, votre Machine ajoute trois sections, dans le même ordre que vos tâches dans The Machine : **Vous attend** en haut, puis **En attente**, puis **Plus tard** (tâches mises en attente), chacune avec la date à laquelle la tâche réapparaît. Elles sont créées une fois et ne sont jamais supprimées. Vos propres sections restent inchangées. Si vous faites glisser une copie ailleurs, elle y reste jusqu’à ce que la tâche passe dans une autre section.

Une copie mise en attente pour une notification programmée reste ouverte et prend cette date jusqu’à ce que la tâche se clôture ou que l’attente prenne fin. Sinon, une tâche qui semble terminée est cochée dans Todoist et se rouvre si elle réapparaît. Un nouveau titre ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Todoist entre-temps : votre version l’emporte alors.

Les messages associés à la tâche restent ici. Un projet appelé **The Machine** créé auparavant devient **Work - The Machine**, avec ses tâches.

- Copie déplacée à un jour ultérieur dans Todoist : la tâche correspondante dans The Machine est mise en attente jusqu’à cette date, et sa date d’échéance reste inchangée.
- Tâche marquée comme terminée ou **Pas nécessaire** ici : elle est aussi terminée dans Todoist, y compris s’il s’agit d’une de vos propres tâches. **Annuler** la rouvre dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : la tâche correspondante dans The Machine se clôture avec le statut Pas nécessaire, et l’action peut être annulée avec **Annuler**.
- Tâche déplacée dans un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Tâche terminée dans Todoist : la tâche correspondante se clôture ici, comme vos propres tâches.

Si plusieurs applications de tâches sont connectées, par exemple Todoist et Microsoft To Do ou deux comptes Todoist, chacune reçoit toutes vos tâches. Une tâche terminée dans une application se clôture ici, ainsi que ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisirez à partir de ce moment seront envoyées dans Todoist.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Todoist. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Todoist. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Todoist** et autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et votre compte Todoist s’affiche.

La catégorie Travail ou Personnel n’est pas demandée : la carte affiche **Professionnel et personnel**.

## Coller un jeton d’API

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Dans Todoist, ouvrez **Paramètres**, **Intégrations**, **Développeur**. Copiez votre jeton d’API, collez-le, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent ici, et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Todoist sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Pour un jeton collé, réinitialisez-le sous **Développeur**.
