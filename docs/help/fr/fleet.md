---
title: Fleets
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 95072f762532d382
---
Une Fleet permet à votre Machine de collaborer avec les Machines de votre équipe, de votre famille ou de vos amis, via The Machine Network. Les informations qu’elles s’échangent sont chiffrées de bout en bout, et votre Machine répond uniquement selon vos règles.

Avec la version 2 du format de message de Network, les Machines utilisent un échange de clés post-quantique hybride (X25519 + ML-KEM-768) pour protéger les nouveaux messages au cas où quelqu’un les enregistrerait afin de les déchiffrer plus tard. Les Machines plus anciennes peuvent toujours recevoir des messages en version 1, qui utilise uniquement X25519.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez qui connaît quelqu’un, faites des mises en relation et consultez un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est disponible, partagez des tâches et des projets, et posez des questions à la Machine des autres. Gratuit ; les Machines hébergées dans cette Fleet bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : toutes les personnes sur The Machine, individuellement. Gratuit. Voir [Amis](friends.md).

## Onglet Fleet

Sur une Machine hébergée, l’onglet est toujours visible. Sur votre ordinateur, il apparaît dès que vous avez rejoint une Fleet. Il comporte un panneau pour chaque Fleet, puis **Amis**, **Network**, **Partage** et **Activité**. Les propriétaires et les admins ont aussi **Gérer**. Une Fleet Travail dont le Graph est partagé comporte également **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le coût de la Machine de chaque membre et le total, qui paie votre Machine et, pour le propriétaire, les informations de facturation de la Fleet. **Quitter cette Fleet** permet de la quitter. Le propriétaire doit d’abord la transmettre à quelqu’un d’autre. **Créer une autre Fleet** en crée une nouvelle. Vous n’êtes pas encore dans une Fleet ? **Créer une Fleet** se trouve sous **Amis**.

Sur une Machine hébergée, ces pages s’ouvrent directement dans l’app. La création d’une Fleet vous mène directement à l’invitation de personnes.

Toute action qui change le montant payé par une personne (commencer à payer, payer vous-même votre Machine, modifier la carte, les factures ou l’abonnement, ou quitter une Fleet qui paie votre Machine) vous mène à l’étape correspondante de votre compte, où le montant à confirmer s’affiche d’abord. Sur une Machine auto-hébergée, votre compte s’ouvre dans un nouvel onglet, où vous pouvez vous connecter.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise ainsi que ce qu’elle en a appris. Les comptes de vos autres entreprises sont conservés, tout comme ceux dont elle n’est pas sûre : l’e-mail que vous recevez les indique.

Les données provenant des comptes de cette entreprise que vous avez déconnectés auparavant sont également supprimées, mais seulement si votre Machine est certaine qu’elles proviennent toutes de ce compte. Pour les comptes que vous avez connectés avant la fin de décembre 2026, elle ne peut pas en être certaine, donc les données qu’ils ont importées sont conservées. L’e-mail ne les mentionne pas.

Les apprentissages portant uniquement sur votre façon de travailler, sans nommer l’entreprise, restent disponibles pendant 7 jours dans la section **D’un emploi que vous avez quitté**, sous Apprentissages. Vous pouvez les conserver ou les supprimer. Ceux dont l’origine est incertaine sont supprimés avec le reste.

## Interroger votre Fleet

