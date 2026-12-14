---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, vos e-mails stockés sous forme chiffrée, et rien n’est envoyé sans votre accord. L’essentiel, avec des liens.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6d80872ee32156bc
---
## En bref

- Votre Machine, rien qu’à vous : une Machine hébergée fonctionne dans le cloud de l’UE, pour vous seul. Elle n’est jamais partagée. Vous pouvez aussi l’exécuter sur votre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés sous forme chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : votre Machine lit et rédige des brouillons, mais c’est vous qui décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Aucune donnée n’est utilisée pour entraîner une IA : nous n’avons pas d’IA à nous. Votre fournisseur utilise votre compte et applique ses propres conditions.
- Apprentissages partagés avec l’équipe, sauf si vous désactivez cette option : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant leur envoi. Voir [Partager les apprentissages](share-learnings.md).
- Rapports d’erreur, sauf si vous désactivez cette option : en cas de problème, le type d’erreur et l’endroit concerné dans le code. Jamais vos messages, noms ou adresses. Voir [Rapports d’erreur](error-reports.md).
- Statistiques d’utilisation sur une Machine hébergée : le nombre quotidien de certaines actions (par exemple, les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, l’heure de votre dernière utilisation de The Machine et de la dernière tâche traitée, ainsi que la vitesse d’ouverture de votre tableau de bord (temps de chargement uniquement, sur téléphone ou ordinateur, dans l’application ou le navigateur).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois que notre équipe consulte le rapport ou les journaux de votre Machine hébergée. Les propriétaires et administrateurs de Fleet peuvent les voir sous **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure, aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Peut-on les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé, séparément des sauvegardes. Les messages contenus dans une sauvegarde sont chiffrés une seconde fois avec une autre clé, que nous détenons également, conservée sous scellés et jamais incluse dans la sauvegarde.

Pour détenir aussi votre propre clé, utilisez **Créer une clé de récupération** sous **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, nous ne la voyons donc jamais. Dès cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans notre aide.

La restauration d’une Machine hébergée conserve aussi la suppression ou la désactivation de tout ce que vous avez supprimé ou désactivé après la sauvegarde. Votre Machine en garde une courte trace, sans contenu, à côté des sauvegardes. La restauration l’applique avant le démarrage de votre Machine.

Cette trace ne couvre pas les 30 dernières minutes avant la perte d’un serveur, une restauration limitée (choisie par l’assistance quand la trace ne peut pas être entièrement utilisée) ni les connexions supprimées après un changement de clé.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie personnelle de ce que vous ne pouvez pas perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Transférer vers un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée vers un autre disque ou un serveur de votre choix. Nous n’en avons aucune copie. Une clé de récupération s’affiche une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Les nouvelles clés de récupération comportent 14 groupes de quatre caractères. Les anciennes clés à neuf groupes fonctionnent toujours.

Une restauration ne rétablit jamais ce que vous avez supprimé ou désactivé après la sauvegarde. Si elle ne peut pas déterminer ce qui a changé depuis, elle s’arrête, explique pourquoi et ne modifie rien. En cas d’échec ou d’arrêt en cours de restauration, elle annule tout ce qu’elle a rétabli. Après un plantage ou une coupure de courant, la restauration vous l’indique : déplacez le dossier de données, puis relancez-la.

Pour restaurer quand même, ajoutez `--restricted`. Les éléments auxquels la restauration peut encore se fier sont appliqués, mais certains éléments que vous avez supprimés depuis peuvent réapparaître. Les IA connectées sont donc désactivées, les suivis et les apprentissages sont en attente, et la règle **Toujours** d’une Fleet vous demande d’abord votre accord (les faits succincts vont dans **Jamais**).

Les options de partage sont également désactivées : le partage de Graph d’équipe, le Network, Travail dans le second cerveau, les demandes des autres Machines, la recherche de contacts professionnels et le partage des questions posées à Help. Rien n’est supprimé, et Faire reste comme vous l’avez configuré. Les éléments conservés ou désactivés sont listés par nom sous **Sauvegarde** : choisissez **Garder** ou **Remettre** pour chacun.

Vous pouvez aussi exporter **Tout** avec une phrase secrète : conservez le fichier sur un autre disque, puis importez-le pour restaurer vos données. Voir [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les paramètres par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre aucune connexion et partage moins de données. Tout votre historique est conservé, comme avec Standard. L’administrateur d’une Fleet Travail peut activer le niveau Prudent pour la Fleet. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder à un tableau de bord hébergé, vous avez besoin d’une clé d’accès, ou de vous connecter avec Google ou Microsoft et un code d’application d’authentification.

Nouvel appareil et clé d’accès sur votre téléphone ? Appuyez sur **Utiliser votre clé d’accès**, choisissez votre téléphone dans la fenêtre qui s’ouvre et scannez le code. Vous pourrez ensuite ajouter une clé d’accès pour le nouvel appareil.

Vous n’avez pas votre téléphone ? Ouvrez **Vous n’avez pas votre téléphone ? Recevoir un lien par e-mail** et appuyez sur **M’envoyer un lien par e-mail**. Ouvrez le lien sur le nouvel appareil pour y ajouter une clé d’accès. Le lien ne fonctionne qu’une fois, pendant 15 minutes, et uniquement après votre connexion à Google ou Microsoft sur cet appareil. Vous pouvez en recevoir 3 au maximum par heure. Vous recevrez un e-mail chaque fois qu’une clé d’accès est ajoutée de cette manière.

## Connexions

L’article de chaque connexion indique ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez les déconnecter à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre Machine et ne peut pas consulter vos données. Seul le sujet de chaque question est transmis à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## Plus

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut ou ne peut pas voir et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez trouvé un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
