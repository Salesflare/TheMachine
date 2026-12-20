---
title: Historique
area: connections
summary: Par défaut, un an d’anciens e-mails, réunions, chats et pages Notion, ou tout l’historique si vous le choisissez, pour rechercher, lire et mieux connaître vos contacts. Jamais de tâche.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 178f1cc22d06b1fe
---
## Ce qui est conservé

Votre Machine importe environ un an d’anciens e-mails, réunions, pages [Notion](notion.md) et messages WhatsApp, Slack et Teams, ou davantage si vous le choisissez (voir « Jusqu’où remonter », ci-dessous). La recherche les retrouve, y compris par le sens, les fils de discussion les affichent et l’[Agenda](calendar.md) montre les réunions passées.

Chaque connexion dans **Connexions** indique jusqu’où elle remonte, par exemple **Historique : jusqu’à** novembre 2025.

## Ce que cela ajoute à votre Graph

Votre [Graph](graph.md) en tient compte : votre proximité avec les personnes, la date de votre dernier échange, qui connaît qui, ainsi que les personnes et les organisations elles-mêmes. La chronologie d’une personne ou d’une organisation en tient aussi compte, pour que le dernier contact y soit toujours affiché. Les réponses de votre Fleet à la question « qui connaît quelqu’un » s’appuient sur ces données issues des comptes professionnels, selon les mêmes [règles de partage](sharing-rules.md) que pour les nouveaux e-mails.

Les données prises en compte couvrent environ les 13 derniers mois. L’historique plus ancien reste disponible pour la recherche et la lecture.

## Ce que cela ne fait jamais

L’historique seul ne crée jamais de tâche ni de promesse, ne compte jamais comme nouveau, ne lance jamais de vérification et n’alimente jamais un projet. L’historique personnel reste personnel, comme les e-mails personnels.

Un e-mail de plus d’un mois qui n’apparaît que maintenant compte lui aussi comme historique, par exemple un ancien message que vous archivez ou déplacez dans un autre dossier. Les tâches créées auparavant à partir de ces e-mails et que vous n’avez pas touchées sont clôturées une seule fois comme Pas nécessaire, avec la possibilité d’**Annuler** pendant une journée.

En dehors de la recherche par le sens, votre modèle d’IA lit ces données dans les cas suivants :

