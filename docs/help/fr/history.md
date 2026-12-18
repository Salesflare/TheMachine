---
title: Historique
area: connections
summary: Un an d’anciens e-mails, réunions, chats et pages Notion par défaut, ou tout l’historique si vous le choisissez, pour rechercher, lire et mieux connaître vos contacts. Jamais une tâche.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 18f25c02a31809b0
---
## Ce qui est conservé

Votre Machine récupère environ un an d’anciens e-mails, de réunions, de pages [Notion](notion.md) et de messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir Jusqu’où remonter, ci-dessous). Vous pouvez les retrouver dans les résultats de recherche, y compris par sens, et dans les fils de discussion. L’[Agenda](calendar.md) affiche aussi les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où remonte l’historique, par exemple **Historique : jusqu’au** novembre 2025.

## Ce que cela ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : la proximité avec vos contacts, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. Leur chronologie l’affiche aussi, pour que le dernier contact y figure toujours. Les réponses de votre Fleet à la question « qui connaît quelqu’un » s’appuient sur l’historique de vos comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

L’historique pris en compte couvre environ les 13 derniers mois. Vous pouvez rechercher et consulter les messages plus anciens.

## Ce que cela ne fait jamais

L’historique ne crée jamais de tâche ni de promesse, ne compte jamais comme une nouveauté, ne lance jamais de vérification et n’ajoute rien à un projet. L’historique personnel reste personnel, comme les e-mails personnels.

Les e-mails de plus d’un mois qui ne sont découverts que maintenant comptent aussi comme de l’historique, par exemple les anciens messages que vous archivez ou déplacez vers un autre dossier.

En dehors de la recherche par sens, votre modèle d’IA ne le consulte qu’à quatre endroits :

- dans les résultats d’une recherche, par exemple pour répondre à une question ou pour traiter une tâche
- dans les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- dans la [préparation de vos réunions](calendar.md#ready-for-your-meetings) : les notes des réunions précédentes et quelques anciens messages échangés avec les personnes que vous rencontrez
- dans les e-mails que vous avez écrits, pour comprendre votre façon de travailler (voir Notes tirées de vos propres messages, ci-dessous)

## Quand cela s’exécute

Le processus démarre après la première analyse de vos messages. Pour chaque connexion, il ne commence qu’une fois sa première semaine terminée, y compris pour une connexion ajoutée plus tard. Il s’exécute lentement en arrière-plan et se met en pause pendant une vérification ou une synchronisation, si un service lui demande de ralentir ou si votre Machine manque d’espace. Les nouveaux messages sont toujours traités en priorité.

Une fois l’historique d’une boîte aux lettres récupéré, votre Machine relit une fois les e-mails conservés pour en extraire les détails de réservation et de billets. Les anciennes réservations s’affichent ainsi aussi dans les [voyages et événements](calendar.md#trips-and-events). Le processus avance tout aussi lentement et se met en pause pour les mêmes raisons.

Il utilise les accès déjà autorisés pour chaque connexion. Aucune nouvelle autorisation n’est nécessaire.

## Notes tirées de vos propres messages

Une fois l’historique et les nouveaux messages d’une boîte Gmail récupérés, votre Machine lit une fois les e-mails que vous avez écrits et retient votre façon de travailler : vos tarifs et conditions, vos préférences et les sujets dont vous vous occupez.

La lecture de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X et d’autres e-mails, ainsi que de vos messages au fur et à mesure de leur arrivée, environ une fois par jour, est en cours d’essai : `history_notes_channels` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) permet de l’activer.

Ces notes s’affichent dans **Apprentissage**, sous **Ce que j’ai appris**. Chacune indique où et quand vous l’avez écrite, ainsi que vos propres mots. Vous pouvez les **Modifier** ou les **Retirer**. Une note retirée ne réapparaît jamais, même si vous la répétez.

- Seuls vos propres mots sont pris en compte. Ce qu’une autre personne vous a demandé ne décrit pas votre façon de travailler, pas plus qu’une réaction, une citation ou un message transféré.
- Seules les informations durables sont conservées : « Je ne prends jamais d’appels avant 10 h » est conservé, mais pas « envoyez-le demain ».
- Ce que vous dites à un client reste associé à ce client. Seul ce que vous dites à vos propres collègues, et à personne d’autre, s’applique à tout le monde.
- Ce que vous dites de vous, de votre produit ou de votre Maison est conservé comme une information à votre sujet, dans ce que j’ai appris, jamais sur la page de la personne à qui vous en avez parlé. Sa page ne répertorie que les informations qui la concernent, comme son prix ou sa commande, si vous l’avez nommée.
- La lecture porte sur ce que votre Machine a déjà. Rien n’est demandé à Slack, WhatsApp ou à un autre service.
- Ce que vous avez dit à un client reste associé à ce client, sur sa page Graph. Une information ne s’applique à tout le monde que si vous l’avez dite uniquement à vos propres collègues, par e-mail ou en message direct. Les discussions de groupe et les canaux Slack ne créent jamais de règle générale. Plusieurs personnes d’un même client comptent toujours comme un seul client. Une offre faite à un client reste associée à celui-ci, même si vous en avez parlé à un collègue. Dans les autres discussions de groupe, seules les informations concernant une personne sont conservées, comme la personne chargée d’une tâche.
- Si un message plus récent de votre part modifie une information, c’est le plus récent qui l’emporte. L’information qu’il remplace disparaît de ce que j’ai appris, avec **Annuler** dans **Modifications**. Un ancien message reçu plus tard ne remplace jamais une information plus récente.
- Chaque connexion est traitée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une même règle écrite deux fois, avec d’autres mots ou sous deux angles, ou en plusieurs parties (un objectif et sa cible), n’est conservée qu’une fois.
- Une note qui ne désignerait que « lui » ou « elle » précise de qui il s’agit à partir de votre message, ou est ignorée.
- Le classement Travail ou Personnel dépend de la raison : une soirée réservée à votre chorale est personnelle, même si vous l’avez dit à un client. Une note personnelle reste en dehors du travail.
- Jamais de tâche, de promesse ni de réponse. Ce qui est terminé le reste.

Le processus s’exécute en arrière-plan après la première analyse, attend qu’une vérification ou une tâche soit en préparation, respecte les limites de votre forfait comme les autres tâches en arrière-plan, et effectue au maximum 8 petites opérations par passage. `history_notes: false` dans le fichier de paramètres le désactive.

## Jusqu’où remonter

Environ un an. Pour modifier cette durée pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Si vous choisissez une durée plus longue, le traitement reprend là où il s’était arrêté. Si vous en choisissez une plus courte, les données déjà récupérées sont conservées. Sur votre propre ordinateur, `history_days` dans le fichier de paramètres définit la durée pour toutes les connexions (0 la désactive, ou `"all"`). Telegram et les autres sources ne récupèrent pas d’historique ancien.

**Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années de chaque autre connexion. Une boîte aux lettres contenant 100,000 e-mails prend environ un jour et demi à traiter et occupe de 0.3 à 1.5 Go sur le disque.

Les messages LinkedIn et X remontent sur 90 jours. Leur lecture est très lente : quelques petites lectures par heure, uniquement pendant la journée, et aucune pendant une journée si le site réagit, afin de protéger votre compte (`social_history_days`, 0 désactive cette fonction).
