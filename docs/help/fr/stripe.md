---
title: Stripe
area: connections
summary: Échecs de paiement, litiges, résiliations et nouveaux abonnements importants. Elle ne fait que lire.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 60538f290ede889c
---
## Ce qu’elle lit

Les événements de votre compte Stripe qui peuvent nécessiter votre attention : échecs de paiement, litiges, résiliations et nouveaux abonnements importants, avec le client concerné. L’adresse e-mail du client relie l’événement à cette personne et à son organisation dans le [Graph](graph.md).

Un échec de paiement indique à quoi correspond le paiement (un premier paiement, un renouvellement) et quand Stripe réessaiera. Il n’indique pas pourquoi la carte a été refusée : l’événement Stripe ne précise pas ce motif. Ouvrez-le dans Stripe pour le connaître.

Dans un compte Stripe que vous avez connecté vous-même, un échec de paiement crée une tâche lorsque Stripe ne réessaiera pas, et un litige lorsqu’une réponse est nécessaire. Plusieurs petits incidents peuvent être regroupés dans une même tâche. Tant que Stripe réessaie, ou lorsqu’un collègue s’en occupe déjà, aucune tâche ne devrait apparaître. Un échec de paiement ou un litige ne marque jamais une tâche comme terminée. Dans un compte qu’un collègue partage avec vous, c’est à lui d’agir.

Votre Machine lit les nouveaux événements toutes les 15 minutes. Pour les lire immédiatement, appuyez sur **Vérifier maintenant** dans **Tâches**.

## Ce qu’elle peut faire

Rien dans Stripe. Elle n’effectue jamais de remboursement, ne réessaie jamais un paiement et ne modifie rien. Elle demande uniquement un accès en lecture, ce que Stripe vous indique avant l’installation.

## Connecter Stripe

Connectez-vous avec Stripe, c’est plus simple :

1. Dans le tableau de bord : **Connexions**, **Clients**, puis Stripe. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, puis Stripe. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Stripe**. Stripe vous demande de choisir un compte et vous indique ce que The Machine peut lire.
3. Appuyez sur **Installer**. Vous revenez à la page de départ et Stripe est connecté.

Sur votre propre ordinateur, vous pouvez aussi coller une clé restreinte :

1. Dans Stripe, créez une clé restreinte avec l’accès en lecture pour Events, Customers et Account, et aucun accès pour le reste. Ajoutez l’accès en lecture pour Charges afin de voir de quel client provient un litige.
2. Trouvez l’identifiant de votre compte (acct_...) sous **Paramètres**, **Informations sur l’entreprise**.
3. Ouvrez Stripe comme ci-dessus (ou exécutez `assistant connect stripe`), ouvrez **Ou collez une clé restreinte**, collez l’identifiant du compte et la clé, puis appuyez sur **Connecter**.

Sur votre propre ordinateur, si la connexion avec Stripe n’est pas encore disponible, Connexions vous l’indique et ouvre directement ce formulaire.

## Connecter Stripe une fois pour votre équipe

Dans une Fleet Travail, un propriétaire ou un administrateur connecte Stripe une fois et le partage avec l’équipe :

1. Connectez Stripe sur votre propre Machine (voir ci-dessus). La section **Connexions partagées** de l’onglet Fleet propose aussi **Connecter Stripe**.
2. Dans l’onglet Fleet, ouvrez **Partager Stripe**. Tout le monde est sélectionné. Désélectionnez les personnes qui ne doivent pas y avoir accès, puis appuyez sur **Partager**.

Les Machines de vos collègues peuvent alors aussi lire les données. Connexions indique qui les a partagées, et seuls les administrateurs de la Fleet peuvent modifier le partage ou y mettre fin. Votre Machine renouvelle leur accès toutes les heures. Si elle est éteinte, l’accès à Stripe est donc suspendu. Personne n’a accès à vos identifiants de connexion. Une nouvelle connexion avec Stripe ne met pas fin au partage. Pour en savoir plus : [Fleets](fleet.md).

Vous avez partagé une clé collée ? Vos collègues peuvent encore l’avoir. Si vous vous connectez avec Stripe, cette connexion s’ajoute à la clé, qui reste partagée. Pour changer de méthode, **Arrêter le partage**, révoquez la clé dans Stripe, puis partagez la connexion.

Si un collègue connecte aussi lui-même le même compte Stripe, les données ne sont lues qu’une fois : la connexion partagée reste inactive.

Une connexion Stripe créée par l’intermédiaire d’un service dont la clé donne aussi accès à d’autres applications ne peut pas être partagée. Connectez plutôt Stripe directement pour l’équipe.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Stripe, puis **Détails** et **Déconnecter**. Les données déjà importées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Stripe, sur la page de configuration.
- Si Stripe est partagé avec une Fleet, choisissez d’abord **Arrêter le partage** dans l’onglet Fleet.

## Révoquer l’accès dans Stripe

- Connexion avec Stripe : dans Stripe, ouvrez **Paramètres**, **Applications installées**, puis désinstallez The Machine. L’accès prend fin immédiatement. Sur une Machine hébergée, Stripe se déconnecte ensuite automatiquement, généralement en quelques minutes. Sur votre propre ordinateur, ou si vous partagez la connexion avec une Fleet, elle reste affichée et vous demande de vous reconnecter jusqu’à ce que vous la déconnectiez.
- Clé restreinte : dans Stripe, ouvrez **Développeurs**, **Clés API**, puis supprimez ou renouvellez la clé.
