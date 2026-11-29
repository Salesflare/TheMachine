---
title: Fleets
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 7e96b4c09dbccb4b
---
Une Fleet permet à votre Machine de collaborer avec les Machines de votre équipe, de votre famille ou de vos amis, via The Machine Network. Les informations qu’elles échangent sont chiffrées de bout en bout, et votre Machine répond uniquement selon vos règles.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez qui connaît quelqu’un, obtenez des mises en relation et un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est libre, partagez des tâches et des projets, et posez des questions à la Machine des autres. Gratuit. Les Machines hébergées qui en font partie bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : n’importe qui sur The Machine, une personne à la fois. Gratuit. Voir [Amis](friends.md).

## L’onglet Fleet

Il s’affiche dès que vous rejoignez une Fleet. Vous y trouverez un volet pour chaque Fleet, puis Amis, Network, Partage et Activité. Les propriétaires et les administrateurs ont aussi accès à **Gérer**. Une Fleet Travail qui partage son Graph dispose également de **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le nombre de places, qui paie votre Machine et, pour le propriétaire, la carte et les factures de la Fleet. **Quitter cette Fleet** vous permet de la quitter. Le propriétaire doit d’abord transférer son rôle à quelqu’un d’autre. **Créer une autre Fleet** permet d’en créer une nouvelle.

Chaque option ouvre la section correspondante de votre compte. Si le prix change, le montant à confirmer s’affiche d’abord. Sur une Machine auto-hébergée, l’option ouvre votre compte dans un nouvel onglet, où vous pouvez vous connecter.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise et ce qu’elle en a appris. Les apprentissages qui concernent uniquement votre façon de travailler, sans rien révéler sur l’entreprise, sont conservés pendant 7 jours sous **D’un emploi que vous avez quitté**, dans Apprentissage. Vous pouvez les conserver ou les supprimer. Ceux qui sont incertains sont supprimés avec le reste.

## Poser une question à votre Fleet

