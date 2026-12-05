---
title: Notion
area: connections
summary: Commentaires, mentions et tâches qui vous sont attribuées dans Notion. Les réponses, les nouvelles pages, les modifications et le marquage des tâches comme faites attendent votre accord.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 5f2725ec4c9b760a
---
## Ce qu’elle lit

Les pages auxquelles votre connexion Notion a accès. Elle récupère :

- Les commentaires sur vos pages, les réponses aux discussions auxquelles vous participez et les commentaires qui vous mentionnent. Un commentaire qui nécessite votre intervention devient une tâche.
- Les éléments de base de données qui vous sont attribués, avec leur date d’échéance et leur statut. Chacun devient une tâche, et sa date d’échéance apparaît dans **Agenda**. Quand l’élément est marqué comme fait dans Notion, la tâche se ferme automatiquement. **Annuler** la rouvre.
- Les nouvelles pages que d’autres personnes ajoutent et auxquelles vous avez accès.
- Une notification discrète quand quelqu’un modifie une page que vous avez demandé de modifier. Elle n’émet jamais de son.

La première synchronisation remonte à 7 jours. Les personnes sont associées à votre [Graph](graph.md) par leur adresse e-mail. Si Notion ne fournit pas d’adresse, elles sont associées uniquement si leur nom complet correspond exactement à celui d’une seule personne dans votre Graph.

Pour l’utiliser uniquement afin d’effectuer des actions, désactivez **Lire les commentaires et les mentions** sous **Détails**.

## Ce qu’elle peut faire

Quand une tâche ou une réunion nécessite le texte d’une page, votre Machine lit cette page uniquement pendant qu’elle travaille dessus. Pour un fichier sur cette page, elle ne voit que son nom. Elle recherche les pages par leur titre, pas les fichiers qu’elles contiennent.

Chacune de ces actions attend votre accord dans la tâche correspondante :

- Répondre à un commentaire dans la discussion correspondante.
- Créer une nouvelle page. Elle reste privée jusqu’à ce que vous la partagiez.
- Modifier une page. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. La modification porte uniquement sur la page telle que vous l’avez vue. Si quelqu’un l’a modifiée entre-temps, rien n’est écrit et la tâche vous l’indique.
- Marquer comme faite une tâche qui vous est attribuée. Seul son statut change.

Elle ne supprime, ne partage et ne déplace jamais de page.

## Connecter Notion

1. Dans le tableau de bord : **Connexions**, **Documents et fichiers**, Notion. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Notion. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Notion**, choisissez votre espace de travail et les pages auxquelles elle peut accéder, puis autorisez l’accès.
3. De retour dans The Machine, elle vérifie immédiatement la connexion et affiche le nom de l’espace de travail.

Pour un autre espace de travail, ajoutez Notion à nouveau.

## Coller un jeton à la place

Sous **Ou collez un jeton d’intégration**, appuyez sur **Obtenir votre jeton**. Notion ouvre sa page d’intégrations : créez une intégration interne, autorisez la lecture et l’ajout de contenu et de commentaires, ainsi que la lecture des informations utilisateur avec les adresses e-mail. Copiez son jeton, collez-le, puis appuyez sur **Connecter**.

Partagez ensuite vos pages avec l’intégration dans Notion, sous **Connexions** sur chaque page. Sur votre propre ordinateur, `assistant connect notion` vous le demande aussi.

## Retirer Notion

- Dans le tableau de bord : **Connexions**, ouvrez Notion, puis **Détails** et **Déconnecter**. Les éléments déjà récupérés restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Notion sur la page de configuration.

## Révoquer l’accès dans Notion

Dans Notion : **Paramètres**, **Connexions**, puis déconnectez The Machine. Pour un jeton collé, supprimez l’intégration sur la page des intégrations.
