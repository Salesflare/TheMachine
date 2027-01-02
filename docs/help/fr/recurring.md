---
title: Tâches récurrentes
area: cards
summary: Des tâches qui reviennent à intervalles réguliers, comme la paie le premier lundi du mois. Une seule tâche ouverte à la fois.
covers: recurring
code: machine/todos/recurring.py, machine/app/recurring.py, dashboard/todos-repeat.js, dashboard/todos-repeat-pick.js
order: 9
keywords: repeat, recurring, every week, every month, workday, business day, routine
translated: 430e3aaeaf04fea6
---
## Créer une tâche

Dans **Nouvelle tâche**, choisissez **Se répète** et une fréquence : **Quotidienne**, **En semaine**, chaque semaine, chaque mois à une date ou un jour de la semaine, comme le premier lundi, ou chaque année. **Personnalisé…** vous permet de décrire la fréquence avec vos propres mots, dans votre langue, par exemple toutes les 2 semaines ou chaque dernier vendredi.

Vous pouvez aussi simplement écrire « traiter la paie le premier lundi du mois » dans Nouvelle tâche ou dans Parler pour créer une tâche récurrente.

« Le 31 de chaque mois » reste fixé au 31. Les mois qui n’en comptent pas, la tâche est prévue le dernier jour.

Les jours ouvrés sont aussi pris en compte : « envoyer les factures le deuxième jour ouvré du mois » ou « clôturer les comptes le dernier jour ouvré du mois ». Un jour ouvré va du lundi au vendredi, hors jours fériés de votre pays.

Si la formulation n’est pas claire, comme « chaque 2e jour ouvrable » (le 2 du mois ou un jour sur deux ?), la tâche conserve tous vos mots et ne se répète pas. Choisissez **Se répète** pour la configurer.

Pour une tâche existante, choisissez **Répéter…** dans **…**, ou écrivez « je dois faire ça chaque semaine » dans son chat. Si c’est The Machine qui effectue le travail à chaque fois, la demande crée plutôt une [routine](routines.md).

## Fonctionnement

La tâche affiche une courte indication, comme « Se répète chaque lundi », ou simplement « Chaque semaine » à côté de son échéance. **Détails** affiche la fréquence complète. Une seule tâche est ouverte à la fois : la suivante apparaît à sa date une fois que celle-ci est terminée ou marquée comme pas nécessaire.

Une tâche manquée ne s’accumule pas. Elle reste ouverte et indique le nombre de dates manquées. Une fois terminée, la suivante apparaît à la prochaine date à partir d’aujourd’hui.

La mettre en attente ne décale que celle-ci. La fréquence reste la même.

Terminée avant son échéance ? Elle compte pour l’échéance en cours, et l’échéance suivante reste prévue pour la période d’après.

Chaque tâche est préparée comme n’importe quelle autre, en tenant compte de la façon dont la précédente s’est passée.

Elle conserve aussi la façon de procéder : les étapes qu’elle a déterminées et vos corrections, pour que la suivante n’ait pas à les refaire. Son chat affiche **Enregistré comment faire la prochaine fois**, avec **Modifier** et **Annuler**. Elle n’envoie jamais rien d’elle-même.

## Modifier ou arrêter la répétition

Dans le chat de la tâche, vous pouvez aussi indiquer une date de fin : « jusqu’au 15 ». Touchez la ligne « Se répète » de la tâche pour choisir une autre fréquence, **Passer celle-ci** (la tâche actuelle est fermée et la suivante apparaît à sa date) ou **Arrêter de répéter**. Vous pouvez aussi écrire « arrêter de répéter » dans son chat. L’arrêt conserve la tâche ouverte. Seules les suivantes n’apparaîtront plus.

## Suggestions

Quand votre Machine apprend que vous faites vous-même quelque chose régulièrement, ou qu’elle voit la même tâche cochée selon un rythme régulier, elle vous demande une fois : **En faire une tâche récurrente ?** **La rendre récurrente** ou **Non merci**.

Elle ne vous le propose que pour une tâche que vous pourriez oublier et cocher une fois terminée, comme **Payer l’aide ménagère**. Une habitude, un trajet domicile-travail, un rendez-vous ou un cours n’en est pas une. Il en va de même des modalités d’un accord, d’un prélèvement ou d’un abonnement renouvelé automatiquement, ou de ce que fait quelqu’un d’autre. Elle ne crée jamais de tâche récurrente d’elle-même et n’envoie jamais rien d’elle-même.
