---
title: Fleets
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c8c567c70df23b40
---
Une Fleet permet à votre Machine de travailler avec les Machines de votre équipe, de votre famille ou de vos amis, sur The Machine Network. Les échanges sont chiffrés de bout en bout, et votre Machine ne répond qu’en suivant vos règles.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez qui connaît quelqu’un, obtenez des mises en relation et un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est disponible, partagez des tâches et des projets, et posez des questions à la Machine des autres. C’est gratuit ; les Machines hébergées dans la Fleet bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : n’importe qui sur The Machine, une personne à la fois. C’est gratuit. Voir [Amis](friends.md).

## Onglet Fleet

L’onglet s’affiche lorsque vous rejoignez une Fleet. Il comprend un volet pour chaque Fleet, puis les sections Amis, Network, Partage et Activité. Les propriétaires et les admins ont aussi accès à **Gérer**, et une Fleet Travail qui partage son Graph dispose de la section **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le nombre de places, qui paie pour votre Machine et, pour le propriétaire, la carte et les factures de la Fleet. **Quitter cette Fleet** permet de la quitter. Le propriétaire doit d’abord transférer son rôle à quelqu’un d’autre. **Créer une autre Fleet** permet d’en créer une nouvelle.

Chaque option ouvre l’étape correspondante de votre compte. Si le prix change, le montant s’affiche pour confirmation. Sur une Machine auto-hébergée, ces options ouvrent votre compte dans un nouvel onglet, où vous devez vous connecter.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise ainsi que ce qu’elle en a appris. Les apprentissages qui concernent uniquement votre façon de travailler, sans nommer l’entreprise, restent disponibles pendant 7 jours sous **D’un emploi que vous avez quitté**, dans Apprentissages. Vous pouvez les garder ou les supprimer. Ceux dont elle n’est pas sûre sont supprimés avec le reste.

## Poser une question à votre Fleet

