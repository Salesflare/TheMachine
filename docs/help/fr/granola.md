---
title: Granola
area: connections
summary: Notes et transcriptions de vos réunions dans Granola. L’intégration est en lecture seule.
covers: connector:granola
code: connectors/granola.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 418adf8d0c15c712
---
## Ce qu’elle lit

Les notes et les transcriptions des réunions auxquelles vous avez participé dans Granola : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Les notes encore en cours de rédaction sont importées une fois que Granola les a terminées.

Chaque note est associée à la réunion correspondante dans votre Agenda, à celle que Granola indique, ou à défaut à la réunion qui a eu lieu au même moment. Les notes de Granola apparaissent sous Notes, et la transcription sous Transcription, avec la mention **Depuis Granola**. Ce que vous avez ajouté vous-même reste inchangé.

Après la réunion, The Machine les lit pour repérer les promesses, les décisions et les éléments encore à faire, comme « Je vous enverrai la présentation », et crée des tâches uniquement pour les prochaines étapes clairement définies. Les personnes présentes à la réunion sont associées à votre [Graph](graph.md) à partir de leur adresse e-mail.

## Ce qu’elle peut faire

Aucune action dans Granola. L’intégration se contente de lire les notes et ne les modifie, ne les partage ni ne les supprime jamais.

## Ce qu’elle demande

Une clé API personnelle de Granola. Les clés API sont disponibles avec les offres Business et Enterprise de Granola. La clé permet de lire vos notes et celles qui sont partagées avec vous, telles qu’elles apparaissent dans Granola.

## Connecter l’intégration

1. Dans l’application de bureau Granola : **Paramètres**, **Connecteurs**, **Clés API**. Créez une clé avec l’accès aux notes personnelles, puis copiez-la.
2. Dans le tableau de bord : **Connexions**, **Réunions**, Granola. Ou, sur la page de configuration d’une Machine hébergée à l’adresse app.themachine.computer/setup : **Autres sources**, Granola. Sur votre propre ordinateur, `assistant connect granola` vous la demande aussi.
3. Collez la clé, choisissez **Travail** ou **Perso**, puis appuyez sur **Connecter**.

La clé est vérifiée immédiatement. Si Granola la refuse par la suite, Granola vous demandera une nouvelle clé dans **Connexions**.

## Supprimer l’intégration

- Dans le tableau de bord : **Connexions**, ouvrez Granola, puis **Détails** et **Déconnecter**. Les données déjà importées restent en place.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de l’intégration sur la page de configuration.

## Révoquer la clé dans Granola

Dans l’application de bureau Granola : **Paramètres**, **Connecteurs**, **Clés API**, puis supprimez la clé.
