---
title: Historique
area: connections
summary: Par défaut, un an d’anciens e-mails, réunions, chats et pages Notion, ou tout l’historique si vous le choisissez, pour rechercher, lire et mieux connaître vos contacts. Jamais de tâche.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: c246491e3006d55d
---
## Ce qu’il conserve

Votre Machine récupère environ un an d’anciens e-mails, de réunions, de pages [Notion](notion.md) et de messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir Jusqu’où remonter, ci-dessous). La recherche les retrouve, y compris par sens, les fils de discussion les affichent et l’[Agenda](calendar.md) montre les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où elle remonte, par exemple **Historique : jusqu’à** novembre 2025.

## Ce qu’il ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : votre proximité avec les personnes, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation l’affiche aussi, pour que le dernier contact soit toujours visible. Les réponses « qui connaît qui » de votre Fleet s’appuient sur les comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

Il prend en compte environ les 13 derniers mois. L’historique plus ancien reste disponible pour la recherche et la lecture.

## Ce qu’il ne fait jamais

L’historique, à lui seul, ne crée jamais de tâche ni de promesse, ne compte jamais comme nouveau, ne lance jamais de vérification et n’est jamais ajouté à un projet. L’historique personnel reste personnel, comme les e-mails personnels.

Les e-mails datant de plus d’un mois qui n’apparaissent que maintenant comptent aussi comme de l’historique, par exemple les anciens messages que vous archivez ou déplacez dans un autre dossier. Les tâches créées auparavant à partir de ces e-mails et que vous n’avez pas touchées sont clôturées une seule fois avec le statut Pas nécessaire, avec la possibilité d’**Annuler** pendant une journée.

En dehors de la recherche par sens, votre modèle d’IA le lit dans les cas suivants :

- les résultats d’une recherche, par exemple pour répondre à une question ou traiter une tâche
- les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- un [briefing de réunion](calendar.md#ready-for-your-meetings) : les notes des réunions précédentes et quelques anciens messages avec les personnes que vous allez rencontrer
- les messages que vous avez écrits, pour comprendre votre façon de travailler, notamment vos décisions durables, leurs raisons, les solutions envisagées et les hypothèses que vous avez formulées
- si vous ajoutez **Qu’est-ce qui a changé ?** dans les [Routines](routines.md), les anciens e-mails qui correspondent aux nouveaux e-mails dans la même boîte de réception

## Quand il s’exécute

Il démarre après le premier examen de vos messages. Pour chaque connexion, il attend que sa première semaine soit terminée, y compris pour les connexions ajoutées par la suite. Il s’exécute lentement en arrière-plan et se met en pause pendant une vérification ou une synchronisation, quand un service lui demande de ralentir ou quand votre Machine manque d’espace. Les nouveaux messages passent toujours en premier.

Une fois l’historique d’une boîte de réception récupéré, votre Machine relit les e-mails conservés pour y repérer les détails de réservation et de billet, afin que les anciennes réservations apparaissent aussi dans les [voyages et événements](calendar.md#trips-and-events). Le processus est tout aussi lent et se met en pause pour les mêmes raisons.

Il utilise les accès déjà accordés à chaque connexion. Rien de nouveau à approuver.

## Notes tirées de vos propres messages

Une fois l’historique et les nouveaux messages d’une boîte Gmail récupérés, votre Machine lit une fois les e-mails que vous avez écrits pour retenir votre façon de travailler : vos tarifs et vos conditions, votre manière de faire et les sujets dont vous vous occupez.

La lecture de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X et d’autres e-mails, ainsi que de vos nouveaux messages au fur et à mesure, environ une fois par jour, est en cours d’expérimentation : `history_notes_channels` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) active cette fonction.

Ces notes apparaissent dans **Apprentissage**, sous **Ce que j’ai appris**, avec l’endroit et la date où vous avez écrit chaque élément, ainsi que vos propres mots. Vous pouvez **Modifier** ou **Retirer** n’importe lequel. Un élément retiré ne réapparaît jamais, même si vous le répétez.

- Seuls vos propres mots sont pris en compte. Ce qu’une autre personne vous a demandé ne décrit pas votre façon de travailler, pas plus qu’une réaction, une citation ou un transfert.
- Seules les informations durables sont conservées : « Je ne prends jamais d’appels avant 10 h » est conservé, mais « envoie-le demain » ne l’est pas.
- Ce que vous avez dit à un client reste associé à ce client. Seul ce que vous avez dit à vos propres collègues, et à personne d’autre, s’applique à tout le monde.
- Ce que vous dites de vous, de votre produit ou de votre maison est conservé comme une information vous concernant, dans ce que j’ai appris, jamais sous le nom de la personne à qui vous l’avez dit. La page de cette personne ne répertorie que les informations qui la concernent, comme son prix ou sa commande, et que vous avez explicitement associées à son nom.
- Il lit ce que votre Machine possède déjà. Aucune information ne lui est demandée à Slack, WhatsApp ou à un autre service.
- Ce que vous avez dit à un client reste associé à ce client, sur sa page Graph. Une information ne s’applique à tout le monde que si vous l’avez dite uniquement à vos propres collègues, par e-mail ou dans un message direct. Les chats de groupe et les canaux Slack ne créent jamais de règle générale. Plusieurs personnes chez un même client comptent toujours comme un seul client. Une offre destinée à un client reste associée à ce client, même si vous en avez parlé à un collègue. Dans les autres chats de groupe, seules les informations qui concernent une personne sont conservées, comme la personne chargée d’une tâche.
- Quand un message plus récent de votre part modifie une information, c’est le plus récent qui l’emporte. L’information remplacée est retirée de ce que j’ai appris, et vous pouvez **Annuler** dans **Modifications**. Un ancien message reçu plus tard ne remplace jamais une information plus récente.
- Chaque connexion est traitée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une même règle répétée deux fois, formulée autrement ou sous deux angles, ou exprimée en plusieurs parties (un objectif et sa cible, par exemple), n’est conservée qu’une fois.
- Une note qui ne ferait que dire « lui » ou « elle » précise de qui il s’agit à partir de votre message, ou est ignorée.
- La catégorie Travail ou Personnel dépend de la raison : une soirée réservée à votre chorale est personnelle, même si vous en avez parlé à un client. Une note personnelle n’apparaît pas dans le contexte professionnel.
- Jamais de tâche, de promesse ni de réponse. Ce qui est terminé le reste.

Le processus s’exécute en arrière-plan après le premier examen, attend pendant une vérification ou la préparation d’une tâche, respecte les limites de votre forfait comme les autres opérations en arrière-plan et utilise au maximum 8 petits tours par passage. `history_notes: false` dans le fichier de paramètres permet de le désactiver.

## Jusqu’où remonter

Environ un an. Pour modifier ce délai pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Si vous choisissez une période plus longue, la récupération reprend là où elle s’était arrêtée. Si vous choisissez une période plus courte, les données déjà récupérées sont conservées. Sur votre ordinateur, `history_days` dans le fichier de paramètres définit cette durée pour toutes les connexions (0 désactive l’historique, ou `"all"`). Telegram et les autres sources ne récupèrent pas les anciens messages.

**Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années de chaque autre connexion. Une boîte de réception contenant 100 000 e-mails prend environ un jour et demi à traiter et occupe de 0,3 à 1,5 Go sur le disque.

Les messages LinkedIn et X remontent à 90 jours et sont lus très lentement : quelques petites lectures par heure, uniquement pendant la journée, puis aucune lecture pendant une journée si le site bloque l’accès, afin de protéger votre compte (`social_history_days`, 0 désactive cette fonction).
