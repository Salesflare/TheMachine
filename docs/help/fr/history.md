---
title: Historique
area: connections
summary: Par défaut, environ un an d’anciens e-mails, réunions, chats et pages Notion, ou tout l’historique si vous le choisissez. Pour rechercher, lire et mieux connaître vos contacts. Jamais pour créer une tâche.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: feadb24218b6c38a
---
## Ce qu’elle conserve

Votre Machine importe environ un an d’anciens e-mails, de réunions, de pages [Notion](notion.md) et de messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir Jusqu’où remonter, ci-dessous). La recherche les trouve, y compris par sens, les fils de discussion les affichent et l’[Agenda](calendar.md) montre les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où elle remonte, par exemple **Historique : jusqu’à** novembre 2025.

## Ce qu’elle ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : votre proximité avec les personnes, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation en tient compte aussi, pour que le dernier contact y figure toujours. Les réponses « qui connaît qui » de votre Fleet s’appuient sur ces données issues des comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

Elle prend en compte environ les 13 derniers mois. L’historique plus ancien reste disponible pour la recherche et la lecture.

## Ce qu’elle ne fait jamais

Elle ne crée jamais de tâche ni de promesse, ne considère jamais ces données comme nouvelles, ne lance jamais de vérification et ne les ajoute jamais à un projet. L’historique personnel reste privé, comme les e-mails personnels.

À part la recherche par sens, votre modèle d’IA ne le lit qu’à quatre occasions :

- dans les résultats d’une recherche, par exemple pour répondre à une question ou effectuer une tâche
- dans les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- dans un [briefing de réunion](calendar.md#ready-for-your-meetings) : des notes de réunions précédentes et quelques anciens messages avec les personnes que vous rencontrez
- dans les e-mails que vous avez écrits vous-même, pour apprendre votre façon de travailler (voir Notes tirées de vos propres messages, ci-dessous)

## Quand elle s’exécute

Elle démarre après le premier examen de vos messages. Pour chaque connexion, elle attend que la première semaine soit importée, y compris pour une connexion ajoutée plus tard. Elle travaille lentement en arrière-plan et se met en pause pendant une vérification ou une synchronisation, si un service lui demande de ralentir ou si votre Machine manque d’espace. Les nouveaux messages passent toujours en premier.

Une fois l’historique d’une boîte mail importé, votre Machine relit une fois les e-mails qu’elle conserve pour y repérer les détails de réservation et de billets. Les anciennes réservations apparaissent ainsi aussi dans les [voyages et événements](calendar.md#trips-and-events). Elle avance tout aussi lentement et se met en pause pour les mêmes raisons.

Elle utilise les autorisations déjà accordées à chaque connexion. Aucune nouvelle autorisation n’est nécessaire.

## Notes tirées de vos propres messages

Une fois l’historique et les nouveaux messages d’une boîte Gmail importés, votre Machine lit une fois les e-mails que vous avez écrits vous-même et retient votre façon de travailler : vos tarifs et conditions, la manière dont vous aimez que les choses soient faites, ce dont vous vous occupez.

La lecture des messages Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X et d’autres e-mails, ainsi que de ce que vous écrivez au fur et à mesure, environ une fois par jour, est en cours d’expérimentation : `history_notes_channels` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) active cette fonction.

Ces notes apparaissent dans **Apprentissage**, sous **Ce que j’ai appris**. Chacune indique où et quand vous l’avez écrite et reprend vos propres mots. Vous pouvez **Modifier** ou **Retirer** n’importe quelle note. Une note retirée ne réapparaît jamais, même si vous répétez la même chose.

- Seuls vos propres mots sont pris en compte. Ce qu’une autre personne vous demande ne décrit pas votre façon de travailler, pas plus qu’une réaction, une citation ou un transfert.
- Seules les habitudes durables sont retenues : « Je ne prends jamais d’appels avant 10 h » est conservé, mais pas « envoie-le demain ».
- Ce que vous avez dit à un client ne concerne que ce client. Seules les informations communiquées à vos propres collègues, et à personne d’autre, s’appliquent à tout le monde.
- La lecture porte sur ce que votre Machine possède déjà. Rien n’est demandé à Slack, WhatsApp ou à un autre service.
- Une information communiquée à un client reste sur sa page Graph. Elle ne s’applique à tout le monde que si vous l’avez communiquée uniquement à vos propres collègues, par e-mail ou en message direct. Les discussions de groupe et les canaux Slack ne créent jamais de règle générale. Plusieurs personnes chez un même client comptent toujours comme un seul client. Une offre destinée à un client ne concerne que ce client, même si vous en avez parlé à un collègue. Dans les autres discussions de groupe, seules les informations concernant une personne sont conservées, par exemple qui effectue une tâche.
- Si un message plus récent de votre part modifie une information, le plus récent l’emporte. L’ancienne information est retirée de **Ce que j’ai appris**, et **Annuler** apparaît sous **Modifications**. Un ancien message reçu plus tard ne remplace jamais une information plus récente.
- Chaque connexion est traitée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une règle écrite deux fois, formulée autrement ou sous deux angles, ou répartie en plusieurs éléments (un objectif et sa cible, par exemple), n’est conservée qu’une fois.
- Si une note ne désigne qu’une personne par « lui » ou « elle », le contexte de votre message permet de savoir de qui il s’agit, sinon la note est écartée.
- La note est classée dans Travail ou Personnel selon sa raison d’être : une soirée réservée à votre chorale est personnelle, même si vous en avez parlé à un client. Une note personnelle n’est pas utilisée dans le cadre professionnel.
- Elle ne crée jamais de tâche, de promesse ni de réponse. Ce qui est terminé le reste.

Elle s’exécute en arrière-plan après le premier examen, attend pendant une vérification ou la préparation d’une tâche, respecte les limites de votre forfait comme les autres tâches d’arrière-plan et utilise au maximum 8 tours courts par passe. `history_notes: false` dans le fichier de paramètres la désactive.

## Jusqu’où remonter

Environ un an. Pour modifier ce réglage pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Pour remonter plus loin, l’import reprend là où il s’était arrêté. Pour remonter moins loin, les données déjà importées sont conservées. Sur votre ordinateur, `history_days` dans le fichier de paramètres définit la durée pour toutes les connexions (0 désactive cette fonction, ou `"all"`). Telegram et les autres sources n’importent pas d’historique plus ancien.

**Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années de chaque autre connexion. Une boîte mail contenant 100 000 e-mails prend environ un jour et demi et occupe entre 0,3 et 1,5 Go sur le disque.

Les messages LinkedIn et X remontent à 90 jours. Leur lecture est très lente : quelques petites lectures par heure, uniquement en journée, et une journée entière de pause si le site s’y oppose, pour protéger votre compte (`social_history_days`, 0 désactive cette fonction).
