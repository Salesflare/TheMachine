---
title: Salesforce
area: connections
summary: Les opportunités, les tâches et l’activité Salesforce sur vos personnes et vos projets. Si vous l’activez, The Machine peut aussi y tenir à jour les coordonnées.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 9d1d70dab167ed04
---
## Ce que The Machine lit

Les nouvelles opportunités, ainsi que celles qui changent d’étape ou de montant. Vos tâches en cours, vos appels et les autres tâches marquées comme faites avec leurs notes, ainsi que les réunions avec une description. Les 7 derniers jours au moment de la connexion, puis les nouvelles données toutes les 15 minutes.

Chaque opportunité devient un projet dans votre Graph, et les contacts associés apparaissent sur les fiches des personnes correspondantes, comme contacts Salesforce dans leur compte.

## Ce que The Machine peut modifier

Rien, tant que vous n’activez pas **Mettre à jour les coordonnées**. Votre connexion à Salesforce reste sur votre Machine.

## Connecter Salesforce

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup, puis allez dans **Plus de sources**.
2. Ouvrez Salesforce et appuyez sur **Connecter Salesforce**.
3. Connectez-vous à Salesforce et autorisez The Machine (créée par Salesflare).

Ou, dans le tableau de bord : **Connexions**, **Clients**, sélectionnez Salesforce et appuyez sur **Se connecter avec Salesforce**. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.

Votre utilisateur Salesforce doit avoir accès à l’API, inclus dans la plupart des éditions.

## Mettre à jour les coordonnées

Lorsque votre Machine dispose d’informations plus récentes sur l’un de vos contacts Salesforce, elle peut mettre à jour sa fiche : fonction, téléphone et lien LinkedIn, si votre organisation a un champ LinkedIn pour les contacts.

1. Dans **Connexions**, ouvrez Salesforce, puis **Mettre à jour les coordonnées** sur sa carte, et appuyez sur **Voir ce qui changerait**.
2. Vérifiez la liste, puis appuyez sur **Activer** ou **Pas maintenant**.

Voici les règles suivies :

- Uniquement les informations données par la personne elle-même, comme celles de son profil LinkedIn ou Slack, ou celles que vous avez ajoutées à sa fiche. Jamais une supposition.
- Uniquement si l’information est plus récente que la dernière modification du contact dans Salesforce. Toute modification faite dans Salesforce est prioritaire.
- Uniquement les champs différents, et jamais une valeur vide. L’adresse e-mail et le compte ne sont jamais modifiés.
- Chaque modification apparaît sous forme d’une ligne datée sur la fiche de la personne.

Appuyez sur **Désactiver** pour arrêter. Une connexion partagée par votre Fleet est en lecture seule.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Salesforce, puis **Détails** et **Déconnecter**. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Salesforce sur votre page de configuration.

## Révoquer l’accès dans Salesforce

Dans Salesforce, ouvrez vos paramètres personnels, puis « Utilisation OAuth des applications connectées », ou demandez à votre administrateur de révoquer l’accès de The Machine. Elle ne pourra alors plus rien lire ni modifier.
