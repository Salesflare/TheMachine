---
title: Notion
area: connections
summary: Vos pages Notion, commentaires, mentions et tâches qui vous sont attribuées. Les réponses, nouvelles pages, modifications et validations de tâches attendent votre accord.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 676fcb14df724776
---
## Ce que l’intégration lit

Les pages auxquelles votre connexion Notion a accès. Elle importe :

- Les commentaires sur vos pages, les réponses dans les discussions auxquelles vous participez et les commentaires qui vous mentionnent. Un commentaire qui nécessite votre intervention devient une tâche.
- Les éléments de base de données qui vous sont attribués, avec leur échéance et leur statut. Chacun devient une tâche, et son échéance apparaît dans **Agenda**. Quand l’élément est marqué comme terminé dans Notion, la tâche se ferme automatiquement. **Annuler** la rouvre.
- Les pages que vous avez écrites ou modifiées au cours des 2 derniers jours, avec leur texte. Une case non cochée, une action à faire ou un suivi après une réunion peut devenir une tâche. Le reste sert de contexte.
- Les nouvelles pages visibles que quelqu’un d’autre ajoute, avec leur texte. Dans une base de données, seules les lignes créées par une application, comme une application de notes, sont importées.
- Les notes de réunion : les notes de réunion de Notion AI et les pages de transcription créées par une application de notes, par exemple sous forme de lignes dans une base de données de réunions. Elles apparaissent dans la réunion de **Agenda**, avec la mention **Depuis Notion**, comme les notes Zoom ou Granola. Seules les actions qui vous sont attribuées deviennent des tâches. Les cases cochées et les éléments attribués à d’autres personnes servent de contexte.
- Une notification discrète quand quelqu’un modifie une page que vous lui avez demandé de modifier. Elle ne déclenche jamais de sonnerie.

Les pages fonctionnent comme les notes [Obsidian](obsidian.md). Quand vous modifiez une page, c’est cette même page qui est mise à jour. Quand votre Machine travaille sur une tâche, elle lit uniquement les pages utiles à cette tâche, dans son espace. Lors de la première connexion, vos pages sont importées uniquement comme contexte, elles ne remplissent donc pas votre liste de tâches.

Quand une tâche fait référence à quelque chose que vous avez peut-être noté, comme une décision, un prix ou un projet, votre Machine recherche une fois dans vos pages, y compris dans les pages plus anciennes, à partir de leur titre.

La première synchronisation remonte à 7 jours. Les personnes sont reliées à votre [Graph](graph.md) par leur adresse e-mail. Si Notion ne fournit pas d’adresse e-mail, elles sont reliées uniquement si leur nom complet correspond exactement à celui d’une seule personne de votre Graph.

Pour utiliser l’intégration uniquement pour effectuer des actions, désactivez **Lire les pages et les commentaires** dans **Détails**.

## Ce qu’elle peut faire

Quand une tâche ou une réunion nécessite une autre page, votre Machine lit cette page uniquement pendant qu’elle travaille dessus. Pour un fichier présent sur une page, elle ne voit que son nom. Elle trouve les pages à partir de leur titre, pas les fichiers qui s’y trouvent.

Chacune de ces actions attend votre accord dans la tâche correspondante :

- Répondre à un commentaire dans la discussion correspondante.
- Créer une nouvelle page. Elle reste privée tant que vous ne la partagez pas.
- Modifier une page. Appuyez sur **Relire les modifications** pour comparer chaque paragraphe avant et après, puis sur **Enregistrer**. Les modifications sont écrites uniquement dans la page telle que vous l’avez vue. Si quelqu’un l’a modifiée entre-temps, rien n’est écrit et la tâche vous l’indique.
- Marquer comme terminée une tâche qui vous est attribuée. Seul son statut change.

Elle ne supprime, ne partage ni ne déplace jamais de page.

## Connecter l’intégration

1. Dans le tableau de bord : **Connexions**, **Documents et fichiers**, Notion. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Notion. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Notion**, choisissez votre espace de travail et les pages auxquelles l’intégration peut accéder, puis autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et le nom de l’espace de travail s’affiche.

Pour utiliser un autre espace de travail, ajoutez Notion à nouveau.

## Coller un jeton à la place

Sous **Ou collez un jeton d’intégration**, appuyez sur **Obtenir votre jeton**. Notion ouvre la page de ses intégrations : créez une intégration interne, autorisez la lecture et l’ajout de contenu et de commentaires, ainsi que la lecture des informations utilisateur avec les adresses e-mail. Copiez son jeton, collez-le, puis appuyez sur **Connecter**.

Partagez ensuite vos pages avec l’intégration dans Notion, sous **Connexions** sur chaque page. Sur votre propre ordinateur, `assistant connect notion` vous le demande aussi.

## Supprimer l’intégration

- Dans le tableau de bord : **Connexions**, ouvrez Notion, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de l’intégration sur sa page de configuration.

## Révoquer l’accès dans Notion

Dans Notion : **Paramètres**, **Connexions**, puis déconnectez The Machine. Pour un jeton collé : supprimez l’intégration sur la page des intégrations.
