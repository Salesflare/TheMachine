---
title: GitHub
area: connections
summary: Consultez les demandes de revue, les mentions, les tâches qui vous sont attribuées et les échecs CI. Les issues ne sont créées qu’après confirmation.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: d58f37a28346ee35
---
## Ce qu’elle lit

Vos notifications GitHub : demandes de revue, mentions, tâches qui vous sont attribuées, réponses et échecs CI. Elle ne les marque jamais comme lues.

## Ce qu’elle peut faire

La lecture ne change rien sur GitHub. Quand une tâche se termine par une étape GitHub, comme créer une issue, la tâche l’indique et l’étape s’exécute uniquement après que vous avez appuyé sur **Confirmer**, ou si vous l’avez demandée précisément dans son chat. Les captures d’écran sont envoyées via le navigateur de votre Machine. Si GitHub n’est pas connecté, la tâche indique qu’elle utilisera le navigateur et affiche **Connecter GitHub**.

## Connecter le compte

Sur une Machine hébergée :

1. Ouvrez **Connexions**, puis **Code**, et choisissez GitHub.
2. Choisissez **Travail** ou **Perso**, puis appuyez sur **Se connecter avec GitHub**.
3. Appuyez sur **Ouvrir GitHub ↗**, saisissez le code affiché et autorisez la connexion. Elle se connecte automatiquement.

La page de configuration sur app.themachine.computer/setup propose la même connexion sous **Plus de sources**.

Sur votre propre ordinateur :

1. Ouvrez **Connexions**, puis **Code**, et choisissez GitHub.
2. Choisissez **Travail** avec son entreprise, ou **Perso**, puis appuyez sur **Connecter**.
3. Si vous y êtes invité, appuyez sur **Ouvrir GitHub ↗**, saisissez le code et autorisez la connexion. Elle se connecte automatiquement.

Vous pouvez aussi exécuter `assistant connect github` et confirmer votre connexion à GitHub.

## Supprimer la connexion

- Ouvrez **Connexions**, puis GitHub, **Détails** et **Déconnecter**. La lecture s’arrête. Les informations déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de GitHub sur la page de configuration.

## Révoquer l’accès sur GitHub

Sur GitHub, ouvrez Settings, Applications, Authorized OAuth Apps et révoquez l’accès de GitHub CLI. Sur votre propre ordinateur, `gh auth logout` vous déconnecte également.
