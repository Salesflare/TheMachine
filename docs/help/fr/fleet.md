---
title: Fleets
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 9c916795c9e6286d
---
Une Fleet permet à votre Machine de travailler avec celles de votre équipe, de votre famille ou de vos amis, via The Machine Network. Les échanges sont chiffrés de bout en bout, et votre Machine répond uniquement selon vos règles.

Avec la version 2 du format de message de Network, les Machines utilisent un échange de clés post-quantique hybride (X25519 + ML-KEM-768) pour protéger les nouveaux messages si quelqu’un les enregistre pour les déchiffrer plus tard. Les Machines plus anciennes peuvent toujours recevoir des messages au format version 1, qui utilise uniquement X25519.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez des tâches, demandez qui connaît quelqu’un, obtenez des mises en relation et un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est disponible, partagez des tâches et des projets, et posez des questions aux Machines des autres. Gratuit. Les Machines hébergées qui en font partie bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : échangez avec chaque personne sur The Machine, une par une. Gratuit. Voir [Amis](friends.md).

## L’onglet Fleet

Il s’affiche dès que vous rejoignez une Fleet. Vous y trouvez un volet pour chaque Fleet, puis Amis, Network, Partage et Activité. Les propriétaires et les admins ont aussi accès à **Gérer**. Une Fleet Travail qui partage son Graph affiche également **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le coût de la Machine de chaque membre et le total, qui paie votre Machine et, pour le propriétaire, les informations de facturation de la Fleet. **Quitter cette Fleet** vous permet de la quitter. Le propriétaire doit d’abord transférer la propriété à quelqu’un d’autre. **Créer une autre Fleet** permet d’en créer une nouvelle.

Sur une Machine hébergée, les pages correspondantes s’ouvrent directement dans l’application. Toute action qui change le montant payé par quelqu’un (commencer à payer, payer vous-même votre Machine, modifier la carte, consulter les factures, annuler ou quitter une Fleet qui paie votre Machine) ouvre l’étape correspondante de votre compte, où le montant à confirmer s’affiche d’abord. Sur une Machine auto-hébergée, votre compte s’ouvre dans un nouvel onglet et vous devez vous connecter.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise ainsi que ce qu’elle en a appris. Les comptes de vos autres entreprises sont conservés, tout comme ceux dont elle n’est pas sûre. L’e-mail que vous recevez indique lesquels. Les apprentissages qui portent uniquement sur votre façon de travailler, sans rien nommer de l’entreprise, restent disponibles pendant 7 jours sous **D’un emploi que vous avez quitté**, dans Apprentissage. Vous pouvez les garder ou les retirer. Ceux dont la provenance n’est pas claire sont supprimés avec le reste.

## Poser une question à votre Fleet

