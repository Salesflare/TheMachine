---
title: Fleets
area: fleet
summary: Une Fleet Travail pour votre équipe, une Fleet Famille pour la maison. Des Machines qui s’entraident, selon vos règles de partage.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: dac162cfc8cbd610
---
Une Fleet permet à votre Machine de travailler avec les Machines de votre équipe, de votre famille ou de vos amis, via The Machine Network. Les informations qu’elles échangent sont chiffrées de bout en bout, et votre Machine répond uniquement selon vos règles.

Avec la version 2 du format de message de Network, les Machines utilisent un échange de clés hybride post-quantique (X25519 + ML-KEM-768) pour protéger les nouveaux messages au cas où quelqu’un les enregistrerait pour les déchiffrer plus tard. Les anciennes Machines peuvent toujours recevoir les messages avec la version 1, qui utilise uniquement X25519.

## Types de Fleet

- **Fleet Travail** : votre équipe. Transférez du travail, demandez qui connaît quelqu’un, faites des mises en relation et recevez un brief d’équipe.
- **Fleet Famille** : jusqu’à 6 personnes. Quand tout le monde est disponible, partagez des tâches et des projets, et posez des questions à la Machine de chacun. Gratuit. Les Machines hébergées dans cette Fleet bénéficient d’un tarif famille. Voir [Famille](family.md).
- **Amis** : n’importe qui sur The Machine, une personne à la fois. Gratuit. Voir [Amis](friends.md).

## L’onglet Fleet

Il s’affiche dès que vous rejoignez une Fleet. Vous y trouverez un panneau pour chaque Fleet, puis Amis, Network, Partage et Activité. Les propriétaires et les admins ont aussi accès à **Gérer**, et une Fleet Travail qui partage son Graph a aussi l’onglet **Ce qui est partagé**.

## Coût, départ et création d’une Fleet

Sous le nom de chaque Fleet, **Ce qu’elle coûte** indique le nombre de places, qui paie pour votre Machine et, pour le propriétaire, la carte et les factures de la Fleet. **Quitter cette Fleet** vous permet de la quitter. Le propriétaire doit d’abord transférer son rôle à quelqu’un d’autre. **Créer une autre Fleet** permet d’en créer une nouvelle.

Chaque option ouvre la section correspondante de votre compte. Si le prix change, le montant à confirmer s’affiche d’abord. Sur une Machine auto-hébergée, elles ouvrent votre compte dans un nouvel onglet, où vous vous connectez.

Quand vous quittez une Fleet Travail, votre Machine supprime les données professionnelles de cette entreprise et ce qu’elle en a appris. Les apprentissages qui portent uniquement sur votre façon de travailler, sans rien révéler sur l’entreprise, sont conservés pendant 7 jours sous **D’un emploi que vous avez quitté**, dans Apprentissages. Vous pouvez les garder ou les supprimer. Ceux dont la nature est incertaine sont supprimés avec le reste.

## Interroger votre Fleet

Posez la question « qui connaît quelqu’un chez Acme ? » depuis l’onglet Fleet, ou sélectionnez **Interroger la Fleet** sur une organisation dans le [Graph](graph.md). La Machine de chaque collègue répond selon ses propres règles de partage et lui demande d’abord son autorisation si la règle le prévoit.

Pour toute autre question, utilisez **Demandez ce que vous voulez** dans le panneau de votre Fleet Travail. Chaque collègue reçoit un brouillon de réponse préparé à partir de ses propres comptes professionnels. Rien n’est transmis tant qu’il ne l’envoie pas. Le brouillon ne tient compte que des messages qu’il a écrits ou des réunions auxquelles il a participé. Les e-mails reçus uniquement, comme une newsletter ou un message en copie, sont repérés, mais ne donnent lieu à aucun brouillon.

## Réponses automatiques dans une Fleet Travail

Dans une Fleet Travail Standard, votre Machine répond automatiquement à trois types de questions de vos collègues : **qui connaît quelqu’un**, **contexte de réunion** (« qui est cette personne invitée ? ») et **qui gère les e-mails partagés**. Elle utilise uniquement ce que le [Graph d’équipe](team-graph.md) partage déjà avec votre équipe, jamais les échanges privés, personnels ou sensibles. Chaque réponse s’affiche dans l’onglet Fleet, sous **Activité**.

Pour désactiver une réponse, choisissez **Jamais** sous **Partage**. Une règle réglée sur **Me demander d’abord** fonctionne comme **Toujours**, sauf après une restauration que vous avez choisi d’effectuer sans journal fiable pour votre Machine. Dans ce cas, elle reste sur **Me demander d’abord** jusqu’à ce que vous choisissiez **Garder** ou **Remettre** sous **Sauvegarde**. Tant que le partage du Graph d’équipe est désactivé, les questions sur les personnes que quelqu’un connaît et le contexte des réunions vous sont d’abord soumises.

