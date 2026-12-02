---
title: Fleets
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c4daf06cbaa88e9d
---
Une Fleet permet à votre Machine de travailler avec les Machines de votre équipe, de votre famille ou de vos amis, via The Machine Network. Ce qu’elles se disent est chiffré de bout en bout, et votre Machine ne répond qu’en suivant vos règles.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez **qui connaît quelqu’un**, obtenez des mises en relation et un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est disponible, partagez des tâches et des projets, et posez des questions à la Machine des autres. Gratuitement. Les Machines hébergées dans la Fleet bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : échangez avec qui vous voulez sur The Machine, une personne à la fois. Gratuitement. Voir [Amis](friends.md).

## L’onglet Fleet

Il s’affiche dès que vous rejoignez une Fleet. Vous y trouverez un panneau pour chaque Fleet, puis Amis, Network, Partage et Activité. Les propriétaires et les admins ont aussi accès à **Gérer**, et une Fleet Travail qui partage son Graph affiche **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le nombre de places, qui paie pour votre Machine et, pour le propriétaire, la carte et les factures de la Fleet. **Quitter cette Fleet** vous permet de la quitter. Le propriétaire doit d’abord transférer son rôle à quelqu’un d’autre. **Créer une autre Fleet** en crée une nouvelle.

Chaque option ouvre la page correspondante de votre compte. Si le prix change, le montant s’affiche pour confirmation. Sur une Machine auto-hébergée, votre compte s’ouvre dans un nouvel onglet, où vous pouvez vous connecter.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise ainsi que ce qu’elle en a appris. Les apprentissages qui concernent uniquement votre façon de travailler, sans nommer l’entreprise, sont conservés pendant 7 jours sous **D’un emploi que vous avez quitté**, dans Apprentissage. Vous pouvez les garder ou les supprimer. Les apprentissages incertains sont supprimés avec le reste.

## Poser des questions à votre Fleet

