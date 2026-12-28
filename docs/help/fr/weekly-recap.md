---
title: Récap hebdo
area: weekly
summary: Une fois par semaine, un bref résumé de votre semaine, de ce qui vous attend et de la suite. Activé par défaut.
covers: weekly-recap
code: assistant.py, machine/app/recap_week.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: ef5cc184e6ef7bd7
---
## Ce qu’il contient

Un message court, à lire en 20 secondes :

- Une ligne sur votre semaine : le nombre de tâches terminées, ou si la semaine a été calme, chargée ou si c’était votre première semaine. Après une semaine d’absence, le message indique combien de tâches peuvent attendre et combien ne le peuvent pas. Si une source s’est arrêtée, il précise depuis quand rien de nouveau n’est arrivé.
- **Vous attend** : trois éléments au maximum. D’abord, une source à laquelle vous reconnecter, puis vos promesses et les échéances, puis ce que les autres vous doivent et ce qui est prêt à recevoir votre accord. Si les objectifs sont activés, le récap peut aussi signaler un objectif très important qui n’a reçu aucune tâche depuis trois semaines.
- **La semaine prochaine** : trois éléments au maximum, en commençant par ceux qui ont une tâche ou une date, puis vos réunions avec d’autres personnes.

Une semaine calme tient en deux lignes.

## Toute la semaine

Touchez **Voir toute la semaine**, ou la notification, pour ouvrir Votre semaine dans le tableau de bord. En plus des éléments du message, vous y trouverez :

- Ce qui d’autre vous attend et ce qui est prévu pour la semaine prochaine.
- Les projets qui ont gagné en activité et les nouvelles personnes que vous connaissez par leur nom.
- **Toujours utile ?** : une source active qui n’a généré aucune tâche (**Ne plus vérifier** ou **Continuer à vérifier**) et une tâche que vous avez mise en attente plusieurs fois (**Pas nécessaire**, **Faire** ou **Garder**). Rien ne change tant que vous n’avez pas choisi. **Annuler** permet de recommencer à vérifier une source.
- Pour l’équipe The Machine : les apprentissages à partager, s’il y en a en attente. Consultez [Partager les apprentissages avec l’équipe](share-learnings.md).

Si vous cessez de vérifier l’expéditeur d’un système de messagerie, ses rapports de remise ne s’affichent plus dans votre boîte de réception ni parmi vos tâches. Votre Machine repère toujours les [adresses qui rejettent les e-mails](people.md#bounced), afin que les relances puissent utiliser une adresse qui fonctionne.

## Quand et où

Une fois par semaine, par défaut le vendredi après 16 h dans votre fuseau horaire, et pas le jour où vous configurez The Machine. Le récap arrive sur [Telegram](telegram.md) ou sous forme de notification intitulée « Votre semaine » dans l’[application pour téléphone](phone-app.md) et l’application du tableau de bord. Si le texte des notifications est désactivé, la notification indique simplement que votre semaine est disponible.

Votre Machine compte les types de lignes que vous ouvrez pendant quatre semaines pour afficher d’abord celles qui vous sont utiles. Ces comptes restent sur votre Machine et n’indiquent pas de quelle ligne il s’agissait.

## Désactiver le récap

Le récap est activé par défaut. Pour le désactiver, allez dans Paramètres › Notifications et utilisez l’interrupteur **Récap hebdo**. Si vous l’avez désactivé, il reste désactivé. Sur votre propre ordinateur, vous pouvez aussi définir `weekly_recap` dans config.json : `enabled` sur false avec `chosen` sur true, et éventuellement `weekday` (de 1 à 7, le vendredi correspond à 5) et `at` ("16:00"). Consultez le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
