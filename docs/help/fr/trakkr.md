---
title: Trakkr
area: connections
summary: Les scores quotidiens de Trakkr indiquent comment les réponses de l’IA mentionnent votre marque. L’intégration ne fait que lire.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a6b5993db8d62830
---
## Données consultées

Les scores que Trakkr suit pour vos marques dans des réponses d’IA comme celles de ChatGPT, Claude, Perplexity et Gemini : les 30 derniers jours au moment de la connexion, puis chaque nouveau jour.

Pour chaque jour : votre score de visibilité (de 0 à 100, plus élevé si votre marque apparaît plus tôt dans les réponses de l’IA), votre présence (le nombre de réponses qui vous mentionnent), votre rang moyen et le nombre de mentions, ainsi que les scores de vos concurrents. Chaque jour, Trakkr actualise aussi une vue d’ensemble sur 30 jours, avec votre score pour chaque modèle d’IA et les sites les plus cités dans les réponses de l’IA.

Posez des questions sur ces chiffres dans le chat ou retrouvez-les dans la recherche. Ils ne créent jamais de tâches.

## Ce que l’intégration peut faire

Rien de plus. Trakkr se contente de lire et ne modifie jamais vos marques, vos prompts ni vos paramètres.

## Ce qu’il vous faut

Une clé API Trakkr. L’API de Trakkr est incluse dans son forfait Scale. La clé donne accès à cinq marques actives au maximum.

## Connecter l’intégration

1. Dans Trakkr : **Exports**, **Clés API**. Créez une clé et copiez-la.
2. Dans le tableau de bord : **Connexions**, **Statistiques**, Trakkr. Sur votre propre ordinateur, `assistant connect trakkr` vous la demande aussi.
3. Collez la clé, gardez **Travail** (ou choisissez **Perso**), puis cliquez sur **Connecter**.

La clé est vérifiée immédiatement, et la connexion est nommée d’après votre marque. Si Trakkr refuse ensuite la clé, Trakkr vous en demande une nouvelle dans **Connexions**.

## Supprimer l’intégration

Dans le tableau de bord : **Connexions**, ouvrez Trakkr, puis sélectionnez **Détails** et **Déconnecter**. Les données déjà importées restent.
