---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, vos e-mails stockés sous forme chiffrée, et rien n’est envoyé sans votre accord. Voici l’essentiel, avec des liens pour en savoir plus.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 3a29681b14f71494
---
## En bref

- Votre Machine, rien qu’à vous : une Machine hébergée fonctionne dans le cloud de l’UE, rien que pour vous, et n’est jamais partagée. Vous pouvez aussi l’exécuter sur votre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés sous forme chiffrée, et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : elle lit et rédige des brouillons, et vous décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Aucune utilisation pour entraîner l’IA : nous n’entraînons pas de modèles d’IA. Votre fournisseur fonctionne avec votre compte et selon ses conditions. Si vous choisissez l’IA incluse, elle fonctionne sur Microsoft Azure OpenAI dans l’UE.
- Des apprentissages pour l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant d’être partagés. Voir [Partager les apprentissages](share-learnings.md).
- Des rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et l’endroit dans le code. Jamais vos messages, vos noms ou vos adresses. Voir [Rapports d’erreur](error-reports.md).
- Statistiques d’utilisation sur une Machine hébergée : le nombre d’actions effectuées chaque jour (par exemple, les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, l’heure de votre dernière utilisation de The Machine et de la dernière tâche traitée, ainsi que la vitesse d’ouverture de votre tableau de bord (temps de chargement uniquement, sur téléphone ou ordinateur, dans l’app ou le navigateur).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes à l’aide d’un seul bouton. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois qu’un membre de notre équipe consulte le rapport de votre Machine hébergée ou ses journaux. Les propriétaires de Fleet et les admins peuvent les consulter sous **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure aux Pays-Bas, dans l’UE. Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Pouvons-nous les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé, séparément des sauvegardes. Les messages contenus dans une sauvegarde sont chiffrés une seconde fois avec une deuxième clé que nous détenons également. Celle-ci est scellée et ne figure jamais dans la sauvegarde.

Pour détenir aussi votre propre clé, utilisez **Créer une clé de récupération** sous **Sauvegarde**, dans **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, nous ne la voyons donc jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et les messages qu’elle contient sans nous.

La restauration d’une Machine hébergée conserve également la suppression ou la désactivation de tout élément après la sauvegarde. Votre Machine en garde une courte trace, sans contenu, à côté des sauvegardes, et la restauration l’applique avant le démarrage de votre Machine.

Cette trace ne couvre pas les 30 dernières minutes avant la perte d’un serveur, une restauration limitée (choisie par l’assistance lorsque la trace ne peut pas être entièrement utilisée) ni les connexions supprimées après un changement de clé.

Les sauvegardes sont une sécurité supplémentaire. Gardez donc votre propre copie de ce que vous ne pouvez pas perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Transférer vers un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée vers un autre disque ou un serveur de votre choix. Nous n’en avons aucune copie. Une clé de récupération s’affiche une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Les nouvelles clés de récupération comportent 14 groupes de quatre caractères. Les anciennes clés comportant neuf groupes fonctionnent toujours.

Une restauration ne rétablit jamais les éléments supprimés ou désactivés après la sauvegarde. Lorsqu’elle ne peut pas déterminer ce qui a changé depuis la sauvegarde, elle s’arrête, en indique la raison et ne modifie rien. En cas d’échec ou d’arrêt en cours de route, elle annule tout ce qu’elle a mis en place. Après un plantage ou une coupure de courant, la restauration vous l’indique : déplacez le dossier de données, puis relancez la restauration.

Pour restaurer quand même, ajoutez `--restricted`. Les éléments qu’elle peut encore considérer comme fiables sont appliqués, mais certains éléments supprimés depuis peuvent réapparaître. Les IA connectées sont donc désactivées, les suivis et les apprentissages sont en attente, et **Toujours** pour une Fleet vous demande d’abord votre accord (les faits brefs sont envoyés à **Jamais**).

Les éléments partagés en votre nom sont également désactivés : le partage de Graph d’équipe, le Network, le Travail dans le second cerveau, les demandes que d’autres Machines peuvent faire, la recherche de contacts professionnels et le partage des sujets abordés avec l’assistance. Rien n’est supprimé, et Faire reste tel que vous l’aviez configuré. Les éléments conservés ou désactivés sont indiqués par leur nom sous **Sauvegarde** : **Garder** ou **Remettre** chacun d’eux.

Vous pouvez aussi utiliser un export de **Tout** protégé par une phrase de passe : conservez-le sur un autre disque et importez-le pour restaurer vos données. Voir [Bien démarrer](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les paramètres par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre pas les connexions et partage moins d’informations. Il conserve tout votre historique, comme Standard. L’admin d’une Fleet Travail peut rendre la Fleet prudente. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder au tableau de bord d’une Machine hébergée, vous devez utiliser une clé d’accès, ou vous connecter avec Google ou Microsoft et saisir un code d’authentification.

Nouvel appareil, clé d’accès sur votre téléphone ? Appuyez sur **Utiliser votre clé d’accès**, choisissez votre téléphone dans la fenêtre qui s’ouvre, puis scannez le code. Vous pourrez ensuite ajouter une clé d’accès pour le nouvel appareil.

Vous n’avez pas votre téléphone ? Ouvrez **Vous n’avez pas votre téléphone ? Recevoir un lien par e-mail** et appuyez sur **M’envoyer un lien par e-mail**. Ouvrez le lien sur le nouvel appareil pour y ajouter une clé d’accès. Le lien ne fonctionne qu’une fois, pendant 15 minutes, et uniquement après votre connexion avec Google ou Microsoft sur cet appareil. Vous pouvez en recevoir 3 par heure au maximum. Vous recevrez aussi un e-mail chaque fois qu’une clé d’accès est ajoutée de cette façon.

## Connexions

L’article de chaque connexion précise ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez la déconnecter à tout moment. Voir [Connexions](connections.md).

## Assistance

L’assistance fonctionne sur votre propre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est envoyé à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## En savoir plus

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut ou ne peut pas voir, et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez découvert un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
