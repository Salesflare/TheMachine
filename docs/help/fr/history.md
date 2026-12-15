---
title: Historique
area: connections
summary: Par défaut, un an d’anciens e-mails, réunions, chats et pages Notion, ou tout l’historique si vous le choisissez, pour rechercher, lire et mieux connaître vos contacts. Jamais une tâche.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 84c4557052fc89d5
---
## Ce qu’elle conserve

Votre Machine importe environ un an d’anciens e-mails, de réunions, de pages [Notion](notion.md) et de messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir Jusqu’où remonter, ci-dessous). La recherche les trouve, y compris par sens, les fils de discussion les affichent et l’[Agenda](calendar.md) montre les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où elle remonte, par exemple **Historique : jusqu’à** novembre 2025.

## Ce qu’elle ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : votre proximité avec les autres, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation en tient compte aussi, pour que le dernier contact y figure toujours. Les réponses de votre Fleet à la question « qui connaît quelqu’un » s’appuient sur l’historique des comptes professionnels, avec les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

Elle prend en compte environ les 13 derniers mois. L’historique plus ancien reste accessible pour la recherche et la lecture.

## Ce qu’elle ne fait jamais

Elle ne crée jamais de tâche ni de promesse, ne considère jamais l’historique comme une nouveauté, ne lance jamais de vérification et ne l’ajoute jamais à un projet. L’historique personnel reste personnel, comme les e-mails personnels.

En dehors de la recherche par sens, votre modèle d’IA ne le lit qu’à quatre occasions :

- quand une recherche le trouve, par exemple pour répondre à une question ou traiter une tâche
- les e-mails avec des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- un [briefing de réunion](calendar.md#ready-for-your-meetings) : les notes de réunions précédentes et quelques anciens messages échangés avec les personnes que vous rencontrez
- les e-mails que vous avez écrits vous-même, pour comprendre votre façon de travailler (voir Notes tirées de vos propres messages, ci-dessous)

## Quand elle s’exécute

Elle démarre après la première analyse de vos messages. Pour chaque connexion, elle attend que sa première semaine soit écoulée. C’est aussi le cas des connexions que vous ajoutez plus tard. Elle s’exécute lentement en arrière-plan et s’interrompt pendant une vérification ou une synchronisation, quand un service lui demande de ralentir ou quand votre Machine manque d’espace. Les nouveaux messages passent toujours en premier.

Une fois l’historique d’une boîte aux lettres importé, votre Machine relit les e-mails qu’elle conserve pour trouver les détails de réservation et de billets. Les réservations plus anciennes apparaissent ainsi aussi dans les [voyages et événements](calendar.md#trips-and-events). La lecture est tout aussi lente et s’interrompt pour les mêmes raisons.

Elle utilise les accès déjà accordés à chaque connexion. Rien de nouveau à approuver.

## Notes tirées de vos propres messages

Une fois l’historique et les nouveaux messages d’une boîte Gmail importés, votre Machine lit une fois les e-mails que vous avez écrits vous-même et retient votre façon de travailler : vos tarifs et conditions, vos préférences et les sujets dont vous vous occupez.

La lecture de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X et d’autres e-mails, ainsi que de vos nouveaux messages au fur et à mesure, environ une fois par jour, est en phase de test : `history_notes_channels` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

Ces notes apparaissent sous **Apprentissage**, dans **Ce que j’ai appris**. Chacune indique où et quand vous l’avez écrite et reprend vos propres mots. Vous pouvez en **Modifier** ou **Retirer** une à tout moment. Une note retirée ne revient jamais, même si vous répétez la même chose.

- Seuls vos propres mots comptent. Ce que quelqu’un d’autre a demandé ne décrit pas votre façon de travailler, pas plus qu’une réaction, une citation ou un message transféré.
- Seules les informations durables sont conservées : « Je ne prends jamais d’appels avant 10 h » est conservé, mais pas « envoie-le demain ».
- Ce que vous avez dit à un client reste associé à ce client. Seul ce que vous avez dit à vos propres collègues, et à personne d’autre, s’applique à tout le monde.
- Ce que vous dites de vous-même, de votre produit ou de votre Maison est conservé comme vous concernant, dans ce que vous avez appris, jamais sous le nom de la personne à qui vous l’avez dit. Sa page ne répertorie que les informations qui la concernent, comme son prix ou sa commande, que vous avez attribuées à cette personne en la nommant.
- La lecture porte sur ce que votre Machine possède déjà. Rien n’est demandé à Slack, WhatsApp ou à un autre service.
- Ce que vous avez dit à un client reste associé à ce client, sur sa page Graph. Cela ne s’applique à tout le monde que si vous l’avez dit uniquement à vos propres collègues, par e-mail ou dans un message direct. Les discussions de groupe et les canaux Slack ne créent jamais de règle générale. Plusieurs personnes chez un même client comptent comme un seul client. Un accord concernant un client reste associé à ce client, même si vous en avez parlé à un collègue. Dans les autres discussions de groupe, seules les informations concernant une personne sont conservées, par exemple qui s’occupe d’une tâche.
- Quand un message plus récent de votre part change une information, c’est le plus récent qui l’emporte. L’information remplacée disparaît de ce que vous avez appris, avec **Annuler** sous **Modifications**. Un ancien message reçu plus tard ne remplace jamais une information plus récente.
- Chaque connexion est analysée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une même règle écrite deux fois, avec des mots différents ou sous deux angles, ou en plusieurs parties (un objectif et sa cible), n’est conservée qu’une seule fois.
- Si une note ne permettait de savoir que « lui » ou « elle », la personne est identifiée à partir de votre message, ou la note est écartée.
- Le classement en professionnel ou personnel dépend de la raison : une soirée réservée à votre chorale est personnelle, même si vous en avez parlé à un client. Une note personnelle reste en dehors du travail.
- Jamais de tâche, de promesse ou de réponse. Ce qui est terminé le reste.

Elle s’exécute en arrière-plan après la première analyse et attend pendant une vérification ou la préparation d’une tâche. Elle respecte les limites de votre forfait, comme les autres tâches en arrière-plan, et effectue au maximum 8 petites étapes par passage. `history_notes: false` dans le fichier de paramètres la désactive.

## Jusqu’où remonter

Environ un an. Pour changer la période d’une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Une période plus longue reprend là où elle s’était arrêtée ; une période plus courte conserve ce qui a déjà été importé. Sur votre propre ordinateur, `history_days` dans le fichier de paramètres définit la période pour chaque connexion (0 la désactive, ou `"all"`). Telegram et les autres sources n’importent pas l’historique plus ancien.

**Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années de chaque autre connexion. Une boîte aux lettres contenant 100,000 e-mails prend environ un jour et demi à traiter et occupe de 0,3 à 1,5 Go sur le disque.

Les messages LinkedIn et X remontent à 90 jours et sont lus très lentement : quelques petites lectures par heure, uniquement en journée, puis aucune lecture pendant une journée si le site réagit, pour protéger votre compte (`social_history_days`, 0 désactive cette option).