Les Fleets Travail en mode prudent, les Amis et les Fleets Famille vous demandent toujours votre autorisation. Les mises en relation, les transferts et les questions gratuites gardent leurs propres règles.

## Apprentissages de l’équipe

Votre Machine consigne la façon dont votre équipe travaille, à partir des échanges avec les clients déjà partagés dans le Graph d’équipe, au maximum une fois par jour. Par exemple : « Les demandes de remboursement reçoivent une réponse depuis la boîte de réception du support, à l’aide du modèle de remboursement. » Ces éléments apparaissent dans le panneau de votre Fleet Travail, sous **Apprentissages de l’équipe**, et sont visibles par tout le monde dans la Fleet. Chacun est également consigné sous **Activité**. Aucune autorisation préalable n’est demandée.

- Uniquement les échanges auxquels une personne de votre équipe a participé. Jamais les échanges privés, personnels ou sensibles.
- Uniquement les éléments valables pour plusieurs clients : un processus, un outil, un style rédactionnel ou la répartition des tâches. Jamais un élément lié à un seul client, un avis sur votre propre produit, ni des noms, adresses, numéros ou citations.
- Les éléments incertains sont écartés.

Votre Machine utilise les apprentissages pertinents lorsqu’elle prépare une tâche professionnelle pour cette entreprise. Vos propres faits, règles et compétences priment, et les tâches personnelles ne s’appuient jamais sur ces apprentissages. Une tâche qui en utilise un le précise, par exemple : « Apprentissage de l’équipe utilisé : les remboursements partent de la boîte de réception du support. » Sélectionnez **Retirer** pour le supprimer de toute la Fleet.

N’importe qui dans la Fleet peut **Retirer** un apprentissage. Il disparaît pour tout le monde et ne sera pas créé à nouveau. Pour désactiver cette fonction, désactivez **Proposer de partager des apprentissages** dans Paramètres, Sécurité. Les Fleets Travail en mode prudent n’en reçoivent aucun.

## Brief d’équipe

Choisissez **Quotidienne** ou **Hebdomadaire** pour le **Brief d’équipe** dans l’onglet Fleet, sous **Partage**. Votre Machine demande alors aux Machines de vos collègues des nombres et des dates. Les éléments qui vous concernent apparaissent dans les tâches, sous Travail : un client qui attend une réponse d’un collègue, une entreprise sans activité depuis au moins deux semaines, deux collègues qui écrivent aux mêmes personnes ou une réunion partagée.

- Une tâche indique qui doit répondre, depuis quand, ce qui a été demandé et l’enjeu, par exemple un projet en cours. Si rien de précis n’est à signaler, l’élément reste dans le brief et ne devient pas une tâche.
- L’entreprise et les collègues renvoient vers leurs pages. **Détails** affiche ce qu’ils ont écrit (sélectionnez-le pour le lire), l’enjeu, les collègues en contact et leurs échanges les plus récents, uniquement ceux que le [Graph d’équipe](team-graph.md) partage.
- Si ce qu’ils ont écrit se trouve uniquement dans les e-mails d’un collègue, la tâche indique à qui poser la question.
- **Demander à l’équipe** leur envoie une question préremplie à ce sujet. Leurs réponses s’affichent dans la tâche.
- **Pas nécessaire** clôt la tâche et permet au brief d’en tenir compte. Elle ne réapparaît qu’en cas de nouveauté.
- Quand quelqu’un répond ou prend la tâche en charge, elle se clôt automatiquement. Une tâche concernant une entreprise pour laquelle vous avez déjà une tâche est ajoutée à celle-ci.

## Demandes de brief

Chaque matin, une Machine dont le collègue a activé le brief d’équipe demande à votre Machine des nombres et des dates. Dans une Fleet Travail, votre Machine répond automatiquement, uniquement à partir de ce que le [Graph d’équipe](team-graph.md) partage déjà, et ne répond pas si le partage du Graph d’équipe est désactivé. Chaque réponse s’affiche dans l’onglet Fleet, sous **Activité**, jamais sous forme de tâche ou de notification.

Pour désactiver cette fonction, désactivez **Partager mes faits de brief avec l’équipe** dans l’onglet Fleet, sous **Partage**. Votre nom apparaîtra alors dans leur brief comme n’ayant pas répondu.

Dans une Fleet prudente, les demandes apparaissent dans l’onglet Fleet, sous **Demandes de brief**. Choisissez **Partager une fois**, **Toujours partager**, **Refuser** ou **Jamais**. Rien n’est partagé avant votre choix, et les demandes sans réponse expirent.

