---
title: Trakkr
area: connections
summary: Les scores quotidiens de Trakkr indiquent comment les réponses de l’IA mentionnent votre marque. L’intégration ne fait que lire.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove, API and MCP
translated: d7453e9a607e5249
---
## Données consultées

Les scores que Trakkr suit pour vos marques dans des réponses d’IA comme celles de ChatGPT, Claude, Perplexity et Gemini : les 30 derniers jours au moment de la connexion, puis chaque nouveau jour.

Pour chaque jour : votre score de visibilité (de 0 à 100, plus élevé si votre marque apparaît plus tôt dans les réponses de l’IA), votre présence (le nombre de réponses qui vous mentionnent), votre rang moyen et le nombre de mentions, ainsi que les scores de vos concurrents. Chaque jour, Trakkr actualise aussi une vue d’ensemble sur 30 jours, avec votre score pour chaque modèle d’IA et les sites les plus cités dans les réponses de l’IA.

Posez des questions sur ces chiffres dans le chat ou retrouvez-les dans la recherche. Ils ne créent jamais de tâches.

## Ce que l’intégration peut faire

Rien dans Trakkr. L’intégration se contente de lire et ne modifie jamais vos marques, vos prompts ni vos paramètres.

## Ce qu’il vous faut

Votre accord dans Trakkr, avec n’importe quelle formule payante. Sans la formule Scale, vous n’avez pas besoin de clé API. L’intégration lit jusqu’à cinq marques actives auxquelles vous avez accès.

Si votre formule n’inclut pas les concurrents ou les sites cités, ils ne seront pas inclus ici non plus. Avec la formule Scale, vous pouvez utiliser une clé API.

## Connecter l’intégration

1. Dans le tableau de bord : **Connexions**, **Statistiques**, Trakkr. Vous pouvez aussi utiliser `assistant connect trakkr` sur votre propre ordinateur.
2. Laissez **Travail** sélectionné (ou choisissez **Perso**), puis appuyez sur **Se connecter avec Trakkr**.
3. Appuyez sur **Ouvrir Trakkr** et autorisez l’accès dans Trakkr. La suite se fait automatiquement. Si votre navigateur affiche une page qui ne s’ouvre pas, copiez son adresse et collez-la ici.

Pour utiliser une clé, appuyez sur **Utiliser une clé API**. Créez-en une dans Trakkr, sous **Exports**, **Clés API**, collez-la, puis appuyez sur **Connecter**.

L’intégration lit immédiatement vos marques et nomme la connexion d’après celles-ci. Si Trakkr met fin à la connexion ou refuse la clé, Trakkr vous demandera de vous reconnecter dans **Connexions**. Chaque espace de travail Trakkr supplémentaire nécessite sa propre connexion. Ajoutez-le avec **+ Ajouter**.

Déjà connecté avec une clé ? Connectez-vous de la même façon. La connexion conserve son historique et aucun élément n’est importé deux fois.

## Supprimer l’intégration

Dans le tableau de bord : **Connexions**, ouvrez Trakkr, appuyez sur **Détails**, puis sur **Déconnecter**. Les données déjà importées sont conservées. La connexion établie avec Trakkr est supprimée de votre Machine. Vous pouvez aussi y mettre fin dans Trakkr, sous **Paramètres**, **API et MCP**.
