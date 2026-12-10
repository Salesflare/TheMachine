---
title: Règles de partage
area: fleet
summary: Pour chaque Fleet et chaque type de question, définissez ce à quoi votre Machine peut répondre : Me demander d’abord, Toujours ou Jamais, et si les noms peuvent être partagés.
covers:
code: fleet.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: 6e85b33dc1eaebf2
---
## Définir les règles

Décidez de ce que votre Machine communique à votre Fleet. Dans l’onglet **Fleet**, ouvrez **Partage**. Chaque type de question a une règle :

- **Me demander d’abord** : vous voyez chaque question et décidez.
- **Toujours** : votre Machine répond toute seule.
- **Jamais** : elle répond non.
- **Noms** : indiquez si la réponse peut nommer des personnes, par exemple un invité, ou si les noms doivent être omis.

Votre Machine ne partage jamais un e-mail entier ni le sujet de vos réunions. Dans votre Fleet Famille, les **Questions** (comme « Des nouvelles du tapis ? ») sont réglées sur **Me demander d’abord** ou **Jamais**, avec **Toujours** pour une personne à la fois : consultez [Famille](family.md#always-for-one-person). **Différent pour quelqu’un ? Ajoutez une exception** permet de définir une règle pour une personne.

Les règles ne peuvent être modifiées que dans le tableau de bord, jamais depuis un message. Après une restauration que vous avez choisi d’effectuer sans journal auquel la Machine peut se fier, une règle reste sur **Me demander d’abord** jusqu’à ce que vous choisissiez **Garder** ou **Remettre** dans **Sauvegarde**, y compris dans une Fleet Travail.

## Dans une Fleet Travail

Dans une Fleet Travail standard, les règles pour savoir qui connaît qui, le contexte des réunions et la personne qui gère les e-mails partagés ont uniquement les options **Toujours** et **Jamais**. Avec **Toujours**, votre Machine répond uniquement à partir des informations que le [Graph d’équipe](team-graph.md) partage déjà avec votre équipe, et ne nomme que les personnes qu’il partage. Une règle enregistrée sur **Me demander d’abord** fonctionne comme **Toujours**.

Tant que le Graph d’équipe ne partage rien, les règles pour savoir qui connaît qui et pour le contexte des réunions restent aussi sur **Me demander d’abord**, tout comme dans une Fleet prudente. Consultez [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).

## La première fois qu’une personne pose une question

Une question qui nécessite votre intervention arrive sous forme de tâche, avec les options **Partager une fois**, **Toujours partager**, **Refuser** ou **Ne jamais partager**.