Posez la question « qui connaît quelqu’un chez Acme ? » depuis l’onglet Fleet, ou sélectionnez **Interroger la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son autorisation si la règle le prévoit.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le panneau de votre Fleet Travail. Chaque collègue reçoit un brouillon de réponse préparé à partir de ses comptes professionnels, et rien n’est envoyé tant qu’il ne l’a pas transmis. Le brouillon ne tient compte que de ce qu’il a écrit ou des réunions auxquelles il a participé. Les e-mails simplement reçus, comme une newsletter ou un e-mail en copie, apparaissent comme trouvés, mais ne génèrent aucun brouillon.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail standard, votre Machine répond automatiquement à trois types de questions de vos collègues : **qui connaît quelqu’un**, **contexte de réunion** (« qui est cette personne invitée ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement ce que le [Graph d’équipe](team-graph.md) partage déjà avec votre équipe, jamais les échanges privés, personnels ou sensibles. Chaque réponse s’affiche dans l’onglet Fleet, sous **Activité**.

Pour désactiver une réponse, choisissez **Jamais** sous **Partage**. Une règle définie sur **Me demander d’abord** fonctionne comme **Toujours**, sauf après une restauration que vous avez choisi d’effectuer sans journal auquel la Machine peut se fier. Dans ce cas, elle reste sur **Me demander d’abord** jusqu’à ce que vous choisissiez **Garder** ou **Remettre** sous **Sauvegarde**. Quand le partage du Graph d’équipe est désactivé, les questions sur les personnes que quelqu’un connaît et le contexte de réunion vous sont d’abord soumises.

Les Fleet Travail avec sécurité prudente, les Fleet Amis et les Fleet Famille vous demandent toujours d’abord votre autorisation. Les mises en relation, les transferts et les questions gratuites suivent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine note le fonctionnement de votre équipe à partir des échanges clients que le Graph d’équipe partage déjà, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception du support, avec le modèle de remboursement. » Ces apprentissages s’affichent dans le panneau de votre Fleet Travail, sous **Apprentissages de l’équipe**, pour tous les membres de la Fleet. Chacun est également consigné sous **Activité**. Personne n’est consulté au préalable.

- Uniquement les échanges auxquels une personne de votre équipe a participé. Jamais les échanges privés, personnels ou sensibles.
- Uniquement les éléments valables pour plusieurs clients : un processus, un outil, un style d’écriture ou la personne chargée de telle ou telle tâche. Jamais un élément concernant un seul client, un avis sur votre propre produit, ni des noms, des adresses, des numéros ou des citations.
- Les éléments incertains sont écartés.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche professionnelle pour cette entreprise. Vos faits, règles et compétences personnelles sont prioritaires, et les tâches personnelles ne les utilisent jamais. Une tâche qui en utilise un le précise, par exemple : « Un apprentissage de l’équipe a été utilisé : les remboursements sont envoyés depuis la boîte de réception du support. » Sélectionnez **Retirer** pour le supprimer de toute la Fleet.

Toute personne dans la Fleet peut **Retirer** un apprentissage. Il disparaît pour tout le monde et n’est pas recréé. Pour empêcher cela, désactivez **Aider à améliorer The Machine** dans **Paramètres**, sous **Sécurité**. Les Fleet Travail avec sécurité prudente n’en reçoivent aucune.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui nécessitent votre attention apparaissent dans les tâches, sous Travail : un client qui attend une réponse d’un collègue, une entreprise sans activité depuis au moins deux semaines, deux personnes de votre équipe qui écrivent aux mêmes contacts ou une réunion partagée.

- Une tâche indique qui doit agir, depuis quand, ce qui a été demandé et ce qui est en jeu, par exemple un projet en cours. Si aucun élément précis ne peut être indiqué, le sujet reste dans le brief, sans devenir une tâche.
- L’entreprise et les collègues renvoient vers leurs pages. **Détails** affiche ce qu’ils ont écrit, que vous pouvez lire en le sélectionnant, ce qui est en jeu, les personnes de l’équipe en contact et leurs derniers échanges. Seuls les éléments partagés par le [Graph d’équipe](team-graph.md) apparaissent.
- Si ce qu’ils ont écrit se trouve uniquement dans les e-mails d’un collègue, la tâche vous indique qui contacter.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses s’affichent dans la tâche.
- **Pas nécessaire** clôt la tâche et permet au brief d’en tenir compte. Elle ne réapparaît qu’en cas de nouvel élément.
- Quand quelqu’un répond ou prend la tâche en charge, elle se clôt automatiquement. Une tâche concernant une entreprise pour laquelle vous avez déjà une tâche est ajoutée à celle-ci.

## Demandes de brief

Chaque matin, la Machine d’un collègue qui a activé le brief d’équipe demande à votre Machine des nombres et des dates. Dans une Fleet Travail, votre Machine répond automatiquement, en utilisant uniquement les éléments déjà partagés par le [Graph d’équipe](team-graph.md). Elle ne répond pas si le partage du Graph d’équipe est désactivé. Chaque réponse s’affiche dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour arrêter le partage, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre nom apparaîtra alors dans le brief de vos collègues comme n’ayant pas répondu.

Dans une Fleet avec sécurité prudente, les demandes sont en attente dans l’onglet Fleet, sous **Demandes de brief** : **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé tant que vous n’avez pas fait votre choix, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail client est partagé avec votre équipe après que vous l’avez vérifié. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Les propriétaires et les admins de la Fleet configurent et gèrent Stripe et Intercom sous **Connexions partagées** dans l’onglet Fleet. Les personnes qui y ont accès peuvent uniquement consulter les connexions et savoir qui leur a accordé cet accès. Consultez les articles [Stripe](stripe.md) et [Intercom](intercom.md) pour savoir comment les configurer et les supprimer.

Vérifiez les adresses e-mail des comptes lorsque vous choisissez les personnes qui y auront accès. Les badges **Admin** et **Propriétaire** correspondent à la liste des personnes.

## Ce à quoi votre Machine répond

Configurez les règles pour chaque Fleet dans le panneau Partage. Voir [Règles de partage](sharing-rules.md). Un raccourci est disponible dans **Paramètres** : **Règles Fleet**.

## Connexion avec un compte d’entreprise

Autorisez vos collègues à rejoindre la Fleet avec leur compte d’entreprise. Dans une Fleet Travail hébergée, un propriétaire ou un admin connecté avec Google Workspace ou Microsoft 365 peut activer **Connexion avec un compte d’entreprise** sous **Gérer** dans l’onglet Fleet ou sur la page Compte.

Les collègues qui se connectent avec le domaine de leur entreprise voient **Demander à rejoindre** en haut de leur onglet Fleet. Un propriétaire ou un admin doit **Approuver** chaque demande. **Pas maintenant** masque la demande pendant un moment. Les comptes Gmail personnels et Outlook.com ne sont jamais acceptés.

Quand vous retirez une personne de la Fleet, elle est déconnectée partout.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Les amis et le Network](friends.md).

