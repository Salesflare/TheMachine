---
title: Shortcut
area: connections
summary: Stories dont l’état change, avec leurs responsables et leurs échéances. L’intégration est en lecture seule.
covers: connector:shortcut
code: connectors/shortcut.py
site: Sign in with Shortcut, Connect, More sources, Remove
translated: 1054739f57343832
---
## Ce que l’intégration lit

Les stories de votre espace de travail Shortcut dont l’état change, avec leurs responsables et leurs échéances.

## Ce qu’elle peut faire

Rien dans Shortcut. L’intégration est en lecture seule.

## Connecter l’intégration

1. Dans le tableau de bord : **Connexions**, **Projets et tâches**, Shortcut. Ou sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Shortcut. Sur votre ordinateur, associez-la d’abord à votre compte.
2. Appuyez sur **Se connecter avec Shortcut** et autorisez l’accès en lecture. L’intégration ne demande à Shortcut qu’un accès en lecture.
3. De retour dans The Machine, la connexion est vérifiée immédiatement. The Machine indique le compte utilisé et l’espace de travail associé.

Vous avez plusieurs espaces de travail Shortcut ? Basculez d’abord vers celui que vous voulez dans Shortcut. Pour connecter un autre espace de travail, ajoutez à nouveau Shortcut.

## Coller un jeton à la place

Sous **Ou collez un jeton d’API**, appuyez sur **Obtenir votre jeton**. Shortcut ouvre sa page API Tokens dans un nouvel onglet : créez un jeton, copiez-le, collez-le, puis appuyez sur **Connecter**. Sur votre ordinateur, `assistant connect shortcut` le demande également. Un jeton donne un accès complet à votre compte, mais The Machine ne l’utilise qu’en lecture.

## Supprimer l’intégration

- Dans le tableau de bord : **Connexions**, ouvrez Shortcut, puis **Détails** et **Déconnecter**. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Shortcut sur la page de configuration.

## Révoquer l’accès dans Shortcut

Si vous avez collé un jeton, supprimez-le sur la page API Tokens. Si vous vous êtes connecté, déconnectez l’intégration ici pour arrêter toute lecture.