Posez la question « qui connaît quelqu’un chez Acme ? » depuis l’onglet Fleet, ou sélectionnez **Interroger la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son autorisation si la règle le prévoit.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le volet de votre Fleet Travail. Chaque collègue reçoit un brouillon de réponse préparé à partir de ses comptes professionnels. Rien n’est partagé tant qu’il ne l’a pas envoyé. Le brouillon tient compte uniquement de ce qu’il a écrit ou des réunions auxquelles il a participé. Les e-mails simplement reçus, comme une newsletter ou un e-mail en copie, apparaissent comme trouvés, mais ne donnent lieu à aucun brouillon.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions de vos collègues : **qui connaît quelqu’un**, **contexte de réunion** (« qui est cet invité ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement les informations déjà partagées avec votre équipe dans le [Graph d’équipe](team-graph.md), jamais les échanges privés, personnels ou sensibles. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**.

Pour désactiver une réponse automatique, sélectionnez **Jamais** sous **Partage**. Une règle réglée sur **Me demander d’abord** fonctionne comme **Toujours**, sauf après une restauration que vous avez choisi d’effectuer sans journal auquel la Machine peut se fier. Dans ce cas, la règle reste sur **Me demander d’abord** jusqu’à ce que vous la régliez sur **Garder** ou **Remettre** sous **Sauvegarde**. Tant que le partage du Graph d’équipe est désactivé, votre Machine vous demande d’abord l’autorisation pour répondre aux questions « qui connaît quelqu’un » et « contexte de réunion ».

Les Fleets Travail avec le niveau de sécurité Prudente, les Amis et les Fleets Famille vous demandent toujours d’abord votre autorisation. Les mises en relation, les transferts et les questions gratuites restent soumis à leurs propres règles.

## Apprentissages de l’équipe

Votre Machine note les habitudes de travail de votre équipe à partir des échanges avec les clients déjà partagés dans le Graph d’équipe, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception du support avec le modèle de remboursement. » Ces apprentissages apparaissent dans le volet de votre Fleet Travail, sous **Apprentissages de l’équipe**, et sont visibles par tout le monde dans la Fleet. Chacun est aussi consigné sous **Activité**. Aucune autorisation n’est demandée au préalable.

- Seuls les échanges auxquels une personne de votre équipe a participé sont pris en compte. Jamais les échanges privés, personnels ou sensibles.
- Seuls les éléments qui se vérifient auprès de plusieurs clients : un processus, un outil, un style d’écriture ou la personne responsable d’un sujet. Jamais un élément concernant un seul client, un commentaire sur votre propre produit, ni des noms, adresses, numéros ou citations.
- Les éléments incertains sont écartés.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche Travail pour cette entreprise. Vos faits, règles et compétences personnels sont prioritaires, et les tâches personnelles ne s’appuient jamais sur ces apprentissages. Une tâche indique si elle en a utilisé un, par exemple : « Apprentissage de l’équipe utilisé : les remboursements sont envoyés depuis la boîte de réception du support. » Sélectionnez **Retirer** pour supprimer cet apprentissage de toute la Fleet.

Toute personne dans la Fleet peut **Retirer** un apprentissage. Il disparaît pour tout le monde et ne sera pas créé à nouveau. Pour désactiver cette fonctionnalité, désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Les Fleets Travail avec le niveau de sécurité Prudente n’en reçoivent aucun.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des décomptes et des dates. Les éléments qui demandent votre attention apparaissent dans les tâches, sous Travail : un client qui attend une réponse d’un collègue, une entreprise sans activité depuis au moins deux semaines, deux personnes de votre équipe qui écrivent aux mêmes contacts ou une réunion partagée.

- Une tâche indique qui doit agir, depuis quand, ce qui a été demandé et ce qui est en jeu, comme un projet en cours. S’il n’y a rien de précis à signaler, l’élément reste dans le brief sans devenir une tâche.
- L’entreprise et les collègues renvoient vers leurs pages. **Détails** affiche ce qu’ils ont écrit (sélectionnez-le pour le lire), ce qui est en jeu, les personnes de l’équipe en contact avec eux et leurs échanges les plus récents, uniquement ceux partagés dans le [Graph d’équipe](team-graph.md).
- Si ce qui a été écrit figure uniquement dans les e-mails d’un collègue, la tâche indique qui contacter.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses s’affichent dans la tâche.
- **Pas nécessaire** clôt la tâche et le brief en tient compte. Elle ne réapparaît qu’en cas de nouveauté.
- Quand quelqu’un répond ou se charge de la tâche, celle-ci se clôt automatiquement. Une tâche concernant une entreprise pour laquelle vous avez déjà une tâche est ajoutée à celle-ci.

## Demandes de brief

Chaque matin, la Machine d’un collègue qui a activé le brief d’équipe demande des décomptes et des dates à votre Machine. Dans une Fleet Travail, votre Machine répond automatiquement avec uniquement les informations déjà partagées dans le [Graph d’équipe](team-graph.md), et ne répond pas si le partage du Graph d’équipe est désactivé. Chaque réponse apparaît dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour arrêter le partage, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre nom apparaîtra alors dans le brief de vos collègues comme n’ayant pas répondu.

Dans une Fleet avec le niveau de sécurité Prudente, les demandes apparaissent dans l’onglet Fleet, sous **Demandes de brief**. Choisissez **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé avant votre choix, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail sur les clients est partagé avec votre équipe après que vous l’avez vérifié. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Les propriétaires et les admins de Fleet configurent et gèrent Stripe et Intercom sous **Connexions partagées**, dans l’onglet Fleet. Les destinataires y ont accès en lecture seule et peuvent voir qui leur a accordé cet accès. Consultez [Stripe](stripe.md) et [Intercom](intercom.md) pour la configuration et la suppression.

Vérifiez les adresses e-mail des comptes au moment de choisir les destinataires. Les badges **Admin** et **Propriétaire** correspondent à ceux de la liste Personnes.

## Réponses de votre Machine

Configurez-les pour chaque Fleet, dans le volet Partage. Voir [Règles de partage](sharing-rules.md). **Paramètres** contient un raccourci : **Règles Fleet**.

## Connexion avec un compte d’entreprise

Autorisez vos collègues à rejoindre la Fleet avec leur compte professionnel. Dans une Fleet Travail hébergée, un propriétaire ou un admin connecté avec Google Workspace ou Microsoft 365 peut activer **Connexion avec un compte d’entreprise** sous **Gérer**, dans l’onglet Fleet, ou sur la page Compte.

Les collègues qui se connectent avec le domaine de leur entreprise voient **Demander à rejoindre** en haut de leur onglet Fleet. Un propriétaire ou un admin doit **Approuver** chaque demande. **Pas maintenant** masque cette option pendant un certain temps. Les comptes personnels Gmail et Outlook.com ne sont jamais acceptés.

Supprimer une personne de la Fleet la déconnecte partout.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Amis et Network](friends.md).

