---
title: Historique
area: connections
summary: Par défaut, un an d’anciens e-mails, réunions et messages WhatsApp, Slack et Teams, ou tout l’historique, pour faire des recherches, lire et mieux connaître votre entourage. Jamais une tâche.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 5629d9da33b3629c
---
## Ce que l’historique conserve

Votre Machine importe environ un an d’anciens e-mails, réunions et messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir Plus loin dans le temps, ci-dessous). La recherche les retrouve, y compris par sens, les fils de discussion les affichent et l’[Agenda](calendar.md) montre les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où elle remonte, par exemple **Historique : jusqu’à** novembre 2025.

## Ce que l’historique ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : la proximité avec les personnes, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation en tient compte aussi, pour que le dernier contact y figure toujours. Les réponses de votre Fleet à la question « qui connaît qui » s’appuient sur les comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

L’historique pris en compte couvre environ les 13 derniers mois. Les données plus anciennes restent disponibles pour la recherche et la lecture.

## Ce que l’historique ne fait jamais

Il ne crée jamais de tâche ni de promesse, ne compte jamais comme une nouveauté, ne lance jamais de vérification et n’ajoute jamais rien à un projet. L’historique personnel reste personnel, comme les e-mails personnels.

À l’exception de la recherche par sens, votre modèle d’IA ne le lit que dans quatre cas :

- les résultats d’une recherche, par exemple pour répondre à une question ou traiter une tâche
- les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- un [briefing de réunion](calendar.md#ready-for-your-meetings) : des notes de réunions précédentes et quelques anciens messages avec les personnes que vous rencontrez
- une seule fois par boîte mail, les e-mails que vous avez vous-même écrits, pour apprendre votre façon de travailler (voir Notes tirées de vos anciens e-mails, ci-dessous)

## Quand l’importation a lieu

Elle commence après le premier passage sur vos messages. Pour chaque connexion, elle ne démarre qu’une fois la première semaine écoulée, y compris pour une connexion ajoutée plus tard. Elle avance lentement en arrière-plan et s’interrompt pendant une vérification ou une synchronisation, si un service lui demande de ralentir ou si votre Machine manque d’espace. Les nouveaux messages passent toujours en premier.

Une fois l’historique d’une boîte mail importé, votre Machine relit les e-mails conservés pour y repérer les détails de réservation et de billets. Les anciennes réservations apparaissent ainsi elles aussi dans [voyages et événements](calendar.md#trips-and-events). Cette étape avance tout aussi lentement et s’interrompt pour les mêmes raisons.

Elle utilise les autorisations déjà accordées à chaque connexion. Rien de nouveau à approuver.

## Notes tirées de vos anciens e-mails

Une fois l’historique et les nouveaux e-mails d’une boîte mail importés, votre Machine lit une seule fois les e-mails que vous y avez vous-même écrits et retient votre façon de travailler : vos tarifs et conditions, vos préférences de travail et vos responsabilités. Ces éléments figurent sous **Apprentissage**, dans **Ce que j’ai appris**, avec la date et vos propres mots. Vous pouvez **Modifier** ou **Retirer** chacun d’eux. Un élément retiré ne réapparaît jamais.

- Seuls vos propres mots comptent. Ce qu’une autre personne vous a demandé ne décrit pas votre façon de travailler.
- Ce que vous avez dit à un client reste associé à ce client, sur sa page Graph, sauf si vos mots montrent qu’il s’agit de votre façon de travailler avec tout le monde, ou si vous ne l’avez dit qu’à vos collègues. Plusieurs personnes chez un même client comptent comme un seul client. Une offre concernant un seul client reste associée à ce client même si vous en avez parlé à un collègue.
- Si un e-mail plus récent de votre part modifie un élément, c’est le plus récent qui compte.
- Chaque boîte mail est traitée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une règle écrite deux fois, avec d’autres mots ou sous deux angles, ou en plusieurs parties (un objectif et sa cible), n’est conservée qu’une fois.
- Si une note ne mentionnerait que « lui » ou « elle », le nom de la personne est déduit de votre message ou la note est écartée.
- La note est classée dans Travail ou Personnel selon la raison : une soirée réservée à votre chorale est personnelle, même si vous l’avez dit à un client. Une note personnelle reste en dehors du travail.
- Jamais de tâche, de promesse ni de réponse. Ce qui est terminé le reste.

Le traitement a lieu en arrière-plan après le premier passage. Comme les autres tâches en arrière-plan, il respecte les limites de votre forfait et utilise au maximum 8 petites étapes par boîte mail. `history_notes: false` dans le fichier de paramètres permet de le désactiver.

## Plus loin dans le temps

Environ un an. Pour modifier ce délai pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Si vous choisissez une période plus longue, l’importation reprend là où elle s’était arrêtée. Si vous choisissez une période plus courte, les données déjà importées sont conservées. Sur votre ordinateur personnel, `history_days` dans le fichier de paramètres définit le délai pour toutes les connexions (0 le désactive, ou `"all"`). Telegram et les autres sources n’importent pas d’anciens messages.

**Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années de chaque autre connexion. Une boîte mail contenant 100 000 e-mails prend environ un jour et demi à traiter et occupe de 0,3 à 1,5 Go sur le disque.

Les messages LinkedIn et X ne remontent que 90 jours. Ils sont lus très lentement : quelques petites lectures par heure, uniquement pendant la journée, et aucune lecture pendant une journée si le site réagit, pour protéger votre compte (`social_history_days`, 0 le désactive).
