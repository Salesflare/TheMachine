---
title: Notion
area: connections
summary: Vos pages Notion, commentaires, mentions et tâches qui vous sont attribuées. Les réponses, nouvelles pages, modifications et tâches marquées comme faites attendent votre accord.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6a101153493bd0c6
---
## Ce que l’intégration lit

Les pages que votre connexion Notion peut consulter. Elle récupère :

- Les commentaires sur vos pages, les réponses dans les discussions auxquelles vous participez et les commentaires qui vous mentionnent. Ceux qui nécessitent votre intervention deviennent des tâches.
- Les éléments de base de données qui vous sont attribués, avec leur échéance et leur statut. Chacun devient une tâche, et son échéance apparaît dans **Agenda**. Quand l’élément est marqué comme terminé dans Notion, la tâche se clôt automatiquement. **Annuler** la rouvre.
- Les pages que vous avez rédigées ou modifiées au cours des 2 derniers jours, avec leur texte. Une case non cochée, une action à faire ou un suivi après une réunion peut devenir une tâche. Le reste sert de contexte.
- Les nouvelles pages que d’autres personnes ajoutent et que vous pouvez consulter, avec leur texte. Dans une base de données, seules les lignes créées par une application, comme une application de prise de notes, sont récupérées.
- Les notes de réunion : les notes de réunion de Notion AI et les pages de transcription créées par une application de prise de notes, par exemple sous forme de lignes dans une base de données de réunions. Elles apparaissent sur la réunion dans **Agenda**, avec la mention **Depuis Notion**, comme les notes Zoom ou Granola. Seules les actions qui vous sont attribuées deviennent des tâches. Les cases cochées et les tâches attribuées à d’autres personnes servent de contexte.
- Un bref avertissement quand quelqu’un modifie une page que vous aviez demandé de modifier. Il ne vous envoie jamais de notification sonore.

Les pages fonctionnent comme les notes [Obsidian](obsidian.md). Quand vous modifiez une page, la même page est mise à jour. Quand votre Machine travaille sur une tâche, elle consulte uniquement les pages pertinentes, dans l’espace de la tâche. Lors de la première connexion, vos pages sont ajoutées comme contexte uniquement, elles ne remplissent donc pas votre liste de tâches.

Quand une tâche fait ressortir quelque chose que vous avez peut-être noté, comme une décision, un prix ou un projet, votre Machine recherche une fois dans vos pages, y compris les plus anciennes, à partir de leur titre.

La première synchronisation remonte à 7 jours. Ensuite, vos anciennes pages sont ajoutées progressivement à l’[historique](history.md), par défaut sur environ un an, pour que votre Machine puisse les retrouver par leur sens. Elles ne deviennent jamais des tâches. Les personnes sont associées à votre [Graph](graph.md) par leur adresse e-mail. Si Notion ne la communique pas, l’association se fait uniquement à partir du nom complet, et seulement si une seule personne de votre Graph porte exactement ce nom.

Pour utiliser l’intégration uniquement pour effectuer des tâches, désactivez **Lire les pages et les commentaires** sous **Détails**.

## Ce qu’elle peut faire

Quand une tâche ou une réunion nécessite une autre page, votre Machine consulte cette page uniquement pendant qu’elle travaille dessus. Pour un fichier présent sur une page, elle ne voit que son nom. Elle recherche les pages à partir de leur titre, pas les fichiers qu’elles contiennent.

Les actions suivantes attendent votre accord dans la tâche correspondante :

- Répondre à un commentaire dans sa discussion.
- Créer une nouvelle page. Elle reste privée tant que vous ne la partagez pas.
- Modifier une page. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Les modifications sont apportées uniquement à la page telle que vous l’avez consultée. Si quelqu’un l’a modifiée entre-temps, rien n’est écrit et la tâche vous l’indique.
- Marquer comme terminée une tâche qui vous est attribuée. Seul son statut change.

Elle ne supprime, ne partage ni ne déplace jamais de page.

## Connecter l’intégration

1. Dans le tableau de bord : **Connexions**, **Documents et fichiers**, Notion. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Notion. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Notion**, choisissez votre espace de travail et les pages auxquelles l’intégration peut accéder, puis autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et le nom de l’espace de travail s’affiche.

Pour connecter un autre espace de travail, ajoutez Notion à nouveau.

## Coller un jeton à la place

Sous **Ou collez un jeton d’intégration**, appuyez sur **Obtenir votre jeton**. Notion ouvre sa page des intégrations : créez une intégration interne, autorisez la lecture et l’insertion de contenu et de commentaires, ainsi que la lecture des informations utilisateur avec les adresses e-mail. Copiez son jeton, collez-le et appuyez sur **Connecter**.

Partagez ensuite vos pages avec l’intégration dans Notion, sous **Connexions** sur chaque page. Sur votre propre ordinateur, `assistant connect notion` vous le demande aussi.

## Supprimer l’intégration

- Dans le tableau de bord : **Connexions**, ouvrez Notion, puis **Détails** et **Déconnecter**. Les données déjà récupérées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Notion sur la page de configuration.

## Révoquer l’accès dans Notion

Dans Notion : **Paramètres**, **Connexions**, puis déconnectez The Machine. Pour un jeton collé, supprimez l’intégration sur la page des intégrations.