Posez la question « qui connaît quelqu’un chez Acme ? » dans l’onglet Fleet, ou sélectionnez **Interroger la Fleet** pour une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son accord si la règle le prévoit.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le volet de votre Fleet Travail. Chaque collègue reçoit un brouillon de réponse préparé à partir de ses propres comptes professionnels. Rien n’est envoyé tant qu’il ne l’a pas fait lui-même. Le brouillon tient compte uniquement de ce qu’il a écrit ou des réunions auxquelles il a participé. Les e-mails reçus uniquement, comme une newsletter ou un e-mail en copie, sont repérés, mais ne donnent lieu à aucun brouillon.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions des collègues : **qui connaît quelqu’un**, **contexte de réunion** (« qui est cette personne invitée ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement les informations déjà partagées avec votre équipe dans le [Graph d’équipe](team-graph.md), jamais les échanges privés, personnels ou sensibles. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**.

Pour désactiver l’une de ces réponses, sélectionnez **Jamais** sous **Partage**. Une règle réglée sur **Me demander d’abord** fonctionne comme **Toujours**, sauf après une restauration sans journal fiable pour la Machine. Dans ce cas, elle reste réglée sur **Me demander d’abord** jusqu’à ce que vous sélectionniez **Garder** ou **Remettre** sous **Sauvegarde**. Tant que le partage du Graph d’équipe est désactivé, les questions sur qui connaît quelqu’un et le contexte des réunions vous sont d’abord adressées.

Les Fleets Travail prudentes, les Fleets Amis et les Fleets Famille vous demandent toujours votre accord au préalable. Les mises en relation, les transferts et les questions gratuites gardent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine consigne la façon dont votre équipe travaille, à partir des échanges clients déjà partagés dans le Graph d’équipe, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception du support, avec le modèle de remboursement. » Ils s’affichent dans le volet de votre Fleet Travail, sous **Apprentissages de l’équipe**, et sont visibles par tout le monde dans la Fleet. Chacun est consigné sous **Activité**. Personne n’est sollicité au préalable.

- Seuls les échanges auxquels une personne de votre équipe a participé sont pris en compte. Jamais les échanges privés, personnels ou sensibles.
- Seuls les éléments valables pour plusieurs clients sont retenus : un processus, un outil, un style d’écriture ou la répartition des tâches. Jamais les informations sur un seul client, les commentaires sur votre propre produit, ni les noms, adresses, numéros ou citations.
- Les éléments dont elle n’est pas sûre sont écartés.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche professionnelle pour cette entreprise. Vos propres faits, règles et compétences restent prioritaires, et les tâches personnelles ne s’appuient jamais sur ces apprentissages. Une tâche qui en utilise un le précise, par exemple : « Apprentissage de l’équipe utilisé : les remboursements sont envoyés depuis la boîte de réception du support. » Sélectionnez **Retirer** pour le supprimer pour toute la Fleet.

Toute personne dans la Fleet peut **Retirer** un apprentissage : il disparaît pour tout le monde et ne sera pas recréé. Pour désactiver cette option, désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Les Fleets Travail prudentes n’en reçoivent aucun.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui nécessitent votre attention s’affichent dans les tâches, sous Travail : un client qui attend la réponse d’un collègue, une entreprise sans activité depuis au moins deux semaines, deux collègues qui écrivent aux mêmes personnes ou une réunion partagée.

- Une tâche indique qui doit agir, depuis quand, ce qui a été demandé et ce qui est en jeu, par exemple un projet en cours. Si elle n’a rien de précis à signaler, l’information reste dans le brief et ne devient pas une tâche.
- L’entreprise et les collègues renvoient vers leurs pages. **Détails** affiche ce qu’ils ont écrit (sélectionnez-le pour le lire), ce qui est en jeu, les personnes de l’équipe en contact et leurs échanges les plus récents. Seules les informations partagées dans le [Graph d’équipe](team-graph.md) sont incluses.
- Si ce qu’ils ont écrit se trouve uniquement dans les e-mails d’un collègue, la tâche indique qui contacter.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses s’affichent dans la tâche.
- **Pas nécessaire** clôt la tâche et le brief en tient compte. Elle ne réapparaît qu’en cas de nouvel élément.
- Dès qu’une personne répond ou se charge de la tâche, celle-ci se clôt automatiquement. Une tâche concernant une entreprise pour laquelle vous en avez déjà une est ajoutée à cette tâche existante.

## Demandes de brief

Chaque matin, la Machine d’un collègue dont le brief d’équipe est activé demande à votre Machine des nombres et des dates. Dans une Fleet Travail, votre Machine répond automatiquement, uniquement à partir des informations déjà partagées dans le [Graph d’équipe](team-graph.md), et ne répond pas lorsque le partage du Graph d’équipe est désactivé. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour arrêter le partage, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Le brief de vos collègues indiquera alors que vous n’avez pas répondu.

Dans une Fleet prudente, les demandes apparaissent dans l’onglet Fleet, sous **Demandes de brief**. Choisissez **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé tant que vous n’avez pas choisi, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail client est partagé avec votre équipe après que vous l’avez vérifié. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Un propriétaire ou un admin peut connecter Stripe ou Intercom une seule fois, puis partager le service avec l’équipe depuis **Connexions partagées** dans l’onglet Fleet. Les collègues peuvent consulter les données, mais pas les modifier, et peuvent voir qui les a partagées. Seuls les admins peuvent modifier ou arrêter le partage. Voir [Stripe](stripe.md) et [Intercom](intercom.md).

## Réponses de votre Machine

Réglez les réponses séparément pour chaque Fleet, dans le volet Partage. Voir [Règles de partage](sharing-rules.md). Vous trouverez aussi un raccourci dans **Paramètres** : **Règles Fleet**.

## Connexion avec le compte professionnel

Autorisez les collègues à rejoindre la Fleet avec leur compte professionnel. Dans une Fleet Travail hébergée, un propriétaire ou un admin connecté à Google Workspace ou Microsoft 365 peut activer **Connexion avec le compte professionnel** sur la page Compte.

Les collègues qui se connectent avec le domaine de leur entreprise voient **Demander à rejoindre**. Un propriétaire ou un admin doit **Approuver** chaque demande. Les comptes Gmail personnels et Outlook.com ne sont jamais acceptés.

Retirer une personne de la Fleet la déconnecte partout.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Les amis et le Network](friends.md).

## Pour les propriétaires et les admins

La section **Gérer** de l’onglet Fleet répertorie chaque Fleet que vous gérez, ainsi que ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez envoyer des invitations, modifier les rôles, retirer des membres et répondre aux demandes pour rejoindre la Fleet directement depuis cette page. Si une modification change le prix, votre compte s’ouvre pour que vous puissiez la confirmer. Sur une Machine auto-hébergée, la page indique les membres de la Fleet et contient un lien vers ses paramètres dans votre compte, où vous pouvez gérer les membres et les invitations.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son volet et dans Gérer, ouvre les paramètres de cette Fleet dans votre compte : connexions partagées, sécurité, connexion avec le compte professionnel, Machines autorisées à répondre, ainsi que ces deux sections :

- **Retirés récemment** : chaque personne qui a été retirée ou qui est partie. « Retirée, confirmé » signifie que sa Machine a supprimé les données professionnelles et qu’elle est déconnectée partout. En attendant, le statut indique **En attente** et en précise la raison.
- **Activité** : qui a fait quoi et quand : invitations, arrivées, retraits, rôles, Machines hébergées, facturation, connexions partagées et approbations. La section indique aussi chaque fois qu’un membre de notre équipe d’assistance a consulté le rapport ou les journaux d’une Machine. Jamais le contenu des messages. **Télécharger le CSV** permet de les exporter. Ils sont conservés pendant 12 mois.

**Me demander avant de démarrer la Machine d’un membre**, pour le propriétaire : lorsque l’option est activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Lorsqu’elle est désactivée, la Machine démarre immédiatement dans une Fleet gratuite et vous en êtes informé. Une Machine payante attend toujours votre confirmation du montant.

Après avoir sélectionné **Arrêter le partage**, une connexion partagée affiche « Retirée, confirmé » dès que toutes les Machines en ont perdu l’accès.
