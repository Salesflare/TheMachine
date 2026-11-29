---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, vos e-mails stockés sous forme chiffrée, et rien n’est envoyé sans votre accord. L’essentiel, avec des liens.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: d9b5b42e4b951fdb
---
## En bref

- Votre propre Machine : une Machine hébergée fonctionne dans le cloud de l’UE, rien que pour vous, et n’est jamais partagée. Vous pouvez aussi l’utiliser sur votre propre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés sous forme chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : elle lit et rédige des brouillons, et vous décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Aucune utilisation pour entraîner une IA : nous n’avons pas d’IA à nous. Votre fournisseur fonctionne avec votre compte et selon ses conditions.
- Des apprentissages pour l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant leur envoi. Voir [Partager des apprentissages](share-learnings.md).
- Des rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et l’endroit dans le code. Jamais vos messages, vos noms ou vos adresses. Voir [Rapports d’erreur](error-reports.md).
- Des statistiques d’utilisation sur une Machine hébergée : le nombre quotidien de vos actions (par exemple, les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, ainsi que le temps de chargement de votre tableau de bord (uniquement le temps de chargement, sur téléphone ou ordinateur, dans l’application ou le navigateur).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois que notre équipe consulte le rapport ou les journaux de votre Machine hébergée. Les propriétaires et les administrateurs de Fleet les voient dans **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Pouvons-nous les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé, séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois avec une deuxième clé que nous détenons aussi. Cette clé est scellée et ne figure jamais dans la sauvegarde.

Pour détenir aussi votre propre clé, utilisez **Créer une clé de récupération** dans **Sauvegarde**, sous **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois : nous ne la voyons donc jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans nous.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie de ce que vous ne pouvez pas perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Passer sur un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée vers un autre disque ou un serveur de votre choix. Nous n’en avons aucune copie. Une clé de récupération vous est affichée une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Vous pouvez aussi exporter **Tout** avec une phrase secrète : gardez le fichier sur un autre disque, puis importez-le pour restaurer vos données. Voir [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les paramètres par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre pas les connexions et partage moins de données. Il conserve tout votre historique, comme **Standard**. L’administrateur d’une Fleet Travail peut régler la Fleet sur **Prudent**. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder à un tableau de bord hébergé, il faut une clé d’accès ou une connexion Google ou Microsoft avec un code d’application d’authentification.

## Connexions

L’article de chaque connexion précise ce qu’elle peut lire et envoyer. Vous pouvez la déconnecter à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre propre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est transmis à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## Pour en savoir plus

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut voir ou non, et comment nous détectons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez découvert un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
