---
title: Historique
area: connections
summary: Par défaut, un an d’anciens e-mails, réunions, chats et pages Notion, ou tout l’historique si vous le choisissez, pour rechercher, lire et mieux connaître vos contacts. Jamais une tâche.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: cfea7be482398132
---
## Ce qui est conservé

Votre Machine importe environ un an d’anciens e-mails, de réunions, de pages [Notion](notion.md) et de messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir Jusqu’où remonte l’historique, ci-dessous). La recherche les trouve, y compris par sens, les fils de discussion les affichent, et l’[Agenda](calendar.md) affiche les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où elle remonte, par exemple **Historique : jusqu’au** novembre 2025.

## Ce que cela ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : la proximité de vos relations, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation en tient compte aussi, pour que le dernier contact y figure toujours. Les réponses de votre Fleet à la question « qui connaît quelqu’un ? » en tiennent compte à partir des comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

L’historique couvre environ les 13 derniers mois. L’historique plus ancien reste disponible pour la recherche et la lecture.

## Ce que cela ne fait jamais

Il ne crée jamais de tâche ni de promesse, ne compte jamais comme une nouveauté, ne lance jamais de vérification et n’est jamais ajouté à un projet. L’historique personnel reste personnel, comme les e-mails personnels.

À part la recherche par sens, votre modèle d’IA ne le lit que dans quatre cas :

- les résultats d’une recherche, par exemple pour répondre à une question ou traiter une tâche
- les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- un [briefing de réunion](calendar.md#ready-for-your-meetings) : les notes des réunions précédentes et quelques anciens messages échangés avec les personnes que vous allez rencontrer
- les messages que vous avez écrits, par e-mail ou dans des chats, pour apprendre votre façon de travailler (voir Notes tirées de vos propres messages, ci-dessous)

## Quand cela s’exécute

Le traitement commence après la première analyse de vos messages. Pour chaque connexion, il ne commence qu’une fois sa première semaine terminée, y compris pour une connexion ajoutée plus tard. Il s’exécute lentement en arrière-plan et s’interrompt pendant une vérification ou une synchronisation, quand un service lui demande de ralentir ou quand votre Machine manque d’espace. Les nouveaux messages passent toujours en premier.

Une fois l’historique d’une boîte mail importé, votre Machine relit les e-mails qu’elle conserve pour repérer les détails de réservation et de billets. Les anciennes réservations apparaissent ainsi aussi dans les [voyages et événements](calendar.md#trips-and-events). Le traitement avance tout aussi lentement et s’interrompt pour les mêmes raisons.

Le traitement utilise les autorisations déjà accordées à chaque connexion. Rien de nouveau à approuver.

## Notes tirées de vos propres messages

Une fois l’historique et les nouveaux messages d’une boîte Gmail importés, votre Machine lit une fois les e-mails que vous avez écrits et retient votre façon de travailler : vos tarifs et conditions, vos préférences et les sujets dont vous vous occupez.

L’analyse des messages Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X et d’autres e-mails, ainsi que de vos nouveaux messages au fur et à mesure, environ une fois par jour, est en phase de test : `history_notes_channels` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

Ces informations apparaissent sous **Apprentissage**, dans **Ce que j’ai appris**, avec pour chacune le lieu et la date où vous l’avez écrite, ainsi que vos propres mots. Vous pouvez les **Modifier** ou les **Retirer**. Une information retirée ne réapparaît jamais, même si vous la mentionnez à nouveau.

- Seuls vos propres mots sont pris en compte. Ce qu’une autre personne vous a demandé ne décrit pas votre façon de travailler, pas plus qu’une réaction, une citation ou un transfert.
- Seules les informations durables sont conservées : « Je ne prends jamais d’appels avant 10 h » est conservé, mais pas « envoie-le demain ».
- Ce que vous avez dit à un client ne concerne que ce client. Seules les informations communiquées à vos propres collègues, et à personne d’autre, s’appliquent à tout le monde.
- L’analyse porte sur ce que votre Machine possède déjà. Rien n’est demandé à Slack, WhatsApp ou à un autre service.
- Ce que vous avez dit à un client reste associé à ce client, sur sa page Graph. Cela ne s’applique à tout le monde que si vous l’avez dit uniquement à vos propres collègues, par e-mail ou en message direct. Les chats de groupe et les canaux Slack ne définissent jamais une règle pour tout le monde. Plusieurs personnes chez un même client comptent toujours comme un seul client. Une affaire concernant un client reste associée à ce client, même si vous en avez parlé à un collègue. Dans les autres chats de groupe, seules les informations concernant une personne sont conservées, par exemple qui s’occupe d’une tâche.
- Si un message plus récent de votre part modifie une information, c’est le plus récent qui l’emporte. L’information remplacée est retirée de ce que j’ai appris, avec **Annuler** sous **Modifications**. Un ancien message reçu plus tard ne remplace jamais une information plus récente.
- Chaque connexion est analysée séparément, dans toutes les langues que vous utilisez.
- Une même règle, répétée deux fois avec d’autres mots ou présentée sous deux angles, ou répartie en plusieurs éléments (un objectif et sa cible, par exemple), n’est conservée qu’une fois.
- Si une note ne désigne qu’« il » ou « elle », la personne est identifiée à partir de votre message, ou la note est écartée.
- Le classement comme professionnel ou personnel dépend de la raison : une soirée réservée à votre chorale est personnelle, même si vous l’avez dit à un client. Une note personnelle n’apparaît pas dans le contexte professionnel.
- Jamais de tâche, de promesse ou de réponse. Ce qui est terminé le reste.

Le traitement s’exécute en arrière-plan après la première analyse, attend pendant une vérification ou la préparation d’une tâche, respecte les limites de votre forfait comme les autres tâches en arrière-plan et utilise au maximum 8 petites itérations par passage. `history_notes: false` dans le fichier de paramètres le désactive.

## Jusqu’où remonte l’historique

Environ un an. Pour modifier cette période pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Si vous choisissez une période plus longue, l’import reprend là où il s’était arrêté. Si vous choisissez une période plus courte, les données déjà importées sont conservées. Sur votre propre ordinateur, `history_days` dans le fichier de paramètres définit la période pour toutes les connexions (0 la désactive, ou `"all"`). Telegram et les autres sources n’importent pas l’historique ancien.

**Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années de chaque autre connexion. Une boîte mail contenant 100 000 e-mails prend environ un jour et demi à traiter et occupe de 0,3 à 1,5 Go sur le disque.

Les messages LinkedIn et X remontent à 90 jours et sont lus très lentement : quelques petites lectures par heure, uniquement en journée, et aucune pendant une journée si le site bloque les requêtes, afin de préserver la sécurité de votre compte (`social_history_days`, 0 le désactive).
