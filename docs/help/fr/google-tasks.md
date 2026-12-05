---
title: Google Tasks
area: connections
summary: Importez vos tâches Google Tasks ouvertes dans The Machine et retrouvez-y aussi vos tâches à faire. Une tâche terminée d’un côté l’est aussi de l’autre.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: ea478cbb708525ce
---
## Importer vos tâches

Connectez Google Tasks pour importer les tâches ouvertes de vos listes, avec leur titre et leur échéance. Les tâches terminées récemment sont conservées pour le contexte, mais ne deviennent pas des tâches à faire.

L’import de grandes listes peut prendre plusieurs passages. **Activité** indique le nombre de tâches à faire importées une fois l’import terminé. Ensuite, les nouvelles tâches et celles dont l’échéance est aujourd’hui ou qui sont en retard depuis peu sont importées au bon moment. Une tâche créée à partir d’un message Gmail renvoie vers celui-ci. Si la conversation contient déjà une tâche à faire ouverte associée à la même adresse Gmail, la tâche s’y rattache.

## Ce qui reste synchronisé

- Une tâche marquée comme terminée dans Google Tasks clôt la tâche à faire ici. **Annuler** la rouvre.
- Rouvrir une tâche dans Google Tasks peut aussi rouvrir la tâche à faire ici. Les modifications du titre ou de l’échéance d’une tâche ouverte sont également répercutées ici.
- Si vous supprimez l’une de vos tâches dans Google Tasks, le lien est rompu et la tâche à faire reste ici.

## Vos tâches à faire dans Google Tasks

Vos tâches à faire dans **Pour vous** apparaissent aussi dans Google Tasks, avec leur échéance et un lien vers la tâche à faire dans les notes de la tâche. Les tâches personnelles apparaissent dans une liste appelée **Personnel - The Machine**, et les tâches professionnelles dans **Travail - The Machine**. Vous pouvez renommer ces listes. Une tâche à faire dont le domaine n’est pas encore déterminé est ajoutée à Travail, puis déplacée une fois son domaine connu.

Les messages de la tâche à faire restent ici. Déplacer une copie vers une autre liste conserve le lien, tant que les notes de cette copie le contiennent.

- Marquer une tâche comme faite ou Pas nécessaire ici la termine dans Google Tasks, y compris vos propres tâches lorsque vous les clôturez vous-même. **Annuler** la rouvre dans Google Tasks. Rien n’est supprimé dans Google Tasks.
- Supprimer une copie dans Google Tasks clôt sa tâche à faire ici comme Pas nécessaire, avec **Annuler**.
- Marquer une tâche comme terminée dans Google Tasks clôt sa tâche à faire ici, comme pour vos propres tâches.

Si plusieurs applis de tâches sont connectées (Google Tasks et Todoist, ou deux comptes Google Tasks), chacune reçoit toutes vos tâches à faire. Une tâche marquée comme terminée dans une appli est clôturée ici, ainsi que ses copies dans les autres applis.

Pour arrêter cette synchronisation, désactivez **Peut agir** dans **Détails**. Vos tâches continuent d’être importées. Si vous réactivez cette option, seules les tâches que vous décidez à partir de ce moment-là sont envoyées à Google Tasks.

## Connecter Google Tasks

Dans **Connexions**, appuyez sur **+ Ajouter**, choisissez Google Tasks, puis **Se connecter avec Google** et autorisez l’accès à vos tâches. Google vous le demande directement, uniquement lorsque vous ajoutez Google Tasks. Votre première connexion à Google ne l’inclut jamais. Si vous refusez, rien d’autre ne change : Gmail et Calendar restent connectés comme avant. Si vous gérez The Machine vous-même, associez-la d’abord à votre compte.

## Déconnecter Google Tasks

Dans **Connexions**, ouvrez Google Tasks, puis **Détails** et **Déconnecter**. Cela supprime uniquement l’accès à vos tâches. Gmail et Calendar restent connectés. Les tâches à faire déjà importées restent ici et vos listes Google Tasks ne changent pas.
