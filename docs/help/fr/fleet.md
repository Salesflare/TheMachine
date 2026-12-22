---
title: Fleet
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: e602f9cacfacffbb
---
Une Fleet permet à votre Machine de collaborer avec les Machines de votre équipe, de votre famille ou de vos amis, via The Machine Network. Leurs échanges sont chiffrés de bout en bout, et votre Machine ne répond qu’en suivant vos règles.

Avec la version 2 du format de message du Network, les Machines utilisent un échange de clés post-quantique hybride (X25519 + ML-KEM-768) pour protéger les nouveaux messages si quelqu’un les enregistre dans le but de les déchiffrer plus tard. Les Machines plus anciennes peuvent toujours recevoir des messages au format version 1, qui utilise uniquement X25519.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez qui connaît quelqu’un, obtenez des présentations et un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est disponible, partagez des tâches et des projets, et posez des questions à la Machine des autres. C’est gratuit, mais les Machines hébergées dans cette Fleet bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : toute personne sur The Machine, une par une. C’est gratuit. Voir [Amis](friends.md).

## Onglet Fleet

L’onglet apparaît lorsque vous rejoignez une Fleet. Il comporte un volet pour chaque Fleet, puis des sections Amis, Network, Partage et Activité. Les propriétaires et les admins ont aussi accès à **Gérer**, et une Fleet Travail qui partage son Graph a aussi la section **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le coût de la Machine de chaque membre et le total, qui paie votre Machine et, pour le propriétaire, les détails de facturation de la Fleet. **Quitter cette Fleet** vous permet de la quitter. Le propriétaire doit d’abord transférer son rôle à quelqu’un d’autre. **Créer une autre Fleet** permet d’en créer une nouvelle.

Sur une Machine hébergée, ces options s’ouvrent directement dans l’application. Toute action qui modifie le montant payé par quelqu’un (commencer à payer, payer vous-même votre Machine, modifier la carte, les factures, résilier ou quitter une Fleet qui paie votre Machine) ouvre la page correspondante de votre compte, où le montant est indiqué pour confirmation. Sur une Machine auto-hébergée, ces options ouvrent votre compte dans un nouvel onglet, où vous devez vous connecter.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise et ce qu’elle en a appris. Les apprentissages qui portent uniquement sur votre façon de travailler, sans rien nommer de l’entreprise, sont conservés 7 jours sous **D’un emploi que vous avez quitté**, dans Apprentissage. Vous pouvez les garder ou les supprimer. Les apprentissages incertains sont supprimés avec le reste.

## Interroger votre Fleet

