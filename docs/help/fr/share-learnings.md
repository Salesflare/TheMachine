---
title: Partager les apprentissages avec l’équipe
area: security
summary: Au plus une fois par jour, votre Machine envoie quelques apprentissages généraux à l’équipe The Machine et vote sur les apprentissages d’autres Machines.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: e9c729ea48da8198
---
## Ce que c’est

Au plus une fois par jour, lorsqu’il y a du nouveau, votre Machine transforme ce qu’elle a appris auprès de vous en quelques apprentissages généraux qui pourraient améliorer The Machine pour tout le monde. Par exemple : « Les brouillons destinés à des personnes qui ne connaissent pas encore le contexte devraient commencer par le présenter. » Elle ne propose jamais deux fois le même apprentissage.

Chaque apprentissage est accompagné de 1 à 3 cas d’usage : une situation, ce que vous faites et ce qui devrait se passer. Par exemple : vous rédigez une première réponse à un client qui ne vous connaît pas, vous ouvrez le brouillon, et celui-ci vous présente avant de formuler votre demande. L’équipe s’appuie sur ces cas d’usage pour développer.

## Ce qui est partagé, et ce qui ne l’est jamais

- Seul le principe général est partagé, avec un court exemple fictif si cela peut aider.
- Aucun contenu d’une conversation réglée sur **Vous seul**, ni d’une conversation avec une personne que vous gardez privée.
- Les noms, adresses e-mail, liens, numéros de téléphone, dates et montants sont d’abord supprimés, aussi bien que possible. Chaque apprentissage indique ce qui a été supprimé.
- Les cas d’usage sont soumis à une vérification plus stricte : aucune citation ni aucun nom. Si un cas ne passe pas la vérification, il est exclu, même après vos modifications.
- Le filtrage peut laisser passer certains détails. Quand votre Machine vous le demande, lisez le texte exact avant de toucher **Envoyer**.
- Un journal d’erreurs n’est transmis que si vous cochez **Joindre le journal d’erreurs**. Lisez aussi cet extrait.

## Quand une demande apparaît

Les apprentissages sont envoyés automatiquement, sauf si vous avez choisi de recevoir une demande de confirmation ou s’ils proviennent de tâches Perso (voir ci-dessous).

Quand votre Machine vous le demande, une note sous **Apprentissage**, **Partagé** affiche « Partager 3 apprentissages avec l’équipe The Machine ? » Touchez **Vérifier** pour voir exactement ce qui serait envoyé. Modifiez ou supprimez chaque apprentissage ou cas d’usage (chaque apprentissage doit en conserver au moins un), puis touchez **Envoyer**. Vous pouvez aussi choisir **Pas maintenant** ou **Ne plus demander**. Une nouvelle proposition remplace celle à laquelle vous n’avez pas encore répondu.

Le contenu est transmis de façon confidentielle à l’équipe sous un nom fictif, sauf si vous cochez **Ajouter mon e-mail pour que l’équipe puisse répondre**.

D’autres Machines peuvent voter sur un apprentissage que vous avez partagé, sans savoir qui l’a envoyé.

## Envoi automatique

Les nouveaux apprentissages sont envoyés automatiquement, après les mêmes vérifications. Si vous aviez choisi de recevoir une demande à chaque fois, ce choix reste inchangé.

Les apprentissages tirés de vos tâches Perso nécessitent toujours votre accord. La façon dont vous écrivez est exclue de ces apprentissages lorsque votre Machine l’a apprise à partir d’une tâche Perso, donc aucune demande ne vous est envoyée à ce sujet. Si vous aviez vous-même activé leur envoi automatique auparavant, ils sont également envoyés automatiquement, comme vous l’aviez choisi.

Chaque apprentissage envoyé, y compris ceux envoyés automatiquement, apparaît tel qu’il a été transmis dans Paramètres, **Activité**, ainsi que dans Fleet, **Activité**. Touchez **Retirer** à cet endroit : l’équipe ne le voit alors plus. The Machine le fait automatiquement si la note dont elle a tiré un apprentissage s’avère trop privée.

Votre adresse e-mail et vos journaux d’erreurs ne sont jamais envoyés automatiquement. Dans une Fleet Travail en mode **Prudent**, votre accord est demandé à chaque fois. Le mode **Prudent**, ou la désactivation de **Aider à améliorer The Machine**, bloque l’envoi des apprentissages.

## Désactiver le partage

Désactivez **Aider à améliorer The Machine** dans Paramètres, Sécurité. Ce réglage transmet à notre équipe des conseils généraux, des votes sur les conseils, des [sujets de l’aide](help-chat.md#what-the-team-sees) et des [rapports d’erreur](error-reports.md). Les noms, adresses, numéros et dates sont d’abord supprimés, aussi bien que possible. Jamais vos messages, tâches ni brouillons. Cette option nécessite [The Machine Network](/network).

Lorsque vous la réactivez, les éléments que vous aviez désactivés séparément restent désactivés. La ligne sous le réglage les indique, et **Tout activer** permet de tout réactiver à cet endroit. Consultez aussi [Niveaux de sécurité](security-levels.md).

Le même réglage désactive les [apprentissages d’équipe](fleet.md#team-learnings) pour votre Fleet Travail et retire ceux que votre Machine a partagés.

## Votes

Les apprentissages partagés depuis d’autres instances de Machine arrivent aussi sur la vôtre. Une fois par jour, une brève vérification demande : « Cela aurait-il changé quelque chose sur votre Machine au cours de la semaine passée ? » Seul le vote est renvoyé, accompagné d’une brève raison formulée en termes généraux. Vos propres apprentissages ne vous sont jamais renvoyés.

Pour voter « utile » ou « non pertinent », il faut un cas concret de la semaine passée : une tâche ou une question que vous avez posée dans son chat, présentée de façon générale et vérifiée comme un cas d’usage. Sans exemple, votre Machine s’abstient et le vote n’est pas comptabilisé. Si aucune activité n’a eu lieu pendant une semaine, il n’y a pas de vote.

L’équipe classe les apprentissages selon les votes utiles et choisit lesquels intégrer à The Machine pour tout le monde. Rien ne change automatiquement.

Elle vote automatiquement. Si vous aviez choisi une autre option, ce choix reste inchangé :

- **Demander d’abord** : les votes vous attendent sous **Apprentissage**, **Partagé**, chacun avec l’apprentissage et le vote correspondant. Envoyez-les ou ignorez-les un par un ou tous à la fois. Aucune tâche ni notification. Les votes laissés en attente expirent après 14 jours.
- **Désactivé** : aucun vote n’est envoyé et les votes en attente ne partent pas.
