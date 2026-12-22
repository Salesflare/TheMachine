---
title: Récap hebdo
area: weekly
summary: Chaque semaine, un bilan de votre Machine : tâches, promesses, personnes et projets, et ce qu’elle a remarqué. Activé par défaut.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: 557e58fdf70c3a2e
---
## Ce qu’il contient

- À traiter : les promesses qu’on vous a faites et qui sont en retard, ainsi que vos propres promesses en retard ou à échéance dans les deux prochaines semaines. Si Objectifs est activé, le récap inclut aussi un objectif très important sans tâche prévue dans les 3 prochaines semaines, au plus une fois toutes les deux semaines, et un même objectif au plus une fois toutes les six semaines.
- La semaine prochaine : vos réunions (avec un lien lorsque leur préparation est prête), les tâches à échéance et les promesses que d’autres vous ont faites pour cette période.
- Ce qui a changé : le nombre de tâches qui en valaient la peine par rapport à la semaine précédente, la fréquence à laquelle **Faire** était le bon choix dès le départ, ce qu’elle a ajusté dans votre façon d’écrire et dans ses filtres, et le nombre de brouillons envoyés tels quels.
- Pour l’équipe The Machine : les apprentissages à partager, s’il y en a en attente. Consultez [Partager les apprentissages avec l’équipe](share-learnings.md).
- Personnes et projets : les projets qui s’accélèrent ou ralentissent, les nouvelles personnes et celles qui ne donnent plus de nouvelles.
- En coulisses : le nombre de signaux vérifiés cette semaine et ceux qui sont encore en attente.
- Sur [Telegram](telegram.md), des choix vous sont proposés, chacun dans son propre message : une source très active sans résultat (**Ne plus vérifier** ou **Continuer à vérifier**) et une tâche mise en attente plusieurs fois (**Pas nécessaire**, **Faire** ou **Garder**). Rien ne change tant que vous n’appuyez pas sur un choix.

Si vous cessez de vérifier l’expéditeur d’un système de messagerie, ses rapports de remise ne s’affichent plus dans votre boîte de réception ni parmi vos tâches. Votre Machine repère toujours les [adresses qui rejettent les e-mails](people.md#bounced), afin que les relances puissent utiliser une adresse qui fonctionne.

## Quand et où

Par défaut, une fois par semaine, le vendredi après 16 h dans votre fuseau horaire. Le récap arrive sur [Telegram](telegram.md), ou sous forme de notification intitulée « Votre semaine » dans l’[application mobile](phone-app.md) et l’application du tableau de bord.

## Désactiver le récap

Le récap est activé par défaut. Pour le désactiver, allez dans Paramètres › Notifications et utilisez l’interrupteur **Récap hebdo**. Si vous l’avez désactivé, il reste désactivé. Sur votre propre ordinateur, vous pouvez aussi définir `weekly_recap` dans config.json : `enabled` sur false avec `chosen` sur true, et éventuellement `weekday` (de 1 à 7, le vendredi correspond à 5) et `at` ("16:00"). Consultez le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
