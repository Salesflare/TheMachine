---
title: Notion
area: connections
summary: Vos pages Notion, commentaires, mentions et tâches qui vous sont attribuées. Les réponses, nouvelles pages, modifications et tâches marquées comme faites attendent votre accord.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 2ef457acf5f2edc0
---
## Ce que lit The Machine

Les pages auxquelles votre connexion Notion donne accès. Elle récupère :

- Les commentaires sur vos pages, les réponses dans les discussions auxquelles vous participez et les commentaires qui vous mentionnent. Ceux qui nécessitent votre attention deviennent des tâches.
- Les éléments de base de données qui vous sont attribués, avec leur échéance et leur statut. Chacun devient une tâche, et son échéance apparaît dans **Agenda**. Quand l’élément est marqué comme fait dans Notion, la tâche se clôt automatiquement. **Annuler** la rouvre.
- Les pages que vous avez écrites ou modifiées au cours des 2 derniers jours, avec leur texte. Une case non cochée, une action à faire ou un suivi après une réunion peut devenir une tâche. Le reste sert de contexte.
- Les nouvelles pages que d’autres personnes ajoutent et auxquelles vous avez accès, avec leur texte. Dans une base de données, seules les lignes créées par une application, comme une application de prise de notes, sont récupérées.
- Les notes de réunion : les notes de réunion Notion AI et les pages de transcription créées par une application de prise de notes, par exemple sous forme de lignes dans une base de données de réunions. Elles apparaissent dans la réunion, dans **Agenda**, avec la mention **Depuis Notion**, comme les notes Zoom ou Granola. Seules les actions qui vous sont attribuées deviennent des tâches. Les cases cochées et les actions attribuées à d’autres servent de contexte.
- Une notification discrète lorsqu’une personne modifie une page que vous avez demandé à faire modifier. Elle ne déclenche jamais de sonnerie.

Les pages fonctionnent comme les notes [Obsidian](obsidian.md). Lorsque vous modifiez une page, la même page est mise à jour. Quand votre Machine travaille sur une tâche, elle lit les pages pertinentes, uniquement dans l’espace de cette tâche. Pour un fichier figurant sur une page, elle ne voit que son nom. Elle trouve les pages à partir de leur titre, pas des fichiers qui s’y trouvent.

Lorsque vous supprimez une page, la déplacez dans la corbeille ou cessez de la partager avec The Machine, votre Machine l’oublie lors d’une vérification ultérieure : son texte, ses versions précédentes et ses commentaires.

Lorsqu’une tâche évoque quelque chose que vous avez peut-être noté, comme une décision, un prix ou un projet, votre Machine recherche une seule fois dans vos pages, y compris les plus anciennes, en fonction de leur titre.

La première synchronisation remonte à 7 jours. Ensuite, vos pages plus anciennes sont ajoutées progressivement à l’[historique](history.md), par défaut jusqu’à environ un an en arrière, afin que votre Machine puisse les retrouver par leur sens. Elles ne deviennent jamais des tâches. Les personnes sont associées à votre [Graph](graph.md) à partir de leur adresse e-mail. Si Notion ne la communique pas, l’association se fait uniquement si une seule personne de votre Graph porte exactement le même nom complet.

Pour utiliser Notion uniquement pour effectuer des actions, désactivez **Lire les pages et les commentaires** dans **Détails**.

## Ce qu’elle peut faire

Lorsqu’une tâche ou une réunion nécessite une autre page, votre Machine lit cette page, uniquement pendant qu’elle travaille dessus. Pour un fichier présent sur une page, elle ne voit que son nom. Elle trouve les pages à partir de leur titre, pas des fichiers qui s’y trouvent.

Chacune des actions suivantes attend votre accord sur la tâche correspondante :

- Répondre à un commentaire dans la discussion correspondante.
- Créer une page. Elle reste privée tant que vous ne la partagez pas.
- Modifier une page. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Les modifications sont apportées uniquement à la page que vous avez consultée. Si quelqu’un l’a modifiée entre-temps, rien n’est enregistré et la tâche vous l’indique.
- Marquer comme faite une tâche qui vous est attribuée. Seul son statut change.

Elle ne supprime, ne partage et ne déplace jamais de page.

## Connecter Notion

1. Dans le tableau de bord : **Connexions**, **Documents et fichiers**, Notion. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Notion. Sur votre propre ordinateur, associez-la d’abord à votre compte.
2. Appuyez sur **Se connecter avec Notion**, choisissez votre espace de travail et les pages auxquelles elle peut accéder, puis autorisez l’accès.
3. De retour dans The Machine, elle vérifie immédiatement la connexion et affiche le nom de l’espace de travail.

Pour connecter un autre espace de travail, ajoutez Notion à nouveau.

## Coller un jeton à la place

Sous **Ou collez un jeton d’intégration**, appuyez sur **Obtenir votre jeton**. Notion ouvre sa page d’intégrations : créez une intégration interne, autorisez la lecture et l’insertion de contenu et de commentaires, ainsi que la lecture des informations utilisateur et des adresses e-mail. Copiez le jeton, collez-le, puis appuyez sur **Connecter**.

Partagez ensuite vos pages avec cette intégration dans Notion, sous **Connexions** sur chaque page. Sur votre propre ordinateur, `assistant connect notion` le demande aussi.

## Retirer Notion

- Dans le tableau de bord : **Connexions**, ouvrez Notion, puis **Détails** et **Déconnecter**. Les données déjà récupérées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Notion sur la page de configuration.

## Révoquer l’accès dans Notion

Dans Notion : **Paramètres**, **Connexions**, puis déconnectez The Machine. Pour un jeton collé : supprimez l’intégration sur la page des intégrations.
