---
title: Fleet
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 5fd397e948d97541
---
Une Fleet permet à votre Machine de travailler avec les Machines de votre équipe, de votre famille ou de vos amis, via The Machine Network. Les échanges sont chiffrés de bout en bout, et votre Machine répond uniquement selon vos règles.

Avec la version 2 du format de message du Network, les Machines utilisent un échange de clés hybride post-quantique (X25519 + ML-KEM-768) pour protéger les nouveaux messages si quelqu’un les enregistre afin de les déchiffrer plus tard. Les Machines plus anciennes peuvent toujours recevoir des messages avec la version 1, qui utilise uniquement X25519.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez qui connaît quelqu’un, obtenez des mises en relation et un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est disponible, partagez des tâches et des plans, et posez des questions à la Machine de chacun. Gratuit. Les Machines hébergées dans cette Fleet bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : toute personne sur The Machine, une par une. Gratuit. Voir [Amis](friends.md).

## L’onglet Fleet

Il s’affiche dès que vous rejoignez une Fleet. Vous y trouverez un panneau pour chaque Fleet, puis Amis, Network, Partage et Activité. Les propriétaires et les admins voient aussi **Gérer**, et une Fleet Travail qui partage son Graph voit **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le nombre de places, qui paie pour votre Machine et, pour la personne propriétaire, la carte bancaire et les factures de la Fleet. **Quitter cette Fleet** vous permet de la quitter. La personne propriétaire doit d’abord transférer la Fleet à quelqu’un d’autre. **Créer une autre Fleet** permet d’en créer une nouvelle.

Chaque option ouvre cette étape de votre compte. Si le prix change, le montant s’affiche pour confirmation. Sur une Machine auto-hébergée, votre compte s’ouvre dans un nouvel onglet, où vous vous connectez.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise et ce qu’elle en a appris. Les apprentissages qui portent uniquement sur votre façon de travailler, sans rien révéler sur l’entreprise, sont conservés pendant 7 jours sous **D’un emploi que vous avez quitté**, dans Apprentissage. Vous pouvez les garder ou les retirer. Ceux qui sont incertains sont supprimés avec le reste.

## Poser une question à votre Fleet

