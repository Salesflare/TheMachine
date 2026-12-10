---
title: Stripe
area: connections
summary: Paiements échoués, litiges, annulations et nouveaux abonnements importants. L’intégration est en lecture seule.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 6fa85b970e8685b0
---
## Ce que l’intégration lit

Les événements de votre compte Stripe qui peuvent nécessiter votre attention : paiements échoués, litiges, annulations et nouveaux abonnements importants, avec le client concerné. L’adresse e-mail du client relie l’événement à cette personne et à son organisation dans le [Graph](graph.md).

Un paiement échoué indique à quoi il correspond (un premier paiement, un renouvellement) et quand Stripe réessaiera. Il n’indique pas pourquoi la carte a été refusée : l’événement Stripe ne contient pas cette information. Ouvrez-le dans Stripe pour en connaître la raison.

## Ce que l’intégration peut faire

Rien dans Stripe. Elle n’effectue jamais de remboursement, ne réessaie jamais un paiement et ne modifie rien. Elle demande uniquement un accès en lecture, comme Stripe vous l’indique avant l’installation.

## Connecter l’intégration

Connectez-vous avec Stripe, c’est simple :

1. Dans le tableau de bord : **Connexions**, **Clients**, Stripe. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Stripe. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Cliquez sur **Se connecter avec Stripe**. Stripe vous demande de choisir un compte et vous indique ce que The Machine pourra lire.
3. Cliquez sur **Installer**. Vous revenez à la page précédente et Stripe est connecté.

Sur votre propre ordinateur, vous pouvez aussi coller une clé restreinte :

1. Dans Stripe, créez une clé restreinte avec un accès en lecture à Events, Customers et Account, et aucun accès à tout le reste.
2. Dans Stripe, trouvez l’identifiant de votre compte (acct_...) sous Settings, Business details.
3. Ouvrez Stripe comme indiqué ci-dessus (ou exécutez `assistant connect stripe`), puis ouvrez **Ou collez une clé restreinte**. Collez l’identifiant du compte et la clé, puis cliquez sur **Connecter**.

Sur votre propre ordinateur, si l’option Se connecter avec Stripe n’est pas encore disponible, **Connexions** vous l’indique et ouvre directement ce formulaire.

## Connecter l’intégration une fois pour votre équipe

Dans une Fleet Travail, un propriétaire ou un administrateur connecte Stripe une seule fois et partage la connexion avec l’équipe :

1. Connectez Stripe sur votre propre Machine (voir ci-dessus). La section **Connexions partagées** de l’onglet Fleet propose aussi **Connecter Stripe**.
2. Dans l’onglet Fleet, ouvrez **Partager Stripe**. Tout le monde est sélectionné. Décochez les personnes qui ne doivent pas y avoir accès, puis cliquez sur **Partager**.

Les Machines de vos collègues pourront alors aussi lire les données. **Connexions** indique qui a partagé l’accès. Seuls les administrateurs de la Fleet peuvent le modifier ou y mettre fin. Votre Machine renouvelle leur accès toutes les heures. Tant qu’elle est éteinte, l’accès à Stripe est donc suspendu pour eux. Personne n’a accès à vos identifiants de connexion. Si vous vous reconnectez avec Stripe, le partage est maintenu. Pour en savoir plus : [Fleets](fleet.md).

Vous avez partagé une clé collée ? Vos collègues peuvent encore l’avoir. Si vous vous connectez avec Stripe, cette connexion s’ajoute à la clé, qui reste partagée. Pour changer de méthode, cliquez sur **Arrêter le partage**, révoquez la clé dans Stripe, puis partagez la connexion Stripe.

Si un collègue connecte lui aussi le même compte Stripe, les données ne sont lues qu’une fois : la connexion partagée reste inactive.

Une connexion Stripe établie par l’intermédiaire d’un service dont une seule clé donne accès à d’autres applications ne peut pas être partagée. Connectez plutôt Stripe directement pour l’équipe.

## Supprimer l’intégration

- Dans le tableau de bord : **Connexions**, ouvrez Stripe, puis **Détails** et **Déconnecter**. Les données déjà importées restent disponibles.
- Sur une Machine hébergée, une connexion Stripe établie avec vos identifiants affiche **Déconnecter ↗**. Ce bouton ouvre votre page de configuration : cliquez sur **Retirer** à côté de Stripe.
- Si la connexion est partagée avec une Fleet, cliquez d’abord sur **Arrêter le partage** dans l’onglet Fleet.

## Révoquer l’accès dans Stripe

- Connexion avec Stripe : dans Stripe, ouvrez Settings, Installed apps, puis supprimez The Machine.
- Clé restreinte : dans Stripe, ouvrez Developers, API keys, puis supprimez ou remplacez la clé.
