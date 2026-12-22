---
title: Règles de partage
area: fleet
summary: Ce que votre Machine peut répondre, par Fleet et par type de question. Choisissez Me demander d’abord, Toujours ou Jamais, et indiquez si les noms peuvent être partagés.
covers:
code: machine/fleet/core.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: c280dbcaca274aa8
---
## Les définir

Décidez ce que votre Machine communique à votre Fleet. Dans l’onglet **Fleet**, ouvrez **Partage**. Chaque type de question a une règle :

- **Me demander d’abord** : vous voyez chaque question et décidez.
- **Toujours** : votre Machine répond toute seule.
- **Jamais** : elle refuse.
- **Noms** : indique si la réponse peut préciser de qui il s’agit, par exemple en donnant le nom d’un invité, ou si elle doit omettre les noms.

Elle ne partage jamais un e-mail entier ni le sujet de vos réunions. Dans votre Fleet Famille, les **Questions** (par exemple « Des nouvelles du tapis ? ») sont réglées sur Me demander d’abord ou Jamais, avec **Toujours** pour une personne à la fois : consultez [Famille](family.md#always-for-one-person). **Différent pour quelqu’un ? Ajoutez une exception** permet de définir une règle pour une personne.

Les règles ne peuvent être modifiées que depuis le tableau de bord, jamais depuis un message. Après une restauration que vous choisissez d’utiliser sans journal fiable pour la Machine, une règle reste sur **Me demander d’abord** jusqu’à ce que vous la **Garder** ou la **Remettre** dans **Sauvegarde**, y compris dans une Fleet Travail.

## Dans une Fleet Travail

Dans une Fleet Travail standard, les règles concernant les personnes qui se connaissent, le contexte des réunions et la personne qui gère les e-mails partagés proposent uniquement **Toujours** et **Jamais**. **Toujours** signifie que la réponse utilise uniquement les informations que le [Graph d’équipe](team-graph.md) partage déjà avec votre équipe, et ne nomme que les personnes qu’il partage. Une règle enregistrée sur **Me demander d’abord** fonctionne comme **Toujours**.

Tant que le Graph d’équipe ne partage pas d’informations, les règles concernant les personnes qui se connaissent et le contexte des réunions restent aussi sur **Me demander d’abord**. C’est également le cas dans une Fleet prudente. Consultez [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).

## La première fois qu’une personne pose une question

Une question qui nécessite votre intervention arrive sous forme de tâche, avec les choix **Partager une fois**, **Toujours partager**, **Refuser** ou **Ne jamais partager**.
