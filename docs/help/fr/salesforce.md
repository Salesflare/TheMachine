---
title: Salesforce
area: connections
summary: Les affaires, tâches et activités Salesforce dans vos fiches de personnes et vos projets. Votre Machine peut aussi tenir les coordonnées à jour dans Salesforce, si vous activez cette option.
covers: connector:salesforce
code: connectors/salesforce.py, crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: c278286d0e0e73a5
---
## Ce qu’elle lit

Les nouvelles affaires, ainsi que celles qui passent à une autre étape ou dont le montant change. Vos tâches ouvertes, vos appels et les autres tâches marquées comme faites avec des notes, ainsi que les réunions avec une description. Les données des 7 derniers jours à la connexion, puis les nouveautés toutes les 15 minutes.

Chaque affaire devient un projet dans votre Graph. Les contacts associés apparaissent sur les fiches des personnes correspondantes, en tant que contacts Salesforce dans leur compte.

## Ce qu’elle peut modifier

Rien, tant que vous n’activez pas **Mettre à jour les coordonnées**. Vos identifiants Salesforce restent sur votre Machine.

## Connecter Salesforce

Sur votre Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup, puis accédez à **Autres sources**.
2. Ouvrez Salesforce et appuyez sur **Connecter Salesforce**.
3. Connectez-vous à Salesforce et autorisez The Machine (créée par Salesflare).

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **Clients**, sélectionnez Salesforce, puis appuyez sur **Se connecter avec Salesforce**. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.

Votre compte utilisateur Salesforce doit avoir accès à l’API, ce qui est le cas de la plupart des éditions.

## Mettre à jour les coordonnées

Lorsque votre Machine connaît des informations plus récentes sur l’un de vos contacts Salesforce, elle peut mettre à jour sa fiche : son poste, son numéro de téléphone et le lien LinkedIn, si votre organisation dispose d’un champ LinkedIn pour les contacts.

1. Dans **Connexions**, ouvrez Salesforce, puis **Mettre à jour les coordonnées** sur sa carte et appuyez sur **Voir ce qui changerait**.
2. Vérifiez la liste, puis appuyez sur **Activer** ou sur **Pas maintenant**.

Voici les règles appliquées :

- Seules les informations formulées par la personne elle-même, par exemple sur son profil LinkedIn ou Slack, ou celles que vous avez ajoutées à sa fiche. Aucune supposition.
- Une information est mise à jour uniquement si elle est plus récente que la dernière modification du contact dans Salesforce. Une modification effectuée dans Salesforce est prioritaire.
- Seuls les champs différents sont modifiés, jamais les champs vides. L’adresse e-mail et le compte ne sont jamais modifiés.
- Chaque modification apparaît sous forme de ligne datée sur la fiche de la personne.

Appuyez sur **Désactiver** pour arrêter. Une connexion partagée par votre Fleet permet uniquement la lecture.

## Supprimer Salesforce

- Dans le tableau de bord : **Connexions**, ouvrez Salesforce, puis **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration : appuyez sur **Retirer** à côté de Salesforce.

## Révoquer l’accès dans Salesforce

Dans Salesforce, ouvrez vos paramètres personnels, puis Utilisation OAuth des applications connectées, ou demandez à votre administrateur de révoquer l’accès de The Machine. Elle ne pourra alors plus rien lire ni modifier.
