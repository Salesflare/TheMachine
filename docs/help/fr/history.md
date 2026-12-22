---
title: Historique
area: connections
summary: Un an d’anciens e-mails, réunions, chats et pages Notion par défaut, ou tout l’historique si vous le choisissez, pour rechercher, lire et mieux connaître vos contacts. Jamais de tâche.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 0c5e663896b16554
---
## Ce que l’historique contient

Votre Machine importe environ un an d’anciens e-mails, de réunions, de pages [Notion](notion.md) et de messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir Jusqu’où remonte l’historique, ci-dessous). La recherche les trouve, y compris par sens, les fils de discussion les affichent et l’[Agenda](calendar.md) montre les réunions passées.

Pour chaque connexion, **Connexions** indique jusqu’où remonte l’historique, par exemple **Historique : jusqu’en** novembre 2025.

## Ce que l’historique ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : votre proximité avec les personnes, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation en tient également compte, pour que le dernier contact y figure toujours. Les réponses « qui connaît qui » de votre Fleet utilisent ces données issues des comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

L’historique pris en compte couvre environ les 13 derniers mois. Les données plus anciennes restent disponibles pour la recherche et la lecture.

## Ce que l’historique ne fait jamais

À lui seul, l’historique ne crée jamais de tâche ni de promesse, ne compte jamais comme nouveau, ne lance jamais de vérification et ne s’ajoute jamais à un projet. L’historique personnel reste personnel, comme les e-mails personnels.

Un message de plus d’un mois qui n’apparaît que maintenant compte aussi comme de l’historique, par exemple un ancien e-mail que vous archivez ou déplacez dans un autre dossier. Les tâches créées auparavant à partir de tels e-mails et auxquelles vous n’avez pas touché sont clôturées une seule fois avec le statut Pas nécessaire. Vous pouvez les annuler pendant une journée.

En dehors de la recherche par sens, votre modèle d’IA lit ces données dans les cas suivants :

