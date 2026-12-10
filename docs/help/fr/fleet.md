---
title: Fleets
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: b61213d6b571b27d
---
Une Fleet permet à votre Machine de collaborer avec les Machines de votre équipe, de votre famille ou de vos amis, sur The Machine Network. Les messages qu’elles s’échangent sont chiffrés de bout en bout, et votre Machine répond uniquement selon vos règles.

Avec la version 2 du format de message du Network, les Machines utilisent un échange de clés hybride post-quantique (X25519 + ML-KEM-768) pour protéger les nouveaux messages si quelqu’un les enregistre dans le but de les déchiffrer plus tard. Les anciennes Machines peuvent toujours recevoir des messages en version 1, qui utilise uniquement X25519.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez qui connaît quelqu’un, obtenez des mises en relation et un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est libre, partagez des tâches et des projets, et posez des questions à la Machine des autres. Gratuit ; les Machines hébergées dans cette Fleet bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : toute personne sur The Machine, une par une. Gratuit. Voir [Amis](friends.md).

## L’onglet Fleet

Il s’affiche dès que vous rejoignez une Fleet. Vous y trouverez un volet pour chaque Fleet, puis Amis, Network, Partage et Activité. Les propriétaires et les admins ont aussi **Gérer**, et une Fleet Travail qui partage son Graph a également **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le nombre de places, qui paie votre Machine et, pour le propriétaire, la carte et les factures de la Fleet. **Quitter cette Fleet** vous permet de la quitter. Le propriétaire doit d’abord transférer son rôle à quelqu’un d’autre. **Créer une autre Fleet** permet d’en créer une nouvelle.

Chaque option ouvre cette étape de votre compte, et toute modification de prix affiche le montant à confirmer. Sur une Machine auto-hébergée, elles ouvrent votre compte dans un nouvel onglet, où vous vous connectez.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise et ce qu’elle en a appris. Les apprentissages qui portent uniquement sur votre façon de travailler, sans rien nommer de l’entreprise, sont conservés 7 jours dans **D’un emploi que vous avez quitté**, sous Apprentissage. Vous pouvez les garder ou les supprimer. Les apprentissages incertains sont supprimés avec le reste.

## Posez une question à votre Fleet

