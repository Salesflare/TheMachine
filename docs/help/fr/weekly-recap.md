---
title: Récap hebdo
area: weekly
summary: Chaque semaine, le bilan de votre Machine : tâches, promesses, personnes, projets et ce qu’elle a remarqué. Activé par défaut.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: fc1426c5d6d0ef50
---
## Ce qu’il contient

- À traiter : les promesses qu’on vous a faites et qui sont en retard, ainsi que vos propres promesses en retard ou à échéance dans les deux prochaines semaines. Si Goals est activé, un objectif très important sans tâche depuis 3 semaines s’affiche aussi, au plus une fois toutes les deux semaines et pour un même objectif au plus une fois toutes les six semaines.
- La semaine prochaine : vos réunions (avec un lien quand la préparation est prête), les tâches à échéance et les promesses que d’autres ont faites pour cette période.
- Ce qui a changé : le nombre de tâches qui en valaient la peine par rapport à la semaine précédente, la fréquence à laquelle **Faire** était le bon choix dès la première fois, les ajustements apportés à votre façon d’écrire et à ses filtres, ainsi que le nombre de brouillons envoyés tels quels.
- Pour l’équipe The Machine : les apprentissages à partager qui vous attendent, le cas échéant. Consultez [Partager les apprentissages avec l’équipe](share-learnings.md).
- Personnes et projets : les projets qui s’accélèrent ou ralentissent, les nouvelles personnes et celles qui ne donnent plus de nouvelles.
- En coulisses : le nombre de signaux vérifiés cette semaine et le nombre de ceux qui sont encore en attente.
- Sur [Telegram](telegram.md), les choix suivants sont proposés, chacun dans son propre message : une source très active sans résultat (**Ne plus vérifier** ou **Continuer à vérifier**) et une tâche mise en attente plusieurs fois (**Pas nécessaire**, **Faire** ou **Garder**). Rien ne change avant que vous appuyiez sur un choix.

Si vous arrêtez de vérifier l’expéditeur d’un système de messagerie, ses rapports de remise restent hors de votre boîte de réception et de vos tâches. Votre Machine repère toujours les [adresses ayant généré un avis de non-remise](people.md#bounced), pour que les suivis puissent utiliser une adresse valide.

## Quand et où

Une fois par semaine, le vendredi après 16 h dans votre fuseau horaire par défaut. Le récap est envoyé sur [Telegram](telegram.md), ou sous forme de notification intitulée « Votre semaine » depuis l’[application mobile](phone-app.md) et l’application du tableau de bord. Il est aussi envoyé par e-mail si l’envoi par e-mail est activé pour **Récap du matin** dans Paramètres › Notifications. Avec le niveau [Prudent](security-levels.md), ou si **Texte dans les notifications** est désactivé, vous ne le recevez pas par e-mail.

## Désactivation

Cette option est activée par défaut. Désactivez-la avec l’interrupteur **Récap hebdo** dans Paramètres › Notifications. Si vous l’avez désactivée, elle reste désactivée. Sur votre propre ordinateur, vous pouvez aussi définir `weekly_recap` dans config.json : `enabled` à false avec `chosen` à true, et éventuellement `weekday` (de 1 à 7, le vendredi correspond à 5) et `at` ("16:00"). Consultez le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