- dans les résultats d’une recherche, par exemple pour répondre à une question ou traiter une tâche
- dans les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- dans la [préparation d’une réunion](calendar.md#ready-for-your-meetings) : les notes des réunions précédentes et quelques anciens messages avec les personnes que vous allez rencontrer
- dans les messages que vous avez écrits vous-même, pour apprendre votre façon de travailler, notamment les décisions durables, leurs raisons, les autres possibilités et les hypothèses que vous avez formulées
- si vous ajoutez **Qu’est-ce qui a changé ?** dans les [Routines](routines.md), dans les anciens e-mails et chats qui correspondent aux nouveaux messages du même côté, Travail ou Personnel

## Quand l’historique est traité

Le traitement commence après la première analyse de vos messages. Pour chaque connexion, il ne commence qu’après l’importation de sa première semaine, y compris si vous l’ajoutez plus tard. Il se fait lentement en arrière-plan et s’interrompt pendant une vérification ou une synchronisation, lorsqu’un service demande à ralentir ou quand votre Machine manque d’espace. Les nouveaux messages passent toujours en premier.

Une fois l’historique d’une boîte mail importé, votre Machine relit une fois les e-mails conservés pour repérer les détails de réservation et de billets. Les anciennes réservations apparaissent ainsi aussi dans les [voyages et événements](calendar.md#trips-and-events). Cette lecture se fait tout aussi lentement et s’interrompt pour les mêmes raisons.

Le traitement utilise les autorisations déjà accordées à chaque connexion. Aucune nouvelle autorisation à accorder.

## Après une interruption

Lorsqu’une connexion n’a pas pu être lue pendant plus d’une semaine, par exemple si un ordinateur est resté éteint pendant les vacances, la dernière semaine est importée en premier. Votre Machine reprend ensuite là où elle s’était arrêtée et remonte jusqu’à 90 jours, petit à petit. Les messages de moins d’un mois peuvent encore devenir des tâches ; les messages plus anciens sont conservés comme historique.

## Notes tirées de vos propres messages

Une fois l’historique et les nouveaux messages d’une boîte Gmail importés, votre Machine lit une fois les e-mails que vous avez écrits et retient votre façon de travailler : vos tarifs et conditions, vos préférences et les sujets dont vous vous occupez.

La lecture des messages Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X et d’autres e-mails, ainsi que de vos nouveaux messages au fil de leur arrivée, environ une fois par jour, est en cours d’expérimentation : `history_notes_channels` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) active cette fonction.

Ces notes s’affichent dans **Apprentissage**, sous **Ce que j’ai appris**. Chacune indique où et quand vous l’avez écrite, avec vos propres mots. Vous pouvez **Modifier** ou **Retirer** n’importe quelle note. Une note retirée ne revient jamais, même si vous répétez la même chose.

- Seuls vos propres mots sont pris en compte. Une demande de quelqu’un d’autre ne décrit pas votre façon de travailler, pas plus qu’une réaction, une citation ou un message transféré.
- Seules les informations durables sont conservées : « Je ne prends jamais d’appels avant 10 h » est conservé, mais « envoyez-le demain » ne l’est pas.
- Ce que vous dites à un client reste associé à ce client. Seules les informations que vous avez communiquées à vos collègues, et à personne d’autre, s’appliquent à tout le monde.
- Ce que vous dites de vous-même, de votre produit ou de votre maison est conservé comme une information vous concernant, dans Ce que j’ai appris, jamais sous le nom de la personne à qui vous l’avez dit. La page de cette personne ne contient que les informations qui la concernent, comme son prix ou sa commande, que vous lui avez attribués par son nom.
- La lecture porte sur ce que votre Machine possède déjà. Aucune donnée n’est demandée à Slack, WhatsApp ou à un autre service.
- Ce que vous dites à un client reste associé à ce client, sur sa page Graph. Une information ne s’applique à tout le monde que si vous l’avez communiquée uniquement à vos collègues, par e-mail ou dans un message direct. Les chats de groupe et les canaux Slack ne créent jamais de règle générale. Plusieurs personnes chez un même client comptent toujours comme un seul client. Une offre faite à un client reste associée à celui-ci, même si vous en avez parlé à un collègue. Dans les autres chats de groupe, seules les informations concernant une personne sont conservées, par exemple qui s’occupe d’une tâche.
- Lorsqu’un message plus récent de votre part modifie une information, c’est la nouvelle version qui l’emporte. L’ancienne est retirée de Ce que j’ai appris, et vous pouvez l’annuler avec **Annuler** dans **Modifications**. Un ancien message importé plus tard ne remplace jamais une information plus récente.
- Chaque connexion est traitée séparément, dans toutes les langues que vous utilisez.
- Une règle écrite deux fois, avec d’autres mots ou sous deux angles, ou en plusieurs parties (un objectif et sa cible, par exemple), n’est conservée qu’une fois.
- Si une note ne mentionne que « lui » ou « elle », le nom de la personne est déduit de votre message ou la note est ignorée.
- La catégorie Travail ou Personnel dépend de la raison : une soirée réservée à votre chorale est une information personnelle, même si vous en avez parlé à un client. Une note personnelle n’est pas utilisée dans le contexte professionnel.
- Cela ne crée jamais de tâche, de promesse ou de réponse. Ce qui est terminé le reste.

Le traitement se fait en arrière-plan après la première analyse. Il attend qu’une vérification soit terminée ou qu’une tâche soit en cours de préparation, respecte les limites de votre forfait comme les autres tâches d’arrière-plan et utilise au maximum 8 petits cycles par traitement. `history_notes: false` dans le fichier de paramètres le désactive.

## Jusqu’où remonte l’historique

Environ un an. Pour modifier cette durée pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Si vous choisissez une durée plus longue, l’importation reprend là où elle s’était arrêtée. Si vous choisissez une durée plus courte, les données déjà importées sont conservées. Sur votre ordinateur, `history_days` dans le fichier de paramètres définit cette durée pour toutes les connexions (0 désactive l’historique, ou `"all"`). Telegram et les autres sources n’importent pas les anciens messages.

L’option **Tout** remonte aussi loin que le permet la source, au même rythme lent, après l’importation des nouveaux messages et après la première année ou les deux premières années de chaque autre connexion. Une boîte mail contenant 100 000 e-mails prend environ un jour et demi à traiter et occupe entre 0,3 et 1,5 Go sur le disque.

Les messages LinkedIn et X remontent à 90 jours et sont lus très lentement : quelques petites lectures par heure, uniquement en journée, et aucune pendant une journée si le site bloque les requêtes, afin de protéger votre compte (`social_history_days`, 0 désactive cette fonction).
