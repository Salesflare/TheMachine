---
title: Notion
area: connections
summary: Vos pages Notion, commentaires, mentions et tâches qui vous sont attribuées. Les réponses, nouvelles pages, modifications et validations de tâches attendent votre accord.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: df62086ee292d86b
---
## Ce que The Machine lit

Les pages visibles par votre connexion Notion. Elle récupère :

- Les commentaires sur vos pages, les réponses dans les discussions auxquelles vous participez et les commentaires qui vous mentionnent. Un commentaire qui nécessite votre intervention devient une tâche.
- Les éléments de base de données qui vous sont attribués, avec leur échéance et leur statut. Chacun devient une tâche et son échéance apparaît dans **Agenda**. Quand l’élément est terminé dans Notion, la tâche se clôt automatiquement. **Annuler** la rouvre.
- Les pages que vous avez écrites ou modifiées au cours des 2 derniers jours, avec leur texte. Une case à cocher non cochée, une action à réaliser ou un suivi après une réunion peut devenir une tâche. Le reste sert de contexte.
- Les nouvelles pages visibles que quelqu’un d’autre ajoute, avec leur texte. Dans une base de données, seules les lignes créées par une application, comme une application de prise de notes.
- Les notes de réunion : les notes de réunion de Notion AI et les pages de transcription créées par une application de prise de notes, par exemple sous forme de lignes dans une base de données de réunions. Elles apparaissent dans la réunion dans **Agenda**, avec la mention **Depuis Notion**, comme les notes de Zoom ou Granola. Seules les actions qui vous sont attribuées deviennent des tâches. Les cases cochées et les actions attribuées à d’autres servent de contexte.
- Une notification discrète quand quelqu’un modifie une page que vous aviez demandé de modifier. Elle ne déclenche jamais de vibration.

Les pages fonctionnent comme les notes d’[Obsidian](obsidian.md). Quand vous modifiez une page, c’est la même page qui est mise à jour. Quand votre Machine travaille sur une tâche, elle lit les pages pertinentes, uniquement dans la zone de la tâche. Quand vous vous connectez pour la première fois, vos pages sont ajoutées uniquement comme contexte : elles ne remplissent donc pas vos tâches.

Quand vous supprimez une page, la déplacez dans la corbeille ou arrêtez de la partager avec The Machine, votre Machine l’oublie lors d’une vérification ultérieure : son texte, ses versions précédentes et ses commentaires.

Quand une tâche fait référence à quelque chose que vous avez peut-être noté, comme une décision, un prix ou un projet, votre Machine recherche une fois dans vos pages, y compris les anciennes, en fonction de leur titre.

La première synchronisation couvre les 7 derniers jours. Ensuite, vos pages plus anciennes sont ajoutées progressivement à l’[historique](history.md), jusqu’à environ un an par défaut, pour que votre Machine puisse les retrouver par leur sens. Elles ne deviennent jamais des tâches. Les personnes sont associées à votre [Graph](graph.md) à partir de leur adresse e-mail. Si Notion ne la transmet pas, l’association se fait uniquement à partir d’un nom complet présent à l’identique pour une seule personne dans votre Graph.

Pour utiliser Notion uniquement pour réaliser des actions, désactivez **Lire les pages et les commentaires** dans **Détails**.

## Ce qu’elle peut faire

Quand une tâche ou une réunion nécessite une autre page, votre Machine lit cette page uniquement pendant qu’elle travaille dessus. Pour un fichier présent sur une page, elle ne voit que son nom. Elle recherche les pages par leur titre, pas les fichiers qu’elles contiennent.

Les actions suivantes attendent votre accord dans la tâche correspondante :

- Répondre à un commentaire dans la discussion correspondante.
- Créer une page. Elle reste privée tant que vous ne la partagez pas.
- Modifier une page. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Les modifications sont écrites uniquement dans la page telle que vous l’avez vue. Si quelqu’un l’a modifiée entre-temps, rien n’est écrit et la tâche vous l’indique.
- Marquer comme terminée une tâche qui vous est attribuée. Seul son statut change.

Elle ne supprime, ne partage et ne déplace jamais de page.

## Connecter Notion

1. Dans le tableau de bord : **Connexions**, **Documents et fichiers**, Notion. Ou, sur la page de configuration d’une Machine hébergée à l’adresse app.themachine.computer/setup : **Autres sources**, Notion. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Notion**, choisissez votre espace de travail et les pages auxquelles elle peut accéder, puis autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et le nom de l’espace de travail s’affiche.

Pour connecter un autre espace de travail, ajoutez Notion à nouveau.

## Coller un jeton à la place

Dans **Ou collez un jeton d’intégration**, appuyez sur **Obtenir votre jeton**. Notion ouvre sa page d’intégrations : créez une intégration interne, autorisez la lecture et l’ajout de contenu et de commentaires, ainsi que la lecture des informations utilisateur avec les adresses e-mail. Copiez son jeton, collez-le, puis appuyez sur **Connecter**.

Partagez ensuite vos pages avec cette intégration dans Notion, sous **Connexions** sur chaque page. Sur votre propre ordinateur, `assistant connect notion` vous le demande également.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Notion, puis **Détails** et **Déconnecter**. Les données déjà récupérées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Notion sur la page de configuration.

## Révoquer l’accès dans Notion

Dans Notion : **Paramètres**, **Connexions**, puis déconnectez The Machine. Pour un jeton collé, supprimez l’intégration sur la page des intégrations.
