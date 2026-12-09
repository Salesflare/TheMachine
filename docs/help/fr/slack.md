---
title: Slack
area: connections
summary: Les canaux et messages directs dont vous faites partie. Les messages directs ne sont envoyés qu’après votre accord.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: fb272d630b59b5f2
---
## Ce que l’intégration lit

Les conversations auxquelles vous participez : canaux, canaux privés, messages directs et messages de groupe. Elle lit les 7 derniers jours lors de la connexion, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais une conversation d’elle-même. Un canal peu actif est lu environ une fois par jour. Si une tâche nécessite les messages les plus récents, The Machine les lit immédiatement.

Environ un an d’anciens messages est importé plus tard sous forme d’[historique](history.md), petit à petit.

Les personnes apparaissent sous leur nom, et les applications sous le leur, jamais sous un identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme un ancien utilisateur Slack.

## Ce que l’intégration peut envoyer

Un message direct à une personne, en votre nom, et uniquement après votre approbation sur la tâche. Une réponse au message Slack à l’origine d’une tâche est envoyée dans le fil de ce message, dans le message direct ou le canal concerné. Le brouillon indique **Dans le fil**. L’intégration ne publie jamais un nouveau message dans un canal.

## Ce que l’intégration conserve

Les contenus lus restent sur votre Machine jusqu’à ce que vous les supprimiez ou supprimiez la Machine. Le service d’hébergement ne conserve aucune copie de vos messages ni aucune donnée de connexion Slack, et aucun modèle d’IA n’est entraîné sur vos messages Slack. The Machine utilise l’IA, qui peut se tromper. Vous voyez donc chaque message avant son envoi.

Lorsqu’un message arrive, Slack indique au service d’hébergement dans quelle conversation il y a du nouveau. Le service transmet uniquement cette information à votre Machine et ne stocke rien.

## Connecter Slack

1. Ouvrez **Connexions**, puis **Chat**, **Slack** et **Se connecter avec Slack**, puis autorisez l’application dans Slack. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs sont importés en premier : une conversation contenant un nouveau message est lue ensuite, généralement en quelques minutes. Slack autorise les applications à lire environ une conversation par minute, donc les anciens messages sont importés sur plusieurs heures.

Vous pouvez aussi utiliser une clé API Maton : connectez-vous sur maton.ai, associez Slack, puis copiez votre clé API Maton depuis l’accueil. Ouvrez ensuite **Ou utilisez une clé API Maton** sous Slack et collez la clé, ou exécutez `assistant connect slack` sur votre propre ordinateur. Une connexion Slack via Maton continue de fonctionner comme avant.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis Slack, **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi cliquer sur **Retirer** à côté de Slack sur votre page de configuration.

## Désinstaller l’application de Slack

Si vous vous êtes connecté avec Slack, ouvrez la page de gestion des applications de votre espace de travail dans Slack et supprimez The Machine. L’application cesse immédiatement de lire les messages et vous demande de vous connecter à nouveau. Les données déjà importées sont conservées. Si vous utilisez Maton, supprimez la connexion Slack dans Maton et effacez la clé API Maton que vous avez fournie. Un administrateur Slack peut aussi supprimer l’une ou l’autre des applications de l’espace de travail, dans la section de gestion des applications.