Posez la question « qui connaît quelqu’un chez Acme ? » depuis l’onglet Fleet, ou choisissez **Interroger la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son accord si sa règle l’exige.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le panneau de votre Fleet Travail. Chaque collègue reçoit un brouillon de réponse préparé à partir de ses propres comptes professionnels. Rien ne vous est transmis avant son envoi. Le brouillon tient uniquement compte de ce que la personne a écrit ou des réunions auxquelles elle a participé. Les e-mails simplement reçus, comme une newsletter ou un e-mail en copie, sont indiqués comme trouvés, mais ne donnent lieu à aucun brouillon.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions de vos collègues : **qui connaît quelqu’un**, **contexte de réunion** (« qui est cette personne invitée ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement les informations que le [Graph d’équipe](team-graph.md) partage déjà avec votre équipe, jamais les échanges privés, personnels ou sensibles. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**.

Pour désactiver une réponse, réglez-la sur **Jamais** sous **Partage**. Une règle enregistrée comme **Me demander d’abord** fonctionne comme **Toujours**, sauf après une restauration que vous avez choisi d’effectuer sans journal fiable pour la Machine. Dans ce cas, elle reste réglée sur **Me demander d’abord** jusqu’à ce que vous choisissiez **Garder** ou **Remettre** sous **Sauvegarde**. Quand le partage du Graph d’équipe est désactivé, les questions « qui connaît quelqu’un » et « contexte de réunion » vous sont d’abord soumises.

Les Fleets Travail avec validation, Amis et Famille vous demandent toujours votre accord au préalable. Les mises en relation, les transferts et les questions gratuites conservent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine consigne le mode de fonctionnement de votre équipe à partir des échanges avec les clients que le Graph d’équipe partage déjà, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception du support, avec le modèle de remboursement. » Ces apprentissages apparaissent dans le panneau de votre Fleet Travail, sous **Apprentissages de l’équipe**, et sont visibles par tout le monde dans la Fleet. Chacun est également enregistré sous **Activité**. Personne n’est sollicité au préalable.

- Uniquement les échanges auxquels une personne de votre équipe a participé. Jamais les échanges privés, personnels ou sensibles.
- Uniquement les informations qui se vérifient auprès de plusieurs clients : un processus, un outil, un style d’écriture ou la répartition des tâches. Jamais une information sur un seul client, un avis sur votre propre produit, ni des noms, adresses, numéros ou citations.
- Les informations incertaines sont écartées.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche professionnelle pour cette entreprise. Vos propres faits, règles et compétences sont prioritaires, et les tâches personnelles n’en tiennent jamais compte. Une tâche qui s’appuie sur un apprentissage le précise, par exemple : « Apprentissage de l’équipe utilisé : les remboursements sont envoyés depuis la boîte de réception du support. » Touchez **Retirer** pour le supprimer pour toute la Fleet.

N’importe qui dans la Fleet peut **Retirer** un apprentissage. Il disparaît pour tout le monde et ne sera pas créé à nouveau. Pour désactiver cette option, désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Les Fleets Travail avec validation n’en reçoivent aucun.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui nécessitent votre attention apparaissent dans les tâches, sous Travail : un client qui attend une réponse d’un collègue, une entreprise sans activité depuis au moins deux semaines, deux personnes de votre équipe qui écrivent aux mêmes contacts ou une réunion partagée.

- Une tâche indique qui doit agir, depuis quand, ce que cette personne a demandé et l’enjeu, par exemple un projet en cours. S’il n’y a rien de précis à indiquer, l’élément reste dans le brief sans devenir une tâche.
- L’entreprise et les collègues renvoient vers leurs pages. **Détails** affiche ce qu’ils ont écrit (touchez pour le lire), l’enjeu, les personnes de l’équipe en contact avec eux et leurs échanges récents. Seules les informations partagées par le [Graph d’équipe](team-graph.md) sont incluses.
- Si ce qu’ils ont écrit figure uniquement dans les e-mails d’un collègue, la tâche indique à qui poser la question.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses apparaissent dans la tâche.
- **Pas nécessaire** clôt la tâche et permet au brief d’en tenir compte. Elle ne réapparaît qu’en cas de nouveauté.
- Quand quelqu’un répond ou prend la tâche en charge, elle se clôt automatiquement. Si une tâche porte sur une entreprise pour laquelle vous avez déjà une tâche, elle s’ajoute à celle-ci.

## Demandes de brief

Chaque matin, la Machine d’un collègue dont le brief d’équipe est activé demande à votre Machine des nombres et des dates. Dans une Fleet Travail, votre Machine répond automatiquement en utilisant uniquement les informations déjà partagées par le [Graph d’équipe](team-graph.md). Elle ne répond pas si le partage du Graph d’équipe est désactivé. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour désactiver cette option, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre nom apparaîtra alors dans le brief comme personne n’ayant pas répondu.

Dans une Fleet avec validation, les demandes vous attendent dans l’onglet Fleet, sous **Demandes de brief**. Choisissez **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé avant votre choix, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail sur les clients est partagé avec votre équipe après que vous l’avez vérifié. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Une personne propriétaire ou admin peut connecter Stripe ou Intercom une seule fois et partager la connexion avec l’équipe depuis **Connexions partagées**, dans l’onglet Fleet. Les collègues peuvent consulter la connexion, mais pas la modifier. Ils peuvent voir qui l’a partagée. Seuls les admins peuvent la modifier ou arrêter le partage. Voir [Stripe](stripe.md) et [Intercom](intercom.md).

## Réponses de votre Machine

Configurez les réponses pour chaque Fleet, dans le panneau Partage. Voir [Règles de partage](sharing-rules.md). **Paramètres** propose un raccourci : **Règles Fleet**.

## Connexion avec un compte d’entreprise

Permettez à vos collègues de rejoindre la Fleet avec leur compte d’entreprise. Dans une Fleet Travail hébergée, une personne propriétaire ou admin connectée avec Google Workspace ou Microsoft 365 peut activer **Connexion avec un compte d’entreprise** sur la page Compte.

Les collègues qui se connectent avec le domaine de leur entreprise voient **Demander à rejoindre**. Une personne propriétaire ou admin doit **Approuver** chaque demande. Les comptes Gmail personnels et Outlook.com ne sont jamais acceptés.

Le retrait d’une personne de la Fleet la déconnecte partout.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Les amis et le Network](friends.md).

## Pour les propriétaires et les admins

**Gérer** dans l’onglet Fleet affiche chaque Fleet que vous gérez, avec ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez envoyer des invitations, modifier les rôles, retirer des membres et répondre aux demandes d’adhésion directement depuis cet écran. Une modification qui change le prix ouvre votre compte pour confirmation. Sur une Machine auto-hébergée, cet écran indique les membres de la Fleet et propose un lien vers ses paramètres dans votre compte, où vous gérez les membres et les invitations.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son panneau et dans Gérer, ouvre les paramètres de cette Fleet dans votre compte : connexions partagées, sécurité, connexion avec un compte d’entreprise, Machine chargée de répondre, et les deux options suivantes :

- **Membres retirés récemment** : chaque personne retirée ou ayant quitté la Fleet. « Retrait confirmé » signifie que sa Machine a supprimé les données professionnelles et que la personne est déconnectée partout. En attendant, l’état **En attente** indique la raison.
- **Activité** : qui a fait quoi et quand : invitations, adhésions, retraits, rôles, Machines hébergées, facturation, connexions partagées et approbations. L’activité indique aussi chaque fois que notre équipe d’assistance a consulté le rapport de la Machine d’un membre ou ses journaux. Jamais le contenu des messages. **Télécharger le CSV** permet de l’exporter. Les données sont conservées 12 mois.

**Me demander avant de démarrer la Machine d’un membre**, pour la personne propriétaire : si l’option est activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Si elle est désactivée, la Machine démarre aussitôt dans une Fleet gratuite et vous en êtes informé. Pour une Machine payante, il faut toujours confirmer le montant.

Après avoir choisi **Arrêter le partage**, une connexion partagée affiche « Retrait confirmé » dès que toutes les Machines n’y ont plus accès.
