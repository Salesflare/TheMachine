---
title: Fleets
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: fb342153e5bf35f5
---
Une Fleet permet à votre Machine de collaborer avec celles de votre équipe, de votre famille ou de vos amis, via The Machine Network. Les échanges sont chiffrés de bout en bout, et votre Machine ne répond qu’en suivant vos règles.

Avec la version 2 du format de messages du Network, les Machines utilisent un échange de clés hybride post-quantique (X25519 + ML-KEM-768) pour protéger les nouveaux messages si quelqu’un les enregistre pour les déchiffrer plus tard. Les anciennes Machines peuvent toujours recevoir des messages au format version 1, qui utilise uniquement X25519.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez qui connaît quelqu’un, obtenez des mises en relation et un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est libre, partagez tâches et projets, et posez des questions aux Machines des autres. Gratuit. Les Machines hébergées dans cette Fleet sont facturées au tarif famille. Voir [Famille](family.md).
- **Amis** : toute personne sur The Machine, une par une. Gratuit. Voir [Amis](friends.md).

## L’onglet Fleet

Il apparaît quand vous rejoignez une Fleet. Vous y trouvez un panneau pour chaque Fleet, puis Amis, Network, Partage et Activité. Les propriétaires et les admins ont aussi accès à **Gérer**. Une Fleet Travail qui partage son Graph affiche également **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le coût de la Machine de chaque membre et le total, qui paie votre Machine et, pour le propriétaire, les détails de facturation de la Fleet. **Quitter cette Fleet** vous permet de la quitter. Le propriétaire doit d’abord transférer son rôle à quelqu’un d’autre. **Créer une autre Fleet** permet d’en créer une nouvelle.

Sur une Machine hébergée, ces pages s’ouvrent directement dans l’application. Toute modification qui change ce que quelqu’un paie (commencer à payer, payer vous-même votre Machine, modifier la carte, les factures, annuler ou quitter une Fleet qui paie votre Machine) ouvre l’étape correspondante de votre compte, où le montant à confirmer s’affiche d’abord. Sur une Machine que vous hébergez vous-même, votre compte s’ouvre dans un nouvel onglet et vous devez vous connecter.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise ainsi que ce qu’elle en a appris. Les apprentissages qui concernent uniquement votre façon de travailler, sans rien nommer de l’entreprise, sont conservés 7 jours sous **D’un emploi que vous avez quitté**, dans Apprentissages. Vous pouvez les garder ou les supprimer. Ceux qui sont incertains sont supprimés avec le reste.

## Interroger votre Fleet

