---
title: Historique
area: connections
summary: Par défaut, un an d’anciens e-mails, réunions, chats et pages Notion, ou tout l’historique si vous le choisissez, pour rechercher, lire et mieux connaître vos contacts. Jamais une tâche.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 3bf6c3e240485640
---
## Ce qu’il conserve

Votre Machine importe environ un an d’anciens e-mails, de réunions, de pages [Notion](notion.md) et de messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir Jusqu’où remonter, ci-dessous). La recherche les trouve, y compris par sens, les fils de discussion les affichent et l’[Agenda](calendar.md) affiche les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où elle remonte, par exemple **Historique : jusqu’à** novembre 2025.

## Ce que cela ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : votre proximité avec les gens, la date de votre dernière conversation, qui connaît qui, et les personnes et organisations elles-mêmes. La chronologie d’une personne ou d’une organisation l’affiche aussi, pour que le dernier contact soit toujours visible. Les réponses de votre Fleet à la question « qui connaît telle personne » s’appuient sur ces données des comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

Cela concerne environ les 13 derniers mois. L’historique plus ancien reste accessible pour la recherche et la lecture.

## Ce qu’il ne fait jamais

Il ne crée jamais de tâche ni de promesse, ne considère jamais ces éléments comme nouveaux, ne lance jamais de vérification et ne les ajoute jamais à un projet. L’historique personnel reste personnel, comme les e-mails personnels.

Les e-mails de plus d’un mois qui apparaissent seulement maintenant sont aussi considérés comme de l’historique, par exemple les anciens messages que vous archivez ou déplacez vers un autre dossier. Les tâches créées à partir de tels e-mails auparavant et que vous n’avez pas modifiées sont clôturées une seule fois avec le statut Pas nécessaire, avec la possibilité d’**Annuler** pendant un jour.

À part la recherche par sens, votre modèle d’IA ne les lit qu’à quatre occasions :

- les résultats d’une recherche, par exemple pour répondre à une question ou pour traiter une tâche
- les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- le [briefing de réunion](calendar.md#ready-for-your-meetings) : les notes des réunions précédentes et quelques anciens messages avec les personnes que vous rencontrez
- les e-mails que vous avez écrits, pour apprendre votre façon de travailler (voir Notes de vos propres messages, ci-dessous)

## Quand cela s’exécute

Le traitement commence après la première analyse de vos messages. Pour chaque connexion, il ne commence qu’une fois sa première semaine écoulée, y compris pour une connexion ajoutée plus tard. Il s’exécute lentement en arrière-plan et se met en pause pendant une vérification ou une synchronisation, lorsqu’un service lui demande de ralentir ou lorsque votre Machine manque d’espace. Les nouveaux messages sont toujours traités en premier.

Une fois l’historique d’une boîte mail importé, votre Machine relit les e-mails qu’elle conserve pour en extraire les détails de réservation et de billets. Les réservations plus anciennes apparaissent ainsi aussi dans [voyages et événements](calendar.md#trips-and-events). Le traitement avance tout aussi lentement et se met en pause pour les mêmes raisons.

Il utilise les autorisations déjà accordées à chaque connexion. Aucune nouvelle autorisation n’est nécessaire.

## Notes de vos propres messages

Une fois l’historique et les nouveaux messages d’une boîte Gmail importés, votre Machine lit une fois les e-mails que vous avez écrits et retient votre façon de travailler : vos tarifs et conditions, la manière dont vous aimez que les choses soient faites, et ce dont vous vous occupez.

La lecture des messages Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X et d’autres e-mails, ainsi que de ce que vous écrivez au fil de l’eau, environ une fois par jour, est en phase de test : `history_notes_channels` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

Ces éléments apparaissent dans **Apprentissage**, sous **Ce que j’ai appris**, avec pour chacun l’endroit et la date où vous l’avez écrit, ainsi que vos propres mots. Vous pouvez **Modifier** ou **Retirer** chacun d’eux. Un élément retiré ne réapparaît jamais, même si vous le répétez.

- Seuls vos propres mots sont pris en compte. Ce qu’une autre personne vous a demandé ne décrit pas votre façon de travailler, pas plus qu’une réaction, une citation ou un transfert.
- Seules les informations durables sont conservées : « Je ne prends jamais d’appels avant 10 h » est conservé, contrairement à « envoie-le demain ».
- Ce que vous avez dit à un client reste associé à ce client. Seuls les éléments que vous avez dits à vos collègues, et à personne d’autre, s’appliquent à tout le monde.
- Ce que vous dites de vous-même, de votre produit ou de votre maison est conservé comme vous appartenant, dans ce que j’ai appris, jamais sous le nom de la personne à qui vous l’avez dit. La page de cette personne ne liste que les informations qui la concernent, comme son prix ou sa commande, que vous avez mentionnées en la nommant.
- Votre Machine lit ce qu’elle possède déjà. Elle ne demande rien à Slack, WhatsApp ni à aucun autre service pour cela.
- Ce que vous avez dit à un client reste associé à ce client, sur sa page Graph. Cela ne s’applique à tout le monde que si vous l’avez dit uniquement à vos propres collègues, par e-mail ou dans un message direct. Les discussions de groupe et les canaux Slack ne créent jamais de règle générale. Plusieurs personnes chez un client comptent toujours comme un seul client. Une affaire concernant un client reste associée à celui-ci, même si vous en avez parlé à un collègue. Dans les autres discussions de groupe, seuls les éléments concernant une personne sont conservés, par exemple qui s’occupe d’une tâche.
- Si un message plus récent de votre part modifie une information, le plus récent l’emporte et l’ancienne information est retirée de ce que j’ai appris, avec **Annuler** dans **Modifications**. Un ancien message reçu plus tard ne remplace jamais une information plus récente.
- Chaque connexion est traitée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une même règle écrite deux fois, en d’autres termes ou sous deux angles, ou en plusieurs parties (un objectif et sa cible), n’est conservée qu’une fois.
- Une note qui ne ferait que dire « lui » ou « elle » précise de qui il s’agit à partir de votre message, ou est laissée de côté.
- Le classement en Travail ou Personnel dépend de la raison : une soirée réservée à votre chorale est personnelle, même si vous l’avez dit à un client. Une note personnelle reste exclue du travail.
- Jamais de tâche, de promesse ni de réponse. Ce qui est terminé le reste.

Le traitement s’exécute en arrière-plan après la première analyse, attend pendant une vérification ou la préparation d’une tâche, respecte les limites de votre forfait comme les autres tâches en arrière-plan et utilise au maximum 8 petites opérations par passage. `history_notes: false` dans le fichier de paramètres le désactive.

## Jusqu’où remonter

Environ un an. Pour modifier cette durée pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Si vous choisissez une durée plus longue, le traitement reprend là où il s’était arrêté. Si vous choisissez une durée plus courte, les éléments déjà importés sont conservés. Sur votre propre ordinateur, `history_days` dans le fichier de paramètres définit la durée pour toutes les connexions (0 la désactive, ou `"all"`). Telegram et les autres sources n’importent pas l’historique plus ancien.

**Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années de chaque autre connexion. Une boîte mail de 100 000 e-mails prend environ un jour et demi et occupe de 0,3 à 1,5 Go sur le disque.

Les messages LinkedIn et X remontent à 90 jours et sont lus très lentement : quelques petites lectures par heure, uniquement le jour, puis aucune lecture pendant un jour si le site s’y oppose, afin de protéger votre compte (`social_history_days`, 0 désactive cette option).