## Pour les propriétaires et les admins

La section **Gérer** de l’onglet Fleet répertorie chaque Fleet que vous gérez, ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez y inviter des personnes, modifier les rôles, retirer des membres et répondre aux demandes d’adhésion. Toute modification qui a une incidence sur le prix ouvre votre compte pour que vous la confirmiez au préalable. Sur une Machine auto-hébergée, la liste des membres s’affiche avec un lien vers les paramètres de la Fleet dans votre compte, où vous gérez les membres et les invitations.

Sur une Machine hébergée, la section Gérer donne également accès aux paramètres de chaque Fleet, avec une option pour chacune :

- **Sécurité Prudente** : voir [Niveaux de sécurité](security-levels.md). L’activer signifie que chaque demande vous sera d’abord soumise.
- **Me demander avant de démarrer la Machine d’un membre**, pour le propriétaire : lorsque cette option est activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Lorsqu’elle est désactivée, la Machine démarre immédiatement dans une Fleet gratuite et vous en êtes informé. Une Machine payante attend toujours que vous confirmiez le montant.
- **Connexion avec un compte d’entreprise** : voir ci-dessus.

Plus bas :

- **Supprimés récemment** : chaque personne retirée ou partie de la Fleet. « Confirmé » signifie que sa Machine a supprimé les données professionnelles et qu’elle est déconnectée partout. Jusqu’à cette confirmation, le statut **En attente** s’affiche avec la raison.
- **Activité** : qui a fait quoi, et quand : invitations, adhésions, suppressions, rôles, Machines hébergées, facturation, connexions partagées et approbations. Cela inclut aussi chaque consultation d’un rapport ou des journaux de la Machine d’un membre par notre équipe d’assistance. Le contenu des messages n’est jamais inclus. **Télécharger le CSV** permet d’exporter l’activité. Les données sont conservées pendant 12 mois.

Si vous avez une Machine hébergée et une Machine auto-hébergée, l’option **Votre Machine dans cette Fleet**, dans le panneau de chaque Fleet, vous permet de choisir laquelle répond à votre place. Si le choix ajoute le coût Network d’une Machine auto-hébergée, votre compte s’ouvre pour vous permettre de confirmer le montant au préalable.

Dans la section Gérer, **Propriétaire suivant** permet au propriétaire de désigner une seule fois la personne qui prendra la relève si son compte est supprimé.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son panneau et dans **Gérer**, ouvre les paramètres ci-dessus pour le propriétaire ou l’admin d’une Machine hébergée. Pour un membre, ou sur votre ordinateur, cette option ouvre les paramètres de cette Fleet dans votre compte.

Après avoir sélectionné **Arrêter le partage**, la connexion partagée affiche « Supprimée, confirmée » une fois que toutes les Machines en ont perdu l’accès.