## Graph d’équipe

Dans une Fleet Travail, le travail avec les clients est partagé avec votre équipe après que vous l’avez vérifié. Voir [Graph d’équipe](team-graph.md).

## Connexions partagées

Les propriétaires et les admins de Fleet configurent et gèrent Stripe et Intercom sous **Connexions partagées**, dans l’onglet Fleet. Les destinataires ont un accès en lecture seule et peuvent voir qui le leur a accordé. Consultez les articles [Stripe](stripe.md) et [Intercom](intercom.md) pour savoir comment les configurer et les supprimer.

Vérifiez les adresses e-mail des comptes lorsque vous choisissez les destinataires. Les badges **Admin** et **Propriétaire** correspondent à la liste des personnes.

## Ce à quoi votre Machine répond

Configurez cette option pour chaque Fleet, dans le panneau Partage. Voir [Règles de partage](sharing-rules.md). **Paramètres** propose un raccourci : **Règles Fleet**.

## Connexion avec un compte d’entreprise

Permettez à vos collègues de rejoindre la Fleet avec leur compte d’entreprise. Dans une Fleet Travail hébergée, un propriétaire ou un admin connecté avec Google Workspace ou Microsoft 365 peut activer **Connexion avec un compte d’entreprise** sous **Gérer**, dans l’onglet Fleet ou sur la page Compte.

Les collègues qui se connectent avec le domaine de l’entreprise voient **Demander à rejoindre** en haut de leur onglet Fleet. Un propriétaire ou un admin doit **Approuver** chaque demande. **Pas maintenant** masque temporairement cette option. Les comptes Gmail personnels et Outlook.com ne sont jamais pris en compte.

Retirer une personne de la Fleet la déconnecte de tous ses comptes.

Pour rejoindre une Fleet, en créer une ou associer une Machine sur votre propre ordinateur, consultez [Forfaits et facturation](plans-and-billing.md) et [Amis et Network](friends.md).

## Pour les propriétaires et les admins

**Gérer**, dans l’onglet Fleet, répertorie chaque Fleet dont vous vous occupez, ses membres, leurs rôles et les invitations. Sur une Machine hébergée, vous pouvez y inviter des personnes, modifier les rôles, retirer des membres et répondre aux demandes d’adhésion. Si une modification a une incidence sur le prix, votre compte s’ouvre d’abord pour vous permettre de la confirmer. Sur une Machine auto-hébergée, la liste des membres s’affiche avec un lien vers les paramètres de la Fleet dans votre compte, où vous gérez les membres et les invitations.

Sur une Machine hébergée, Gérer donne aussi accès aux paramètres de chaque Fleet, avec un interrupteur pour chaque option :

- **Sécurité Prudente** : voir [Niveaux de sécurité](security-levels.md). Son activation demande une confirmation.
- **Me demander avant de démarrer la Machine d’un membre**, pour le propriétaire : si cette option est activée, la Machine d’un nouveau membre attend votre accord, même dans une Fleet gratuite. Si elle est désactivée, la Machine démarre immédiatement dans une Fleet gratuite et vous en êtes informé. Pour une Machine payante, votre confirmation du montant est toujours nécessaire avant son démarrage.
- **Connexion avec un compte d’entreprise** : voir ci-dessus.

En dessous :

- **Supprimés récemment** : chaque personne retirée ou ayant quitté la Fleet. « Confirmé » signifie que sa Machine a supprimé les données professionnelles et qu’elle a été déconnectée de tous ses comptes. Tant que ce n’est pas fait, l’état indique **En attente** et en précise la raison.
- **Activité** : qui a fait quoi et quand : invitations, arrivées, suppressions, rôles, Machines hébergées, facturation, connexions partagées et approbations. La liste indique aussi chaque fois que notre équipe d’assistance a consulté le rapport d’une Machine membre ou ses journaux. Jamais le contenu des messages. **Télécharger le CSV** permet d’exporter la liste. Elle est conservée pendant 12 mois.

Si vous avez une Machine hébergée et une Machine auto-hébergée, **Votre Machine dans cette Fleet**, dans le panneau de chaque Fleet, vous permet de choisir laquelle répond pour vous. Si le choix entraîne des frais Network pour une Machine auto-hébergée, votre compte s’ouvre d’abord pour que vous confirmiez le montant.

**Paramètres de la Fleet**, sous le nom de chaque Fleet dans son panneau et dans Gérer, ouvre les paramètres de cette Fleet dans votre compte : les connexions partagées et, sur une Machine auto-hébergée, les paramètres ci-dessus.

Après avoir sélectionné **Arrêter le partage**, une connexion partagée affiche « Supprimée, confirmée » dès que toutes les Machines y ont perdu l’accès.
