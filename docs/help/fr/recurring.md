---
title: Tâches récurrentes
area: cards
summary: Des tâches qui reviennent à intervalles réguliers, comme la paie le premier lundi du mois. Une seule tâche ouverte à la fois.
covers: recurring
code: recurring.py, machine/app/recurring.py, dashboard/todos-repeat.js, dashboard/todos-repeat-pick.js
order: 9
keywords: repeat, recurring, every week, every month, workday, business day, routine
translated: f2d81361ec4bb1b0
---
## En créer une

Dans **Nouvelle tâche**, choisissez **Répéter** et une fréquence : **Quotidienne**, **En semaine**, chaque semaine, chaque mois à une date précise ou un jour donné, comme le premier lundi, ou chaque année. **Personnalisé…** vous permet d’utiliser vos propres mots, dans votre langue, par exemple « toutes les 2 semaines » ou « chaque dernier vendredi ».

Vous pouvez aussi simplement le demander : « verse la paie le premier lundi de chaque mois », dans Nouvelle tâche ou dans le chat, pour créer une tâche récurrente.

Les jours ouvrés sont aussi pris en compte : « envoie les factures le deuxième jour ouvré de chaque mois » ou « clôture les comptes le dernier jour ouvré du mois ». Un jour ouvré va du lundi au vendredi, hors jours fériés de votre pays.

Si la demande n’est pas claire, par exemple « le 2e jour ouvrable » (le 2 du mois ou un jour sur deux ?), la tâche conserve vos mots et ne se répète pas. Choisissez **Répéter** pour la configurer.

Pour une tâche existante, choisissez **Répéter…** sous **…**, ou dites « je dois faire ça chaque semaine » dans son chat. Si c’est The Machine qui effectue le travail à chaque fois, votre demande crée plutôt une [routine](routines.md).

## Comment les répétitions fonctionnent

La tâche affiche une courte indication, comme « Se répète chaque lundi », ou simplement « Chaque semaine » à côté de sa date d’échéance. **Détails** affiche la fréquence complète. Une seule tâche est ouverte à la fois : la suivante apparaît à sa date, une fois que celle-ci est terminée ou marquée comme pas nécessaire.

Une tâche manquée ne s’accumule pas. Elle reste ouverte et indique le nombre de dates manquées. Quand vous la terminez, la suivante apparaît à la prochaine date prévue à partir d’aujourd’hui.

Reporter une tâche ne décale que celle-ci. La fréquence reste la même.

Vous la terminez avant sa date ? Elle compte pour l’échéance en cours, et la date suivante reste prévue pour la période d’après.

Chaque tâche est préparée comme n’importe quelle tâche, en tenant compte de la façon dont la précédente s’est déroulée.

La façon de procéder est également conservée : les étapes définies et vos corrections, pour que la tâche suivante n’ait pas à les refaire. Son chat indique **Enregistré comment faire la prochaine fois**, avec les options **Modifier** et **Annuler**. Rien n’est jamais envoyé automatiquement.

## Modifier ou arrêter les répétitions

Dans son chat, vous pouvez aussi indiquer une date de fin : « jusqu’au 15 ». Touchez la ligne « Répéter » de la tâche pour choisir une autre fréquence, **Passer celle-ci** (la tâche en cours est clôturée et la suivante apparaît à sa date) ou **Arrêter de répéter**. Vous pouvez aussi écrire « Arrêter de répéter » dans son chat. L’arrêt conserve la tâche ouverte, mais les suivantes n’apparaissent plus.

## Suggestions

Quand votre Machine remarque que vous faites régulièrement quelque chose vous-même, ou qu’une même tâche est terminée selon un rythme régulier, elle vous le propose une fois : **En faire une tâche récurrente ?** Choisissez **La rendre récurrente** ou **Non merci**. Les conditions d’un accord, les prélèvements ou abonnements qui se renouvellent automatiquement, ainsi que les tâches effectuées par quelqu’un d’autre ne sont jamais proposés. The Machine ne crée jamais de tâche récurrente de son propre chef et n’envoie rien automatiquement.
