---
title: Rankshift
area: connections
summary: Chiffres quotidiens sur la fréquence à laquelle les réponses de l’IA mentionnent votre marque, fournis par Rankshift. Lecture seule.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 53f08d61096c45e5
---
## Ce que Rankshift lit

Les chiffres que Rankshift suit pour votre marque dans les réponses de l’IA, comme celles de ChatGPT, Perplexity et Gemini : les 30 derniers jours au moment de la connexion, puis chaque nouvelle journée.

Pour chaque jour : votre visibilité (le nombre de réponses de l’IA où votre marque apparaît), votre part de voix, la fréquence à laquelle votre site est cité, votre visibilité par modèle d’IA et les concurrents que Rankshift suit à vos côtés. Chaque jour, un aperçu des 30 derniers jours est également actualisé avec les sites les plus cités dans les réponses de l’IA.

Posez des questions sur ces chiffres dans le chat ou consultez-les dans **Recherche**. Ils ne créent jamais de tâches.

## Ce que Rankshift peut faire

Rien dans Rankshift. L’intégration se contente de lire les données et ne modifie jamais vos prompts, vos marques ni vos paramètres.

## Ce qu’il vous demande

Un jeton API Rankshift. Un jeton donne accès à un seul projet en lecture. L’accès à l’API est inclus dans les offres payantes de Rankshift.

## Connecter Rankshift

1. Dans Rankshift : **Intégrations**, **API**. Créez un jeton et copiez-le.
2. Dans le tableau de bord : **Connexions**, **Statistiques**, Rankshift. Sur votre propre ordinateur, `assistant connect rankshift` vous le demande aussi.
3. Collez le jeton, gardez **Travail** (ou choisissez **Perso**) et appuyez sur **Connecter**.

Le jeton est vérifié immédiatement et la connexion porte le nom de votre marque. Si aucune marque du projet n’est encore définie comme la vôtre, Rankshift vous demande de le faire d’abord dans Rankshift. Si Rankshift refuse le jeton par la suite, Rankshift, dans **Connexions**, vous en demande un nouveau.

## Déconnecter Rankshift

Dans le tableau de bord : **Connexions**, ouvrez Rankshift, puis **Détails** et **Déconnecter**. Les données déjà importées restent.
