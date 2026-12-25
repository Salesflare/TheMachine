---
title: GitHub
area: connections
summary: Consulte les demandes de revue, les mentions, les assignations et les réponses. Ne crée des issues qu’après votre confirmation.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: c8e25b1286741b48
---
## Ce qu’elle lit

Vos notifications GitHub : demandes de revue, mentions, assignations et réponses. Elle ne les marque jamais comme lues.

## Vérifications échouées

Les vérifications échouées (GitHub Actions) sont transmises uniquement si vous avez une [routine](routines.md) qui se déclenche dans ce cas, par exemple « À chaque échec d’une vérification sur main dans GitHub, dites-moi ce qui a échoué et pourquoi ». Elles sont transmises uniquement à cette routine : elles ne deviennent jamais des tâches à elles seules.

- Où elle regarde : la branche par défaut des dépôts où des modifications ont été envoyées au cours des deux dernières semaines, dans la limite de 20 dépôts. Indiquez un dépôt ou une branche dans la routine pour qu’elle regarde à cet endroit. Elle voit ce que votre compte GitHub connecté peut voir, sans accès supplémentaire.
- Ce qui est pris en compte : un message par commit, quel que soit le nombre de vérifications échouées. Si une vérification échoue puis est relancée, aucun autre message n’est envoyé. Les vérifications sur les pull requests ne sont pas prises en compte.
- Quand : elle vérifie toutes les 10 minutes et lit la fin du journal de la vérification échouée pour expliquer pourquoi elle a échoué. Mettez la routine en pause ou arrêtez-la pour qu’elle cesse de vérifier.

## Ce qu’elle peut faire

La lecture ne modifie rien sur GitHub. Lorsqu’une tâche se termine par une étape GitHub, comme la création d’une issue, la tâche vous l’indique et l’étape ne s’exécute qu’après que vous avez appuyé sur **Confirmer**, ou si vous l’avez explicitement demandé dans le chat correspondant. Les captures d’écran sont importées depuis le navigateur de votre Machine. Si GitHub n’est pas connecté, la tâche indique qu’elle utilisera le navigateur et affiche **Connecter GitHub**.

## Connecter GitHub

Sur une Machine hébergée :

1. Ouvrez **Connexions**, puis **Code**, et sélectionnez GitHub.
2. Sélectionnez **Travail** ou **Perso**, puis appuyez sur **Se connecter avec GitHub**.
3. Appuyez sur **Ouvrir GitHub ↗**, saisissez le code affiché et autorisez la connexion. Elle se connecte automatiquement.

La page de configuration sur app.themachine.computer/setup propose la même connexion sous **Plus de sources**.

Sur votre propre ordinateur :

1. Ouvrez **Connexions**, puis **Code**, et sélectionnez GitHub.
2. Sélectionnez **Travail** avec le nom de votre entreprise, ou **Perso**, puis appuyez sur **Connecter**.
3. Si vous y êtes invité, appuyez sur **Ouvrir GitHub ↗**, saisissez le code et autorisez la connexion. Elle se connecte automatiquement.

Vous pouvez aussi exécuter `assistant connect github` et confirmer votre connexion à GitHub.

## Supprimer la connexion

- Ouvrez **Connexions**, puis GitHub, **Détails** et **Déconnecter**. Elle cesse de lire vos notifications. Les informations déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de GitHub sur votre page de configuration.

## Désinstaller sur GitHub

Sur GitHub, ouvrez Paramètres, Applications, Applications OAuth autorisées, puis révoquez l’accès de GitHub CLI. Sur votre propre ordinateur, `gh auth logout` déconnecte également votre compte.
