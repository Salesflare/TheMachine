---
title: Todoist
area: connections
summary: Vos tâches Todoist qui comptent maintenant deviennent des tâches, et vos tâches apparaissent aussi dans Todoist. Une tâche terminée d’un côté l’est aussi de l’autre.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 996ce0845bc84f5a
---
## Ce que l’intégration lit

Vos propres tâches dans Todoist. Une tâche devient une tâche dans The Machine quand elle compte maintenant :

- Elle arrive à échéance aujourd’hui ou l’échéance est passée depuis moins de deux semaines.
- Elle a été ajoutée au cours de la dernière semaine.

Le reste de votre liste reste en arrière-plan : il aide à répondre aux questions et à compléter votre [Graph](graph.md), sans créer de tâche. Une tâche devient une tâche dans The Machine à son échéance.

Elle conserve son titre et sa date d’échéance. The Machine complète le reste, comme pour toute tâche que vous ajoutez.

Les projets partagés sont exclus, tout comme les tâches ajoutées par quelqu’un d’autre ou qui vous sont attribuées.

Todoist contient vos tâches professionnelles et personnelles. Chaque tâche est donc associée à Travail ou Personnel en fonction de son contenu, comme une tâche que vous ajoutez. Une tâche que vous placez dans **Travail - The Machine** ou **Personnel - The Machine** est associée à ce volet. Déplacez-la dans l’autre projet et sa tâche dans The Machine suit. Todoist n’est jamais partagé avec une Fleet Travail.

## Une tâche terminée d’un côté l’est aussi de l’autre

- Tâche terminée dans Todoist : sa tâche dans The Machine est automatiquement clôturée. **Annuler** la rouvre. Si vous terminez une tâche récurrente dans Todoist, sa tâche dans The Machine est clôturée pour cette occurrence. Si vous la déplacez à un autre jour, sa tâche dans The Machine est simplement déplacée aussi.
- Tâche rouverte dans Todoist : sa tâche dans The Machine est rouverte.
- Nouveau titre ou nouvelle échéance dans Todoist : sa tâche dans The Machine est mise à jour.
- Tâche supprimée dans Todoist : sa tâche reste ici, mais n’est plus liée à la tâche Todoist.

## Vos tâches dans Todoist

Vos tâches dans **Pour vous** apparaissent aussi dans Todoist, avec l’étiquette **machine** et leur échéance : celles du volet Personnel dans un projet appelé **Personnel - The Machine**, celles du volet Travail dans **Travail - The Machine**. Vous pouvez renommer ces projets. Une tâche dont le volet n’est pas encore déterminé est associée à Travail, puis déplacée une fois son volet connu.

Avec l’offre gratuite de Todoist, si vous ne pouvez pas créer d’autre projet, les tâches sont ajoutées à votre boîte de réception. C’est aussi le cas si vous partagez le projet. Chaque tâche renvoie à la tâche correspondante dans The Machine et à son chat.

Quand une tâche quitte **Pour vous** (elle attend les autres ou vous la mettez en attente), sa copie dans Todoist est marquée comme terminée. Elle est rouverte quand la tâche revient. Les messages associés à la tâche restent ici. Un projet appelé **The Machine** créé auparavant devient **Travail - The Machine**, avec ses tâches.

- Tâche marquée comme faite ou Pas nécessaire ici : elle est aussi marquée comme terminée dans Todoist, même si c’est l’une de vos propres tâches. **Annuler** la rouvre dans Todoist. Rien n’est supprimé dans Todoist.
- Copie supprimée dans Todoist : sa tâche dans The Machine est clôturée avec le statut Pas nécessaire. Vous pouvez utiliser **Annuler**.
- Tâche déplacée dans un projet partagé ou attribuée à quelqu’un d’autre : votre Machine cesse de la modifier.
- Tâche terminée dans Todoist : sa tâche dans The Machine est clôturée, comme pour vos propres tâches.

Si plusieurs applications de tâches sont connectées (Todoist et Microsoft To Do, ou deux comptes Todoist), chacune reçoit toutes vos tâches. Terminer une tâche dans une application clôture la tâche ici et ses copies dans les autres applications.

Pour arrêter cette synchronisation, désactivez **Ajouter et clôturer des tâches** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous choisissez à partir de ce moment seront envoyées dans Todoist.

## Connecter Todoist

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, puis Todoist. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, puis Todoist. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Todoist** et autorisez l’accès.
3. De retour dans The Machine, elle vérifie immédiatement la connexion et affiche votre compte Todoist.

L’application ne vous demande pas de choisir entre Travail et Personnel : sa fiche affiche **Professionnel et personnel**.

## Coller un jeton d’API à la place

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Todoist ouvre **Paramètres**, **Intégrations**, puis **Développeur**. Copiez votre jeton d’API, collez-le et appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect todoist` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Todoist, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent ici, et rien ne change dans Todoist. Votre Machine oublie la connexion.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Todoist sur la page de configuration.

## Révoquer l’accès dans Todoist

Dans Todoist : **Paramètres**, **Intégrations**, **Connecté**, puis supprimez The Machine. Si vous avez collé un jeton, réinitialisez-le sous **Développeur**.