Posez la question « Qui connaît quelqu’un chez Acme ? » dans l’onglet Fleet, ou sélectionnez **Interroger la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son accord si la règle le prévoit.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le volet de votre Fleet Travail. Chaque collègue reçoit une réponse provisoire préparée à partir de ses propres comptes professionnels, qui n’est transmise que s’il l’envoie. La réponse provisoire ne tient compte que de ce qu’il a écrit ou des réunions auxquelles il a participé. Les e-mails uniquement reçus, comme une newsletter ou un e-mail en copie, apparaissent comme trouvés, mais ne servent pas à préparer de réponse.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions de vos collègues : **qui connaît quelqu’un**, **contexte de réunion** (« Qui est cette personne invitée ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement ce que le [Graph d’équipe](team-graph.md) partage déjà avec votre équipe, jamais les fils de discussion privés, personnels ou sensibles. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**.

Pour désactiver une réponse, choisissez **Jamais** dans **Partage**. Une règle enregistrée sur **Me demander d’abord** fonctionne comme **Toujours**, sauf après la restauration que vous avez choisi d’effectuer sans journal fiable pour la Machine : elle reste alors sur **Me demander d’abord** jusqu’à ce que vous choisissiez **Garder** ou **Remettre** dans **Sauvegarde**. Lorsque le partage du Graph d’équipe est désactivé, les questions « qui connaît quelqu’un » et « contexte de réunion » vous sont d’abord soumises.

Les Fleets Prudentes, les Amis et les Fleets Famille vous demandent toujours votre accord au préalable. Les présentations, les transferts et les questions gratuites suivent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine note comment votre équipe travaille à partir des échanges clients déjà partagés par le Graph d’équipe, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception du support, avec le modèle de remboursement. » Ces apprentissages apparaissent dans le volet de votre Fleet Travail, sous **Apprentissages de l’équipe**, et sont visibles par tous les membres de la Fleet. Chacun est aussi consigné sous **Activité**. Personne n’est consulté au préalable.

- Ils portent uniquement sur les fils de discussion auxquels une personne de votre équipe a contribué. Jamais sur des échanges privés, personnels ou sensibles.
- Ils concernent uniquement ce qui se vérifie auprès de plusieurs clients : un processus, un outil, un style d’écriture ou la répartition des responsabilités. Jamais un seul client, jamais des commentaires sur votre propre produit, et jamais de noms, d’adresses, de numéros ou de citations.
- Les éléments incertains sont écartés.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche professionnelle pour cette entreprise. Vos propres faits, règles et compétences restent prioritaires, et les tâches personnelles ne s’appuient jamais sur ces apprentissages. Une tâche qui en utilise un le précise, par exemple : « Apprentissage de l’équipe utilisé : les remboursements sont envoyés depuis la boîte de réception du support. » Sélectionnez **Retirer** pour le supprimer de toute la Fleet.

Tous les membres de la Fleet peuvent **Retirer** un apprentissage. Il est alors supprimé pour tout le monde et ne sera pas recréé. Pour empêcher leur création, désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Les Fleets Travail Prudentes n’en reçoivent aucun.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui nécessitent votre attention apparaissent dans les tâches, sous Travail : un client qui attend la réponse d’un collègue, une entreprise sans nouvelles depuis au moins deux semaines, deux d’entre vous qui écrivent aux mêmes personnes ou une réunion partagée.

- Une tâche indique qui doit répondre, depuis quand, ce qui a été demandé et ce qui est en jeu, comme un projet en cours. Si elle n’a rien de précis à signaler, l’information reste dans le brief et ne devient pas une tâche.
- L’entreprise et les collègues renvoient vers leurs pages. **Détails** affiche ce qu’ils ont écrit, que vous pouvez consulter en le sélectionnant, ce qui est en jeu, les personnes de l’équipe en contact avec eux et leurs derniers échanges. Seules les informations partagées par le [Graph d’équipe](team-graph.md) sont incluses.
- Si ce qu’ils ont écrit se trouve uniquement dans la messagerie d’un collègue, la tâche indique qui contacter.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses apparaissent dans la tâche.
- **Pas nécessaire** ferme la tâche et le brief en tient compte. Elle ne réapparaît que s’il y a du nouveau.
- Lorsqu’une personne répond ou prend la tâche en charge, elle se ferme automatiquement. Une tâche concernant une entreprise pour laquelle vous avez déjà une tâche est ajoutée à celle-ci.

## Demandes de brief

Chaque matin, un collègue qui a activé le brief d’équipe demande à votre Machine des nombres et des dates. Dans une Fleet Travail, votre Machine répond automatiquement, uniquement avec les informations déjà partagées par le [Graph d’équipe](team-graph.md), et ne répond pas si le partage du Graph d’équipe est désactivé. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour arrêter le partage, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre nom apparaîtra alors dans leur brief comme n’ayant pas répondu.

Dans une Fleet Prudente, les demandes apparaissent dans l’onglet Fleet, sous **Demandes de brief**. Vous pouvez choisir **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé avant votre choix, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail client est partagé avec votre équipe après que vous l’avez vérifié. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Les propriétaires et les admins d’une Fleet configurent et gèrent Stripe et Intercom sous **Connexions partagées**, dans l’onglet Fleet. Les destinataires ont un accès en lecture seule et peuvent voir qui l’a accordé. Voir [Stripe](stripe.md) et [Intercom](intercom.md) pour la configuration et la suppression.

Vérifiez les adresses e-mail des comptes lorsque vous choisissez les destinataires. Les badges **Admin** et **Propriétaire** correspondent à ceux de la liste des personnes.

## Ce à quoi répond votre Machine

Configurez les règles pour chaque Fleet dans le volet Partage. Voir [Règles de partage](sharing-rules.md). **Paramètres** propose un raccourci : **Règles Fleet**.

## Connexion avec un compte d’entreprise

Autorisez vos collègues à rejoindre la Fleet avec leur compte d’entreprise. Dans une Fleet Travail hébergée, un propriétaire ou un admin connecté avec Google Workspace ou Microsoft 365 peut activer **Connexion avec un compte d’entreprise** sous **Gérer**, dans l’onglet Fleet ou sur la page Compte.

Les collègues connectés avec le domaine de cette entreprise voient **Demander à rejoindre** en haut de leur onglet Fleet. Un propriétaire ou un admin doit **Approuver** chaque demande. **Pas maintenant** masque l’option pendant un moment. Les comptes Gmail personnels et Outlook.com ne sont jamais acceptés.

La suppression d’une personne de la Fleet la déconnecte de tous ses appareils.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Amis et Network](friends.md).

