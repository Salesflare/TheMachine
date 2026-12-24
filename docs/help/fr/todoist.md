---
title: Todoist
area: connections
summary: Les tâches Todoist qui comptent maintenant deviennent des tâches dans The Machine, et vos tâches apparaissent aussi dans Todoist. Une tâche terminée dans l’un ou l’autre l’est dans les deux.
covers: connector:todoist
code: connectors/todoist.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 88577d16388ca126
---
## Ce qu’elle lit

Vos propres tâches dans Todoist. Une tâche devient une tâche dans The Machine quand elle compte maintenant :

- Elle arrive à échéance aujourd’hui ou est arrivée à échéance au cours des deux dernières semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre à vos questions et à compléter votre [Graph](graph.md), sans créer de tâche. Une tâche devient une tâche dans The Machine à son échéance.

Son titre reste le vôtre, tout comme sa date d’échéance. The Machine complète le reste, comme pour toute tâche que vous ajoutez.

Les projets partagés restent à l’écart, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous ont été attribuées.

Todoist contient vos tâches professionnelles et personnelles. Chaque tâche est donc classée dans Travail ou Personnel selon son contenu, comme une tâche que vous ajoutez. Une tâche placée dans **Travail - The Machine** ou **Personnel - The Machine** va dans la section correspondante. Déplacez-la dans l’autre projet et sa tâche dans The Machine suit. Todoist n’est jamais partagé avec une Fleet Travail.

## Fait des deux côtés

- Une tâche terminée dans Todoist : la tâche correspondante se clôture automatiquement. **Annuler** la rouvre. Une tâche récurrente terminée dans Todoist clôture sa tâche dans The Machine pour cette occurrence. Si elle est déplacée à un autre jour, sa tâche dans The Machine est simplement déplacée aussi.
- Une tâche rouverte dans Todoist : sa tâche dans The Machine s’ouvre de nouveau.
- Un nouveau titre ou une nouvelle date d’échéance dans Todoist : la tâche dans The Machine est mise à jour.
- Une tâche déplacée à un jour ultérieur dans Todoist : sa tâche dans The Machine est mise en attente jusqu’à cette date. Si elle est déplacée à aujourd’hui ou à une date antérieure, la tâche mise en attente réapparaît. Une tâche avec un **Envoyer plus tard** conserve son heure.
- Une tâche supprimée dans Todoist : sa tâche dans The Machine reste ici, sans être liée à la tâche Todoist.

## Vos tâches dans Todoist

Vos tâches ouvertes apparaissent aussi dans Todoist, y compris celles mises en attente et celles en attente d’une réponse, avec leur titre et leur date d’échéance : les tâches personnelles dans un projet appelé **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces projets. Une tâche dont la catégorie n’est pas encore certaine est classée dans Travail, puis déplacée une fois sa catégorie connue.

Avec l’offre gratuite de Todoist, s’il n’y a plus de place pour un autre projet, les tâches sont ajoutées à votre boîte de réception. C’est aussi le cas si vous partagez le projet. Chaque tâche contient un lien **Ouvrir dans The Machine** dans sa description. Une copie créée sans ce lien reçoit plutôt l’étiquette **machine**.

Quand vous mettez une tâche en attente, sa copie reste ouverte et est déplacée à la date de son retour. Quand elle attend une réponse, sa copie est déplacée à la date du prochain suivi. L’échéance d’origine reste dans The Machine et dans le champ d’échéance de Todoist avec les offres Pro et Business, sauf si vous avez déjà défini une échéance dans Todoist.

Déplacez vous-même une copie à un jour ultérieur : la tâche suit, avec ses autres copies. Une date définie par The Machine ne compte jamais comme une nouvelle mise en attente.

Dans chaque projet, votre Machine ajoute trois sections, dans le même ordre que vos tâches dans The Machine : **Vous attend** en premier, puis **En attente**, puis **Plus tard** (mises en attente), chacune avec la date de retour. Ces sections sont créées une fois et ne sont jamais supprimées. Vos propres sections restent telles quelles. Si vous faites glisser une copie ailleurs, elle y reste jusqu’à ce que sa tâche passe dans une autre section.

Une copie mise en attente pour une notification programmée reste ouverte et conserve cette date jusqu’à la clôture de sa tâche ou jusqu’à la fin de la mise en attente. Sinon, une tâche qui semble terminée est cochée dans Todoist, puis rouverte si elle réapparaît. Un nouveau titre ici est aussi appliqué à sa copie, sauf si vous avez modifié le titre dans Todoist depuis : dans ce cas, votre titre est conservé.

Les messages de la tâche restent ici. Un projet appelé **The Machine** créé précédemment devient **Travail - The Machine**, avec ses tâches.

- Une copie déplacée à un jour ultérieur dans Todoist : sa tâche est mise en attente jusque-là et sa date d’échéance est conservée.
- Une tâche marquée **Fait** ou **Pas nécessaire** ici : elle est aussi terminée dans Todoist, même s’il s’agit d’une de vos propres tâches. **Annuler** la rouvre dans Todoist. Rien n’est supprimé dans Todoist.
- Une copie supprimée dans Todoist : sa tâche est clôturée comme **Pas nécessaire**, avec **Annuler**.
- Une tâche déplacée dans un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Une tâche terminée dans Todoist : sa tâche est clôturée ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Todoist et Microsoft To Do, ou deux comptes Todoist), chacune reçoit toutes les tâches. Une tâche terminée dans une application est clôturée ici, ainsi que ses copies dans les autres applications.

Pour arrêter cela, désactivez **Ajouter et clôturer des tâches** sous **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisirez à partir de ce moment seront envoyées dans Todoist.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Todoist. Ou sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Todoist. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Todoist** et autorisez l’accès.
3. De retour dans The Machine, elle vérifie immédiatement la connexion et affiche votre compte Todoist.

Vous n’avez pas à choisir Travail ou Personnel : la carte indique **Professionnel et personnel**.

## Coller plutôt un jeton d’API

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Dans Todoist, ouvrez **Paramètres**, **Intégrations**, **Développeur**, puis copiez votre jeton d’API, collez-le et appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Retirer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les données déjà importées restent, et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Todoist sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Pour un jeton collé, réinitialisez-le dans **Développeur**.