Posez la question « qui connaît quelqu’un chez Acme ? » dans l’onglet Fleet, ou sélectionnez **Interroger la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son accord si la règle le prévoit.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le panneau de votre Fleet Travail. Chaque collègue reçoit un brouillon préparé à partir de ses propres comptes professionnels. Rien n’est envoyé avant qu’il ou elle ne le transmette. Le brouillon tient uniquement compte de ce que la personne a écrit ou des réunions auxquelles elle a participé. Les e-mails reçus sans réponse, comme une newsletter ou un e-mail en copie, apparaissent dans les résultats, mais ne servent pas à préparer de brouillon.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions de vos collègues : **qui connaît quelqu’un**, **contexte de réunion** (« qui est cette personne invitée ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement les informations que le [Graph d’équipe](team-graph.md) partage déjà avec votre équipe, jamais les échanges privés, personnels ou sensibles. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**.

Pour désactiver une réponse automatique, sélectionnez **Jamais** sous **Partage**. Une règle enregistrée avec **Me demander d’abord** fonctionne comme **Toujours**, sauf après une restauration que vous avez choisi d’effectuer sans journal auquel la Machine peut se fier. Dans ce cas, la règle reste **Me demander d’abord** jusqu’à ce que vous choisissiez **Garder** ou **Remettre** sous **Sauvegarde**. Tant que le partage du Graph d’équipe est désactivé, les questions sur les personnes que quelqu’un connaît et le contexte des réunions vous demandent d’abord votre accord.

Les Fleet Travail avec la sécurité Prudente, les Fleet Amis et les Fleet Famille vous demandent toujours d’abord votre accord. Les mises en relation, les transferts et les questions gratuites suivent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine consigne les façons de travailler de votre équipe à partir des échanges clients déjà partagés dans le Graph d’équipe, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception de l’assistance, avec le modèle de remboursement. » Ces apprentissages apparaissent dans le panneau de votre Fleet Travail, sous **Apprentissages de l’équipe**, et sont visibles par tout le monde dans la Fleet. Chacun est aussi consigné sous **Activité**. Personne n’est sollicité au préalable.

- Seuls les échanges auxquels une personne de votre équipe a participé sont pris en compte. Jamais les échanges privés, personnels ou sensibles.
- Seules les informations qui s’appliquent à plusieurs clients sont retenues : un processus, un outil, un style d’écriture ou la répartition des tâches. Jamais une information sur un seul client, un commentaire sur votre propre produit, ni des noms, adresses, numéros ou citations.
- Les informations incertaines sont écartées.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche professionnelle pour cette entreprise. Vos propres faits, règles et compétences sont prioritaires, et les tâches personnelles ne les utilisent jamais. Une tâche qui s’appuie sur un apprentissage le précise, par exemple : « Apprentissage de l’équipe utilisé : les remboursements sont envoyés depuis la boîte de réception de l’assistance. » Touchez **Retirer** pour le supprimer de toute la Fleet.

Toute personne dans la Fleet peut **Retirer** un apprentissage. Il disparaît pour tout le monde et ne sera pas créé à nouveau. Pour désactiver cette option, désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Les Fleet Travail avec la sécurité Prudente ne reçoivent aucun apprentissage.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui nécessitent votre attention apparaissent dans les tâches, sous Travail : un client qui attend la réponse d’un collègue, une entreprise silencieuse depuis au moins deux semaines, deux collègues qui écrivent aux mêmes personnes ou une réunion partagée.

- Une tâche indique qui doit agir, depuis quand, ce qui a été demandé et ce qui est en jeu, comme un projet en cours. Si elle n’a rien de précis à indiquer, l’information reste une ligne dans le brief et ne devient pas une tâche.
- Les liens vers l’entreprise et les collègues ouvrent leurs pages. **Détails** affiche ce qu’ils ont écrit (touchez pour le lire), les enjeux, les collègues en contact et leurs échanges les plus récents. Seules les informations partagées par le [Graph d’équipe](team-graph.md) sont affichées.
- Si ce qu’ils ont écrit se trouve uniquement dans les e-mails d’un collègue, la tâche indique à qui poser la question.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses apparaissent dans la tâche.
- **Pas nécessaire** clôt la tâche et le brief en tient compte. Elle ne réapparaît qu’en cas de nouveauté.
- Quand quelqu’un répond ou prend la tâche en charge, celle-ci se clôt automatiquement. Si une tâche concerne une entreprise pour laquelle vous avez déjà une tâche, elle y est ajoutée.

## Demandes de brief

Chaque matin, un collègue dont le brief d’équipe est activé demande à votre Machine des nombres et des dates. Dans une Fleet Travail, votre Machine répond automatiquement, uniquement à partir des informations déjà partagées dans le [Graph d’équipe](team-graph.md), et ne répond pas si le partage du Graph d’équipe est désactivé. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour désactiver cette option, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre nom apparaîtra alors dans leur brief comme n’ayant pas répondu.

Dans une Fleet Prudente, les demandes vous attendent dans l’onglet Fleet, sous **Demandes de brief**. Choisissez **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé avant votre choix, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail client est partagé avec votre équipe après vérification de votre part. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Les propriétaires et les admins de Fleet configurent et gèrent Stripe et Intercom sous **Connexions partagées** dans l’onglet Fleet. Les destinataires ont un accès en lecture seule et peuvent voir qui le leur a accordé. Consultez [Stripe](stripe.md) et [Intercom](intercom.md) pour la configuration et la suppression.

Vérifiez les adresses e-mail des comptes lorsque vous choisissez les destinataires. Les badges **Admin** et **Propriétaire** correspondent à la liste des personnes.

## Ce à quoi répond votre Machine

Configurez cette option pour chaque Fleet, dans le panneau Partage. Voir [Règles de partage](sharing-rules.md). **Paramètres** propose aussi un raccourci : **Règles Fleet**.

## Connexion avec un compte d’entreprise

Permettez à vos collègues de rejoindre la Fleet avec leur compte d’entreprise. Dans une Fleet Travail hébergée, un propriétaire ou un admin connecté avec Google Workspace ou Microsoft 365 peut activer **Connexion avec un compte d’entreprise** sous **Gérer** dans l’onglet Fleet, ou sur la page Compte.

Les collègues qui se connectent avec le domaine de leur entreprise voient **Demander à rejoindre** en haut de leur onglet Fleet. Un propriétaire ou un admin doit **Approuver** chaque demande. **Pas maintenant** masque l’option pendant un certain temps. Les comptes Gmail personnels et Outlook.com ne sont jamais acceptés.

Retirer une personne de la Fleet la déconnecte de tous ses appareils.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Amis et Network](friends.md).

