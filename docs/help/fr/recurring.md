---
title: Tâches récurrentes
area: cards
summary: Des tâches qui reviennent à intervalles réguliers, comme la paie le premier lundi du mois. Une seule tâche ouverte à la fois.
covers: recurring
code: recurring.py, machine/app/recurring.py, dashboard/todos-repeat.js, dashboard/todos-repeat-pick.js
order: 9
keywords: repeat, recurring, every week, every month, workday, business day, routine
translated: f2e10a0b16a5e0d1
---
## En créer une

Dans **Nouvelle tâche**, choisissez **Répéter**, puis un rythme : **Quotidienne**, **En semaine**, chaque semaine, chaque mois à une date ou un jour de la semaine comme le premier lundi, ou chaque année. **Personnalisé…** vous permet de décrire le rythme avec vos propres mots, dans votre langue, par exemple toutes les 2 semaines ou chaque dernier vendredi.

Vous pouvez aussi simplement dire : « payer les salaires chaque premier lundi du mois » dans Nouvelle tâche ou dans Talk pour créer une tâche récurrente.

Les jours ouvrés sont aussi pris en compte : « envoyer les factures le deuxième jour ouvré du mois » ou « clôturer les comptes le dernier jour ouvré du mois ». Un jour ouvré est un jour du lundi au vendredi, hors jours fériés de votre pays.

Si la formulation n’est pas claire, comme « chaque 2e jour ouvrable » (le 2 du mois ou un jour sur deux ?), la tâche conserve tous vos mots sans se répéter. Choisissez **Répéter** pour définir le rythme.

Pour une tâche existante, choisissez **Répéter…** sous **…**, ou dites « répète cette tâche chaque semaine » dans son chat.

## Fonctionnement

La tâche affiche une courte indication, comme « Répétition chaque lundi », ou simplement « Chaque semaine » à côté de son échéance. **Détails** affiche le rythme complet. Une seule tâche est ouverte à la fois : la suivante apparaît à la date prévue une fois que celle-ci est terminée ou marquée comme pas nécessaire.

Une tâche manquée ne s’accumule pas. Elle reste ouverte et indique le nombre de dates manquées. Une fois terminée, la suivante apparaît à la prochaine date prévue à partir d’aujourd’hui.

Reporter une tâche ne décale que celle-ci. Le rythme reste le même.

Vous la terminez avant sa date ? Elle compte pour l’échéance actuelle, et la date suivante reste prévue pour la période d’après.

Chaque tâche est préparée comme n’importe quelle autre, en tenant compte de la façon dont la précédente s’est déroulée.

Elle conserve aussi la façon de la réaliser : les étapes qu’elle a définies et vos corrections, pour que la suivante n’ait pas à les refaire. Son chat affiche **Enregistré comment faire la prochaine fois**, avec **Modifier** et **Annuler**. Rien n’est jamais envoyé automatiquement.

## Modifier ou arrêter

Touchez la ligne « Répéter » de la tâche pour choisir un autre rythme, **Passer celle-ci** (la tâche actuelle est clôturée et la suivante apparaît à sa date prévue) ou **Arrêter de répéter**. Vous pouvez aussi dire « arrête de répéter » dans son chat. Si vous arrêtez la répétition, la tâche ouverte reste en place, mais les suivantes n’apparaissent pas.

## Suggestions

Quand votre Machine apprend que vous effectuez vous-même une tâche à intervalles réguliers, ou constate que vous terminez la même tâche selon un rythme régulier, elle vous le propose une fois : **En faire une tâche récurrente ?** Choisissez **La rendre récurrente** ou **Non merci**. Elle ne suggère jamais les conditions d’un contrat, un débit ou un abonnement qui se renouvelle automatiquement, ni les tâches effectuées par quelqu’un d’autre. Elle ne crée jamais de tâche récurrente automatiquement, et rien n’est envoyé automatiquement.
