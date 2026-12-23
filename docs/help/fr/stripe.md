---
title: Stripe
area: connections
summary: Paiements échoués, litiges, annulations et nouveaux abonnements importants. Accès en lecture seule.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 73bfc4b90c338b08
---
## Ce que Stripe lit

Les événements de votre compte Stripe qui peuvent nécessiter votre attention : paiements échoués, litiges, annulations et nouveaux abonnements importants, avec le client concerné. L’adresse e-mail du client relie l’événement à cette personne et à son organisation dans le [Graph](graph.md).

Un paiement échoué indique à quoi il correspond (un premier paiement, un renouvellement) et quand Stripe réessaiera. Il n’indique pas pourquoi la carte a été refusée : Stripe ne fournit pas cette information dans l’événement. Ouvrez-le dans Stripe pour en connaître la raison.

Votre Machine lit les nouveaux événements toutes les 15 minutes. Pour les lire immédiatement, appuyez sur **Vérifier maintenant** dans **Tâches**.

## Ce qu’elle peut faire

Elle ne peut rien faire dans Stripe. Elle ne rembourse jamais, ne réessaie jamais un paiement et ne modifie rien. Elle demande uniquement un accès en lecture, ce que Stripe vous indique avant l’installation.

## Connecter Stripe

Connectez-vous avec Stripe, en toute simplicité :

1. Dans le tableau de bord : **Connexions**, **Clients**, Stripe. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Stripe. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Stripe**. Stripe vous demande de choisir un compte et indique ce que The Machine peut lire.
3. Appuyez sur **Installer**. Vous revenez à la page de départ et Stripe est connecté.

Sur votre propre ordinateur, vous pouvez aussi coller une clé à accès restreint :

1. Dans Stripe, créez une clé à accès restreint avec un accès en lecture pour Événements, Clients et Compte, et aucun accès pour le reste.
2. Trouvez l’identifiant de votre compte (acct_...) sous Paramètres, Informations sur l’entreprise.
3. Ouvrez Stripe comme indiqué ci-dessus (ou exécutez `assistant connect stripe`), ouvrez **Ou collez une clé restreinte**, collez l’identifiant du compte et la clé, puis appuyez sur **Connecter**.

Sur votre propre ordinateur, si l’option Se connecter avec Stripe n’est pas encore disponible, Connexions vous l’indique et ouvre directement ce formulaire.

## Connecter Stripe une seule fois pour votre équipe

Dans un Fleet Travail, un propriétaire ou un administrateur connecte Stripe une seule fois, puis le partage avec l’équipe :

1. Connectez Stripe sur votre propre Machine (voir ci-dessus). La section **Connexions partagées** de l’onglet Fleet propose aussi **Connecter Stripe**.
2. Dans l’onglet Fleet, ouvrez **Partager Stripe**. Tout le monde est sélectionné. Décochez les personnes qui ne doivent pas y avoir accès, puis appuyez sur **Partager**.

Les Machines de vos collègues peuvent alors aussi lire ces données. Connexions indique qui les a partagées. Seuls les administrateurs du Fleet peuvent modifier le partage ou y mettre fin. Votre Machine renouvelle leur accès toutes les heures. Lorsqu’elle est éteinte, leur accès à Stripe est donc suspendu. Personne n’a accès à vos identifiants de connexion. Se reconnecter avec Stripe maintient le partage. Pour en savoir plus : [Fleets](fleet.md).

Vous avez partagé une clé collée ? Vos collègues peuvent encore la détenir. Se connecter à Stripe ajoute donc cette connexion sans supprimer la clé, qui reste partagée. Pour changer de méthode, **Arrêter le partage**, révoquez la clé dans Stripe, puis partagez la connexion Stripe.

Si un collègue connecte aussi lui-même le même compte Stripe, les données ne sont lues qu’une fois : la connexion partagée reste inactive.

Une connexion Stripe effectuée par l’intermédiaire d’un service dont une même clé donne accès à d’autres applications ne peut pas être partagée. Connectez plutôt Stripe directement pour l’équipe.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Stripe, puis **Détails** et **Déconnecter**. Les données déjà importées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Stripe, sur la page de configuration.
- Si la connexion est partagée avec un Fleet : appuyez d’abord sur **Arrêter le partage** dans l’onglet Fleet.

## Révoquer l’accès dans Stripe

- Si vous vous êtes connecté avec Stripe : dans Stripe, ouvrez Paramètres, Applications installées, puis désinstallez The Machine. Son accès prend fin immédiatement. Sur une Machine hébergée, Stripe se déconnecte alors automatiquement, généralement en quelques minutes. Sur votre propre ordinateur, ou si vous partagez la connexion avec un Fleet, elle reste dans la liste et vous demande de vous reconnecter jusqu’à ce que vous la déconnectiez.
- Si vous utilisez une clé à accès restreint : dans Stripe, ouvrez Développeurs, Clés API, puis supprimez ou renouvelez la clé.