## Pour les propriétaires et les admins

**Gérer**, dans l’onglet Fleet, répertorie chaque Fleet que vous gérez, avec ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez envoyer des invitations, modifier les rôles, retirer des personnes et répondre aux demandes d’adhésion directement dans cet onglet. Toute modification qui change le prix ouvre votre compte pour que vous puissiez d’abord la confirmer. Sur une Machine que vous hébergez vous-même, la liste des membres s’affiche avec un lien vers les paramètres de la Fleet dans votre compte, où vous pouvez gérer ses membres et ses invitations.

Sur une Machine hébergée, Gérer affiche aussi les paramètres de chaque Fleet et un bouton pour chacune des options suivantes :

- **Sécurité Prudente** : voir [Niveaux de sécurité](security-levels.md). Son activation demande d’abord votre accord.
- **Me demander avant de lancer la Machine d’un membre**, pour le propriétaire : si l’option est activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Si elle est désactivée, la Machine démarre aussitôt dans une Fleet gratuite et vous en êtes informé. Une Machine payante attend toujours que vous confirmiez le montant.
- **Connexion avec un compte d’entreprise** : voir ci-dessus.

Plus bas :

- **Supprimés récemment** : chaque personne retirée ou ayant quitté la Fleet. « Confirmée » signifie que sa Machine a supprimé les données professionnelles et qu’elle est déconnectée de tous ses appareils. Tant que ce n’est pas fait, le statut indique **En attente** et en donne la raison.
- **Activité** : qui a fait quoi et quand : invitations, arrivées, suppressions, rôles, Machines hébergées, facturation, connexions partagées et approbations. Sont également consignés chaque accès de notre équipe d’assistance au rapport de Machine d’un membre ou à ses journaux. Le contenu des messages n’est jamais inclus. **Télécharger le CSV** permet de l’exporter. Les données sont conservées pendant 12 mois.

Si vous avez une Machine hébergée et une Machine que vous hébergez vous-même, **Votre Machine dans cette Fleet**, dans le panneau de chaque Fleet, permet de choisir laquelle vous représente dans cette Fleet. Si le choix d’une Machine que vous hébergez vous-même entraîne des frais Network, votre compte s’ouvre pour que vous puissiez d’abord les confirmer.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son panneau et dans Gérer, ouvre les paramètres de cette Fleet dans votre compte : les connexions partagées et, pour une Machine que vous hébergez vous-même, les paramètres ci-dessus.

Après avoir sélectionné **Arrêter le partage**, une connexion partagée affiche « Supprimée, confirmé » dès que toutes les Machines n’y ont plus accès.
