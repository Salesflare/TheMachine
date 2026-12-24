---
title: Stripe
area: connections
summary: Échecs de paiement, litiges, résiliations et nouveaux abonnements importants. Accès en lecture seule.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: cc1d97a4e09c2569
---
## Ce que Stripe lit

Les événements de votre compte Stripe qui peuvent nécessiter votre attention : échecs de paiement, litiges, résiliations et nouveaux abonnements importants, avec le client concerné. L’adresse e-mail du client relie l’événement à cette personne et à son organisation dans le [Graph](graph.md).

Un échec de paiement indique à quoi il correspond (un premier paiement, un renouvellement) et quand Stripe réessaiera. Il n’indique pas pourquoi la carte a été refusée : l’événement Stripe ne contient pas cette information. Ouvrez-le dans Stripe pour en connaître la raison.

Dans un compte Stripe que vous avez connecté vous-même, un échec de paiement devient une tâche lorsque Stripe ne réessaiera pas, et un litige devient une tâche lorsqu’il faut y répondre. Plusieurs petits événements peuvent être regroupés dans une seule tâche. Tant que Stripe réessaie, ou qu’un collègue s’en occupe déjà, aucune tâche n’est créée. Un échec de paiement ou un litige ne marque jamais une tâche comme faite. Dans un compte qu’un collègue partage avec vous, c’est à cette personne d’agir.

Votre Machine lit les nouveaux événements toutes les 15 minutes. Pour les lire tout de suite, appuyez sur **Vérifier maintenant** dans **Tâches**.

## Ce que votre Machine peut faire

Rien dans Stripe. Elle n’effectue jamais de remboursement, ne relance jamais de paiement et ne modifie rien. Elle demande uniquement un accès en lecture, ce que Stripe vous indique avant l’installation.

## Connecter Stripe

Connectez-vous avec Stripe, en toute simplicité :

1. Dans le tableau de bord : **Connexions**, **Clients**, Stripe. Ou sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Stripe. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Stripe**. Stripe vous demande de choisir un compte et vous indique ce que The Machine peut lire.
3. Appuyez sur **Installer**. Vous revenez à la page de départ et Stripe est connecté.

Sur votre propre ordinateur, vous pouvez aussi coller une clé restreinte :

1. Dans Stripe, créez une clé restreinte avec l’autorisation Lecture pour Events, Customers et Account, et Aucun pour tout le reste. Ajoutez l’autorisation Lecture pour Charges afin de voir de quel client provient un litige.
2. Trouvez l’ID de votre compte (acct_...) sous Paramètres, Informations sur l’entreprise.
3. Ouvrez Stripe comme indiqué ci-dessus (ou exécutez `assistant connect stripe`), puis ouvrez **Ou collez une clé restreinte**, collez l’ID du compte et la clé, puis appuyez sur **Connecter**.

Sur votre propre ordinateur, si la connexion avec Stripe n’est pas encore disponible, Connexions vous l’indique et ouvre directement ce formulaire.

## Connecter Stripe une seule fois pour votre équipe

Dans une Fleet Travail, un propriétaire ou un administrateur connecte Stripe une seule fois et le partage avec l’équipe :

1. Connectez Stripe sur votre propre Machine (voir ci-dessus). La section **Connexions partagées** de l’onglet Fleet contient aussi **Connecter Stripe**.
2. Dans l’onglet Fleet, ouvrez **Partager Stripe**. Tout le monde est sélectionné. Décochez les personnes qui ne doivent pas y avoir accès. Appuyez sur **Partager**.

Les Machines de vos collègues peuvent alors aussi lire ces données. Connexions indique qui a effectué le partage. Seuls les administrateurs de la Fleet peuvent le modifier ou y mettre fin. Votre Machine renouvelle leur accès toutes les heures. Tant qu’elle est éteinte, l’accès à Stripe est donc suspendu pour ces collègues. Personne n’a accès à vos identifiants de connexion. Si vous vous connectez de nouveau avec Stripe, le partage est conservé. Pour en savoir plus : [Fleets](fleet.md).

Vous avez partagé une clé collée ? Vos collègues peuvent encore la détenir. Se connecter avec Stripe ajoute donc cette méthode à côté de la clé, qui reste partagée. Pour changer de méthode, **Arrêter le partage**, révoquez la clé dans Stripe, puis partagez la connexion.

Un collègue qui connecte aussi lui-même le même compte Stripe ne le lit qu’une seule fois : la connexion partagée reste inactive.

Une connexion Stripe établie par un service dont une seule clé permet aussi d’ouvrir d’autres applications ne peut pas être partagée. Connectez plutôt Stripe directement pour l’équipe.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Stripe, puis **Détails** et **Déconnecter**. Les données déjà importées restent.
  Reconnectez le même compte pour reprendre là où vous en étiez : rien ne sera importé deux fois.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Stripe sur la page de configuration.
- Si la connexion est partagée avec une Fleet : appuyez d’abord sur **Arrêter le partage** dans l’onglet Fleet.

## Révoquer l’accès dans Stripe

- Connexion avec Stripe : dans Stripe, ouvrez Paramètres, Applications installées, puis désinstallez The Machine. L’accès est immédiatement révoqué. Sur une Machine hébergée, Stripe se déconnecte ensuite automatiquement, généralement en quelques minutes. Sur votre propre ordinateur, ou si vous partagez la connexion avec une Fleet, elle reste dans la liste et vous demande de vous reconnecter jusqu’à ce que vous la déconnectiez.
- Clé restreinte : dans Stripe, ouvrez Développeurs, Clés API, puis supprimez ou renouvelez la clé.
