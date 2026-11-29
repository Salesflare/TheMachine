---
title: Historique
area: connections
summary: Environ un an d’anciens e-mails, réunions et messages WhatsApp, Slack et Teams, consultables et recherchables pour mieux connaître votre réseau. Jamais de tâches.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails
translated: d3a8872155938421
---
## Ce qu’elle conserve

Votre Machine importe environ un an d’anciens e-mails, réunions et messages WhatsApp, Slack et Teams. La recherche les retrouve, y compris par sens, les fils de discussion les affichent et l’[Agenda](calendar.md) affiche les réunions passées.

Dans **Connexions**, chaque connexion indique jusqu’où elle remonte, par exemple **Historique : jusqu’à** novembre 2025.

## Ce qu’elle ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : votre proximité avec les gens, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation en tient compte aussi, pour que le dernier contact y figure toujours. Les réponses de votre Fleet à la question « qui connaît quelqu’un ? » s’appuient sur ces données provenant des comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

## Ce qu’elle ne fait jamais

Elle ne crée jamais de tâche ni de promesse, ne compte jamais comme du nouveau, ne lance jamais de contrôle et n’ajoute jamais rien à un projet. L’historique personnel reste personnel, comme les e-mails personnels.

En dehors de la recherche par sens, votre modèle d’IA ne le lit qu’à quatre endroits :

- les résultats d’une recherche, par exemple pour répondre à une question ou traiter une tâche
- les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- un [briefing de réunion](calendar.md#ready-for-your-meetings) : des notes de réunions précédentes et quelques anciens messages avec les personnes que vous allez rencontrer
- une fois par boîte mail, les e-mails que vous avez écrits vous-même, pour comprendre votre façon de travailler (voir Notes de vos anciens e-mails ci-dessous)

## Quand elle s’exécute

Elle démarre après le premier examen de vos messages et, pour chaque connexion, seulement après sa première semaine. C’est aussi le cas pour les connexions que vous ajoutez plus tard. Elle s’exécute lentement en arrière-plan et se met en pause pendant un contrôle ou une synchronisation, lorsqu’un service lui demande de ralentir ou lorsque votre Machine manque d’espace. Les nouveaux messages passent toujours en premier.

Une fois l’historique d’une boîte mail importé, votre Machine relit les e-mails qu’elle conserve pour en extraire les détails de réservation et de billets. Les anciennes réservations apparaissent ainsi aussi dans [voyages et événements](calendar.md#trips-and-events). Elle avance tout aussi lentement et se met en pause pour les mêmes raisons.

Elle utilise les autorisations déjà accordées à chaque connexion. Rien de nouveau à approuver.

## Notes de vos anciens e-mails

Une fois l’historique et les nouveaux e-mails d’une boîte mail importés, votre Machine relit une fois les e-mails que vous avez écrits vous-même et retient votre façon de travailler : vos tarifs et conditions, vos préférences et les sujets dont vous vous occupez. Ces notes apparaissent sous **Apprentissage**, dans **Ce que j’ai appris**, avec la date à laquelle vous les avez écrites et vos propres mots. Vous pouvez **Modifier** ou **Retirer** chacune d’elles. Une note retirée ne revient jamais.

- Seuls vos propres mots comptent. Ce qu’une autre personne a demandé ne décrit pas votre façon de travailler.
- Ce que vous avez dit à un client reste associé à ce client, sur sa page Graph, sauf si vos mots indiquent que c’est votre façon de travailler avec tout le monde, ou si vous ne l’avez dit qu’à vos collègues. Plusieurs personnes chez un même client comptent toujours comme un seul client. Une affaire concernant un client reste associée à ce client, même si vous en avez parlé à un collègue.
- Si un de vos e-mails plus récents modifie une information, c’est la version la plus récente qui l’emporte.
- Chaque boîte mail est traitée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une même règle écrite deux fois, avec d’autres mots ou sous deux angles, ou en plusieurs parties (un objectif et sa cible), n’est conservée qu’une fois.
- Une note qui ne ferait que dire « lui » ou « elle » précise de qui il s’agit d’après votre message, ou est écartée.
- Le caractère professionnel ou personnel dépend de la raison. Une soirée réservée à votre chorale est personnelle, même si vous l’avez dit à un client. Une note personnelle n’apparaît pas dans le contexte professionnel.
- Jamais de tâche, de promesse ou de réponse. Ce qui est terminé le reste.

Elle s’exécute en arrière-plan après le premier examen, respecte les limites de votre forfait comme les autres tâches en arrière-plan et effectue au maximum 8 petites opérations par boîte mail. `history_notes: false` dans le fichier de paramètres permet de la désactiver.

## Jusqu’où elle remonte

Environ un an. Sur votre propre ordinateur, `history_days` dans le fichier de paramètres permet de modifier cette durée (0 la désactive, jusqu’à 730). Telegram et les autres sources n’importent pas d’historique plus ancien.

Les messages LinkedIn et X remontent sur 90 jours. Leur lecture est très lente : quelques petites lectures par heure, uniquement en journée, et aucune pendant une journée si le site réagit, afin de protéger votre compte (`social_history_days`, 0 désactive cette lecture).
