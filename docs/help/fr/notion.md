---
title: Notion
area: connections
summary: Vos pages Notion, commentaires, mentions et tâches qui vous sont attribuées. Les réponses, nouvelles pages, modifications et clôtures de tâches attendent votre accord.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 046715c134d0496a
---
## Ce que l’intégration consulte

Les pages auxquelles votre connexion Notion a accès. Elle récupère :

- Les commentaires sur vos pages, les réponses aux discussions auxquelles vous participez et les commentaires qui vous mentionnent. Ceux qui nécessitent votre attention deviennent des tâches.
- Les éléments de base de données qui vous sont attribués, avec leur date d’échéance et leur statut. Chacun devient une tâche, et sa date d’échéance apparaît dans **Agenda**. Quand l’élément est marqué comme terminé dans Notion, la tâche se ferme automatiquement. **Annuler** la rouvre.
- Les pages que vous avez écrites ou modifiées au cours des 2 derniers jours, avec leur texte. Une case non cochée, une action à faire ou un suivi après une réunion peut devenir une tâche. Le reste sert de contexte.
- Les nouvelles pages que d’autres personnes ajoutent et que vous pouvez consulter, avec leur texte. Dans une base de données, seules les lignes créées par une application, comme une application de prise de notes, sont récupérées.
- Les notes de réunion : les notes de réunion Notion AI et les pages de transcription créées par une application de prise de notes, par exemple sous forme de lignes dans une base de données de réunions. Elles apparaissent dans la réunion correspondante dans **Agenda**, avec la mention **Depuis Notion**, comme les notes de Zoom ou Granola. Seules les actions qui vous sont attribuées deviennent des tâches. Les cases cochées et les éléments attribués à d’autres personnes servent de contexte.
- Une notification discrète quand quelqu’un modifie une page que vous avez demandé de modifier. Elle ne déclenche jamais de sonnerie.

Les pages fonctionnent comme les notes [Obsidian](obsidian.md). Quand vous modifiez une page, c’est cette même page qui est mise à jour. Quand votre Machine travaille sur une tâche, elle consulte uniquement les pages qui s’y rapportent, dans l’espace de la tâche. Pour un fichier présent sur une page, elle ne voit que son nom. Elle trouve les pages à partir de leur titre, pas des fichiers qu’elles contiennent.

Quand vous supprimez une page, la déplacez dans la corbeille ou cessez de la partager avec The Machine, votre Machine l’oublie lors d’une vérification ultérieure : son texte, ses versions précédentes et ses commentaires.

Quand une tâche fait référence à quelque chose que vous avez peut-être noté, comme une décision, un prix ou un plan, votre Machine recherche une fois dans vos pages, y compris les plus anciennes, à partir de leur titre.

La première synchronisation couvre les 7 derniers jours. Ensuite, vos anciennes pages sont ajoutées progressivement à l’[historique](history.md), jusqu’à environ un an en arrière par défaut, afin que votre Machine puisse les retrouver par leur sens. Elles ne deviennent jamais des tâches. Les personnes sont associées à votre [Graph](graph.md) par leur adresse e-mail. Si Notion ne fournit pas d’adresse, l’association se fait uniquement si une seule personne de votre Graph porte exactement le même nom complet.

Pour utiliser l’intégration uniquement pour effectuer des actions, désactivez **Lire les pages et les commentaires** dans **Détails**.

## Ce qu’elle peut faire

Quand une tâche ou une réunion nécessite une autre page, votre Machine consulte cette page uniquement pendant qu’elle travaille dessus. Pour un fichier présent sur une page, elle ne voit que son nom. Elle trouve les pages à partir de leur titre, pas des fichiers qu’elles contiennent.

Chacune de ces actions attend votre accord dans la tâche correspondante :

- Répondre à un commentaire dans la discussion correspondante.
- Créer une page. Elle reste privée tant que vous ne la partagez pas.
- Modifier une page. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Les modifications sont écrites uniquement dans la page telle que vous l’avez vue. Si quelqu’un l’a modifiée entre-temps, rien n’est écrit et la tâche vous en informe.
- Marquer comme terminée une tâche qui vous est attribuée. Seul son statut change.

Elle ne supprime, ne partage ni ne déplace jamais de page.

## Connecter l’intégration

1. Dans le tableau de bord : **Connexions**, **Documents et fichiers**, Notion. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Notion. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Notion**, choisissez votre espace de travail et les pages auxquelles l’intégration peut accéder, puis autorisez l’accès.
3. De retour dans The Machine, l’intégration vérifie aussitôt la connexion et affiche le nom de l’espace de travail.

Pour connecter un autre espace de travail, ajoutez Notion à nouveau.

## Coller un jeton à la place

Sous **Ou collez un jeton d’intégration**, appuyez sur **Obtenir votre jeton**. Notion ouvre sa page d’intégrations : créez une intégration interne, autorisez la lecture et l’ajout de contenu et de commentaires, ainsi que la lecture des informations utilisateur avec les adresses e-mail. Copiez son jeton, collez-le, puis appuyez sur **Connecter**.

Partagez ensuite vos pages avec l’intégration dans Notion, sous **Connexions** sur chaque page. Les pages imbriquées dans une page partagée sont également accessibles. Si elle ne trouve presque aucune page, sa fiche dans **Connexions** vous l’indique. Sur votre propre ordinateur, `assistant connect notion` vous le demande également.

## Supprimer l’intégration

- Dans le tableau de bord : **Connexions**, ouvrez Notion, puis **Détails** et **Déconnecter**. Les éléments déjà récupérés restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de l’intégration sur la page de configuration.

## Révoquer l’accès dans Notion

Dans Notion : **Paramètres**, **Connexions**, puis déconnectez The Machine. Pour un jeton collé, supprimez l’intégration sur la page des intégrations.
