---
title: Récap hebdo
area: weekly
summary: Chaque semaine, le bilan de votre Machine : tâches, promesses, personnes et projets, et ce qu’elle a remarqué. Activé par défaut.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: f8f5e9c29dbbae14
---
## Ce qu’il contient

- À voir : les promesses qu’on vous a faites et qui sont en retard, ainsi que vos propres promesses en retard ou à échéance dans les deux prochaines semaines. Si les objectifs sont activés, un objectif très important sans tâches depuis 3 semaines apparaît aussi, au maximum une fois toutes les deux semaines, et au maximum une fois toutes les six semaines pour le même objectif.
- La semaine prochaine : vos réunions (avec un lien lorsque la préparation est prête), les tâches à échéance et les promesses que d’autres vous ont faites pour la semaine à venir.
- Ce qui a changé : le nombre de tâches qui se sont révélées utiles par rapport à la semaine précédente, la fréquence à laquelle **Faire** était juste du premier coup, les ajustements apportés à votre façon d’écrire et à ses filtres, et le nombre de brouillons envoyés tels quels.
- Pour l’équipe The Machine : les apprentissages à partager, s’il y en a qui vous attendent. Voir [Partager les apprentissages avec l’équipe](share-learnings.md).
- Personnes et projets : les projets qui prennent de l’ampleur ou ralentissent, les nouvelles personnes et celles qui ne donnent plus de nouvelles.
- En coulisses : le nombre de signaux vérifiés cette semaine et le nombre de ceux qui sont encore en attente.
- Sur [Telegram](telegram.md), vous recevez ensuite des choix, chacun dans son propre message : une source très active sans résultats (**Ne plus vérifier** ou **Continuer à vérifier**) et une tâche mise en attente plusieurs fois (**Pas nécessaire**, **Faire** ou **Garder**). Rien ne change tant que vous n’appuyez pas sur un choix.

## Quand et où

Une fois par semaine, le vendredi après 16 h dans votre fuseau horaire, par défaut. Le récap arrive sur [Telegram](telegram.md), ou sous forme de notification intitulée « Votre semaine » depuis l’[application mobile](phone-app.md) et l’application du tableau de bord. Il arrive aussi par e-mail lorsque l’e-mail est activé pour **Récap du matin** dans Paramètres › Notifications. Avec le [mode prudent](security-levels.md), ou si **Texte dans les notifications** est désactivé, il n’arrive pas par e-mail.

## Désactiver le récap

Le récap est activé par défaut. Désactivez-le dans Paramètres › Notifications avec le bouton **Récap hebdo**. Si vous l’avez désactivé, il reste désactivé. Sur votre propre ordinateur, vous pouvez aussi définir `weekly_recap` dans config.json : `enabled` false avec `chosen` true, et, en option, `weekday` (de 1 à 7, le vendredi correspond à 5) et `at` ("16:00"). Voir le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
