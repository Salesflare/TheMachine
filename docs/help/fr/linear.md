---
title: Linear
area: connections
summary: Vos tickets Linear, mentions, commentaires, demandes de révision et échéances. Les commentaires, changements de statut ou d’assignation et nouveaux tickets attendent votre validation.
covers: connector:linear
code: connectors/linear.py, linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: 6176859bb522b662
---
## Ce que Linear lit

Votre boîte de réception Linear et les tickets qui vous sont assignés. Les éléments suivants sont importés :

- Les tickets qui vous sont assignés : les nouveaux et ceux dont le statut, l’échéance ou le titre a changé. Quand un ticket est marqué comme terminé ou annulé dans Linear, la tâche correspondante se ferme automatiquement. **Annuler** la rouvre.
- Les mentions de votre nom, ainsi que les commentaires et réponses sur les tickets que vous suivez.
- Les demandes de révision et les tickets ajoutés au triage.
- Les rappels d’échéance.

Chaque élément ne devient une tâche que s’il nécessite votre intervention, selon son contenu. Vos propres modifications ne sont jamais importées. La première synchronisation remonte à 7 jours. Les personnes sont associées à votre [Graph](graph.md) via l’adresse e-mail que Linear affiche pour elles.

Pour utiliser Linear uniquement pour agir, désactivez **Lire les tickets** sous **Détails**.

## Ce que Linear peut faire

Chacune de ces actions attend votre validation sur la tâche correspondante :

- Commenter le ticket concerné par la tâche ou répondre dans un fil de commentaires. Le commentaire est publié en votre nom.
- Modifier le statut du ticket, en choisissant parmi ceux de son équipe.
- Attribuer le ticket à une personne de son équipe ou à vous-même.
- Créer un ticket dans l’une de vos équipes.

Linear ne supprime, n’archive ni ne déplace jamais un ticket vers une autre équipe.

## Connecter Linear

1. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Linear. Ou sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Linear. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Linear**, choisissez votre espace de travail et autorisez l’accès.
3. De retour dans The Machine, la connexion est vérifiée immédiatement et le nom de l’espace de travail s’affiche.

Pour ajouter un autre espace de travail, ajoutez Linear à nouveau. Choisissez **Travail** ou **Perso**, comme pour toute connexion.

## Coller une clé API

Sous **Ou collez une clé API**, appuyez sur **Obtenir votre jeton**. Linear ouvre **Paramètres**, **Sécurité et accès** : créez une clé API personnelle, copiez-la, collez-la et appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linear` vous la demande également.

## Retirer Linear

- Dans le tableau de bord : **Connexions**, ouvrez Linear, puis **Détails** et **Déconnecter**. Les éléments déjà importés restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Linear sur la page de configuration.

## Révoquer l’accès dans Linear

Dans Linear : **Paramètres**, **Sécurité et accès**, puis révoquez l’accès de The Machine dans les applications autorisées. Si vous avez collé une clé, révoquez-la sur la même page.
