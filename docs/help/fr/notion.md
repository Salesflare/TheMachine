---
title: Notion
area: connections
summary: Vos pages Notion, commentaires, mentions et tâches qui vous sont attribuées. Les réponses, nouvelles pages, modifications et tâches marquées comme faites attendent votre accord.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6d9c5670e851266b
---
## Ce que Notion lit

Les pages auxquelles votre connexion Notion a accès. Elle récupère :

- Les commentaires sur vos pages, les réponses dans les discussions auxquelles vous participez et les commentaires qui vous mentionnent. Un commentaire qui nécessite votre intervention devient une tâche.
- Les éléments de base de données qui vous sont attribués, avec leur échéance et leur statut. Chacun devient une tâche, et son échéance apparaît dans **Agenda**. Quand l’élément est terminé dans Notion, la tâche se ferme automatiquement. **Annuler** la rouvre.
- Les pages que vous avez écrites ou modifiées au cours des 2 derniers jours, avec leur texte. Une case non cochée, une action à faire ou un suivi après une réunion peut devenir une tâche. Le reste sert de contexte.
- Les nouvelles pages visibles que d’autres personnes ajoutent, avec leur texte. Dans une base de données, seules les lignes créées par une application, comme une application de prise de notes.
- Les notes de réunion : les notes de réunion Notion AI et les pages de transcription créées par une application de prise de notes, par exemple sous forme de lignes dans une base de données de réunions. Elles apparaissent dans la réunion de l’**Agenda**, avec la mention **Depuis Notion**, comme les notes de Zoom ou Granola. Seules les actions qui vous sont attribuées deviennent des tâches. Les cases cochées et les éléments attribués à d’autres personnes servent de contexte.
- Une notification discrète quand quelqu’un modifie une page que vous avez demandé de faire modifier. Elle ne déclenche jamais de sonnerie.

Les pages fonctionnent comme les notes [Obsidian](obsidian.md). Quand vous modifiez une page, c’est cette même page qui est mise à jour. Quand votre Machine travaille sur une tâche, elle consulte uniquement les pages qui s’y rapportent, dans la zone de la tâche. Lors de la première connexion, vos pages sont importées uniquement comme contexte, sans remplir vos tâches.

La première synchronisation remonte à 7 jours. Les personnes sont associées à votre [Graph](graph.md) par leur adresse e-mail. Si Notion ne la communique pas, elles sont associées uniquement si leur nom complet correspond exactement à celui d’une seule personne de votre Graph.

Pour utiliser cette connexion uniquement pour effectuer des actions, désactivez **Lire les pages et les commentaires** dans **Détails**.

## Ce qu’elle peut faire

Quand une tâche ou une réunion nécessite une autre page, votre Machine lit cette page uniquement pendant qu’elle s’en occupe. Pour un fichier présent sur une page, elle ne voit que son nom. Elle trouve les pages à partir de leur titre, pas des fichiers qu’elles contiennent.

Chacune de ces actions attend votre accord dans sa tâche :

- Répondre à un commentaire dans la discussion correspondante.
- Créer une nouvelle page. Elle reste privée tant que vous ne la partagez pas.
- Modifier une page. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. La Machine écrit uniquement dans la page telle que vous l’avez vue. Si quelqu’un l’a modifiée entre-temps, rien n’est écrit et la tâche vous en informe.
- Marquer comme terminée une tâche qui vous est attribuée. Seul son statut change.

Elle ne supprime, ne partage ni ne déplace jamais de page.

## Connecter Notion

1. Dans le tableau de bord : **Connexions**, **Documents et fichiers**, Notion. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Notion. Sur votre propre ordinateur, associez-la d’abord à votre compte.
2. Appuyez sur **Se connecter avec Notion**, choisissez votre espace de travail et les pages auxquelles elle peut accéder, puis autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et le nom de l’espace de travail s’affiche.

Pour connecter un autre espace de travail, ajoutez Notion à nouveau.

## Coller un jeton à la place

Sous **Ou collez un jeton d’intégration**, appuyez sur **Obtenir votre jeton**. Notion ouvre sa page d’intégrations : créez une intégration interne, autorisez la lecture et l’ajout de contenu et de commentaires, ainsi que la lecture des informations utilisateur avec les adresses e-mail. Copiez son jeton, collez-le, puis appuyez sur **Connecter**.

Partagez ensuite vos pages avec cette intégration dans Notion, sous **Connexions** sur chaque page. Sur votre propre ordinateur, `assistant connect notion` vous le demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Notion, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Notion, sur la page de configuration.

## Révoquer l’accès dans Notion

Dans Notion : **Paramètres**, **Connexions**, puis déconnectez The Machine. Pour un jeton collé, supprimez l’intégration sur la page des intégrations.
