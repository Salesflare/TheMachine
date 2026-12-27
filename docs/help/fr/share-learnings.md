---
title: Partager les apprentissages avec l’équipe
area: security
summary: Au plus une fois par jour, votre Machine propose quelques apprentissages généraux à l’équipe The Machine et vote sur les apprentissages d’autres Machines. Aucun élément personnel.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: c31102c68c79a7fa
---
## De quoi s’agit-il ?

Au plus une fois par jour, lorsqu’il y a du nouveau, votre Machine transforme ce qu’elle a appris à vos côtés en quelques apprentissages généraux qui pourraient améliorer The Machine pour tout le monde. Par exemple : « Les brouillons destinés à des personnes qui ne connaissent pas encore le contexte devraient le présenter d’abord. » Elle ne propose jamais deux fois le même apprentissage.

Chaque apprentissage comprend de 1 à 3 cas d’utilisation : une situation, ce que vous faites et ce qui devrait se passer. Par exemple : vous répondez pour la première fois à un client qui ne vous connaît pas ; vous ouvrez le brouillon ; il vous présente avant de formuler la demande. L’équipe s’en sert pour orienter ses développements.

## Ce qui est partagé, et ce qui ne l’est jamais

- Seul le principe général est partagé, avec un court exemple fictif si cela peut aider.
- Les noms, adresses e-mail, liens, numéros de téléphone, dates et montants sont supprimés avant que vous puissiez consulter le contenu. Chaque apprentissage indique ce qui a été supprimé.
- Les cas d’utilisation font l’objet de vérifications plus strictes : ils ne contiennent ni citation ni nom. Ceux qui ne passent pas ces vérifications sont exclus, même après vos modifications.
- Le filtrage peut laisser passer certains détails. Lisez donc le texte exact avant d’appuyer sur **Envoyer**.
- Le journal d’erreurs n’est envoyé que si vous cochez **Joindre le journal d’erreurs**. Lisez aussi cet extrait.

## Quand vous recevez une demande

Les apprentissages sont envoyés automatiquement, sauf si vous avez désactivé cette option (voir ci-dessous). Lorsqu’une demande vous est envoyée, une note apparaît sous **Apprentissage**, **Partagé** : « Partager 3 apprentissages avec l’équipe The Machine ? » Appuyez sur **Vérifier** pour voir exactement ce qui serait envoyé. Modifiez ou supprimez des apprentissages ou des cas d’utilisation (chaque apprentissage doit en conserver au moins un), puis appuyez sur **Envoyer**. Vous pouvez aussi choisir **Pas maintenant** ou **Ne plus demander**. Une nouvelle proposition remplace celle à laquelle vous n’avez pas encore répondu.

Le contenu est transmis à l’équipe de manière confidentielle et sous un nom fictif, sauf si vous cochez **Ajouter mon e-mail pour que l’équipe puisse répondre**.

D’autres Machines peuvent voter sur un apprentissage que vous avez partagé, sans savoir qui l’a envoyé.

## Envoi automatique

L’option **Envoyer les apprentissages automatiquement**, dans Paramètres, Sécurité, est activée par défaut. Les nouveaux apprentissages sont envoyés sans vous demander votre avis et font l’objet des mêmes vérifications. Désactivez-la pour recevoir une demande à chaque fois. Si vous l’aviez déjà désactivée, elle le reste.

Les apprentissages issus de vos tâches personnelles nécessitent toujours votre accord. Si vous aviez vous-même activé l’envoi automatique auparavant, ils sont aussi envoyés automatiquement, comme vous l’aviez choisi.

Tous les apprentissages envoyés figurent dans Paramètres, **Activité**, et dans Fleet, **Activité**, exactement tels qu’ils ont été transmis. Appuyez sur **Retirer** pour qu’ils ne soient plus visibles par l’équipe.

Votre adresse e-mail et vos journaux d’erreurs ne sont jamais envoyés automatiquement. Le niveau **Prudent**, un Fleet Travail en mode Prudent ou la désactivation de **Proposer de partager des apprentissages** interrompt l’envoi automatique. Si vous réactivez l’option, une demande vous est de nouveau présentée à chaque fois.

## Désactiver le partage

Désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Consultez l’article [Niveaux de sécurité](security-levels.md). Le partage nécessite [The Machine Network](/network).

Le même réglage désactive les [apprentissages d’équipe](fleet.md#team-learnings) de votre Fleet Travail et retire ceux que votre Machine a partagés.

## Votes

Les apprentissages d’autres Machines arrivent aussi sur la vôtre. Une fois par jour, une courte vérification vous demande si cet apprentissage aurait changé quelque chose sur votre Machine au cours de la semaine passée. Seul le vote est transmis. Vos propres apprentissages ne vous sont jamais renvoyés.

Pour voter « utile » ou « pas pertinent », vous devez indiquer un cas concret de la semaine passée : une tâche ou quelque chose que vous avez demandé dans son chat, décrit de façon générale et vérifié comme un cas d’utilisation. Sans exemple, votre Machine s’abstient et le vote n’est pas comptabilisé. Si aucune activité n’a eu lieu pendant une semaine, aucun vote n’est envoyé.

L’équipe classe les apprentissages selon les votes « utile » et choisit ceux qui seront intégrés à The Machine pour tout le monde. Rien ne change automatiquement.

L’option **Voter sur les apprentissages d’autres Machines**, dans Paramètres, Sécurité, propose trois choix :

- **Activé**, le choix par défaut : votre Machine vote automatiquement.
- **Demander d’abord** : les votes attendent votre réponse sous **Apprentissage**, **Partagé**, avec l’apprentissage et le vote correspondant. Envoyez-les ou ignorez-les un par un ou tous à la fois. Aucune tâche ni notification n’est créée. Les votes auxquels vous ne donnez pas suite expirent après 14 jours.
- **Désactivé** : aucun vote n’est envoyé et les votes en attente sont supprimés.
