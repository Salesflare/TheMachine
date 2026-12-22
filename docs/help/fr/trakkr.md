---
title: Trakkr
area: connections
summary: Scores quotidiens sur la façon dont les réponses de l’IA mentionnent votre marque, fournis par Trakkr. L’intégration est en lecture seule.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a5897258e8152dc0
---
## Ce que l’intégration lit

Les scores que Trakkr suit pour vos marques dans les réponses de l’IA, par exemple sur ChatGPT, Claude, Perplexity et Gemini : les 30 derniers jours au moment de la connexion, puis chaque nouvelle journée.

Pour chaque jour : votre score de visibilité (de 0 à 100, plus élevé si les réponses de l’IA vous mentionnent plus tôt), votre présence (le nombre de réponses qui vous mentionnent), votre classement moyen et le nombre de mentions, ainsi que les scores de vos concurrents. Chaque jour, un aperçu actualisé des 30 derniers jours indique aussi votre score pour chaque modèle d’IA et les sites les plus souvent cités dans les réponses de l’IA.

[Pages](pages.md) et le chat peuvent utiliser ces chiffres et les citer comme sources. Ils ne créent jamais de tâches.

## Ce que l’intégration peut faire

Rien dans Trakkr. L’intégration est en lecture seule et ne modifie jamais vos marques, vos prompts ni vos paramètres.

## Ce dont l’intégration a besoin

Une clé API Trakkr. L’API de Trakkr est incluse dans son offre Scale. La clé donne accès aux données de cinq marques actives au maximum.

## Connecter l’intégration

1. Dans Trakkr : **Exportations**, **Clés API**. Créez une clé et copiez-la.
2. Dans le tableau de bord : **Connexions**, **+ Ajouter**, Trakkr. Sur votre ordinateur, `assistant connect trakkr` vous la demande aussi.
3. Collez la clé, gardez **Travail** (ou choisissez **Perso**), puis appuyez sur **Connecter**.

La clé est vérifiée immédiatement et la connexion prend le nom de votre marque. Si Trakkr refuse la clé par la suite, Trakkr dans **Connexions** vous en demande une nouvelle.

Trakkr est d’abord testé sur quelques Machines seulement. Il se peut donc qu’il n’apparaisse pas encore sous **+ Ajouter**.

## Supprimer l’intégration

Dans le tableau de bord : **Connexions**, ouvrez Trakkr, puis **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