## Pour les propriétaires et les admins

**Gérer**, dans l’onglet Fleet, répertorie chaque Fleet que vous gérez, avec ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez inviter des personnes, modifier leurs rôles, les supprimer et répondre aux demandes pour rejoindre la Fleet directement depuis cette page. Toute modification qui a une incidence sur le prix ouvre votre compte afin que vous puissiez la confirmer d’abord. Sur une Machine auto-hébergée, la page indique qui en fait partie et contient un lien vers les paramètres de cette Fleet dans votre compte, où vous pouvez gérer ses membres et ses invitations.

Sur une Machine hébergée, la page Gérer contient aussi les paramètres de chaque Fleet, avec un interrupteur pour chacun :

- **Sécurité Prudente** : voir [Niveaux de sécurité](security-levels.md). Si vous activez cette option, une confirmation vous sera demandée au préalable.
- **Me demander avant de démarrer la Machine d’un membre**, pour le propriétaire : si l’option est activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Si elle est désactivée, la Machine démarre immédiatement dans une Fleet gratuite et vous en êtes informé. Une Machine payante attend toujours que vous confirmiez le montant.
- **Connexion avec un compte d’entreprise** : voir ci-dessus.

Plus bas :

- **Supprimés récemment** : chaque personne supprimée ou ayant quitté la Fleet. « Confirmée » signifie que sa Machine a supprimé les données professionnelles et qu’elle est déconnectée partout. D’ici là, le statut **En attente** s’affiche avec sa raison.
- **Activité** : qui a fait quoi et quand : invitations, adhésions, suppressions, rôles, Machines hébergées, facturation, connexions partagées et approbations. La liste indique aussi chaque fois que notre équipe d’assistance a consulté le rapport de Machine d’un membre ou ses journaux. Le contenu des messages n’y figure jamais. **Télécharger le CSV** permet de l’exporter. Les données sont conservées pendant 12 mois.

Avec une Machine hébergée et une Machine auto-hébergée, **Votre Machine dans cette Fleet**, dans le volet de chaque Fleet, vous permet de choisir laquelle répond en votre nom dans cette Fleet. Si l’ajout d’une Machine auto-hébergée entraîne des frais Network, votre compte s’ouvre pour que vous puissiez les confirmer d’abord.

**Propriétaire suivant**, dans Gérer, permet de demander une fois au propriétaire qui reprendra la Fleet s’il supprime son compte.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son volet et dans Gérer, ouvre les paramètres de cette Fleet dans votre compte : les connexions partagées et, sur une Machine auto-hébergée, les paramètres indiqués ci-dessus.

Après avoir sélectionné **Arrêter le partage**, une connexion partagée affiche « Supprimée, confirmée » dès que toutes les Machines en ont perdu l’accès.
