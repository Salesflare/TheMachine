---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, des e-mails stockés de façon chiffrée et aucun envoi sans votre accord. L’essentiel, avec des liens.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 27660a1192017cc5
---
## En bref

- Votre Machine : une Machine hébergée fonctionne dans le cloud de l’UE, rien que pour vous, et n’est jamais partagée. Vous pouvez aussi l’exécuter sur votre propre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés de façon chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Aucun envoi sans votre accord : votre Machine lit et rédige des brouillons, mais vous décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Aucune utilisation pour entraîner l’IA : nous n’entraînons pas de modèles d’IA. Votre fournisseur fonctionne avec votre compte et selon ses conditions. Si vous choisissez l’IA incluse, elle fonctionne sur Microsoft Azure OpenAI. Les requêtes peuvent aussi être traitées en dehors de l’UE.
- Des apprentissages pour l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant leur envoi. Voir [Partager les apprentissages](share-learnings.md).
- Des rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et son emplacement dans le code. Jamais vos messages, noms ou adresses. Voir [Rapports d’erreur](error-reports.md).
- Statistiques d’utilisation sur une Machine hébergée : le nombre quotidien de vos actions (comme les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, l’heure de votre dernière utilisation de The Machine et de votre dernière intervention sur une tâche, la vitesse d’ouverture de votre tableau de bord (temps de chargement uniquement, sur téléphone ou ordinateur, dans l’application ou le navigateur), et la vitesse à laquelle votre Machine effectue son propre travail (quelques chiffres par jour : la fréquence et la durée, ainsi qu’une estimation du nombre de messages, faible ou élevé).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont consignés : chaque fois qu’un membre de notre équipe consulte le rapport ou les journaux de votre Machine hébergée. Les propriétaires et administrateurs de Fleet peuvent les consulter dans **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure, aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées lorsque votre Machine est supprimée.

Pouvons-nous les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé, séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois avec une autre clé que nous détenons également. Cette clé est conservée sous scellés et ne figure jamais dans la sauvegarde.

Pour détenir aussi votre propre clé, utilisez **Créer une clé de récupération** sous **Sauvegarde**, dans **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, nous ne la voyons donc jamais. À partir de la sauvegarde de cette nuit-là, elle permet d’ouvrir votre sauvegarde et ses messages sans nous.

La restauration d’une Machine hébergée conserve aussi les suppressions et les désactivations effectuées après la sauvegarde. Votre Machine en garde une trace succincte, sans contenu, à côté des sauvegardes. La restauration applique cette trace avant le démarrage de votre Machine.

Cette trace ne couvre pas les 30 dernières minutes avant la perte d’un serveur, une restauration limitée (choisie par l’assistance lorsque la trace ne peut pas être utilisée entièrement) ni les connexions supprimées après un changement de clé.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie de ce que vous ne pouvez pas perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Passer à un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée vers un autre disque ou un serveur de votre choix. Nous n’en avons aucune copie. Une clé de récupération s’affiche une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Si une sauvegarde échoue, par exemple parce que le disque est débranché, une nouvelle tentative est effectuée quelques heures plus tard. Après trois jours sans sauvegarde, vous recevez une tâche intitulée **Votre sauvegarde nécessite votre attention**, avec la raison.

Les nouvelles clés de récupération comportent 14 groupes de quatre caractères. Les anciennes clés, avec neuf groupes, fonctionnent toujours.

Une restauration ne rétablit jamais les éléments supprimés ou désactivés après la sauvegarde. Si elle ne peut pas déterminer ce qui a changé depuis la sauvegarde, elle s’arrête, explique pourquoi et ne modifie rien. En cas d’échec ou d’interruption à mi-parcours, elle annule tout ce qu’elle a appliqué. Après un plantage ou une coupure de courant, la restauration vous l’indique : déplacez le dossier de données, puis relancez la restauration.

Pour restaurer quand même, ajoutez `--restricted`. Les éléments auxquels elle peut encore faire confiance sont appliqués, mais certains éléments supprimés depuis peuvent réapparaître. Les IA connectées sont donc désactivées, les suivis et les apprentissages attendent votre intervention, et **Toujours** dans une Fleet vous demande d’abord votre accord (les faits succincts vont dans **Jamais**).

Les options de partage sont également désactivées : le partage de Graph d’équipe, Network, le travail dans le second cerveau, les demandes que d’autres Machines peuvent faire, la recherche de contacts professionnels et le partage des demandes envoyées à l’assistance. Rien n’est supprimé et Faire reste tel que vous l’aviez configuré. Les éléments conservés ou désactivés sont répertoriés sous **Sauvegarde**, avec leur nom : **Garder** ou **Remettre** chacun d’eux.

Vous pouvez aussi exporter **Tout** avec une phrase secrète : conservez l’export sur un autre disque, puis importez-le pour restaurer vos données. Voir [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les paramètres par défaut actuels. **Prudent** masque le texte des notifications, n’enregistre pas les identifiants et partage moins de données. Il conserve tout votre historique, comme Standard. L’administrateur d’une Fleet Travail peut rendre la Fleet prudente. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder à un tableau de bord hébergé, vous avez besoin d’une clé d’accès, ou d’une connexion Google ou Microsoft avec un code d’authentification.

Nouvel appareil, clé d’accès sur votre téléphone ? Appuyez sur **Utiliser votre clé d’accès**, choisissez votre téléphone dans la fenêtre qui s’ouvre et scannez le code. Vous pourrez ensuite ajouter une clé d’accès pour le nouvel appareil.

Vous n’avez pas votre téléphone ? Ouvrez **Vous n’avez pas votre téléphone ? Recevoir un lien par e-mail** et appuyez sur **M’envoyer un lien par e-mail**. Ouvrez le lien sur le nouvel appareil pour y ajouter une clé d’accès. Il ne fonctionne qu’une fois, pendant 15 minutes, et uniquement après vous être connecté à Google ou Microsoft sur cet appareil. Vous pouvez recevoir jusqu’à 3 liens par heure. Un e-mail vous est envoyé chaque fois qu’une clé d’accès est ajoutée de cette façon.

Vous avez perdu votre application d’authentification ? Connectez-vous avec Google ou Microsoft. Sur la page où votre code est demandé, ouvrez **Vous avez perdu votre application d’authentification ?** et appuyez sur **M’envoyer un lien par e-mail**. Le lien fonctionne de la même façon. Votre ancienne application d’authentification continue de fonctionner jusqu’à ce que vous appuyiez sur **Supprimer l’application d’authentification** dans la page de votre compte, sous **Sécurité**.

## Connexions

L’article de chaque connexion indique ce qu’elle peut lire et envoyer. Vous pouvez déconnecter n’importe laquelle à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre propre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est transmis à l’équipe The Machine, jamais vos mots. Voir [Poser une question à l’aide](help-chat.md#what-the-team-sees).

## En savoir plus

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut voir ou non, et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez repéré un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
