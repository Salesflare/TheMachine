---
title: Todoist
area: connections
summary: Vos tâches Todoist qui comptent maintenant deviennent des tâches dans The Machine, et vos tâches dans The Machine apparaissent dans Todoist. Une tâche terminée dans l’un ou l’autre l’est dans les deux.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76253a3d285f53b
---
## Ce que The Machine lit

Vos propres tâches dans Todoist. Une tâche devient une tâche dans The Machine quand elle compte maintenant :

- Elle arrive à échéance aujourd’hui ou est arrivée à échéance au cours des deux dernières semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre aux questions et à compléter votre [Graph](graph.md), sans devenir une tâche dans The Machine. Une tâche en devient une quand son échéance arrive.

Son titre reste le vôtre, tout comme sa date d’échéance. The Machine complète le reste, comme pour toute tâche que vous ajoutez.

Les projets partagés sont exclus, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous ont été attribuées.

Todoist regroupe vos tâches professionnelles et personnelles. Chaque tâche est donc classée dans la catégorie professionnelle ou personnelle selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Professionnel - The Machine** ou **Personnel - The Machine** va dans la catégorie correspondante. Déplacez-la dans l’autre projet et sa tâche dans The Machine suit. Todoist n’est jamais partagé avec un Fleet Travail.

## Une tâche terminée dans l’un ou l’autre

- Tâche terminée dans Todoist : sa tâche dans The Machine se clôt automatiquement. **Annuler** la rouvre. Une tâche récurrente terminée dans Todoist clôt sa tâche dans The Machine pour cette occurrence. Si elle est déplacée à un autre jour, sa tâche dans The Machine est simplement déplacée aussi.
- Tâche rouverte dans Todoist : sa tâche dans The Machine est rouverte.
- Nouveau titre ou nouvelle date d’échéance dans Todoist : la tâche dans The Machine est mise à jour.
- Tâche déplacée à un jour ultérieur dans Todoist : sa tâche dans The Machine est mise en attente jusqu’à cette date. Si elle est déplacée à aujourd’hui ou à une date antérieure, la tâche mise en attente réapparaît. Une tâche avec un envoi programmé conserve son heure.
- Tâche supprimée dans Todoist : sa tâche dans The Machine reste ici, mais n’est plus liée à la tâche Todoist.

## Vos tâches dans Todoist

Vos tâches non terminées apparaissent aussi dans Todoist, y compris celles qui sont en attente ou qui attendent une réponse, avec leur titre et leur date d’échéance : les tâches personnelles dans un projet nommé **Personnel - The Machine**, les tâches professionnelles dans **Professionnel - The Machine**. Vous pouvez renommer ces projets. Une tâche dont la catégorie n’est pas encore certaine est classée dans le projet professionnel, puis déplacée lorsque sa catégorie est connue.

Avec l’offre gratuite de Todoist, si vous n’avez plus de place pour un projet, les tâches sont ajoutées à votre boîte de réception. C’est aussi le cas si vous partagez ce projet. Chaque tâche comporte un lien **Ouvrir dans The Machine** dans sa description. Une copie créée sans ce lien porte plutôt le libellé **machine**.

Lorsque vous mettez une tâche en attente, sa copie reste ouverte et est déplacée au jour où elle réapparaît. Lorsqu’elle attend une réponse, sa copie est déplacée à la date prévue pour la relance. L’échéance initiale reste dans The Machine et dans le champ d’échéance de Todoist avec les offres Pro et Business, sauf si vous y aviez déjà défini une échéance.

Dans chaque projet, votre Machine ajoute trois sections, dans le même ordre que vos tâches dans The Machine : **Vous attend** en haut, puis **En attente**, puis **Plus tard** (tâches mises en attente), chacune avec la date de réapparition. Elles sont créées une seule fois et ne sont jamais supprimées. Vos propres sections restent inchangées. Si vous faites glisser une copie ailleurs, elle y reste jusqu’à ce que sa tâche passe dans une autre section.

Une tâche qui semble terminée est cochée dans Todoist. Si elle réapparaît, elle est rouverte. Un nouveau titre modifié ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Todoist depuis : dans ce cas, votre titre dans Todoist est conservé.

Les messages de la tâche restent dans The Machine. Un projet nommé **The Machine** que vous aviez déjà devient **Professionnel - The Machine**, avec ses tâches.

- Copie déplacée à un jour ultérieur dans Todoist : sa tâche dans The Machine est mise en attente jusqu’à cette date, et sa date d’échéance reste inchangée.
- Tâche marquée comme terminée ou pas nécessaire ici : elle est aussi terminée dans Todoist, même s’il s’agit d’une de vos propres tâches. **Annuler** la rouvre aussi dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : sa tâche dans The Machine est clôturée avec le statut Pas nécessaire. Vous pouvez **Annuler**.
- Tâche déplacée dans un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Tâche terminée dans Todoist : sa tâche est clôturée ici, comme pour vos propres tâches.

Si plusieurs applications de gestion des tâches sont connectées (Todoist et Microsoft To Do, ou deux comptes Todoist), chacune reçoit toutes vos tâches. Une tâche terminée dans une application est clôturée ici et dans les autres applications.

Pour arrêter cela, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisirez à partir de ce moment seront envoyées dans Todoist.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, puis Todoist. Ou, sur la page de configuration d’une Machine hébergée à l’adresse app.themachine.computer/setup : **Plus de sources**, puis Todoist. Sur votre propre ordinateur, associez d’abord la Machine à votre compte.
2. Appuyez sur **Se connecter avec Todoist** et autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et votre compte Todoist s’affiche.

Vous n’avez pas à choisir entre professionnel et personnel : sa fiche affiche **Professionnel et personnel**.

## Coller plutôt un jeton d’API

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Dans Todoist, ouvrez **Paramètres**, **Intégrations**, **Développeur**, puis copiez votre jeton d’API, collez-le et appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les tâches déjà importées restent ici et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Todoist sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Si vous avez collé un jeton, réinitialisez-le dans **Développeur**.
