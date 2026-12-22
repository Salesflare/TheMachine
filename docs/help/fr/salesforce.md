---
title: Salesforce
area: connections
summary: Opportunités, tâches et activité Salesforce sur vos personnes et projets. Votre Machine peut aussi y mettre à jour les coordonnées, si vous activez cette option.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 1df4c098db540112
---
## Ce que lit la connexion

Les nouvelles opportunités, ainsi que celles qui passent à une autre étape ou dont le montant change. Vos tâches en cours, vos appels et les autres tâches marquées comme faites avec des notes, ainsi que les réunions avec une description. Les 7 derniers jours au moment de la connexion, puis les nouvelles données toutes les 15 minutes.

Chaque opportunité devient un projet dans votre Graph, et les contacts associés apparaissent sur leur fiche, comme contacts Salesforce rattachés à leur compte.

## Ce qu’elle peut modifier

Rien tant que vous n’activez pas **Mettre à jour les coordonnées**. Vos identifiants Salesforce restent sur votre Machine.

## Connecter la connexion

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup, puis accédez à **Autres sources**.
2. Ouvrez Salesforce et cliquez sur **Connecter Salesforce**.
3. Connectez-vous à Salesforce et autorisez The Machine (créée par Salesflare).

Ou, dans le tableau de bord : **Connexions**, **Clients**, sélectionnez Salesforce et cliquez sur **Se connecter avec Salesforce**. Sur votre propre ordinateur, associez d’abord votre compte à la Machine.

Votre utilisateur Salesforce doit avoir accès à l’API, ce qui est inclus dans la plupart des éditions.

## Mettre à jour les coordonnées

Lorsque votre Machine trouve des informations plus récentes sur l’un de vos contacts Salesforce, elle peut mettre à jour sa fiche : fonction, téléphone et lien LinkedIn, si votre organisation a un champ LinkedIn sur les contacts.

1. Dans **Connexions**, ouvrez Salesforce, puis **Mettre à jour les coordonnées** sur sa carte, et cliquez sur **Voir ce qui changerait**.
2. Vérifiez la liste, puis cliquez sur **Activer** ou **Pas maintenant**.

Voici ce qui est pris en compte :

- Uniquement les informations formulées par la personne elle-même, comme celles de son profil LinkedIn ou Slack, ou celles que vous avez ajoutées à sa fiche. Aucune supposition.
- Uniquement si l’information est plus récente que la dernière modification du contact dans Salesforce. Toute modification faite dans Salesforce est prioritaire.
- Uniquement les champs qui diffèrent, jamais les champs vides. L’adresse e-mail et le compte ne sont jamais modifiés.
- Chaque modification apparaît sous forme de ligne datée sur la fiche de la personne.

Cliquez sur **Désactiver** pour arrêter. Une connexion partagée par votre Fleet est en lecture seule.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Salesforce, puis **Détails** et **Déconnecter**. Les données déjà importées restent.
- Sur une Machine hébergée, cliquez sur **Déconnecter ↗** pour ouvrir votre page de configuration, puis cliquez sur **Retirer** à côté de Salesforce.

## Révoquer l’accès dans Salesforce

Dans Salesforce, ouvrez vos paramètres personnels, puis Connected Apps OAuth Usage, ou demandez à votre administrateur de révoquer l’accès de The Machine. Elle ne pourra alors plus rien lire ni modifier.
