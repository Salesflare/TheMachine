---
title: Salesflare CRM
area: connections
summary: Comptes, contacts et opportunités, pour savoir qui compte. The Machine lit ces données avec votre clé API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 364dc0cd354a00f2
---
## Ce qu’elle lit

Vos comptes, contacts et opportunités dans Salesflare, ainsi que le fil d’activité de chaque compte : les e-mails de vos collègues dont vous n’étiez pas destinataire et les réunions avec leurs notes.

Dans la [Boîte de réception](inbox.md), une conversation par e-mail de Salesflare apparaît sous le nom du client et affiche son objet, comme dans Gmail. Ouvrez la conversation pour lire les messages envoyés. Si le dernier e-mail a créé une tâche marquée comme faite ou comme pas nécessaire, le lien reste dans sa ligne. Les tâches fermées avec **Semble fait** n’apparaissent pas dans la ligne de la boîte de réception.

Les e-mails conservent l’espacement entre les paragraphes et les simples sauts de ligne, avec une ligne vide entre la signature et le message cité qui suit. Les anciens e-mails retrouvent leur espacement lors d’une synchronisation régulière.

## Ce qu’elle peut modifier

Rien. (Sur votre propre ordinateur, le paramètre `join_pipelines` peut lui permettre de vous ajouter aux comptes des pipelines sélectionnés. Cette option est désactivée par défaut.)

## Connecter le service

1. Dans Salesflare, ouvrez [Paramètres, clés API](https://app.salesflare.com/#/settings/apikeys) et créez une clé.
2. Sur une Machine hébergée : ouvrez votre page de configuration à app.themachine.computer/setup, accédez à **Plus de sources**, ouvrez Salesflare CRM, collez la clé et appuyez sur **Connecter**.
3. Dans le tableau de bord : **Connexions**, **Clients**, Salesflare CRM, collez la clé et appuyez sur **Connecter**. La carte indique alors où en est la synchronisation.

## Détails de la synchronisation

Dans **Connexions**, **Clients**, Salesflare indique où en est la synchronisation : les comptes vérifiés pendant cette opération, ceux qui ont été ignorés parce que Salesflare était trop lent et ceux auxquels votre clé API ne donne pas accès (**sans accès**). Si une opération dure des heures, un message indique qu’elle est peut-être bloquée.

Les tuiles indiquent le nombre de comptes lus cette semaine, ainsi que les e-mails et les réunions importés.

Quelques comptes sans accès ne nécessitent aucune intervention : le reste est importé normalement. Si votre clé API ne donne accès à aucun compte, la carte affiche **Attend votre aide** : utilisez la clé d’un utilisateur qui peut les consulter. Une nouvelle clé repart de zéro et relit la semaine écoulée. Si Salesflare met régulièrement trop de temps à répondre, mais que chaque nouvelle tentative aboutit, un message indique que Salesflare est **parfois lent**.

Si Salesflare n’a pas activé l’accès au fil d’activité par clé API pour votre équipe, la carte l’indique : aucun e-mail ni aucune réunion n’est importé tant que le support Salesflare n’a pas activé cette option. The Machine vérifie de nouveau toutes les 10 minutes le premier jour, puis environ toutes les heures. La synchronisation reprend automatiquement dès que l’accès est activé.

- **Arrêter** : aucun nouvel élément n’est importé tant que vous n’appuyez pas sur **Démarrer**. La synchronisation reprend là où elle en était.
- **Relancer la synchro** : recommence la synchronisation depuis le début et relit la semaine écoulée. Les éléments déjà importés ne sont pas perdus.
- **Clés API** : ouvre la page des clés API de Salesflare pour en créer une nouvelle.

## Supprimer le service

- Dans le tableau de bord : **Connexions**, ouvrez Salesflare, puis **Détails** et **Déconnecter**. Les éléments déjà importés sont conservés.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du service sur votre page de configuration.

## Révoquer l’accès dans Salesflare

Supprimez la clé API dans Salesflare, sous Paramètres, clés API.
