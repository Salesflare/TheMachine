---
title: Fleets
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c3cd947b14b91a65
---
Une Fleet permet à votre Machine de travailler avec les Machines de votre équipe, de votre famille ou de vos amis, via The Machine Network. Les échanges sont chiffrés de bout en bout, et votre Machine ne répond qu’en suivant vos règles.

Avec la version 2 du format de message de Network, les Machines utilisent un échange de clés post-quantique hybride (X25519 + ML-KEM-768) pour protéger les nouveaux messages si quelqu’un les enregistre afin de les déchiffrer plus tard. Les Machines plus anciennes peuvent toujours recevoir des messages avec la version 1, qui utilise uniquement X25519.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez qui connaît quelqu’un, obtenez des mises en relation et un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est libre, partagez des tâches et des projets, et posez des questions à la Machine des autres. C’est gratuit, et les Machines hébergées dans cette Fleet bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : n’importe qui sur The Machine, une personne à la fois. C’est gratuit. Voir [Amis](friends.md).

## L’onglet Fleet

Il s’affiche dès que vous rejoignez une Fleet, avec un volet pour chaque Fleet, puis Amis, Network, Partage et Activité. Les propriétaires et les admins ont aussi accès à **Gérer**, et une Fleet Travail qui partage son Graph affiche **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le coût de la Machine de chaque membre et le total, qui paie votre Machine et, pour le propriétaire, les détails de facturation de la Fleet. **Quitter cette Fleet** vous permet de la quitter. Le propriétaire doit d’abord transférer la Fleet à quelqu’un d’autre. **Créer une autre Fleet** permet d’en créer une nouvelle.

Sur une Machine hébergée, ces options s’ouvrent directement dans l’application. Toute action qui modifie le montant payé (commencer à payer, payer vous-même votre Machine, modifier la carte, les factures, annuler ou quitter une Fleet qui paie votre Machine) ouvre l’étape correspondante de votre compte. Le montant à confirmer s’affiche d’abord. Sur une Machine auto-hébergée, votre compte s’ouvre dans un nouvel onglet, où vous devez vous connecter.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise ainsi que ce qu’elle en a appris. Les comptes de vos autres entreprises sont conservés, tout comme ceux dont elle n’est pas sûre. L’e-mail que vous recevez indique lesquels. Les apprentissages qui concernent uniquement votre façon de travailler, sans rien révéler sur l’entreprise, restent 7 jours dans **D’un emploi que vous avez quitté**, sous Apprentissage. Vous pouvez les garder ou les supprimer. Ceux dont elle n’est pas sûre sont supprimés avec le reste.

## Interroger votre Fleet

