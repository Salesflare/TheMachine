---
title: Salesflare CRM
area: connections
summary: Comptes, contacts et opportunités pour savoir qui compte. La connexion lit vos données à l’aide de votre clé API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: ebad7aa388906369
---
## Données consultées

Vos comptes, contacts et opportunités dans Salesflare, ainsi que le fil d’activité de chaque compte : les e-mails de vos collègues auxquels vous n’avez pas participé et les réunions avec leurs notes.

Dans la [Boîte de réception](inbox.md), une conversation par e-mail de Salesflare apparaît sous le nom du client et indique son objet, comme dans Gmail. Ouvrez la conversation pour lire les messages envoyés.

## Modifications possibles

Aucune. (Sur votre propre ordinateur, le paramètre `join_pipelines` peut vous ajouter aux comptes des pipelines sélectionnés. Cette option est désactivée par défaut.)

## Connecter Salesflare

1. Dans Salesflare, ouvrez [Paramètres, clés API](https://app.salesflare.com/#/settings/apikeys) et créez une clé.
2. Sur une Machine hébergée : ouvrez votre page de configuration sur app.themachine.computer/setup, allez dans **Autres sources**, ouvrez Salesflare CRM, collez la clé et appuyez sur **Connecter**.
3. Dans le tableau de bord : **Connexions**, **Clients**, Salesflare CRM, collez la clé et appuyez sur **Connecter**. La carte indique ensuite où en est la synchronisation.

## Détails de la synchronisation

Dans **Connexions**, **Clients**, Salesflare indique où en est la synchronisation : les comptes vérifiés pendant cette session, ceux qui ont été ignorés parce que Salesflare était trop lent et ceux auxquels votre clé API ne donne pas accès (**sans accès**). Si une session dure plusieurs heures, un message indique qu’elle est peut-être bloquée.

Les tuiles affichent le nombre de comptes consultés cette semaine, ainsi que les e-mails et les réunions importés.

Il n’y a rien à faire si quelques comptes sont sans accès : le reste des données est importé normalement. Si votre clé API ne donne accès à aucun compte, la carte affiche **Attend votre aide** : utilisez la clé d’un utilisateur qui peut les consulter. Une nouvelle clé repart de zéro et lit à nouveau les données de la semaine passée. Si Salesflare expire souvent, mais que chaque nouvelle tentative aboutit, un message indique que Salesflare est **parfois lent**.

Si Salesflare n’a pas activé l’accès au fil d’activité pour les clés API de votre équipe, la carte vous le signale : aucun e-mail ni aucune réunion ne sera importé avant que l’assistance Salesflare active cette option. La vérification a lieu toutes les 10 minutes le premier jour, puis environ toutes les heures. La synchronisation reprend automatiquement dès que l’accès est activé.

- **Arrêter** : aucune nouvelle donnée n’est importée jusqu’à ce que vous appuyiez sur **Démarrer**. La synchronisation reprend là où elle s’était arrêtée.
- **Relancer la synchro** : recommence la synchronisation et lit à nouveau les données de la semaine passée. Les données déjà importées sont conservées.
- **Clés API** : ouvre la page des clés API de Salesflare pour en créer une nouvelle.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Salesflare, puis **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Salesflare sur votre page de configuration.

## Révoquer l’accès dans Salesflare

Supprimez la clé API dans Salesflare, sous Paramètres, Clés API.
