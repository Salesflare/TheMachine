---
title: Aucune nouvelle tâche
area: troubleshooting
summary: Les vérifications sont désactivées, en attente ou arrêtées parce que votre modèle a atteint sa limite d’utilisation. Voici comment le savoir et quoi faire.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, machine/models/budget.py, machine/app/ahead_hold.py
order: 3
translated: 738650342d89de5b
---
Les tâches viennent des vérifications : votre Machine examine ce qui arrive dans un délai d’environ 15 minutes.

## Vous venez de vous inscrire

Sur une nouvelle Machine hébergée, les vérifications démarrent automatiquement dès que votre IA et vos e-mails sont connectés. La page Tâches affiche une barre de progression pendant le premier passage, sans indiquer de nombre avant le début de la lecture. Une fois la durée estimée connue, elle indique environ combien de temps cela prendra : « Premières tâches dans environ 2 min. » S’il manque une étape, **Vous attend** indique laquelle, par exemple **Connecter vos e-mails**, avec un lien vers cette étape.

Pendant la lecture, la page Tâches indique la progression (« 20 messages lus sur 132. Lecture des 40 suivants… »), quelques personnes et organisations trouvées, et affiche votre première tâche dès qu’elle est prête. Le nombre correspond aux messages dont la lecture est terminée ; la barre continue d’avancer pendant la lecture des suivants. Les noms viennent de vos e-mails, et vous seul pouvez les voir.

Si la première vérification ne trouve rien pour vous, elle indique ce qu’elle a lu et propose des pistes, comme connecter un service qui vous envoie souvent des e-mails ou demander ce qui a changé cette semaine. En attendant votre première tâche, ce message reste affiché pendant une semaine au maximum et indique le nombre de messages déjà lus.

Si moins de trois tâches ressortent de la semaine écoulée, la première vérification se poursuit directement avec vos e-mails du mois précédent, une seule fois. Elle en lit jusqu’à 40 : des questions auxquelles vous n’avez jamais répondu, ainsi que des factures et des réservations dont la date est encore à venir. La page Tâches l’indique pendant la vérification. Une tâche issue de ces e-mails indique depuis combien de temps elle a été rédigée. Si [Historique](history.md) est désactivé pour une boîte mail, celle-ci n’est pas prise en compte.

## Les vérifications sont désactivées

En haut de la page Tâches, le message indique : « Les vérifications sont désactivées. Aucune tâche n’arrive pour l’instant. » Sur une Machine hébergée, sélectionnez **Activer les vérifications**. Sur votre ordinateur, exécutez `./install.sh --activate`.

## La limite de votre modèle

Pour garder de la marge pour vos chats, les vérifications se mettent en pause à environ 65 % de la limite de 5 heures de votre forfait d’IA et à 90 % de sa limite hebdomadaire. Si vous avez un modèle de secours sur un autre forfait, les vérifications n’attendent pas. Consultez [Modèle](model.md).

Pendant l’attente des vérifications, le haut du tableau de bord indique jusqu’à quand, par exemple : « Les vérifications attendent jusqu’à 07:15 pour préserver votre quota hebdomadaire ChatGPT. » **Vérifier maintenant** en lance une quand même. Dans **Paramètres**, **Modèle** affiche vos limites.

Rien n’est perdu : les nouveaux éléments sont vérifiés dès que possible. Après une longue attente, les messages récents de personnes sont traités en premier, et une partie de chaque vérification porte sur les plus anciens.

Jusqu’à ce que les vérifications aient rattrapé leur retard, les nouvelles tâches arrivent sans brouillon, afin que votre forfait soit d’abord consacré à vos messages. Les brouillons suivent ensuite, et les tâches urgentes n’attendent pas. Sélectionnez **Faire** pour en obtenir un tout de suite.

## La nuit

De 00:00 à 06:30, les vérifications sont en pause et les nouveaux messages attendent. Ils sont vérifiés ensemble à 06:30, avant votre récapitulatif du matin. **Vérifications** indique : « En pause pour la nuit. Rattrapage à 06:30. » Utilisez l’application, écrivez dans un chat ou sélectionnez une tâche pour relancer les vérifications. Elles continuent jusqu’à ce que vous soyez inactif depuis une heure. **Vérifier maintenant** lance une vérification immédiatement.

## Une exécution a échoué

**Exécutions récentes**, sous **Connexions**, **Vérifications**, affiche chaque exécution. Une exécution échouée est relancée automatiquement. Si votre IA cesse de répondre, par exemple parce que votre session a expiré, reconnectez-vous dans **Paramètres**, **Modèle** : les vérifications reprennent aussitôt.

Une exécution interrompue parce que votre forfait d’IA a atteint sa limite d’utilisation indique **La limite d’utilisation de l’IA est atteinte.** et précise quand elle sera réinitialisée. Il s’agit d’une pause, pas d’un échec : les messages attendent et seront vérifiés après la réinitialisation. Rien n’est envoyé dans les [rapports d’erreur](error-reports.md).

## Mis de côté

Lorsqu’une vérification reporte deux fois un message, celui-ci est mis de côté. **Connexions**, **Vérifications** indique combien il y en a, et **Mis de côté** les répertorie.

Un message qui fait échouer toutes les vérifications alors que votre IA fonctionne est mis de côté de la même façon, pour que le reste puisse être vérifié.

Un message envoyé par une personne qui vous écrit, une personne que vous connaissez ou un client est vérifié une dernière fois environ 3 jours après sa réception. Cette vérification crée une tâche ou clôt le message. Ce que vous avez écarté ou mis en attente le reste.