Posez la question « qui connaît quelqu’un chez Acme ? » depuis l’onglet Fleet, ou choisissez **Demander à la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son accord si ses règles l’exigent.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le volet de votre Fleet Travail. Chaque collègue reçoit un brouillon de réponse préparé à partir de ses comptes professionnels. Rien ne vous est transmis avant qu’il ne l’envoie. Le brouillon tient uniquement compte de ce qu’il a écrit ou des réunions auxquelles il a participé. Les e-mails simplement reçus, comme une newsletter ou un e-mail en copie, apparaissent comme trouvés, mais ne génèrent aucun brouillon.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions de vos collègues : **qui connaît quelqu’un**, **contexte de réunion** (« qui est cet invité ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement les informations déjà partagées avec votre équipe dans le [Graph d’équipe](team-graph.md), jamais les fils privés, personnels ou sensibles. Chaque réponse s’affiche dans l’onglet Fleet, sous **Activité**.

Pour désactiver une réponse, choisissez **Jamais** sous **Partage**. Une règle réglée sur **Me demander d’abord** fonctionne comme **Toujours**. Tant que le partage du Graph d’équipe est désactivé, les questions sur les personnes que quelqu’un connaît et le contexte des réunions vous sont d’abord soumises.

Les Fleet Travail prudentes, Amis et Famille vous demandent toujours d’abord votre accord. Les mises en relation chaleureuses, les transferts et les questions gratuites gardent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine consigne les méthodes de travail de votre équipe à partir des fils clients déjà partagés dans le Graph d’équipe, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception du support, à l’aide du modèle de remboursement. » Ces apprentissages apparaissent dans le volet de votre Fleet Travail, sous **Apprentissages de l’équipe**, où toute l’équipe peut les consulter. Chacun est également consigné sous **Activité**. Personne n’est sollicité au préalable.

- Seuls les fils auxquels une personne de votre équipe a participé sont pris en compte. Jamais les fils privés, personnels ou sensibles.
- Seuls les éléments qui se vérifient auprès de plusieurs clients sont retenus : un processus, un outil, un style d’écriture ou la répartition des tâches. Rien qui concerne un seul client, aucun commentaire sur votre propre produit, et aucun nom, adresse, numéro ou citation.
- Les éléments incertains sont écartés.

Votre Machine tient compte des apprentissages pertinents lorsqu’elle prépare une tâche professionnelle pour cette entreprise. Vos propres faits, règles et compétences restent prioritaires, et les tâches personnelles ne s’appuient jamais sur ces apprentissages. Une tâche qui s’appuie sur l’un d’eux le précise, par exemple : « Apprentissage de l’équipe utilisé : les remboursements sont envoyés depuis la boîte de réception du support. » Touchez **Retirer** pour le supprimer de toute la Fleet.

Toute personne dans la Fleet peut **Retirer** un apprentissage : il disparaît pour tout le monde et ne sera pas créé à nouveau. Pour désactiver cette option, désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Les Fleet Travail prudentes n’en reçoivent aucun.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui nécessitent votre attention apparaissent dans les tâches, sous Travail : un client qui attend une réponse d’un collègue, une entreprise sans activité depuis deux semaines ou plus, deux collègues qui écrivent aux mêmes personnes ou une réunion partagée.

- Une tâche indique qui doit agir, depuis quand, ce qui a été demandé et ce qui est en jeu, comme un projet en cours. S’il n’y a rien de précis à ajouter, l’élément reste une ligne dans le brief et ne devient pas une tâche.
- L’entreprise et les collègues renvoient vers leurs pages. **Détails** indique ce qu’ils ont écrit (touchez pour le lire), ce qui est en jeu, les personnes de l’équipe en contact et leurs derniers fils, uniquement ceux que le [Graph d’équipe](team-graph.md) partage.
- Si le message se trouve uniquement dans la boîte mail d’un collègue, la tâche indique qui contacter.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses s’affichent dans la tâche.
- **Pas nécessaire** clôt la tâche et le brief en tient compte. Elle ne réapparaît qu’en cas de nouveauté.
- Quand quelqu’un répond ou prend la tâche en charge, elle se clôt automatiquement. Une tâche concernant une entreprise pour laquelle vous en avez déjà une est ajoutée à cette tâche.

## Demandes de brief

Chaque matin, un collègue qui a activé le brief d’équipe demande à votre Machine des nombres et des dates. Dans une Fleet Travail, votre Machine répond automatiquement, uniquement avec les informations déjà partagées dans le [Graph d’équipe](team-graph.md), et ne répond pas si le partage du Graph d’équipe est désactivé. Chaque réponse s’affiche dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour désactiver cette option, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre collègue verra alors dans son brief que vous n’avez pas répondu.

Dans une Fleet prudente, les demandes apparaissent dans l’onglet Fleet, sous **Demandes de brief**. Choisissez **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé avant votre choix, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail client est partagé avec votre équipe après que vous l’avez vérifié. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Un propriétaire ou un administrateur peut connecter Stripe ou Intercom une seule fois et partager la connexion avec l’équipe depuis **Connexions partagées**, dans l’onglet Fleet. Les collègues peuvent consulter la connexion, mais pas la modifier, et voient qui l’a partagée. Seuls les administrateurs peuvent la modifier ou y mettre fin. Voir [Stripe](stripe.md) et [Intercom](intercom.md).

## Réponses de votre Machine

Définissez les règles pour chaque Fleet, dans le volet Partage. Voir [Règles de partage](sharing-rules.md). **Paramètres** propose un raccourci : **Règles Fleet**.

## Connexion avec le compte de l’entreprise

Permettez à vos collègues de rejoindre la Fleet avec leur compte professionnel. Dans une Fleet Travail hébergée, un propriétaire ou un administrateur connecté à Google Workspace ou Microsoft 365 peut activer **Connexion avec le compte de l’entreprise** sur la page Compte.

Les collègues qui se connectent avec le domaine de l’entreprise voient **Demander à rejoindre**. Un propriétaire ou un administrateur doit **Approuver** chaque demande. Les comptes Gmail personnels et Outlook.com ne sont jamais acceptés.

Retirer une personne de la Fleet la déconnecte partout.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Les amis et le Network](friends.md).

## Pour les propriétaires et les administrateurs

**Gérer**, dans l’onglet Fleet, répertorie chaque Fleet que vous gérez : ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez y inviter des personnes, modifier les rôles, retirer des membres et répondre aux demandes d’adhésion. Tout changement qui modifie le prix ouvre votre compte pour confirmation. Sur une Machine auto-hébergée, vous voyez les membres et un lien vers les paramètres de cette Fleet dans votre compte, où vous pouvez gérer les membres et les invitations.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son volet et dans Gérer, ouvre les paramètres de cette Fleet dans votre compte : connexions partagées, sécurité, connexion avec le compte de l’entreprise, Machine chargée de répondre et les deux options suivantes :

- **Personnes retirées récemment** : chaque personne qui a été retirée ou qui est partie. « Retirée, confirmée » signifie que sa Machine a supprimé les données professionnelles et que la personne est déconnectée partout. En attendant, le statut indique **En attente** et en précise la raison.
- **Activité** : qui a fait quoi et quand : invitations, adhésions, départs, rôles, Machines hébergées, facturation, connexions partagées et approbations. Sont également consignées chaque consultation, par notre équipe d’assistance, du rapport de Machine d’un membre ou de ses journaux. Jamais le contenu des messages. **Télécharger le CSV** permet de l’exporter. Les données sont conservées 12 mois.

Pour le propriétaire, l’option **Me demander avant de démarrer la Machine d’un membre** permet de décider du fonctionnement : activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Désactivée, la Machine démarre immédiatement dans une Fleet gratuite et vous en êtes informé. Une Machine payante attend toujours que vous confirmiez le montant.

Après avoir choisi **Arrêter le partage**, une connexion partagée affiche « Retirée, confirmée » dès que toutes les Machines en ont perdu l’accès.
