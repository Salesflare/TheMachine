---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, vos e-mails chiffrés et aucun envoi sans votre accord. L’essentiel et des liens.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: a66fc66804b48b27
---
## En bref

- Votre Machine, rien qu’à vous : une Machine hébergée fonctionne dans le cloud de l’UE et vous est réservée. Vous pouvez aussi l’exécuter sur votre propre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés sous forme chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : votre Machine lit et rédige des brouillons, mais c’est vous qui décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Aucune utilisation pour entraîner une IA : nous n’avons pas d’IA à nous. Votre fournisseur travaille sous votre compte et selon ses conditions.
- Apprentissages pour l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant leur envoi. Voir [Partager les apprentissages](share-learnings.md).
- Rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et l’endroit où elle se produit dans le code sont signalés. Jamais vos messages, vos noms ou vos adresses. Voir [Rapports d’erreur](error-reports.md).
- Statistiques d’utilisation sur une Machine hébergée : un décompte quotidien de vos actions, comme les tâches ouvertes ou les e-mails envoyés, jamais leur contenu, ainsi que le temps de chargement de votre tableau de bord (temps de chargement uniquement, sur téléphone ou ordinateur, dans l’application ou le navigateur).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en appuyant sur un seul bouton. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois que notre équipe consulte le rapport de votre Machine hébergée ou ses journaux. Les propriétaires et les administrateurs de Fleet peuvent le voir dans **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure aux Pays-Bas, dans l’UE. Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Pouvons-nous les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé, séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois avec une autre clé que nous détenons également. Cette clé est scellée et ne figure jamais dans la sauvegarde.

Pour détenir aussi votre propre clé, utilisez **Créer une clé de récupération** dans **Sauvegarde**, sous **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, nous ne la voyons donc jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans passer par nous.

La restauration d’une Machine hébergée laisse également supprimés ou désactivés les éléments que vous avez supprimés ou désactivés après la sauvegarde. Votre Machine conserve à côté des sauvegardes un court relevé de ces changements, sans leur contenu. La restauration l’applique avant le démarrage de votre Machine.

Ce relevé ne couvre pas les 30 dernières minutes avant la perte d’un serveur, une restauration limitée (choisie par l’assistance lorsque le relevé ne peut pas être utilisé intégralement) ni les connexions supprimées après un changement de clé.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie de tout ce que vous ne pouvez pas vous permettre de perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Transférer vers un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est enregistrée sur un autre disque ou serveur de votre choix. Nous n’en avons aucune copie. Une clé de récupération ne s’affiche qu’une fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Les nouvelles clés de récupération comportent 14 groupes de quatre caractères. Les clés existantes de neuf groupes fonctionnent toujours.

Une restauration ne rétablit jamais ce que vous avez supprimé ou désactivé après la sauvegarde. Si elle ne peut pas déterminer ce qui a changé depuis, elle s’arrête, explique pourquoi et ne modifie rien. En cas d’échec ou d’interruption en cours de route, elle annule tout ce qu’elle a mis en place. Après un plantage ou une coupure de courant, la restauration vous l’indique : déplacez le dossier de données, puis relancez la restauration.

Pour restaurer quand même, ajoutez `--restricted`. La restauration applique ce qu’elle peut encore valider, mais certains éléments supprimés depuis peuvent réapparaître. Les IA connectées sont donc désactivées, les suivis et les apprentissages restent en attente, et le réglage **Toujours** d’une Fleet vous demande d’abord confirmation (les faits succincts passent à **Jamais**).

Les options de partage sont également désactivées : le partage de Graph d’équipe, Network, le travail dans le second cerveau, les demandes des autres Machines, la recherche de contacts professionnels et le partage des questions posées à l’assistance. Rien n’est supprimé et le réglage Faire reste tel que vous l’avez défini. Les éléments conservés ou désactivés sont indiqués par leur nom sous **Sauvegarde** : choisissez **Garder** ou **Remettre** pour chacun.

Vous pouvez aussi exporter **Tout** avec une phrase secrète, la conserver sur un autre disque, puis l’importer pour restaurer vos données. Voir [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les paramètres par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre aucun identifiant de connexion et partage moins de données. Tout votre historique est conservé, comme avec Standard. L’administrateur d’une Fleet Travail peut régler la Fleet sur **Prudent**. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder au tableau de bord d’une Machine hébergée, vous avez besoin d’une clé d’accès ou d’une connexion avec Google ou Microsoft, suivie d’un code d’authentification.

Nouvel appareil et clé d’accès sur votre téléphone ? Appuyez sur **Utiliser votre clé d’accès**, choisissez votre téléphone dans la fenêtre qui s’ouvre, puis scannez le code. Vous pourrez ensuite ajouter une clé d’accès pour le nouvel appareil.

Vous n’avez pas votre téléphone ? Ouvrez **Vous n’avez pas votre téléphone ? Recevoir un lien par e-mail**, puis appuyez sur **M’envoyer un lien par e-mail**. Ouvrez le lien sur le nouvel appareil pour y ajouter une clé d’accès. Le lien n’est utilisable qu’une fois, pendant 15 minutes, et seulement après votre connexion à Google ou Microsoft sur cet appareil. Vous pouvez en recevoir au maximum 3 par heure. Un e-mail vous est envoyé chaque fois qu’une clé d’accès est ajoutée de cette façon.

## Connexions

L’article de chaque connexion indique ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez déconnecter n’importe laquelle à tout moment : voir [Connexions](connections.md).

## Assistance

L’assistance fonctionne sur votre propre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est transmis à l’équipe de The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## Pour en savoir plus

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut ou ne peut pas voir et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez découvert un problème de sécurité ? Consultez notre [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
