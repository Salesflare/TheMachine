---
title: Historique
area: connections
summary: Un an d’e-mails, de réunions, de chats et de pages Notion par défaut, ou tout l’historique, pour chercher, lire et mieux connaître vos contacts. Jamais de tâches.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: b6e949f4a44a7452
---
## Ce que l’historique conserve

Votre Machine importe environ un an d’anciens e-mails, de réunions, de pages [Notion](notion.md) et de messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir la section « Jusqu’où remonter » ci-dessous). La recherche les retrouve, y compris par sens, les fils de discussion les affichent et l’[Agenda](calendar.md) montre les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où elle remonte, par exemple **Historique : jusqu’à** novembre 2025.

## Ce que l’historique ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : votre proximité avec les personnes, la date de votre dernier échange, les personnes qui se connaissent, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation en tient compte aussi, pour que le dernier contact soit toujours visible. Les réponses de votre Fleet à la question « qui connaît qui » s’appuient sur l’historique des comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

L’historique pris en compte couvre environ les 13 derniers mois. Les éléments plus anciens restent disponibles pour la recherche et la lecture.

## Ce que l’historique ne fait jamais

À lui seul, l’historique ne crée jamais de tâche ni de promesse, ne compte jamais comme un nouvel élément, ne lance jamais de vérification et n’alimente jamais un projet. L’historique personnel reste personnel, comme les e-mails personnels.

Un message de plus d’un mois qui n’apparaît que maintenant compte aussi comme historique, par exemple un ancien e-mail que vous archivez ou déplacez dans un autre dossier. Les tâches créées auparavant à partir de ces e-mails, que vous n’avez pas modifiées, sont clôturées une seule fois avec le statut Pas nécessaire. Vous pouvez les rétablir pendant un jour avec **Annuler**.

En dehors de la recherche par sens, votre modèle d’IA lit ces éléments dans les cas suivants :

