---
title: Salesflare CRM
area: connections
summary: Comptes, contacts et opportunités pour savoir qui compte. The Machine les lit avec votre clé API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 901dec186142b216
---
## Ce qu’elle lit

Vos comptes, contacts et opportunités dans Salesflare, ainsi que le fil d’activité de chaque compte : les e-mails de vos collègues auxquels vous n’étiez pas destinataire et les réunions avec leurs notes.

Dans la [Boîte de réception](inbox.md), une conversation par e-mail de Salesflare apparaît sous le nom du client et affiche son objet, comme dans Gmail. Ouvrez la conversation pour lire les messages envoyés. Si le dernier e-mail a entraîné la création d’une tâche marquée comme faite ou pas nécessaire, la ligne de la tâche conserve le lien vers la conversation. Les tâches qui se terminent par **Semble fait** n’apparaissent pas dans la ligne de la Boîte de réception.

## Ce qu’elle peut modifier

Rien. (Sur votre propre ordinateur, le paramètre `join_pipelines` peut lui permettre de vous ajouter à des comptes dans les pipelines choisis. Cette option est désactivée par défaut.)

## Connecter le service

1. Dans Salesflare, ouvrez [Paramètres, clés API](https://app.salesflare.com/#/settings/apikeys) et créez une clé.
2. Sur une Machine hébergée : ouvrez votre page de configuration sur app.themachine.computer/setup, allez dans **Plus de sources**, ouvrez Salesflare CRM, collez la clé et appuyez sur **Connecter**.
3. Dans le tableau de bord : ouvrez **Connexions**, puis **Clients**, sélectionnez Salesflare CRM, collez la clé et appuyez sur **Connecter**. Sa fiche indique ensuite où en est la synchronisation.

## Détails de la synchronisation

Dans **Connexions**, puis **Clients**, Salesflare indique où en est la synchronisation : les comptes vérifiés pendant ce cycle, ceux qui ont été ignorés parce que Salesflare était trop lent et ceux auxquels votre clé API ne donne pas accès (**sans accès**). Si un cycle dure plusieurs heures, un message indique qu’il est peut-être bloqué.

Ses tuiles indiquent le nombre de comptes lus cette semaine, ainsi que les e-mails et les réunions importés.

Quelques comptes sans accès, ce n’est pas un problème : le reste est importé normalement. Si votre clé API ne donne accès à aucun compte, la fiche affiche **Attend votre aide** : utilisez la clé d’un utilisateur qui peut les consulter. Une nouvelle clé repart de zéro et lit à nouveau les données de la dernière semaine. Si Salesflare dépasse régulièrement le délai d’attente, mais que chaque nouvelle tentative aboutit, le message indique que Salesflare est **parfois lent**.

Si Salesflare n’a pas activé l’accès aux fils d’activité pour les clés API de votre équipe, la fiche l’indique : aucun e-mail ni aucune réunion ne sera importé tant que le support de Salesflare n’aura pas activé cette option. The Machine vérifie à nouveau toutes les 10 minutes le premier jour, puis environ une fois par heure. La synchronisation reprend automatiquement dès que l’accès est activé.

- **Arrêter** : aucune nouvelle donnée n’est importée tant que vous n’appuyez pas sur **Démarrer**. La synchronisation reprend là où elle en était.
- **Relancer la synchro** : repart de zéro et lit à nouveau les données de la dernière semaine. Les données déjà importées ne sont pas perdues.
- **Clés API** : ouvre la page des clés API de Salesflare pour en créer une nouvelle.

## Supprimer le service

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez Salesflare, puis **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté du service sur votre page de configuration.

## Révoquer l’accès dans Salesflare

Supprimez la clé API dans Salesflare, sous Paramètres, clés API.
