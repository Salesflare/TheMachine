---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, vos e-mails chiffrés et rien n’est envoyé sans votre accord. L’essentiel, avec des liens.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6698377d777a5338
---
## En bref

- Votre propre Machine : une Machine hébergée fonctionne dans le cloud de l’UE, rien que pour vous, et n’est jamais partagée. Vous pouvez aussi l’utiliser sur votre propre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés sous forme chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : votre assistante lit et rédige des brouillons, et vous décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Aucune utilisation pour entraîner l’IA : nous n’avons pas notre propre IA. Votre fournisseur agit depuis votre compte et selon ses conditions.
- Les apprentissages destinés à l’équipe sont activés, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, sont vérifiés avant d’être transmis. Voir [Partager les apprentissages](share-learnings.md).
- Les rapports d’erreur sont activés, sauf si vous les désactivez : en cas de problème, le type d’erreur et l’endroit du code concerné sont indiqués. Jamais vos messages, vos noms ou vos adresses. Voir [Rapports d’erreur](error-reports.md).
- Sur une Machine hébergée, les statistiques d’utilisation indiquent chaque jour ce que vous avez fait (par exemple, les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, ainsi que la vitesse d’ouverture de votre tableau de bord (temps de chargement uniquement, sur téléphone ou ordinateur, dans l’app ou le navigateur).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois qu’un membre de notre équipe consulte le rapport de votre Machine hébergée ou ses journaux. Les propriétaires et administrateurs de Fleet peuvent consulter ces accès sous **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières sauvegardes hebdomadaires et les 3 dernières sauvegardes mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Pouvons-nous les ouvrir ? Oui, pour restaurer une Machine en panne : nous conservons la clé séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois à l’aide d’une deuxième clé que nous conservons également, scellée et jamais incluse dans la sauvegarde.

Pour avoir aussi votre propre clé, utilisez **Créer une clé de récupération** sous **Sauvegarde**, dans **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, donc nous ne la voyons jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans nous.

Les sauvegardes sont un filet de sécurité. Gardez donc votre propre copie de ce que vous ne pouvez pas vous permettre de perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Passer sur un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée vers un autre disque ou un serveur de votre choix, et nous n’en conservons aucune copie. Une clé de récupération s’affiche une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Une restauration ne réactive jamais ce qui a été désactivé après la sauvegarde. Si elle ne peut pas déterminer ce qui a changé depuis la sauvegarde, les IA connectées sont désactivées, les suivis et les apprentissages attendent votre intervention, et l’option **Toujours** d’une Fleet vous demande d’abord votre accord (les faits succincts passent sur **Jamais**).

Les options de partage sont également désactivées : le partage de Graph d’équipe, le Network, Work dans le second cerveau, ce que d’autres Machines peuvent demander, la recherche de contacts professionnels et le partage des demandes adressées à Help. Rien n’est supprimé et Faire reste tel que vous l’avez configuré. La liste des éléments conservés ou désactivés se trouve sous **Sauvegarde**, avec leur nom et l’option **Garder** ou **Remettre** pour chacun.

Un export de **Tout** protégé par une phrase secrète fonctionne aussi : conservez-le sur un autre disque, puis importez-le pour restaurer vos données. Voir [Bien démarrer](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les réglages par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre aucune connexion et partage moins de données. Toutes vos données restent conservées, comme avec Standard. L’administrateur d’une Fleet Travail peut appliquer le niveau Prudent à la Fleet. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder au tableau de bord d’une Machine hébergée, vous devez utiliser une clé d’accès, ou vous connecter avec Google ou Microsoft et saisir un code d’authentification.

## Connexions

L’article de chaque connexion indique ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez déconnecter n’importe laquelle à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre propre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est transmis à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## Plus d’informations

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut ou ne peut pas voir et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez découvert un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