- les résultats d’une recherche, par exemple pour répondre à une question ou traiter une tâche
- les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- le [briefing de réunion](calendar.md#ready-for-your-meetings) : les notes des réunions précédentes et quelques anciens messages avec les personnes que vous allez rencontrer
- les messages que vous avez écrits vous-même, pour apprendre votre façon de travailler, notamment les décisions durables, leurs raisons, les alternatives et les hypothèses que vous avez formulées
- si vous ajoutez **Qu’est-ce qui a changé ?** dans [Routines](routines.md), les anciens e-mails et messages de chat qui correspondent aux nouveaux du même côté, Travail ou Personnel

## Quand l’historique est traité

Le traitement commence après le premier examen de vos messages. Pour chaque connexion, il commence une fois les messages de sa première semaine importés, y compris pour une connexion ajoutée plus tard. Il s’effectue lentement en arrière-plan et s’interrompt pendant une vérification ou une synchronisation, si un service lui demande de ralentir ou si votre Machine manque d’espace. Les nouveaux messages sont toujours traités en priorité.

Une fois l’historique d’une boîte mail importé, votre Machine relit les e-mails qu’elle conserve afin d’en extraire les détails de réservation et de billets. Les anciennes réservations apparaissent ainsi aussi dans [voyages et événements](calendar.md#trips-and-events). La lecture se fait tout aussi lentement et s’interrompt pour les mêmes raisons.

Le traitement utilise les autorisations déjà accordées à chaque connexion. Aucune nouvelle autorisation n’est nécessaire.

## Après une interruption

Lorsqu’une connexion n’a pas pu être lue pendant plus d’une semaine, par exemple parce que votre ordinateur était éteint pendant les vacances, la dernière semaine est importée en premier. Votre Machine remonte ensuite jusqu’au point où elle s’était arrêtée, jusqu’à 90 jours en arrière, petit à petit. Les messages datant de moins d’un mois peuvent encore devenir des tâches ; les plus anciens sont conservés comme historique.

## Notes tirées de vos propres messages

Une fois l’historique et les nouveaux messages d’une boîte Gmail importés, votre Machine lit une fois les e-mails que vous avez écrits et retient votre façon de travailler : vos tarifs et conditions, vos préférences et les sujets dont vous vous occupez.

La lecture des messages Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X et d’autres e-mails, ainsi que de vos nouveaux messages environ une fois par jour, est en phase de test : `history_notes_channels` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) permet de l’activer.

Ces éléments s’affichent dans **Apprentissage**, sous **Ce que j’ai appris**, avec l’endroit et la date où vous les avez écrits, ainsi que vos propres mots. Vous pouvez **Modifier** ou **Retirer** chaque élément. Un élément retiré ne revient jamais, même si vous le répétez.

- Seuls vos propres mots sont pris en compte. Une demande de quelqu’un d’autre ne décrit pas votre façon de travailler, pas plus qu’une réaction, une citation ou un message transféré.
- Seuls les éléments durables sont conservés : « Je ne prends jamais d’appels avant 10 h » est conservé, mais pas « envoie-le demain ».
- Ce que vous avez dit à un client reste associé à ce client. Seuls les éléments que vous avez dits à vos propres collègues, et à personne d’autre, s’appliquent à tout le monde.
- Ce que vous dites de vous, de votre produit ou de votre domicile est conservé comme une information qui vous concerne, dans « Ce que j’ai appris », jamais sous le nom de la personne à qui vous l’avez dit. La page de cette personne ne contient que les informations qui la concernent, comme son prix ou sa commande, que vous avez explicitement associées à son nom.
- Votre Machine lit les éléments qu’elle possède déjà. Aucune information n’est demandée à Slack, WhatsApp ou à un autre service.
- Ce que vous avez dit à un client reste associé à ce client, sur sa page Graph. Un élément ne s’applique à tout le monde que si vous l’avez dit uniquement à vos propres collègues, par e-mail ou dans un message direct. Les discussions de groupe et les canaux Slack ne créent jamais de règle générale. Plusieurs personnes chez un même client comptent toujours comme un seul client. Une offre destinée à un client lui reste associée, même si vous en avez parlé à un collègue. Dans les autres discussions de groupe, seuls les éléments qui concernent une personne sont conservés, comme la personne chargée d’une tâche.
- Si un message plus récent de votre part modifie un élément, le plus récent l’emporte et l’élément remplacé est retiré de « Ce que j’ai appris ». **Annuler** est disponible dans **Modifications**. Un ancien message reçu plus tard ne remplace jamais un élément plus récent.
- Chaque connexion est traitée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une même règle répétée deux fois, formulée autrement ou sous deux angles, ou exprimée en plusieurs parties (un objectif et sa cible), n’est conservée qu’une fois.
- Une note qui ne ferait que dire « lui » ou « elle » précise de qui il s’agit à partir de votre message, ou est écartée.
- La catégorie Travail ou Personnel dépend de la raison : une soirée réservée à votre chorale est Personnelle, même si vous l’avez dit à un client. Une note Personnelle n’est pas utilisée pour le travail.
- Les sujets privés ne sont jamais conservés : santé, vie amoureuse, religion, politique, salaire, épargne ou dettes, mots de passe et codes, ou informations confiées en privé. Si l’un de ces éléments avait été conservé auparavant, il est supprimé une fois. **Modifications** indique leur nombre, avec la possibilité d’**Annuler**.
- Jamais de tâche, de promesse ni de réponse. Ce qui est terminé le reste.

Le traitement s’effectue en arrière-plan après le premier examen. Il attend tant qu’une vérification est en cours ou qu’une tâche se prépare, respecte les limites de votre forfait comme les autres tâches en arrière-plan et effectue au maximum 9 petites étapes par passage. `history_notes: false` dans le fichier de paramètres le désactive.

## Jusqu’où remonter

Environ un an. Pour modifier cette durée pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Si vous choisissez une durée plus longue, le traitement reprend là où il s’était arrêté. Si vous choisissez une durée plus courte, les éléments déjà importés sont conservés. Sur votre propre ordinateur, `history_days` dans le fichier de paramètres définit la durée pour toutes les connexions (0 la désactive, ou `"all"`). Telegram et les autres sources n’importent pas d’historique plus ancien.

**Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années de traitement de chaque autre connexion. Une boîte mail contenant 100 000 e-mails prend environ un jour et demi et occupe de 0,3 à 1,5 Go sur le disque.

Les messages LinkedIn et X remontent jusqu’à 90 jours et sont lus très lentement : quelques petites lectures par heure, uniquement pendant la journée, et aucune lecture pendant un jour si le site freine l’accès, afin de protéger votre compte (`social_history_days`, 0 désactive cette option).
