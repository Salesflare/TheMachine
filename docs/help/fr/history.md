---
title: Historique
area: connections
summary: Par défaut, un an d’anciens e-mails, réunions, chats et pages Notion, ou tout l’historique si vous le choisissez, pour rechercher, lire et mieux connaître votre entourage. Jamais de tâches.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 87395620bfa90c43
---
## Ce qu’il conserve

Votre Machine importe environ un an d’anciens e-mails, réunions, pages [Notion](notion.md) et messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir Jusqu’où remonter, ci-dessous). La recherche les retrouve, y compris par sens, les fils de discussion les affichent et l’[Agenda](calendar.md) montre les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où elle remonte, par exemple **Historique : jusqu’en** novembre 2025.

## Ce qu’il ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : la proximité avec les personnes, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation en tient compte aussi, pour que le dernier contact soit toujours visible. Les réponses « qui connaît qui » de votre Fleet s’appuient sur les comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

Il prend en compte les quelque 13 derniers mois. L’historique plus ancien reste accessible en lecture et dans la recherche.

## Ce qu’il ne fait jamais

Il ne crée jamais de tâche ni de promesse, ne considère jamais ces éléments comme nouveaux, ne lance jamais de vérification et ne les ajoute jamais à un projet. L’historique personnel reste personnel, comme les e-mails personnels.

En dehors de la recherche par sens, votre modèle d’IA ne le lit que dans quatre cas :

- les résultats d’une recherche, par exemple pour répondre à une question ou traiter une tâche
- les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- la [préparation d’une réunion](calendar.md#ready-for-your-meetings) : les notes de réunions précédentes et quelques anciens messages échangés avec les personnes que vous allez rencontrer
- une seule fois par boîte mail, les e-mails que vous avez rédigés, pour apprendre votre façon de travailler (voir Notes tirées de vos anciens e-mails, ci-dessous)

## Quand il s’exécute

Le traitement commence après la première analyse de vos messages. Pour chaque connexion, il attend que sa première semaine soit écoulée, y compris si vous l’ajoutez plus tard. Il s’exécute lentement en arrière-plan et s’interrompt pendant une vérification ou une synchronisation, si un service lui demande de ralentir ou si votre Machine manque d’espace. Les nouveaux messages sont toujours traités en priorité.

Une fois l’historique d’une boîte mail importé, votre Machine relit les e-mails conservés pour en repérer les détails de réservation et de billets. Les anciennes réservations apparaissent ainsi elles aussi sous [voyages et événements](calendar.md#trips-and-events). La relecture se fait tout aussi lentement et s’interrompt pour les mêmes raisons.

Le traitement utilise les autorisations déjà accordées à chaque connexion. Aucune nouvelle autorisation n’est nécessaire.

## Notes tirées de vos anciens e-mails

Une fois l’historique et les nouveaux e-mails d’une boîte mail importés, votre Machine relit une fois les e-mails que vous y avez rédigés et retient votre façon de travailler : vos tarifs et conditions, vos préférences et les tâches dont vous vous occupez. Ces éléments figurent sous **Apprentissage**, **Ce que j’ai appris**, avec la date de rédaction et vos propres mots. Vous pouvez les **Modifier** ou les **Retirer**. Un élément retiré ne réapparaît jamais.

- Seuls vos propres mots sont pris en compte. Ce qu’une autre personne vous a demandé ne décrit pas votre façon de travailler.
- Ce que vous avez dit à un seul client reste associé à ce client, sur sa page Graph, sauf si vos propos montrent que c’est ainsi que vous travaillez avec tout le monde, ou si vous ne l’avez dit qu’à vos collègues. Plusieurs personnes chez un même client comptent toujours comme un seul client. Une affaire concernant un seul client reste associée à celui-ci, même si vous en avez parlé à un collègue.
- Si un e-mail plus récent de votre part modifie un élément, c’est la version la plus récente qui l’emporte.
- Chaque boîte mail est analysée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une même règle écrite deux fois, en d’autres termes ou sous deux angles, ou en plusieurs parties (un objectif et sa cible), n’est conservée qu’une fois.
- Si une note ne permet de savoir que « lui » ou « elle », la personne est identifiée à partir de votre message, ou la note est écartée.
- La catégorie Travail ou Personnel dépend de la raison : une soirée réservée à votre chorale est personnelle, même si vous en avez parlé à un client. Une note personnelle n’apparaît pas dans le contexte professionnel.
- Il ne s’agit jamais d’une tâche, d’une promesse ou d’une réponse. Ce qui est terminé le reste.

Le traitement s’exécute en arrière-plan après la première analyse, respecte les limites de votre forfait comme les autres tâches en arrière-plan et utilise au maximum 8 petites passes par boîte mail. `history_notes: false` dans le fichier de paramètres permet de le désactiver.

## Jusqu’où remonter

Environ un an. Pour modifier ce réglage pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Si vous choisissez une période plus longue, le traitement reprend là où il s’était arrêté. Si vous choisissez une période plus courte, les données déjà importées sont conservées. Sur votre propre ordinateur, `history_days` dans le fichier de paramètres définit la période pour toutes les connexions (0 la désactive, ou `"all"`). Telegram et les autres sources n’importent pas l’historique plus ancien.

**Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années d’historique de chaque autre connexion. Une boîte mail contenant 100,000 e-mails prend environ un jour et demi à traiter et occupe 0.3 à 1.5 Go sur le disque.

Les messages LinkedIn et X remontent à 90 jours et sont lus très lentement : quelques petites lectures par heure, uniquement pendant la journée, et aucune lecture pendant une journée si le site impose des limites, afin de protéger votre compte (`social_history_days`, 0 désactive cette fonction).