Posez la question « qui connaît quelqu’un chez Acme ? » depuis l’onglet Fleet, ou sélectionnez **Interroger la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son accord si ses règles l’exigent.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le volet de votre Fleet Travail. Chaque collègue reçoit un brouillon de réponse préparé à partir de ses propres comptes professionnels. Rien n’est partagé tant qu’il ne l’envoie pas. Le brouillon ne tient compte que de ce qu’il a écrit ou des réunions auxquelles il a participé. Les e-mails reçus sans réponse, comme les newsletters ou les e-mails en copie, sont signalés comme trouvés, mais ne donnent lieu à aucun brouillon.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions des collègues : **qui connaît quelqu’un**, **contexte de réunion** (« qui est cette personne invitée ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement ce que le [Graph d’équipe](team-graph.md) partage déjà avec votre équipe, jamais les conversations privées, personnelles ou sensibles. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**.

Pour désactiver l’une de ces réponses, sélectionnez **Jamais** sous **Partage**. Une règle réglée sur **Me demander d’abord** fonctionne comme **Toujours**, sauf après une restauration que vous avez choisi d’effectuer sans journal fiable pour la Machine. Dans ce cas, elle reste réglée sur **Me demander d’abord** jusqu’à ce que vous la sélectionniez sous **Garder** ou **Remettre**, dans **Sauvegarde**. Lorsque le partage du Graph d’équipe est désactivé, votre Machine vous demande d’abord votre accord pour les questions « qui connaît quelqu’un » et « contexte de réunion ».

Les Fleets Travail avec Sécurité Prudente, les Fleets Amis et les Fleets Famille vous demandent toujours d’abord votre accord. Les mises en relation chaleureuses, les transferts et les questions gratuites suivent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine note comment votre équipe travaille à partir des conversations avec les clients que le Graph d’équipe partage déjà, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception du support, à l’aide du modèle de remboursement. » Ces apprentissages apparaissent dans le volet de votre Fleet Travail, sous **Apprentissages de l’équipe**, où toute la Fleet peut les consulter. Chacun est aussi consigné sous **Activité**. Personne n’est sollicité au préalable.

- Uniquement les conversations auxquelles une personne de votre équipe a participé. Jamais les conversations privées, personnelles ou sensibles.
- Uniquement les éléments qui se vérifient auprès de plusieurs clients : un processus, un outil, un style rédactionnel ou la répartition des tâches. Jamais un élément concernant un seul client, un retour sur votre propre produit, ni des noms, adresses, numéros ou citations.
- Les éléments dont elle n’est pas sûre sont écartés.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche Travail pour cette entreprise. Vos faits, règles et compétences personnels restent prioritaires, et les tâches personnelles ne les utilisent jamais. Une tâche qui en utilise un le précise, par exemple : « Apprentissage de l’équipe utilisé : les remboursements sont traités depuis la boîte de réception du support. » Sélectionnez **Retirer** pour le supprimer de toute la Fleet.

Toute personne dans la Fleet peut **Retirer** un apprentissage. Il disparaît pour tout le monde et n’est pas recréé. Pour désactiver cette option, désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Les Fleets Travail avec Sécurité Prudente ne reçoivent aucun apprentissage.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le brief d’équipe dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui nécessitent votre attention apparaissent dans les tâches, sous Travail : un client qui attend une réponse d’un collègue, une entreprise sans activité depuis au moins deux semaines, deux collègues qui écrivent aux mêmes personnes ou une réunion partagée.

- Une tâche indique qui doit répondre, depuis quand, ce qu’il a demandé et ce qui est en jeu, par exemple un projet en cours. S’il n’y a rien de précis à signaler, l’élément reste une ligne dans le brief et ne devient pas une tâche.
- Les liens vers l’entreprise et les collègues ouvrent leurs pages. **Détails** affiche ce qu’ils ont écrit (sélectionnez-le pour le lire), ce qui est en jeu, les membres de l’équipe en contact et leurs dernières conversations. Seuls les éléments partagés par le [Graph d’équipe](team-graph.md) sont affichés.
- Si ce qu’un collègue a écrit se trouve uniquement dans ses e-mails, la tâche indique qui contacter.
- **Demander à l’équipe** leur envoie une question à ce sujet, déjà préremplie. Leurs réponses s’affichent dans la tâche.
- **Pas nécessaire** clôt la tâche et permet au brief d’en tenir compte. Elle ne réapparaît qu’en cas de nouveauté.
- Lorsqu’une personne répond ou prend la tâche en charge, celle-ci se clôt automatiquement. Une tâche concernant une entreprise pour laquelle vous avez déjà une tâche est ajoutée à celle-ci.

## Demandes de brief

Chaque matin, la Machine d’un collègue dont le brief d’équipe est activé demande des nombres et des dates à votre Machine. Dans une Fleet Travail, votre Machine répond automatiquement avec uniquement ce que le [Graph d’équipe](team-graph.md) partage déjà, et ne répond pas lorsque le partage du Graph d’équipe est désactivé. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour désactiver cette option, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre nom apparaîtra alors dans leur brief comme n’ayant pas répondu.

Dans une Fleet avec Sécurité Prudente, les demandes apparaissent dans l’onglet Fleet, sous **Demandes de brief** : **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé avant que vous choisissiez une option, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail client est partagé avec votre équipe après que vous l’avez vérifié. Voir le [Graph d’équipe](team-graph.md).

## Connexions partagées

Les propriétaires et les admins de Fleet configurent et gèrent Stripe et Intercom sous **Connexions partagées**, dans l’onglet Fleet. Les personnes qui y ont accès peuvent uniquement consulter les informations et voir qui leur a accordé cet accès. Voir [Stripe](stripe.md) et [Intercom](intercom.md) pour savoir comment les configurer et les supprimer.

Vérifiez les e-mails des comptes lorsque vous choisissez les personnes qui y auront accès. Les badges **Admin** et **Propriétaire** correspondent à ceux de la liste des personnes.

## Réponses de votre Machine

Configurez les réponses pour chaque Fleet, dans le volet Partage. Voir [Règles de partage](sharing-rules.md). Un raccourci vers **Règles Fleet** se trouve dans **Paramètres**.

## Connexion avec un compte d’entreprise

Permettez à vos collègues de rejoindre la Fleet avec leur compte d’entreprise. Dans une Fleet Travail hébergée, un propriétaire ou un admin connecté avec Google Workspace ou Microsoft 365 peut activer **Connexion avec un compte d’entreprise** sous **Gérer**, dans l’onglet Fleet, ou sur la page Compte.

Les collègues qui se connectent avec le domaine de leur entreprise voient **Demander à rejoindre** en haut de leur onglet Fleet. Un propriétaire ou un admin doit **Approuver** chaque demande. **Pas maintenant** masque l’option pendant un certain temps. Les comptes Gmail personnels et Outlook.com ne sont jamais acceptés.

Lorsqu’une personne est retirée de la Fleet, elle est déconnectée partout.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Amis et Network](friends.md).