Depuis l’onglet Fleet, demandez « qui connaît quelqu’un chez Acme ? », ou choisissez **Demander à la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son accord si la règle le prévoit.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le panneau de votre Fleet Travail. Chaque collègue reçoit une réponse provisoire rédigée à partir de ses propres comptes professionnels, et rien n’est transmis tant qu’il ne l’envoie pas. La réponse provisoire ne tient compte que de ce qu’il a écrit ou des réunions auxquelles il a participé. Les e-mails simplement reçus, comme une newsletter ou un e-mail en copie, sont repérés, mais ne servent pas à rédiger de réponse.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions des collègues : **qui connaît quelqu’un**, le **contexte de réunion** (« qui est cette personne invitée ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement les informations du [Graph d’équipe](team-graph.md) déjà partagées avec votre équipe, jamais les échanges privés, personnels ou sensibles. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**.

Pour désactiver une réponse, choisissez **Jamais** sous **Partage**. Une règle enregistrée sur **Me demander d’abord** fonctionne comme **Toujours**, sauf après une restauration lancée sans journal fiable pour votre Machine. Dans ce cas, elle reste sur **Me demander d’abord** jusqu’à ce que vous choisissiez **Garder** ou **Remettre** dans **Sauvegarde**. Tant que le partage du Graph d’équipe est désactivé, les questions sur les contacts connus et le contexte de réunion vous sont d’abord soumises.

Les Fleets Travail en mode prudent, Amis et Famille vous demandent toujours votre accord. Les mises en relation, les transferts et les questions gratuites conservent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine consigne la façon dont votre équipe travaille à partir des échanges avec des clients déjà partagés dans le Graph d’équipe, au maximum une fois par jour. Par exemple : « Les demandes de remboursement sont traitées depuis la boîte de réception du support avec le modèle de remboursement. » Ils apparaissent dans le panneau de votre Fleet Travail, sous **Apprentissages de l’équipe**, et sont visibles par tout le monde dans la Fleet. Chaque apprentissage est aussi consigné sous **Activité**. Personne n’est sollicité au préalable.

- Uniquement les échanges auxquels une personne de votre équipe a participé. Jamais les échanges privés, personnels ou sensibles.
- Uniquement ce qui se vérifie auprès de plusieurs clients : un processus, un outil, un style d’écriture ou la répartition des tâches. Jamais une information sur un seul client, un avis sur votre propre produit, ni des noms, des adresses, des numéros ou des citations.
- Les apprentissages incertains sont écartés.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche professionnelle pour cette entreprise. Vos faits, règles et compétences personnels passent en premier, et les tâches personnelles ne s’appuient jamais sur ces apprentissages. Une tâche qui en utilise un le précise, par exemple : « Un apprentissage de l’équipe a été utilisé : les remboursements partent de la boîte de réception du support. » Appuyez sur **Retirer** pour le supprimer de toute la Fleet.

Tout le monde dans la Fleet peut **Retirer** un apprentissage. Il est alors supprimé pour tout le monde et ne sera pas recréé. Pour empêcher cela, désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Les Fleets Travail en mode prudent ne reçoivent aucun apprentissage.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui nécessitent votre attention apparaissent dans Tâches, sous Travail : un client qui attend la réponse d’un collègue, une entreprise sans nouvelles depuis au moins deux semaines, deux personnes de l’équipe qui écrivent aux mêmes contacts, ou une réunion partagée.

- Une tâche indique qui doit agir, depuis quand, ce qui a été demandé et les enjeux, par exemple un projet en cours. Si rien de précis ne peut être indiqué, l’élément reste dans le brief et ne devient pas une tâche.
- L’entreprise et les collègues renvoient vers leurs pages. **Détails** affiche ce qu’ils ont écrit (appuyez dessus pour le lire), les enjeux, les personnes de l’équipe en contact et leurs échanges les plus récents, uniquement ceux que partage le [Graph d’équipe](team-graph.md).
- Si ce qu’ils ont écrit se trouve uniquement dans la boîte mail d’un collègue, la tâche indique à qui poser la question.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses s’affichent dans la tâche.
- **Pas nécessaire** ferme la tâche et le brief en tient compte. Elle ne réapparaît qu’en cas de nouveauté.
- Quand quelqu’un répond ou prend la tâche en charge, elle se ferme automatiquement. Une tâche concernant une entreprise pour laquelle vous avez déjà une tâche est ajoutée à celle-ci.

## Demandes de brief

Chaque matin, la Machine d’un collègue qui a activé le brief d’équipe demande à votre Machine des nombres et des dates. Dans une Fleet Travail, votre Machine répond automatiquement, uniquement avec les informations déjà partagées dans le [Graph d’équipe](team-graph.md), et ne répond pas si le partage du Graph d’équipe est désactivé. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour arrêter le partage, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre nom apparaîtra alors dans leur brief comme n’ayant pas répondu.

Dans une Fleet avec validation, les demandes apparaissent dans l’onglet Fleet, sous **Demandes de brief**. Choisissez **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé avant votre choix, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail client est partagé avec votre équipe après que vous l’avez vérifié. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Un propriétaire ou un admin peut connecter Stripe ou Intercom une fois, puis le partager avec l’équipe depuis **Connexions partagées** dans l’onglet Fleet. Les collègues peuvent consulter la connexion, mais pas la modifier, et voient qui l’a partagée. Seuls les admins peuvent la modifier ou arrêter le partage. Voir [Stripe](stripe.md) et [Intercom](intercom.md).

## Ce à quoi votre Machine répond

Définissez les règles pour chaque Fleet dans le panneau Partage. Voir [Règles de partage](sharing-rules.md). **Paramètres** propose un raccourci : **Règles Fleet**.

## Connexion avec le compte de l’entreprise

Permettez à vos collègues de rejoindre la Fleet avec leur compte professionnel. Dans une Fleet Travail hébergée, un propriétaire ou un admin connecté avec Google Workspace ou Microsoft 365 peut activer **Connexion avec le compte de l’entreprise** sur la page Compte.

Les collègues qui se connectent avec le domaine de l’entreprise voient **Demander à rejoindre**. Un propriétaire ou un admin doit **Approuver** chaque demande. Les comptes Gmail personnels et Outlook.com ne sont jamais acceptés.

Retirer une personne de la Fleet la déconnecte partout.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Les amis et le Network](friends.md).

## Propriétaires et admins

**Gérer** dans l’onglet Fleet répertorie chaque Fleet que vous administrez : ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez inviter des personnes, modifier les rôles, retirer des membres et répondre aux demandes d’adhésion directement depuis cette page. Toute modification qui a une incidence sur le prix ouvre votre compte pour confirmation. Sur une Machine auto-hébergée, la liste des membres s’affiche avec un lien vers les paramètres de la Fleet dans votre compte, où vous pouvez gérer les membres et les invitations.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son panneau et dans Gérer, ouvre les paramètres de cette Fleet dans votre compte : connexions partagées, sécurité, connexion avec le compte de l’entreprise, Machine qui répond, et les deux éléments suivants :

- **Personnes récemment retirées** : chaque personne retirée ou partie. « Retirée, confirmé » signifie que sa Machine a supprimé les données professionnelles et qu’elle est déconnectée partout. Jusque-là, le statut **En attente** s’affiche avec la raison.
- **Activité** : qui a fait quoi et quand : invitations, arrivées, retraits, rôles, Machines hébergées, facturation, connexions partagées et approbations. L’activité indique aussi chaque fois que notre équipe d’assistance a consulté le rapport d’une Machine ou ses journaux. Jamais le contenu des messages. **Télécharger le CSV** permet de l’exporter. L’activité est conservée pendant 12 mois.

**Me demander avant de démarrer la Machine d’un membre**, pour le propriétaire : activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Désactivée, la Machine démarre immédiatement dans une Fleet gratuite, et vous recevez une notification. Une Machine payante attend toujours votre confirmation du montant.

Après **Arrêter le partage**, une connexion partagée affiche « Retirée, confirmé » dès que toutes les Machines ont perdu l’accès.
