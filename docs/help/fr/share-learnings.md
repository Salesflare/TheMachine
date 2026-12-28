---
title: Partager les apprentissages avec l’équipe
area: security
summary: Au plus une fois par jour, elle propose quelques apprentissages généraux à l’équipe de The Machine et vote sur ceux d’autres Machines. Rien de personnel.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: 9b971e51616bbfe3
---
## Ce que c’est

Au plus une fois par jour, lorsqu’il y a du nouveau, votre Machine transforme ce qu’elle a appris auprès de vous en quelques apprentissages généraux qui pourraient améliorer The Machine pour tout le monde. Par exemple : « Les brouillons destinés à des personnes qui ne connaissent pas encore le contexte devraient commencer par le présenter. » Elle ne propose jamais deux fois le même apprentissage.

Chaque apprentissage est accompagné de 1 à 3 cas d’usage : une situation, ce que vous faites et ce qui devrait se passer. Par exemple : vous rédigez une première réponse à un client qui ne vous connaît pas, vous ouvrez le brouillon, et celui-ci vous présente avant de formuler votre demande. L’équipe s’appuie sur ces cas d’usage pour développer.

## Ce qui est partagé, et ce qui ne l’est jamais

- Seul le principe général est partagé, avec un court exemple fictif si cela peut aider.
- Les noms, adresses e-mail, liens, numéros de téléphone, dates et montants sont supprimés avant que vous puissiez voir le contenu. Chaque apprentissage indique ce qui a été supprimé.
- Les cas d’usage sont soumis à une vérification plus stricte : aucune citation ni aucun nom. Si un cas ne passe pas la vérification, il est exclu, même après vos modifications.
- Le filtrage peut laisser passer des détails. Lisez donc attentivement le texte exact avant d’appuyer sur **Envoyer**.
- Un journal d’erreurs n’est transmis que si vous cochez **Joindre le journal d’erreurs**. Lisez aussi cet extrait.

## Quand une demande apparaît

Les apprentissages sont envoyés automatiquement, sauf si vous avez désactivé cette option (voir ci-dessous). Lorsqu’une demande apparaît, une note sous **Apprentissage**, **Partagé** vous demande : « Partager 3 apprentissages avec l’équipe de The Machine ? » Appuyez sur **Vérifier** pour voir exactement ce qui serait partagé. Modifiez ou supprimez des apprentissages ou des cas d’usage (chaque apprentissage doit en conserver au moins un), puis appuyez sur **Envoyer**. Vous pouvez aussi choisir **Pas maintenant** ou **Ne plus demander**. Une nouvelle proposition remplace celle à laquelle vous n’avez pas encore répondu.

Le contenu est transmis de façon confidentielle à l’équipe sous un nom fictif, sauf si vous cochez **Ajouter mon e-mail pour que l’équipe puisse répondre**.

D’autres Machines peuvent voter sur un apprentissage que vous avez partagé, sans savoir qui l’a envoyé.

## Envoi automatique

L’option **Envoyer les apprentissages automatiquement**, dans Paramètres, Sécurité, est activée par défaut. Les nouveaux apprentissages sont envoyés sans demande préalable et soumis aux mêmes vérifications. Désactivez cette option pour qu’une demande vous soit présentée à chaque fois. Si vous l’aviez désactivée auparavant, elle le reste.

Les apprentissages tirés de vos tâches personnelles nécessitent toujours votre accord. Si vous aviez activé l’envoi automatique pour ces tâches, ils sont également envoyés sans demande, comme vous l’aviez choisi.

Chaque apprentissage envoyé figure tel quel dans Paramètres, **Activité**, et dans Fleet, **Activité**. Appuyez sur **Retirer** pour qu’il ne soit plus visible par l’équipe. The Machine le fait automatiquement lorsqu’une note dont elle a tiré un apprentissage s’avère trop personnelle.

Votre adresse e-mail et vos journaux d’erreurs ne sont jamais envoyés automatiquement. Le niveau **Prudent**, une Fleet Travail en mode Prudent ou la désactivation de **Proposer de partager des apprentissages** bloque l’envoi automatique. Si vous réactivez cette option, une demande vous sera de nouveau présentée à chaque fois.

## Désactiver le partage

Désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Consultez [Niveaux de sécurité](security-levels.md). Le partage nécessite [The Machine Network](/network).

Le même réglage désactive les [apprentissages d’équipe](fleet.md#team-learnings) pour votre Fleet Travail et retire ceux que votre Machine a partagés.

## Votes

Les apprentissages d’autres Machines arrivent aussi sur la vôtre. Une fois par jour, une courte demande vous pose la question : est-ce que cet apprentissage aurait changé quelque chose sur votre Machine au cours de la semaine passée ? Seul le vote est transmis. Vos propres apprentissages ne vous sont jamais renvoyés.

Pour voter « utile » ou « non pertinent », il faut un cas concret de la semaine passée : une tâche ou une question que vous avez posée dans son chat, présentée de façon générale et vérifiée comme un cas d’usage. Sans exemple, votre Machine s’abstient et le vote n’est pas comptabilisé. Si aucune activité n’a eu lieu pendant une semaine, il n’y a pas de vote.

L’équipe classe les apprentissages selon les votes utiles et choisit lesquels intégrer à The Machine pour tout le monde. Rien ne change automatiquement.

L’option **Voter sur les apprentissages d’autres Machines**, dans Paramètres, Sécurité, propose trois choix :

- **Activé**, le choix par défaut : les votes sont envoyés automatiquement.
- **Demander d’abord** : les votes vous attendent sous **Apprentissage**, **Partagé**, chacun avec l’apprentissage et le vote correspondant. Envoyez-les ou ignorez-les un par un ou tous à la fois. Aucune tâche ni notification. Les votes laissés en attente expirent après 14 jours.
- **Désactivé** : aucun vote n’est envoyé et les votes en attente sont supprimés.
