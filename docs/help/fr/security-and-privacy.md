---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, vos e-mails stockés de façon chiffrée, et rien n’est envoyé sans votre accord. L’essentiel, avec des liens.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 10533321a0215d3b
---
## En bref

- Votre Machine, rien qu’à vous : une Machine hébergée fonctionne dans le cloud de l’UE, rien que pour vous, sans être partagée. Vous pouvez aussi l’exécuter sur votre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés de façon chiffrée, et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : elle lit et rédige des brouillons, et vous décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Aucune utilisation pour entraîner l’IA : nous n’avons pas d’IA à nous. Votre fournisseur travaille avec votre compte et selon ses conditions.
- Apprentissages pour l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant d’être envoyés. Voir [Partager les apprentissages](share-learnings.md).
- Rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et son emplacement dans le code. Jamais vos messages, noms ou adresses. Voir [Rapports d’erreur](error-reports.md).
- Statistiques d’utilisation sur une Machine hébergée : décompte quotidien de vos actions, comme les tâches ouvertes ou les e-mails envoyés, jamais de leur contenu, ainsi que la vitesse d’ouverture de votre tableau de bord (temps de chargement uniquement, sur téléphone ou ordinateur, dans l’application ou le navigateur).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois que notre équipe consulte le rapport ou les journaux de votre Machine hébergée. Les propriétaires de Fleet et les administrateurs le voient sous **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure, aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Pouvons-nous les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé, séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois avec une deuxième clé que nous détenons aussi. Celle-ci est conservée sous scellés et ne figure jamais dans la sauvegarde.

Pour détenir aussi votre propre clé, utilisez **Créer une clé de récupération** sous **Sauvegarde**, dans **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, nous ne la voyons donc jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans nous.

La restauration d’une Machine hébergée conserve aussi les suppressions et les désactivations effectuées après la sauvegarde. Votre Machine en garde une trace succincte, sans contenu, à côté des sauvegardes. La restauration l’applique avant le démarrage de votre Machine.

Cette trace ne couvre pas les 30 dernières minutes avant la perte d’un serveur, une restauration limitée (choisie par l’assistance lorsque la trace ne peut pas être entièrement utilisée), ni les connexions supprimées après un changement de clé.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie personnelle de ce que vous ne voulez pas perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Passer sur un autre ordinateur](moving.md).

Sur votre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée vers un autre disque ou serveur de votre choix. Nous n’en avons aucune copie. Une clé de récupération vous est affichée une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Une restauration ne rétablit jamais ce que vous avez supprimé ou désactivé après la sauvegarde. Si elle ne peut pas déterminer ce qui a changé depuis, elle s’arrête, explique pourquoi et ne modifie rien. En cas d’échec ou d’interruption en cours de route, elle annule toutes les modifications effectuées. Après un plantage ou une coupure de courant, la restauration vous le signale : déplacez le dossier de données, puis relancez la restauration.

Pour restaurer quand même, ajoutez `--restricted`. Les éléments qui restent fiables sont appliqués, mais certains éléments supprimés depuis peuvent réapparaître. Les IA connectées sont donc désactivées, les relances et les apprentissages attendent votre intervention, et une Fleet vous demande d’abord confirmation avec **Toujours** (les faits succincts passent à **Jamais**).

Les options de partage sont également désactivées : le partage de Graph d’équipe, le Network, le travail dans le second cerveau, les demandes des autres Machines, la recherche de contacts professionnels et le partage des demandes envoyées à Help. Rien n’est supprimé, et Faire reste tel que vous l’avez configuré. Les éléments conservés ou désactivés sont répertoriés sous **Sauvegarde**, avec leur nom : **Garder** ou **Remettre** chacun d’eux.

Un export de **Tout** avec une phrase secrète fonctionne aussi : conservez-le sur un autre disque, puis importez-le pour restaurer vos données. Voir [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les réglages par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre pas les connexions et partage moins de données. Il conserve tout votre historique, comme Standard. L’administrateur d’une Fleet Travail peut activer le niveau Prudent pour la Fleet. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder au tableau de bord hébergé, utilisez une clé d’accès ou connectez-vous avec Google ou Microsoft, puis saisissez un code d’authentification.

Nouvel appareil, clé d’accès sur votre téléphone ? Appuyez sur **Utiliser votre clé d’accès**, choisissez votre téléphone dans la fenêtre qui s’ouvre et scannez le code. Vous pourrez ensuite ajouter une clé d’accès pour le nouvel appareil.

Vous n’avez pas votre téléphone ? Ouvrez **Vous n’avez pas votre téléphone ? Recevoir un lien par e-mail** et appuyez sur **M’envoyer un lien par e-mail**. Ouvrez le lien sur le nouvel appareil pour y ajouter une clé d’accès. Il n’est utilisable qu’une fois, pendant 15 minutes, et seulement après vous être connecté à Google ou Microsoft sur cet appareil. Vous pouvez en recevoir 3 au maximum par heure. Un e-mail vous est envoyé chaque fois qu’une clé d’accès est ajoutée de cette façon.

## Connexions

L’article de chaque connexion précise ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez les déconnecter à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est envoyé à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## Plus

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut ou ne peut pas voir, et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions relatives au traitement des données](/dpa).
- Vous avez trouvé un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
