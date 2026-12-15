---
title: Aucune nouvelle tâche
area: troubleshooting
summary: Les vérifications sont désactivées, en attente ou arrêtées par la limite d’utilisation de votre modèle. Voici comment le savoir et quoi faire.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, model_budget.py, machine/app/ahead_hold.py
order: 3
translated: 8278a00d7cf9890a
---
Les tâches viennent des vérifications : votre Machine examine ce qui est arrivé au cours des quelque 15 dernières minutes.

## Vous venez de vous inscrire

Sur une nouvelle Machine hébergée, les vérifications démarrent automatiquement une fois votre IA et votre messagerie connectées. La page Tâches affiche une barre de progression pendant la première vérification, sans compteur tant que la lecture n’a pas commencé. Une fois la durée estimée connue, elle indique environ combien de temps cela prendra : « Premières tâches dans environ 2 min ». Si une étape manque, **Vous attend** indique laquelle, par exemple **Connecter vos e-mails**, avec un lien vers cette étape.

Pendant la lecture, la page Tâches indique la progression (« 20 messages lus sur 132. Lecture des 40 suivants… »), quelques personnes et organisations repérées, ainsi que votre première tâche dès qu’elle est prête. Le nombre indique les messages dont la lecture est terminée ; la barre continue d’avancer pendant la lecture des suivants. Les noms viennent de vos e-mails et vous seul les voyez.

Si la première vérification ne trouve rien pour vous, elle indique ce qu’elle a lu et propose les prochaines étapes, par exemple connecter un service qui vous envoie souvent des e-mails ou demander ce qui a changé cette semaine.

## Les vérifications sont désactivées

En haut de la page Tâches, le message indique : « Les vérifications sont désactivées, aucune tâche n’arrivera pour le moment. » Sur une Machine hébergée, appuyez sur **Activer les vérifications**. Sur votre propre ordinateur, exécutez `./install.sh --activate`.

## La limite de votre modèle

Pour garder de la marge pour vos propres chats, les vérifications se mettent en pause lorsqu’elles atteignent environ 65 % de la limite de 5 heures de votre forfait d’IA et 90 % de sa limite hebdomadaire. Si vous avez un modèle de secours associé à un autre forfait, les vérifications n’attendent pas. Consultez [Modèle](model.md).

Pendant l’attente des vérifications, le haut du tableau de bord indique jusqu’à quelle heure, par exemple : « Les vérifications attendent jusqu’à 07:15 pour préserver votre quota hebdomadaire ChatGPT. » **Vérifier maintenant** en lance une quand même. Vos limites sont affichées dans **Paramètres**, **Modèle**.

Rien n’est perdu : les messages reçus sont vérifiés dès que possible. Après une longue attente, les messages récents de personnes sont traités en premier, et une partie de chaque vérification sert à remonter les plus anciens.

Tant que le rattrapage n’est pas terminé, les nouvelles tâches arrivent sans brouillon, afin que votre forfait serve d’abord à traiter vos messages. Les brouillons arrivent ensuite, et les tâches urgentes n’attendent pas. Appuyez sur **Faire** pour obtenir un brouillon tout de suite.

## La nuit

De 00:00 à 06:30, les vérifications sont en pause et les nouveaux messages attendent. Ils sont vérifiés ensemble à 06:30, avant votre résumé du matin. **Vérifications** indique : « En pause pour la nuit, rattrapage à 06:30 ». Utilisez l’application, écrivez dans le chat ou appuyez sur une tâche pour relancer les vérifications. Elles continuent jusqu’à ce que vous vous absentiez pendant une heure. **Vérifier maintenant** lance une vérification immédiatement.

## Une exécution a échoué

**Exécutions récentes**, sous **Connexions**, **Vérifications**, affiche chaque exécution. En cas d’échec, une nouvelle tentative est lancée automatiquement. Si votre IA cesse de répondre, par exemple parce que sa session a expiré, reconnectez-vous dans **Paramètres**, **Modèle** : les vérifications reprennent aussitôt.

Une exécution interrompue par la limite d’utilisation de votre forfait d’IA affiche **La limite d’utilisation de l’IA a été atteinte.** ainsi que l’heure à laquelle elle sera réinitialisée. Il s’agit d’une pause, pas d’un échec : les messages attendent et seront vérifiés après la réinitialisation. Rien n’est envoyé aux [rapports d’erreur](error-reports.md).

## Mis de côté

Quand une vérification reporte deux fois un message, celui-ci est mis de côté. **Connexions**, **Vérifications** indique combien il y en a, et **Mis de côté** les affiche.

Un message qui fait échouer toutes les vérifications alors que votre IA fonctionne est mis de côté de la même façon, afin que le reste puisse être vérifié.

Un message envoyé par une personne qui vous écrit, une personne que vous connaissez ou un client fait l’objet d’une nouvelle vérification environ 3 jours après sa réception. Cette vérification crée une tâche ou clôt le message. Ce que vous avez écarté ou mis en attente le reste.
