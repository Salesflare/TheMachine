---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, vos e-mails stockés de façon chiffrée et aucun envoi sans votre accord. L’essentiel, avec des liens.
covers:
code: machine/message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 9de80724663bf7ae
---
## En bref

- Votre Machine, rien qu’à vous : une Machine hébergée fonctionne dans le cloud de l’UE, rien que pour vous, et n’est jamais partagée. Vous pouvez aussi l’exécuter sur votre propre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés de façon chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : elle lit et rédige des brouillons, et c’est vous qui décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Vos données ne servent pas à entraîner l’IA : nous n’entraînons pas de modèles d’IA. Votre fournisseur fonctionne avec votre compte et selon ses conditions. Si vous choisissez l’IA incluse, elle fonctionne sur Microsoft Azure OpenAI. Les requêtes peuvent aussi être traitées hors de l’UE.
- Apprentissages pour l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux et votes sur les conseils. Les noms, adresses, nombres et dates sont d’abord supprimés, aussi bien que possible. Voir [Partager les apprentissages](share-learnings.md).
- Des rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et son emplacement dans le code. Jamais vos messages, noms ou adresses. Voir [Rapports d’erreur](error-reports.md).
- Données d’utilisation d’une Machine hébergée : le nombre quotidien de vos actions (par exemple, les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, l’heure de votre dernière utilisation de The Machine et de la dernière tâche traitée, le temps d’ouverture de votre tableau de bord (temps de chargement uniquement, selon que vous utilisez un téléphone ou un ordinateur, l’application ou un navigateur), et la vitesse à laquelle votre Machine effectue ses propres tâches (quelques chiffres par jour : leur fréquence et leur durée, ainsi qu’une estimation approximative du nombre de messages, faible ou élevé). Les noms des paramètres qui diffèrent des valeurs par défaut sont également envoyés, jamais ce que vous avez saisi ou choisi. Pour un bouton marche/arrêt, le nom indique son état. Seule la liste la plus récente est conservée.
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes avec un seul bouton. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois qu’un membre de notre équipe consulte le rapport ou les journaux de votre Machine hébergée. Les propriétaires et les administrateurs de Fleet peuvent les consulter dans **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure, aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées lorsque votre Machine est supprimée.

Peut-on les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé, séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois avec une autre clé, que nous détenons également. Cette clé est scellée et ne figure jamais dans la sauvegarde.

Pour détenir aussi votre propre clé, utilisez **Créer une clé de récupération** sous **Sauvegarde**, dans **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, nous ne la voyons donc jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans nous.

La restauration d’une Machine hébergée conserve aussi les suppressions et les désactivations effectuées après la sauvegarde. Votre Machine en garde une trace succincte, sans contenu, à côté des sauvegardes. Lors de la restauration, cette trace est appliquée avant le démarrage de votre Machine.

Cette trace ne couvre pas les 30 dernières minutes avant la perte d’un serveur, une restauration restreinte (choisie par l’assistance lorsque la trace ne peut pas être entièrement utilisée) ni les connexions supprimées après un changement de clé.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie personnelle de ce que vous ne pouvez pas vous permettre de perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Passer à un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est enregistrée sur un autre disque ou serveur de votre choix. Nous n’en avons aucune copie. Une clé de récupération s’affiche une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Si une sauvegarde échoue, par exemple parce que le disque est débranché, une nouvelle tentative a lieu quelques heures plus tard. Après trois jours sans sauvegarde, vous recevez une tâche, **Votre sauvegarde nécessite votre attention**, avec la raison.

Les nouvelles clés de récupération comportent 14 groupes de quatre caractères. Les clés existantes à neuf groupes fonctionnent toujours.

Une restauration ne rétablit jamais les éléments que vous avez supprimés ou désactivés après la sauvegarde. Si elle ne peut pas déterminer ce qui a changé depuis la sauvegarde, elle s’arrête, vous explique pourquoi et ne change rien. En cas d’échec ou d’interruption en cours de restauration, elle annule tout ce qu’elle a mis en place. Après un plantage ou une coupure de courant, la restauration vous l’indique : déplacez le dossier de données, puis relancez la restauration.

Pour restaurer quand même, ajoutez `--restricted`. Les éléments encore fiables sont appliqués, mais certains éléments que vous avez supprimés depuis peuvent réapparaître. Les IA connectées sont donc désactivées, les relances attendent votre accord et une Fleet vous demande confirmation pour les actions réglées sur **Toujours** (les faits du brief vont dans **Jamais**).

Le partage à votre place est également désactivé : le partage du Graph d’équipe, le Network, Travail dans le second brain, ce que d’autres Machines peuvent demander, la recherche de contacts professionnels et tout ce que couvre **Aider à améliorer The Machine**. Rien n’est supprimé et **Faire** reste tel que vous l’avez configuré. Ce qui a été conservé ou désactivé est répertorié par son nom sous **Sauvegarde** : **Garder** ou **Remettre** pour chaque élément.

Vous pouvez aussi restaurer à partir d’un export **Tout** protégé par une phrase secrète : conservez-le sur un autre disque, puis importez-le pour lancer la restauration. Voir [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les réglages par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre pas les identifiants de connexion et partage moins de données. Il conserve tout votre historique, comme Standard. L’administrateur d’une Fleet Travail peut appliquer le niveau Prudent à la Fleet. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder au tableau de bord d’une Machine hébergée, vous avez besoin d’une clé d’accès, ou de vous connecter avec Google ou Microsoft et un code d’authentification.

Nouvel appareil et clé d’accès sur votre téléphone ? Appuyez sur **Utiliser votre clé d’accès**, choisissez votre téléphone dans la fenêtre qui s’ouvre et scannez le code. Vous pourrez ensuite ajouter une clé d’accès pour le nouvel appareil.

Vous n’avez pas votre téléphone ? Ouvrez **Vous n’avez pas votre téléphone ? Recevoir un lien par e-mail** et appuyez sur **M’envoyer un lien par e-mail**. Ouvrez le lien sur le nouvel appareil pour y ajouter une clé d’accès. Le lien ne fonctionne qu’une fois, pendant 15 minutes, et uniquement après vous être connecté avec Google ou Microsoft sur cet appareil. Vous pouvez en recevoir au maximum 3 par heure. Un e-mail vous est envoyé chaque fois qu’une clé d’accès est ajoutée de cette façon.

Vous avez perdu votre application d’authentification ? Connectez-vous avec Google ou Microsoft. Sur la page où votre code vous est demandé, ouvrez **Vous avez perdu votre application d’authentification ?** et appuyez sur **M’envoyer un lien par e-mail**. Le lien fonctionne de la même façon. Votre ancienne application d’authentification continue de fonctionner jusqu’à ce que vous appuyiez sur **Supprimer l’application d’authentification** sur la page de votre compte, sous **Sécurité**.

## Connexions

L’article de chaque connexion indique ce qu’elle peut lire et envoyer. Vous pouvez déconnecter n’importe laquelle à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre Machine et ne peut pas consulter vos données. Seul le sujet de chaque question est envoyé à l’équipe The Machine, jamais vos mots. Voir [Poser une question à l’aide](help-chat.md#what-the-team-sees).

## Pour en savoir plus

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut ou ne peut pas voir et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez découvert un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
