---
title: Sécurité et confidentialité
area: security
summary: Votre Machine personnelle, des e-mails stockés de façon chiffrée et rien n’est envoyé sans votre accord. Voici l’essentiel, avec des liens pour en savoir plus.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 87c49f7da0fd43db
---
## En bref

- Votre Machine personnelle : si elle est hébergée, elle se trouve dans le cloud de l’UE et vous est réservée. Elle n’est jamais partagée. Vous pouvez aussi l’exécuter sur votre propre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés de façon chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : elle lit et rédige des brouillons, et vous décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Aucune utilisation pour entraîner l’IA : nous n’avons pas d’IA à nous. Votre fournisseur utilise votre compte et applique ses propres conditions.
- Des apprentissages pour l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, sont vérifiés avant d’être envoyés. Voir [Partager les apprentissages](share-learnings.md).
- Des rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et l’endroit où elle s’est produite dans le code. Jamais vos messages, noms ou adresses. Voir [Rapports d’erreur](error-reports.md).
- Comptage de l’utilisation sur une Machine hébergée : chaque jour, le nombre d’actions effectuées (par exemple, les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, ainsi que la vitesse d’ouverture de votre tableau de bord (temps de chargement uniquement, sur téléphone ou ordinateur, dans l’application ou le navigateur).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un seul clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois qu’un membre de notre équipe consulte le rapport ou les journaux de votre Machine hébergée. Les propriétaires et admins de Fleet peuvent les voir sous **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Pouvons-nous les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois avec une autre clé que nous détenons aussi. Cette clé est scellée et ne se trouve jamais dans la sauvegarde.

Les sauvegardes sont une mesure de sécurité. Gardez donc votre propre copie de ce que vous ne pouvez pas perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Passer sur un autre ordinateur](moving.md).

Sur votre propre ordinateur, aucune sauvegarde n’est faite automatiquement et nous n’en avons aucune copie. Votre sauvegarde est un export de **Tout** protégé par une phrase secrète : conservez-le sur un autre disque et importez-le pour restaurer vos données. Vous pouvez aussi sauvegarder chaque nuit votre dossier personnel de façon chiffrée : voir [Bien démarrer](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les réglages par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre pas les connexions et partage moins d’informations. Tout votre historique est conservé, comme avec Standard. L’admin d’une Fleet Travail peut définir la Fleet sur Prudent. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder au tableau de bord d’une Machine hébergée, vous avez besoin d’une clé d’accès, ou de vous connecter avec Google ou Microsoft et de saisir un code d’authentification.

## Connexions

L’article de chaque connexion indique ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez déconnecter n’importe laquelle à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre propre Machine et ne peut pas consulter vos données. Seul le sujet de chaque question est transmis à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## En savoir plus

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut ou ne peut pas voir et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez trouvé un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