## Pour les propriétaires et les admins

La section **Gérer** de l’onglet Fleet répertorie chaque Fleet que vous gérez, ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez inviter des personnes, modifier leurs rôles, les supprimer et répondre aux demandes d’adhésion depuis cette section. Toute modification qui influe sur le prix ouvre votre compte pour confirmation. Sur une Machine auto-hébergée, la section indique les personnes qui en font partie et propose un lien vers les paramètres de la Fleet dans votre compte, où vous pouvez gérer les membres et les invitations.

Sur une Machine hébergée, la section Gérer donne aussi accès aux paramètres de chaque Fleet, avec une option pour chacun de ces réglages :

- **Sécurité Prudente** : voir [Niveaux de sécurité](security-levels.md). Son activation demande votre accord au préalable.
- **Me demander avant de démarrer la Machine d’un membre**, pour le propriétaire : activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Désactivée, elle démarre immédiatement dans une Fleet gratuite, et vous en êtes informé. Une Machine payante attend toujours votre confirmation du montant.
- **Connexion avec un compte d’entreprise** : voir ci-dessus.

Plus bas :

- **Supprimés récemment** : chaque personne supprimée ou ayant quitté la Fleet. « Confirmée » signifie que sa Machine a supprimé les données professionnelles et que la personne est déconnectée de tous ses appareils. Tant que ce n’est pas le cas, le statut **En attente** s’affiche, avec la raison.
- **Activité** : qui a fait quoi et quand : invitations, adhésions, suppressions, rôles, Machines hébergées, facturation, connexions partagées et approbations. La liste indique aussi chaque fois que notre équipe d’assistance a consulté le rapport d’une Machine ou ses journaux. Le contenu des messages n’y apparaît jamais. **Télécharger le CSV** permet de l’exporter. Les données sont conservées 12 mois.

Avec une Machine hébergée et une Machine auto-hébergée, **Votre Machine dans cette Fleet**, dans le volet de chaque Fleet, vous permet de choisir laquelle répond à votre place. Si l’ajout d’une Machine auto-hébergée entraîne des frais de Network, votre compte s’ouvre pour confirmation.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son volet et dans la section Gérer, ouvre les paramètres de cette Fleet dans votre compte : les connexions partagées et, sur une Machine auto-hébergée, les paramètres ci-dessus.

Après avoir sélectionné **Arrêter le partage**, une connexion partagée affiche « Supprimée, confirmée » dès que toutes les Machines y ont perdu l’accès.
