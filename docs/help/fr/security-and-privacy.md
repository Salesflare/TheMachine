---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, des e-mails stockés chiffrés et rien qui soit envoyé sans votre accord. L’essentiel, avec des liens.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 05bbc8a2f16d036d
---
## En bref

- Votre Machine : une Machine hébergée fonctionne dans le cloud de l’UE, rien que pour vous, et n’est jamais partagée. Vous pouvez aussi l’exécuter sur votre propre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés chiffrés et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : votre Machine lit et rédige des brouillons, et vous décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Vos données ne servent pas à entraîner l’IA : nous n’avons pas notre propre IA. Votre fournisseur fonctionne avec votre compte et selon ses conditions.
- Apprentissages partagés avec l’équipe, sauf si vous désactivez cette option : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant leur envoi. Voir [Partager les apprentissages](share-learnings.md).
- Rapports d’erreur, sauf si vous désactivez cette option : en cas de problème, le type d’erreur et l’endroit dans le code. Jamais vos messages, noms ou adresses. Voir [Rapports d’erreur](error-reports.md).
- Statistiques d’utilisation sur une Machine hébergée : le nombre quotidien de vos actions, comme les tâches ouvertes ou les e-mails envoyés, jamais leur contenu, ainsi que la vitesse d’ouverture de votre tableau de bord (temps de chargement uniquement, sur téléphone ou ordinateur, dans l’application ou le navigateur).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois qu’un membre de notre équipe consulte le rapport de votre Machine hébergée ou ses journaux. Les propriétaires et administrateurs de Fleet le voient sous **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure, aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées quand votre Machine l’est.

Pouvons-nous les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois, avec une deuxième clé que nous détenons également, conservée séparément et jamais incluse dans la sauvegarde.

Pour détenir aussi votre propre clé, utilisez **Créer une clé de récupération** sous **Sauvegarde**, dans **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois : nous ne la voyons donc jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans nous.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie personnelle de ce que vous ne pouvez pas perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Passer sur un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée sur un autre disque ou un serveur de votre choix. Nous n’en conservons aucune copie. Une clé de récupération s’affiche une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Une restauration ne réactive jamais ce qui a été désactivé après la sauvegarde. Les éléments tels qu’ils étaient dans la sauvegarde sont listés sous **Sauvegarde**, avec leur nom : choisissez **Garder** ou **Remettre** pour chacun.

Vous pouvez aussi exporter **Tout** avec une phrase secrète : conservez le fichier sur un autre disque, puis importez-le pour restaurer vos données. Voir [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les réglages par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre pas les connexions et partage moins de données. Tout votre historique est conservé, comme avec Standard. L’administrateur d’une Fleet Travail peut régler la Fleet sur Prudent. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder au tableau de bord d’une Machine hébergée, utilisez une clé d’accès ou connectez-vous avec Google ou Microsoft, puis saisissez un code d’authentification.

## Connexions

L’article de chaque connexion indique ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez déconnecter n’importe laquelle à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre propre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est transmis à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## Pour en savoir plus

- [Sécurité](/security) : comment le système est conçu, ce que notre équipe peut ou ne peut pas voir et comment nous recherchons les failles.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez trouvé un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
