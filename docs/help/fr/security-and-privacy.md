---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, vos e-mails stockés de façon chiffrée et rien n’est envoyé sans votre accord. L’essentiel, avec des liens.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: e86d26184149753c
---
## En bref

- Votre Machine, rien qu’à vous : si elle est hébergée, elle fonctionne dans le cloud de l’UE, rien que pour vous, et n’est jamais partagée. Vous pouvez aussi la faire fonctionner sur votre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés de façon chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : elle lit et rédige des brouillons, mais c’est vous qui décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Vos données ne servent pas à entraîner l’IA : nous n’entraînons pas de modèles d’IA. Votre fournisseur fonctionne sous votre compte et selon ses conditions. Si vous choisissez l’IA incluse, elle fonctionne sur Microsoft Azure OpenAI. Les requêtes peuvent aussi être traitées en dehors de l’UE.
- Des apprentissages partagés avec l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant leur envoi. Voir [Partager les apprentissages](share-learnings.md).
- Des rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et l’endroit du code concerné. Jamais vos messages, noms ou adresses. Voir [Rapports d’erreur](error-reports.md).
- Des données d’utilisation sur une Machine hébergée : le nombre quotidien de certaines actions (par exemple, les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, l’heure de votre dernière utilisation de The Machine et de la dernière tâche traitée, le temps de chargement de votre tableau de bord (uniquement les temps de chargement, sur téléphone ou ordinateur, dans l’app ou le navigateur) et la vitesse à laquelle votre Machine effectue son propre travail (quelques chiffres par jour : fréquence et durée, et une estimation du nombre de messages, faible ou élevé).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont enregistrés : chaque fois qu’un membre de notre équipe consulte le rapport ou les journaux de votre Machine hébergée. Les propriétaires et les admins de Fleet peuvent les voir dans **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure aux Pays-Bas, dans l’UE. Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Pouvons-nous les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois à l’aide d’une deuxième clé, que nous détenons également. Elle est conservée séparément et ne se trouve jamais dans la sauvegarde.

Pour détenir aussi votre propre clé, utilisez **Créer une clé de récupération** dans **Sauvegarde**, sous **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, donc nous ne la voyons jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans notre aide.

La restauration d’une Machine hébergée conserve aussi les suppressions et désactivations effectuées après la sauvegarde. Votre Machine en garde une courte trace, sans contenu, à côté des sauvegardes. La restauration applique cette trace avant le démarrage de votre Machine.

Cette trace ne couvre pas les 30 dernières minutes avant la perte d’un serveur, une restauration restreinte (choisie par l’assistance quand la trace ne peut pas être entièrement utilisée) ni les connexions supprimées après un changement de clé.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie de ce que vous ne pouvez pas perdre : **Tout**, sous **Paramètres** › **Général** › **Exporter**. Voir [Transférer vers un autre ordinateur](moving.md).

Sur votre ordinateur, activez **Sauvegarde** sous **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée sur un autre disque ou serveur de votre choix. Nous n’en conservons aucune copie. Une clé de récupération ne s’affiche qu’une fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Si une sauvegarde échoue, par exemple parce que le disque est débranché, une nouvelle tentative a lieu quelques heures plus tard. Après trois jours sans sauvegarde, vous recevez une tâche intitulée **Votre sauvegarde nécessite votre attention**, avec la raison du problème.

Les nouvelles clés de récupération comportent 14 groupes de quatre caractères. Les anciennes clés, avec neuf groupes, fonctionnent toujours.

Une restauration ne rétablit jamais les éléments que vous avez supprimés ou désactivés après la sauvegarde. Si elle ne peut pas déterminer ce qui a changé depuis la sauvegarde, elle s’arrête, indique pourquoi et ne modifie rien. En cas d’échec ou d’interruption en cours de route, elle annule tout ce qu’elle a rétabli. Après un plantage ou une coupure de courant, la restauration vous l’indique : déplacez le dossier de données, puis relancez la restauration.

Pour restaurer malgré tout, ajoutez `--restricted`. Les éléments qui peuvent encore être considérés comme fiables sont appliqués. Certains éléments supprimés depuis peuvent réapparaître. Les IA connectées sont donc désactivées, les suivis et les apprentissages attendent votre accord, et l’option **Toujours** d’une Fleet vous demande d’abord votre autorisation (les faits succincts sont classés dans **Jamais**).

Les options de partage sont également désactivées : le partage du Graph d’équipe, le Network, le travail dans le second cerveau, les questions que d’autres Machines peuvent poser, la recherche de contacts professionnels et le partage des questions posées à Help. Rien n’est supprimé et l’option Faire reste telle que vous l’avez configurée. Les éléments conservés ou désactivés sont répertoriés par nom sous **Sauvegarde** : choisissez **Garder** ou **Remettre** pour chacun.

Vous pouvez aussi restaurer une exportation **Tout** protégée par une phrase de passe : conservez-la sur un autre disque, puis importez-la pour effectuer la restauration. Voir [Premiers pas](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les réglages par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre pas les connexions et partage moins de données. Comme Standard, il conserve tout votre historique. L’admin d’une Fleet Travail peut régler la Fleet sur Prudent. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder au tableau de bord d’une Machine hébergée, vous avez besoin d’une clé d’accès, ou d’une connexion Google ou Microsoft et d’un code d’application d’authentification.

Nouvel appareil et clé d’accès sur votre téléphone ? Appuyez sur **Utiliser votre clé d’accès**, choisissez votre téléphone dans la fenêtre qui s’ouvre, puis scannez le code. Vous pourrez ensuite ajouter une clé d’accès pour le nouvel appareil.

Vous n’avez pas votre téléphone ? Ouvrez **Vous n’avez pas votre téléphone ? Recevoir un lien par e-mail**, puis appuyez sur **M’envoyer un lien par e-mail**. Ouvrez le lien sur le nouvel appareil pour y ajouter une clé d’accès. Le lien ne fonctionne qu’une fois, pendant 15 minutes, et seulement après votre connexion Google ou Microsoft sur cet appareil. Vous pouvez en recevoir au maximum 3 par heure. Un e-mail vous est envoyé chaque fois qu’une clé d’accès est ajoutée de cette façon.

## Connexions

L’article de chaque connexion indique ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez toutes les déconnecter à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est envoyé à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## Pour en savoir plus

- [Sécurité](/security) : comment le produit est conçu, ce que notre équipe peut voir ou non et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez découvert un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
