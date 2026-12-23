---
title: Sécurité et confidentialité
area: security
summary: Votre Machine, rien qu’à vous. Vos e-mails sont chiffrés et rien n’est envoyé sans votre accord. Voici l’essentiel et des liens pour en savoir plus.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 62cc22a181888392
---
## En bref

- Votre Machine, rien qu’à vous : une Machine hébergée fonctionne dans le cloud de l’UE et n’est partagée avec personne. Vous pouvez aussi l’utiliser sur votre propre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés sous forme chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : The Machine lit et rédige des brouillons, mais c’est vous qui décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Vos données ne servent pas à entraîner l’IA : nous n’entraînons pas de modèles d’IA. Votre fournisseur utilise votre compte et applique ses conditions. Si vous choisissez l’IA incluse, elle fonctionne sur Microsoft Azure OpenAI. Les requêtes peuvent aussi être traitées hors de l’UE.
- Les apprentissages de l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant leur envoi. Voir [Partager les apprentissages](share-learnings.md).
- Les rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et l’endroit où il s’est produit dans le code. Jamais vos messages, noms ou adresses. Voir [Rapports d’erreur](error-reports.md).
- Les statistiques d’utilisation d’une Machine hébergée : le nombre quotidien de vos actions (comme les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, l’heure de votre dernière utilisation de The Machine et de votre dernière tâche traitée, ainsi que la vitesse d’ouverture de votre tableau de bord (temps de chargement uniquement, sur téléphone ou ordinateur, dans l’application ou le navigateur).
- Exportez vos données ou supprimez votre Machine : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois qu’un membre de notre équipe consulte le rapport de votre Machine hébergée ou ses journaux. Les propriétaires et administrateurs de Fleet le voient dans **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Peut-on les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé, séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une deuxième fois avec une autre clé que nous détenons aussi sous scellés, et qui ne figure jamais dans la sauvegarde.

Pour avoir également votre propre clé, utilisez **Créer une clé de récupération** dans **Sauvegarde**, sous **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, nous ne la voyons donc jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans nous.

La restauration d’une Machine hébergée conserve aussi les suppressions et désactivations effectuées après la sauvegarde. Votre Machine garde une courte trace de ces changements, sans leur contenu, à côté des sauvegardes. La restauration applique cette trace avant le démarrage de votre Machine.

Cette trace ne couvre pas les 30 dernières minutes avant la perte d’un serveur, une restauration limitée (choisie par l’assistance lorsque la trace ne peut pas être utilisée entièrement), ni les connexions supprimées après un changement de clé.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie de ce que vous ne pouvez pas perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Transférer vers un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée vers un autre disque ou un serveur de votre choix. Nous n’en avons aucune copie. Une clé de récupération vous est affichée une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Si une sauvegarde échoue, par exemple parce que le disque est débranché, un nouvel essai a lieu quelques heures plus tard. Après trois jours sans sauvegarde, une tâche apparaît : **Votre sauvegarde nécessite votre attention**, avec la raison.

Les nouvelles clés de récupération comportent 14 groupes de quatre caractères. Les clés existantes de neuf groupes restent utilisables.

Une restauration ne rétablit jamais ce que vous avez supprimé ou désactivé après la sauvegarde. Si elle ne peut pas déterminer ce qui a changé depuis, elle s’arrête, vous en explique la raison et ne modifie rien. En cas d’échec ou d’interruption en cours de route, elle annule tout ce qu’elle a mis en place. Après un plantage ou une coupure de courant, la restauration vous l’indique : mettez le dossier de données de côté, puis relancez-la.

Pour restaurer quand même, ajoutez `--restricted`. Les éléments auxquels la restauration peut encore se fier sont appliqués, mais certaines données que vous avez supprimées depuis peuvent réapparaître. Les IA connectées sont donc désactivées, les suivis et les apprentissages attendent votre accord, et le réglage **Toujours** d’une Fleet vous demande d’abord votre accord (les faits succincts passent dans **Jamais**).

Tout ce qui partage des informations pour vous est également désactivé : le partage de Team Graph, le Network, le travail dans le second cerveau, les demandes des autres Machines, la recherche de contacts professionnels et le partage des questions posées à l’assistance. Rien n’est supprimé et Faire reste tel que vous l’avez configuré. Les éléments conservés ou rétablis sont indiqués par nom sous **Sauvegarde** : **Garder** ou **Remettre** chacun d’eux.

Vous pouvez aussi restaurer à partir d’une exportation de **Tout** protégée par une phrase de passe : conservez-la sur un autre disque, puis importez-la pour restaurer vos données. Voir [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les paramètres par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre aucun identifiant de connexion et partage moins d’informations. Tout votre historique est conservé, comme avec Standard. L’administrateur d’une Fleet Travail peut la mettre en mode Prudent. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder à un tableau de bord hébergé, vous devez utiliser une clé d’accès ou vous connecter avec Google ou Microsoft et saisir un code d’authentification.

Nouvel appareil et clé d’accès sur votre téléphone ? Appuyez sur **Utiliser votre clé d’accès**, choisissez votre téléphone dans la fenêtre qui s’ouvre, puis scannez le code. Vous pourrez ensuite ajouter une clé d’accès pour ce nouvel appareil.

Vous n’avez pas votre téléphone ? Ouvrez **Pas de téléphone avec vous ? Recevoir un lien par e-mail**, puis appuyez sur **M’envoyer un lien par e-mail**. Ouvrez le lien sur le nouvel appareil pour y ajouter une clé d’accès. Il ne fonctionne qu’une fois, pendant 15 minutes, et uniquement après votre connexion à Google ou Microsoft sur cet appareil. Vous pouvez en recevoir au maximum 3 par heure et vous recevez un e-mail chaque fois qu’une clé d’accès est ajoutée de cette façon.

## Connexions

L’article de chaque connexion indique ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez la déconnecter à tout moment. Voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre propre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est transmis à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## Pour en savoir plus

- [Sécurité](/security) : comment le système est conçu, ce que notre personnel peut ou ne peut pas voir, et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez découvert un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