## Pour les propriétaires et les admins

**Gérer**, dans l’onglet Fleet, affiche chaque Fleet que vous gérez : ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez inviter des personnes, modifier les rôles, retirer des membres et répondre aux demandes pour rejoindre la Fleet, directement depuis cet écran. Si une modification change le prix, votre compte s’ouvre pour que vous puissiez la confirmer d’abord. Sur une Machine auto-hébergée, vous voyez qui en fait partie, avec un lien vers les paramètres de cette Fleet dans votre compte, où vous gérez ses membres et ses invitations.

Sur une Machine hébergée, Gérer donne aussi accès aux paramètres de chaque Fleet, avec une option pour chacune :

- **Sécurité Prudente** : voir [Niveaux de sécurité](security-levels.md). Son activation demande votre accord.
- **Me demander avant de lancer la Machine d’un membre**, pour le propriétaire : si l’option est activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Si elle est désactivée, la Machine démarre immédiatement dans une Fleet gratuite et vous en êtes informé. Une Machine payante attend toujours votre confirmation du montant.
- **Connexion avec un compte d’entreprise** : voir ci-dessus.

Plus bas :

- **Supprimés récemment** : chaque personne retirée ou ayant quitté la Fleet. « Confirmée » signifie que sa Machine a supprimé les données professionnelles et qu’elle a été déconnectée partout. Jusque-là, le statut indique **En attente** et en donne la raison.
- **Activité** : qui a fait quoi et quand : invitations, arrivées, départs, rôles, Machines hébergées, facturation, connexions partagées et approbations. Cette liste indique aussi chaque fois que notre équipe d’assistance consulte le rapport d’une Machine ou ses journaux. Le contenu des messages n’y figure jamais. **Télécharger le CSV** permet de l’exporter. Les données sont conservées 12 mois.

Si vous avez une Machine hébergée et une Machine auto-hébergée, **Votre Machine dans cette Fleet**, dans le volet de chaque Fleet, vous permet de choisir laquelle répond à votre place. Si le choix ajoute le coût Network d’une Machine auto-hébergée, votre compte s’ouvre pour que vous puissiez le confirmer d’abord.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son volet et dans Gérer, ouvre les paramètres de cette Fleet dans votre compte : ses connexions partagées et, sur une Machine auto-hébergée, les paramètres ci-dessus.

Après avoir sélectionné **Arrêter le partage**, une connexion partagée affiche « Supprimée, confirmée » une fois que toutes les Machines y ont perdu accès.
