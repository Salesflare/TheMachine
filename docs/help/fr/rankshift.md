---
title: Rankshift
area: connections
summary: Les chiffres quotidiens de Rankshift sur la fréquence à laquelle les réponses de l’IA mentionnent votre marque. Lecture seule.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 28d9bf8cf2596a21
---
## Ce que l’intégration lit

Les chiffres que Rankshift suit pour votre marque dans les réponses de l’IA, comme celles de ChatGPT, Perplexity et Gemini : les 30 derniers jours au moment de la connexion, puis chaque nouvelle journée.

Pour chaque journée : votre visibilité (le nombre de réponses de l’IA qui mentionnent votre marque), votre part de voix, la fréquence à laquelle votre site est cité, votre visibilité par modèle d’IA et les concurrents que Rankshift suit à vos côtés. Chaque journée met aussi à jour un aperçu des 30 derniers jours qui répertorie les sites les plus cités dans les réponses de l’IA.

[Pages](pages.md) et le chat peuvent utiliser ces chiffres et les citer comme sources. Ils ne créent jamais de tâches.

## Ce que l’intégration peut faire

Rien dans Rankshift. Elle ne fait que lire et ne modifie jamais vos prompts, vos marques ni vos paramètres.

## Ce qu’elle demande

Un jeton API Rankshift. Un jeton permet de lire un projet. L’accès à l’API est inclus dans les forfaits payants de Rankshift.

## Connecter l’intégration

1. Dans Rankshift : **Intégrations**, **API**. Créez un jeton et copiez-le.
2. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Rankshift. Sur votre propre ordinateur, `assistant connect rankshift` vous le demande aussi.
3. Collez le jeton, gardez **Travail** (ou choisissez **Perso**), puis cliquez sur **Connecter**.

L’intégration vérifie le jeton immédiatement et nomme la connexion d’après votre marque. Si aucun élément du projet n’est encore défini comme votre marque, un message vous demande de le faire d’abord dans Rankshift. Si Rankshift refuse ensuite le jeton, Rankshift vous demande d’en fournir un nouveau dans **Connexions**.

Rankshift est d’abord testé sur quelques Machines seulement. Il se peut donc qu’il n’apparaisse pas encore sous **+ Ajouter**.

## Supprimer l’intégration

Dans le tableau de bord : **Connexions**, ouvrez Rankshift, puis **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