Demandez « qui connaît quelqu’un chez Acme ? » dans l’onglet Fleet, ou **Demander à la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord si sa règle le prévoit.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le volet de votre Fleet Travail. Chaque collègue reçoit un brouillon de réponse préparé à partir de ses propres comptes professionnels. Rien n’est transmis tant qu’il ne l’a pas envoyé. Le brouillon ne tient compte que de ce que la personne a écrit ou des réunions auxquelles elle a participé. Les e-mails reçus uniquement, comme une newsletter ou un e-mail en copie, sont signalés comme trouvés, mais ne donnent lieu à aucun brouillon.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions de vos collègues : **qui connaît quelqu’un**, **contexte de réunion** (« qui est cette personne invitée ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement ce que le [Graph d’équipe](team-graph.md) partage déjà avec votre équipe, jamais les échanges privés, personnels ou sensibles. Chaque réponse s’affiche dans l’onglet Fleet, sous **Activité**.

Pour désactiver une réponse, choisissez **Jamais** sous **Partage**. Une règle réglée sur **Me demander d’abord** fonctionne comme **Toujours**, sauf après une restauration que vous avez choisi d’effectuer sans journal auquel la Machine peut se fier. Dans ce cas, elle reste sur **Me demander d’abord** jusqu’à ce que vous choisissiez **Garder** ou **Remettre** sous **Sauvegarde**. Tant que le partage du Graph d’équipe est désactivé, les questions sur les personnes que quelqu’un connaît et le contexte des réunions vous sont d’abord soumises.

Les Fleets Travail prudentes, Amis et Famille vous demandent toujours d’abord. Les mises en relation, les transferts et les questions gratuites suivent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine note comment votre équipe travaille, à partir des échanges avec les clients déjà partagés par le Graph d’équipe, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception du support, avec le modèle de remboursement. » Ces apprentissages s’affichent dans le volet de votre Fleet Travail, sous **Apprentissages de l’équipe**, à la vue de tout le monde dans la Fleet. Chacun est aussi consigné sous **Activité**. Personne n’a à les approuver.

- Seuls les échanges auxquels une personne de votre équipe a participé. Jamais les échanges privés, personnels ou sensibles.
- Uniquement ce qui s’applique à plusieurs clients : un processus, un outil, un style d’écriture ou la personne qui s’occupe de quoi. Jamais un élément qui concerne un seul client, un commentaire sur votre propre produit, ni des noms, des adresses, des numéros ou des citations.
- Les apprentissages incertains sont écartés.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche Travail pour cette entreprise. Vos faits, règles et compétences personnels passent d’abord, et les tâches personnelles n’utilisent jamais ces apprentissages. Une tâche qui en utilise un le précise, par exemple : « Un apprentissage de l’équipe a été utilisé : les remboursements sont envoyés depuis la boîte de réception du support. » Sélectionnez **Retirer** pour le supprimer pour toute la Fleet.

Toute personne dans la Fleet peut **Retirer** un apprentissage. Il disparaît pour tout le monde et ne sera pas recréé. Pour désactiver cette option, désactivez **Proposer de partager des apprentissages** dans les Paramètres, sous Sécurité. Les Fleets Travail prudentes n’en reçoivent aucun.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui nécessitent votre attention apparaissent dans les tâches, sous Travail : un client qui attend une réponse d’un collègue, une entreprise sans activité depuis au moins deux semaines, deux personnes qui écrivent aux mêmes contacts ou une réunion partagée.

- Une tâche indique qui doit répondre, depuis quand, ce qui a été demandé et ce qui est en jeu, comme un projet en cours. Si elle n’a rien de précis à signaler, elle reste une ligne dans le brief et ne devient pas une tâche.
- L’entreprise et les collègues renvoient vers leurs pages. **Détails** affiche ce qu’ils ont écrit (sélectionnez-le pour le lire), ce qui est en jeu, les personnes de l’équipe en contact et leurs échanges les plus récents, uniquement ceux partagés par le [Graph d’équipe](team-graph.md).
- Si ce qu’ils ont écrit se trouve uniquement dans la messagerie d’un collègue, la tâche indique qui contacter.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses s’affichent dans la tâche.
- **Pas nécessaire** ferme la tâche et permet au brief d’en tenir compte. Elle ne réapparaît qu’en cas de nouveauté.
- Quand quelqu’un répond ou prend la tâche en charge, elle se ferme automatiquement. Une tâche concernant une entreprise pour laquelle vous avez déjà une tâche est ajoutée à celle-ci.

## Demandes de brief

Chaque matin, un collègue qui a activé le brief d’équipe demande à votre Machine des nombres et des dates. Dans une Fleet Travail, votre Machine répond automatiquement, uniquement à partir de ce que le [Graph d’équipe](team-graph.md) partage déjà. Elle ne répond pas si le partage du Graph d’équipe est désactivé. Chaque réponse s’affiche dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour désactiver cette option, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre nom apparaîtra alors dans le brief des autres comme n’ayant pas répondu.

Dans une Fleet prudente, les demandes vous attendent dans l’onglet Fleet, sous **Demandes de brief**. Choisissez **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé avant que vous fassiez un choix, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, les données professionnelles des clients sont partagées avec votre équipe après que vous les avez vérifiées. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Les propriétaires et les admins d’une Fleet configurent et gèrent Stripe et Intercom sous **Connexions partagées** dans l’onglet Fleet. Les destinataires disposent d’un accès en lecture seule et peuvent voir qui l’a accordé. Voir [Stripe](stripe.md) et [Intercom](intercom.md) pour la configuration et la suppression.

Vérifiez les adresses e-mail des comptes avant de choisir les destinataires. Les badges **Admin** et **Propriétaire** correspondent à la liste des personnes.

## Ce à quoi votre Machine répond

Définissez les règles pour chaque Fleet, dans le volet Partage. Voir [Règles de partage](sharing-rules.md). **Paramètres** propose un raccourci : **Règles Fleet**.

## Connexion avec un compte d’entreprise

Permettez à vos collègues de rejoindre la Fleet avec leur compte professionnel. Dans une Fleet Travail hébergée, un propriétaire ou un admin connecté avec Google Workspace ou Microsoft 365 peut activer **Connexion avec un compte d’entreprise** sur la page Compte.

Les collègues qui se connectent avec le domaine de leur entreprise voient **Demander à rejoindre**. Un propriétaire ou un admin doit **Approuver** chaque demande. Les comptes Gmail et Outlook.com personnels ne sont jamais acceptés.

Supprimer une personne de la Fleet la déconnecte de tous les appareils.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Les amis et le Network](friends.md).

## Pour les propriétaires et les admins

**Gérer** dans l’onglet Fleet répertorie chaque Fleet que vous gérez, avec ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez inviter des personnes, modifier les rôles, supprimer des membres et répondre aux demandes d’adhésion directement depuis cet onglet. Toute modification qui a une incidence sur le prix ouvre votre compte pour vous permettre de la confirmer. Sur une Machine auto-hébergée, la liste des membres s’affiche, avec un lien vers les paramètres de cette Fleet dans votre compte, où vous pouvez gérer les membres et les invitations.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son volet et dans Gérer, ouvre les paramètres de cette Fleet dans votre compte : connexions partagées, sécurité, connexion avec un compte d’entreprise, Machine qui répond, et les deux éléments suivants :

- **Supprimés récemment** : chaque personne supprimée ou qui a quitté la Fleet. « Supprimée, confirmé » signifie que sa Machine a supprimé les données professionnelles et qu’elle est déconnectée de tous les appareils. En attendant, le statut **En attente** s’affiche avec la raison.
- **Activité** : qui a fait quoi et quand : invitations, adhésions, suppressions, rôles, Machines hébergées, facturation, connexions partagées et approbations. Cela inclut chaque fois que notre équipe d’assistance consulte le rapport d’une Machine membre ou ses journaux. Aucun contenu de message n’est inclus. **Télécharger le CSV** permet d’exporter l’activité. Elle est conservée 12 mois.

**Me demander avant de démarrer la Machine d’un membre**, pour le propriétaire : si l’option est activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Si elle est désactivée dans une Fleet gratuite, la Machine démarre immédiatement et vous en êtes informé. Une Machine payante attend toujours votre confirmation du montant.

Après **Arrêter le partage**, une connexion partagée affiche « Supprimée, confirmé » lorsque toutes les Machines en ont perdu l’accès.
