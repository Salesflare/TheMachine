---
title: Todoist
area: connections
summary: Vos tâches Todoist qui comptent maintenant deviennent des tâches, et vos tâches apparaissent aussi dans Todoist. Une tâche terminée d’un côté l’est des deux côtés.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c78d25f8ee88375d
---
## Ce que The Machine consulte

Vos propres tâches dans Todoist. Une tâche devient une tâche à faire quand elle compte maintenant :

- Son échéance est aujourd’hui ou remonte aux deux dernières semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : ces tâches aident à répondre aux questions et à compléter votre [Graph](graph.md), sans devenir des tâches à faire. Une tâche devient une tâche à faire lorsque son échéance arrive.

Son titre et son échéance restent les vôtres. The Machine complète le reste, comme pour toute tâche à faire que vous ajoutez.

Les projets partagés restent à l’écart, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous sont attribuées.

Todoist contient vos tâches professionnelles et personnelles. Chaque tâche va dans Professionnel ou Personnel selon son contenu, comme une tâche à faire que vous ajoutez. Une tâche placée dans **Professionnel - The Machine** ou **Personnel - The Machine** va dans la catégorie correspondante. Déplacez-la dans l’autre projet et sa tâche à faire suit. Todoist n’est jamais partagé avec un Fleet Travail.

## Terminer une tâche d’un côté

- Tâche terminée dans Todoist : la tâche à faire correspondante est clôturée automatiquement. **Annuler** la rouvre. Une tâche récurrente terminée dans Todoist clôture sa tâche à faire pour cette occurrence. Si elle est déplacée à un autre jour, sa tâche à faire suit simplement.
- Tâche rouverte dans Todoist : sa tâche à faire est rouverte.
- Nouveau titre ou nouvelle échéance dans Todoist : le changement est repris dans la tâche à faire.
- Tâche déplacée à un jour ultérieur dans Todoist : sa tâche à faire est mise en attente jusqu’à cette date. Déplacée à aujourd’hui ou à une date antérieure, une tâche à faire mise en attente réapparaît. Une tâche à faire avec un horaire d’envoi différé conserve son heure.
- Tâche supprimée dans Todoist : sa tâche à faire reste ici, mais n’est plus liée à la tâche Todoist.

## Vos tâches à faire dans Todoist

Vos tâches à faire ouvertes apparaissent aussi dans Todoist, y compris celles mises en attente et celles en attente d’autres personnes, avec leur titre et leur échéance : les tâches personnelles dans un projet appelé **Personnel - The Machine**, les tâches professionnelles dans **Professionnel - The Machine**. Vous pouvez renommer ces projets. Une tâche à faire dont la catégorie n’est pas encore déterminée va dans Professionnel, puis est déplacée lorsque sa catégorie est connue.

Avec l’offre gratuite de Todoist, s’il n’y a plus de place pour un autre projet, les tâches vont dans votre boîte de réception. C’est aussi le cas si vous partagez ce projet. Chaque tâche comporte un lien **Ouvrir dans The Machine** dans sa description. Une copie créée sans ce lien porte plutôt le libellé **machine**.

Quand vous mettez une tâche à faire en attente, sa copie reste ouverte et passe à la date de son retour. Lorsqu’elle attend d’autres personnes, sa copie passe à la date prévue pour la relance. L’échéance d’origine reste dans The Machine et dans le champ d’échéance de Todoist avec les offres Pro et Business, sauf si vous avez déjà défini une échéance dans Todoist.

Déplacez vous-même une copie à un jour ultérieur et la tâche à faire suit, avec ses autres copies. Une date définie par The Machine ne compte jamais comme une nouvelle mise en attente.

Dans chaque projet, votre Machine ajoute trois sections, dans le même ordre que vos tâches à faire dans The Machine : **Vous attend** en premier, puis **En attente**, puis **Plus tard** (mises en attente), chacune avec la date de retour. Elles sont créées une fois et ne sont jamais supprimées. Vos propres sections restent inchangées. Si vous déplacez une copie ailleurs, elle y reste jusqu’à ce que sa tâche à faire passe dans une autre section.

Une copie mise de côté pour une notification programmée reste ouverte et prend cette date jusqu’à la clôture de sa tâche à faire ou jusqu’à la fin de la mise de côté. Sinon, une tâche à faire qui semble terminée est cochée dans Todoist et rouverte si elle réapparaît. Un nouveau titre saisi ici est aussi repris dans sa copie, sauf si vous avez modifié le titre dans Todoist entre-temps : dans ce cas, votre titre prévaut.

Les messages de la tâche à faire restent ici. Un projet appelé **The Machine** créé précédemment devient **Professionnel - The Machine**, avec ses tâches.

- Copie déplacée à un jour ultérieur dans Todoist : sa tâche à faire est mise en attente jusqu’à cette date, et son échéance ne change pas.
- Tâche marquée comme terminée ou comme pas nécessaire ici : sa tâche Todoist est aussi terminée, même s’il s’agit d’une de vos propres tâches. **Annuler** la rouvre aussi dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : sa tâche à faire est clôturée avec le statut Pas nécessaire, et **Annuler** est proposé.
- Tâche déplacée dans un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Tâche terminée dans Todoist : sa tâche à faire est clôturée ici, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Todoist et Microsoft To Do, ou deux comptes Todoist), chacune reçoit toutes les tâches à faire. Une tâche terminée dans une application clôture la tâche à faire ici et ses copies dans les autres applications.

Pour désactiver cette fonctionnalité, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisirez ensuite seront ajoutées à Todoist.

## Connecter le compte

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Todoist. Ou, sur la page de configuration d’une Machine hébergée à l’adresse app.themachine.computer/setup : **Autres sources**, Todoist. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Todoist** et autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et votre compte Todoist s’affiche.

Aucune question ne vous est posée sur le choix entre Professionnel et Personnel : la carte affiche **Professionnel et personnel**.

## Coller un jeton d’API à la place

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Dans Todoist, ouvrez **Paramètres**, **Intégrations**, **Développeur**, puis copiez votre jeton d’API, collez-le et appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent ici et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de la connexion sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Si vous avez collé un jeton, réinitialisez-le sous **Développeur**.
