---
title: Linear
area: connections
summary: Vos tickets Linear, mentions, commentaires, demandes de revue et échéances. Les commentaires, changements de statut et d’attribution, ainsi que les nouveaux tickets, attendent votre accord.
covers: connector:linear
code: connectors/linear.py, machine/sending/linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: f8c3218a0db69def
---
## Ce que The Machine lit

Votre boîte de réception Linear et les tickets qui vous sont attribués. The Machine importe :

- Les tickets qui vous sont attribués : les nouveaux, ainsi que ceux dont le statut, l’échéance ou le titre a changé. Lorsqu’un ticket est marqué comme fait ou annulé dans Linear, la tâche correspondante se clôt automatiquement. **Annuler** la rouvre.
- Les mentions de votre nom, ainsi que les commentaires et les réponses sur les tickets que vous suivez.
- Les demandes de revue et les tickets ajoutés au triage.
- Les rappels d’échéance.

Chaque élément ne devient une tâche que lorsqu’il nécessite votre attention, d’après son contenu. Vos propres modifications ne sont jamais importées. La première synchronisation remonte à 7 jours. Les personnes sont associées à votre [Graph](graph.md) à l’aide de l’adresse e-mail que Linear affiche pour elles.

Pour l’utiliser uniquement pour agir, désactivez **Lire les tickets** sous **Détails**.

## Ce que The Machine peut faire

Chacune de ces actions attend votre accord dans la tâche correspondante :

- Commenter un ticket lié à la tâche, ou répondre dans le fil d’un commentaire. Le commentaire est publié en votre nom.
- Modifier le statut du ticket, en choisissant l’un des statuts de son équipe.
- Attribuer le ticket à une personne de son équipe, ou à vous-même.
- Créer un ticket dans l’une de vos équipes.

The Machine ne supprime, n’archive ni ne déplace jamais un ticket vers une autre équipe.

## Connecter Linear

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Linear. Ou, sur la page de configuration d’une Machine hébergée à l’adresse app.themachine.computer/setup : **Plus de sources**, Linear. Sur votre propre ordinateur, associez d’abord la Machine à votre compte.
2. Appuyez sur **Se connecter avec Linear**, choisissez votre espace de travail et autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et le nom de l’espace de travail s’affiche.

Pour ajouter un autre espace de travail, ajoutez à nouveau Linear. Choisissez **Travail** ou **Perso**, comme pour toute connexion.

## Coller une clé API à la place

Sous **Ou collez une clé API**, appuyez sur **Obtenir votre jeton**. Linear ouvre **Paramètres**, **Sécurité et accès** : créez une clé API personnelle, copiez-la, collez-la, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linear` vous la demande aussi.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Linear, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Linear sur la page de configuration.

## Révoquer l’accès dans Linear

Dans Linear : **Paramètres**, **Sécurité et accès**, puis révoquez l’accès de The Machine dans les applications autorisées. Pour une clé collée : révoquez-la sur la même page.