- dans les résultats d’une recherche, par exemple pour répondre à une question ou traiter une tâche
- dans les e-mails contenant des détails de réservation, pour les [voyages et événements](calendar.md#trips-and-events)
- dans le [briefing de réunion](calendar.md#ready-for-your-meetings) : les notes de réunions précédentes et quelques anciens messages avec les personnes que vous allez rencontrer
- dans les messages que vous avez écrits vous-même, pour apprendre votre façon de travailler, notamment les décisions durables, leurs raisons, les solutions envisagées et les suppositions que vous avez formulées
- si vous ajoutez **Qu’est-ce qui a changé ?** dans les [Routines](routines.md), dans les anciens e-mails et messages de chat qui correspondent aux nouveaux du même côté, Travail ou Personnel

## Quand cela s’exécute

Le traitement commence après le premier examen de vos messages. Pour chaque connexion, il ne commence qu’une fois sa première semaine écoulée, y compris pour une connexion ajoutée plus tard. Il s’exécute lentement en arrière-plan et s’interrompt pendant une vérification ou une synchronisation, si un service lui demande de ralentir ou si votre Machine manque d’espace. Les nouveaux messages sont toujours traités en priorité.

Une fois l’historique d’une boîte mail importé, votre Machine relit une fois les e-mails qu’elle conserve pour en extraire les détails de réservations et de billets. Les anciennes réservations apparaissent ainsi aussi dans les [voyages et événements](calendar.md#trips-and-events). Le traitement est tout aussi lent et s’interrompt pour les mêmes raisons.

Le traitement utilise les accès déjà accordés à chaque connexion. Rien de nouveau à approuver.

## Notes tirées de vos propres messages

Une fois l’historique et les nouveaux messages d’une boîte Gmail importés, votre Machine lit une fois les e-mails que vous avez écrits et retient votre façon de travailler : vos tarifs et conditions, vos préférences et les sujets dont vous vous occupez.

L’analyse des messages Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X et d’autres e-mails, ainsi que de ce que vous écrivez au fil de l’eau, environ une fois par jour, est en cours d’essai : `history_notes_channels` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

Ces éléments apparaissent sous **Apprentissage**, dans **Ce que j’ai appris**, chacun accompagné de l’endroit et de la date où vous l’avez écrit, ainsi que de vos propres mots. Vous pouvez **Modifier** ou **Retirer** n’importe lequel. Un élément retiré ne réapparaît jamais, même si vous le mentionnez de nouveau.

- Seuls vos propres mots sont pris en compte. Ce qu’une autre personne vous a demandé ne décrit pas votre façon de travailler, pas plus qu’une réaction, une citation ou un transfert.
- Seuls les éléments durables sont retenus : « Je ne prends jamais d’appels avant 10 h » est conservé, mais pas « envoie-le demain ».
- Ce que vous dites à un client reste associé à ce client. Seuls les éléments que vous avez communiqués à vos propres collègues, et à personne d’autre, s’appliquent à tout le monde.
- Ce que vous dites sur vous-même, votre produit ou votre maison est conservé comme vous l’avez dit, dans « Ce que j’ai appris », jamais sous le nom de la personne à qui vous l’avez dit. Sa page ne liste que les informations qui la concernent, comme son tarif ou sa commande, que vous avez mentionnée en la nommant.
- L’analyse porte sur ce que votre Machine possède déjà. Aucune donnée n’est demandée à Slack, WhatsApp ou à un autre service.
- Ce que vous avez dit à un client reste associé à ce client, sur sa page Graph. Un élément ne s’applique à tout le monde que si vous l’avez communiqué uniquement à vos propres collègues, par e-mail ou dans un message direct. Les discussions de groupe et les canaux Slack ne créent jamais de règle générale. Plusieurs personnes chez un même client comptent toujours comme un seul client. Une offre destinée à un client reste associée à ce client, même si vous en avez parlé à un collègue. Dans les autres discussions de groupe, seuls les éléments qui concernent une personne précise sont conservés, par exemple qui s’occupe d’une tâche.
- Si un message plus récent de votre part modifie un élément, le plus récent l’emporte et l’élément remplacé disparaît de « Ce que j’ai appris ». Vous pouvez **Annuler** cette modification sous **Modifications**. Un ancien message qui arrive plus tard ne remplace jamais un élément plus récent.
- Chaque connexion est traitée séparément, quelle que soit la langue dans laquelle vous écrivez.
- Une même règle écrite deux fois, formulée différemment ou sous deux angles, ou répartie en plusieurs éléments (un objectif et sa cible), n’est conservée qu’une seule fois.
- Si une note ne permettrait de désigner quelqu’un que par « il » ou « elle », la personne est identifiée à partir de votre message, ou la note est ignorée.
- Le classement entre Travail et Personnel dépend de la raison : une soirée réservée à votre chorale est personnelle, même si vous l’avez dit à un client. Une note personnelle reste en dehors du travail.
- Jamais de tâche, de promesse ou de réponse. Ce qui est terminé le reste.

Le traitement s’exécute en arrière-plan après le premier examen. Il attend qu’une vérification ou qu’une tâche soit en préparation, respecte les limites de votre forfait comme les autres opérations en arrière-plan et utilise au maximum 8 petites étapes par passage. `history_notes: false` dans le fichier de paramètres le désactive.

## Jusqu’où remonter

Environ un an. Pour modifier cette période pour une connexion, ouvrez sa fiche dans **Connexions**, puis **Détails**, et choisissez **Historique** : **Désactivé**, **1 an**, **2 ans** ou **Tout**. Pour remonter plus loin, le traitement reprend là où il s’était arrêté. Pour une période plus courte, les données déjà importées sont conservées. Sur votre propre ordinateur, `history_days` dans le fichier de paramètres définit cette période pour toutes les connexions (0 la désactive, ou `"all"`). Telegram et les autres sources n’importent pas d’historique plus ancien.

L’option **Tout** remonte aussi loin que le permet la source, au même rythme lent, après les nouveaux messages et après la première ou les deux premières années de l’historique de chaque autre connexion. Une boîte mail contenant 100 000 e-mails prend environ un jour et demi à traiter et occupe de 0,3 à 1,5 Go sur le disque.

Les messages LinkedIn et X remontent à 90 jours et sont lus très lentement : quelques petites lectures par heure, uniquement en journée, et aucune pendant une journée si le site s’y oppose, pour protéger votre compte (`social_history_days`, 0 désactive cette option).
