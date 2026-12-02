---
title: Sécurité et confidentialité
area: security
summary: Votre Machine privée, vos e-mails stockés de façon chiffrée, et rien n’est envoyé sans votre accord. L’essentiel, avec des liens.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 22b1bb1dad73d878
---
## En bref

- Votre Machine : une Machine hébergée fonctionne dans le cloud de l’UE, rien que pour vous, et n’est jamais partagée. Vous pouvez aussi la faire fonctionner sur votre propre ordinateur.
- Nous ne lisons pas vos e-mails : les messages sont stockés de façon chiffrée et nos outils d’assistance ne peuvent pas les ouvrir.
- Rien n’est envoyé sans votre accord : elle lit et rédige des brouillons, et vous décidez de ce qui est envoyé. Voir [Faire](do-it.md).
- Aucune utilisation pour entraîner l’IA : nous n’avons pas d’IA à nous. Votre fournisseur fonctionne avec votre compte et selon ses conditions.
- Apprentissages partagés avec l’équipe, sauf si vous les désactivez : de temps en temps, quelques conseils généraux, rien de personnel, vérifiés avant leur envoi. Voir [Partager les apprentissages](share-learnings.md).
- Rapports d’erreur, sauf si vous les désactivez : en cas de problème, le type d’erreur et l’endroit où elle s’est produite dans le code. Jamais vos messages, noms ou adresses. Voir [Rapports d’erreur](error-reports.md).
- Statistiques d’utilisation sur une Machine hébergée : le nombre quotidien de choses que vous avez faites (par exemple, les tâches ouvertes ou les e-mails envoyés), jamais leur contenu, ainsi que le temps de chargement de votre tableau de bord (uniquement le temps de chargement, sur téléphone ou ordinateur, dans l’application ou le navigateur).
- Emportez vos données ou supprimez-les : exportez tout depuis **Paramètres** › **Général**, ou supprimez votre Machine et ses sauvegardes en un clic. Voir [Résilier ou supprimer](cancel-and-delete.md).
- Nos accès sont enregistrés : chaque fois que notre équipe consulte le rapport ou les journaux de votre Machine hébergée. Les propriétaires et admins de Fleet peuvent les voir dans **Activité**. Voir [Fleets](fleet.md).

## Sauvegardes

Une Machine hébergée sauvegarde vos données chaque nuit. La sauvegarde est chiffrée sur votre Machine avant d’en sortir, puis stockée dans Microsoft Azure aux Pays-Bas (UE). Les 7 dernières sauvegardes quotidiennes, les 4 dernières hebdomadaires et les 3 dernières mensuelles sont conservées, soit environ 3 mois. Elles sont supprimées avec votre Machine.

Peut-on les ouvrir ? Oui, pour restaurer une Machine en panne : nous détenons la clé, séparément des sauvegardes. Les messages d’une sauvegarde sont chiffrés une seconde fois avec une autre clé, que nous détenons également sous scellés et qui ne figure jamais dans la sauvegarde.

Pour avoir aussi votre propre clé, utilisez **Créer une clé de récupération** sous **Sauvegarde**, dans **Paramètres** › **Général** › **Exporter**. Elle est créée sur votre Machine et affichée une seule fois, nous ne la voyons donc jamais. À partir de cette nuit-là, elle vous permet d’ouvrir votre sauvegarde et ses messages sans nous.

La restauration d’une Machine hébergée conserve également les suppressions et désactivations effectuées après la sauvegarde. Votre Machine en garde une trace succincte, sans contenu, à côté des sauvegardes, et la restauration l’applique avant le démarrage de votre Machine.

Cette trace ne couvre pas les 30 dernières minutes avant la perte d’un serveur, une restauration limitée (choisie par l’assistance lorsque la trace ne peut pas être entièrement utilisée) ni les connexions supprimées après un changement de clé.

Les sauvegardes sont un filet de sécurité. Gardez donc une copie de ce que vous ne pouvez pas perdre : **Tout**, dans **Paramètres** › **Général** › **Exporter**. Voir [Passer sur un autre ordinateur](moving.md).

Sur votre propre ordinateur, activez **Sauvegarde** dans **Paramètres** › **Général** › **Exporter**. Chaque nuit, une copie chiffrée est envoyée vers un autre disque ou un serveur de votre choix. Nous n’en avons aucune copie. Une clé de récupération s’affiche une seule fois : imprimez-la ou enregistrez-la ailleurs que sur cet ordinateur. Sans elle, la sauvegarde ne peut pas être ouverte.

Une restauration ne rétablit jamais ce que vous avez supprimé ou désactivé après la sauvegarde. Si elle ne peut pas savoir ce qui a changé depuis, elle s’arrête, explique pourquoi et ne change rien. En cas d’échec ou d’interruption en cours de restauration, elle annule tout ce qu’elle a mis en place. Après un plantage ou une coupure de courant, elle vous l’indique : déplacez le dossier de données, puis relancez la restauration.

Pour restaurer quand même, ajoutez `--restricted`. Les éléments auxquels elle peut encore se fier sont appliqués, mais certains éléments supprimés depuis peuvent réapparaître. Les IA connectées sont donc désactivées, les relances et les apprentissages attendent votre intervention, et **Toujours** dans une Fleet vous demande d’abord votre accord (les faits succincts vont dans **Jamais**).

Le partage de vos données est également désactivé : le partage du Graph d’équipe, le Network, le travail dans le second cerveau, les demandes des autres Machines, la recherche de contacts professionnels et le partage des questions posées à l’assistance. Rien n’est supprimé, et Faire reste tel que vous l’avez configuré. Les éléments conservés ou désactivés sont indiqués par leur nom sous **Sauvegarde** : **Garder** ou **Remettre** pour chacun.

Vous pouvez aussi exporter **Tout** avec une phrase secrète, conserver l’export sur un autre disque, puis l’importer pour restaurer vos données. Voir [Bien démarrer](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Niveaux de sécurité

**Standard** conserve les réglages par défaut actuels. **Prudent** n’affiche aucun texte dans les notifications, n’enregistre aucun identifiant de connexion et partage moins de données. Il conserve tout votre historique, comme Standard. L’admin d’une Fleet Travail peut rendre la Fleet prudente. Voir [Niveaux de sécurité](security-levels.md).

## Connexion

Pour accéder au tableau de bord d’une Machine hébergée, vous avez besoin d’une clé d’accès, ou d’une connexion avec Google ou Microsoft accompagnée d’un code d’authentification.

## Connexions

L’article de chaque connexion indique ce qu’elle lit et ce qu’elle peut envoyer. Vous pouvez déconnecter chacune d’elles à tout moment : voir [Connexions](connections.md).

## Aide

L’aide fonctionne sur votre propre Machine et ne peut pas voir vos données. Seul le sujet de chaque question est transmis à l’équipe The Machine, jamais vos mots. Voir [Demander de l’aide](help-chat.md#what-the-team-sees).

## En savoir plus

- [Sécurité](/security) : comment elle est conçue, ce que notre équipe peut ou ne peut pas voir, et comment nous recherchons les problèmes.
- [Avis de confidentialité](/privacy) et [conditions de traitement des données](/dpa).
- Vous avez trouvé un problème de sécurité ? Consultez la [politique de sécurité](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
