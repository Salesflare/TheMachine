---
title: Stripe
area: connections
summary: Paiements échoués, litiges, résiliations et nouveaux abonnements importants. Accès en lecture seule.
covers: connector:stripe
code: connectors/stripe.py, machine/fleet/shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 7380af1e4ab5a608
---
## Ce qu’elle lit

Les événements de votre compte Stripe qui peuvent nécessiter votre attention : paiements échoués, litiges, résiliations et nouveaux abonnements importants, avec le client concerné. L’adresse e-mail d’un client relie l’événement à cette personne et à son organisation dans le [Graph](graph.md).

Un paiement échoué indique son motif (premier paiement, renouvellement) et la date de la prochaine tentative de Stripe. Il n’indique pas pourquoi la carte a été refusée : l’événement Stripe ne le précise pas. Ouvrez-le dans Stripe pour en connaître la raison.

Dans un compte Stripe que vous avez connecté vous-même, un paiement échoué devient une tâche si Stripe ne réessaiera plus, et un litige devient une tâche s’il nécessite une réponse. Plusieurs petits événements peuvent être regroupés en une seule tâche. Tant que Stripe réessaie, ou si un collègue s’en occupe déjà, aucune tâche ne devrait apparaître. Un paiement échoué ou un litige ne marque jamais une tâche comme faite. Dans un compte qu’un collègue partage avec vous, c’est à lui d’agir.

Votre Machine lit les nouveaux événements toutes les 15 minutes. Pour les lire immédiatement, appuyez sur **Vérifier maintenant** dans **Tâches**.

## Ce qu’elle peut faire

Rien dans Stripe. Elle n’effectue jamais de remboursement, ne relance jamais de paiement et ne modifie rien. Elle demande uniquement un accès en lecture, comme Stripe vous l’indique avant l’installation.

## Connecter Stripe

Connectez-vous avec Stripe, en toute simplicité :

1. Dans le tableau de bord : **Connexions**, **Clients**, Stripe. Ou, sur la page de configuration d’une Machine hébergée à l’adresse app.themachine.computer/setup : **Plus de sources**, Stripe. Sur votre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Stripe**. Stripe vous demande de choisir un compte et vous indique ce que The Machine peut lire.
3. Appuyez sur **Installer**. Vous revenez à la page de départ, et Stripe est connecté.

Sur votre ordinateur, vous pouvez aussi coller une clé restreinte :

1. Dans Stripe, créez une clé restreinte avec l’accès Read pour Events, Customers et Account, et None pour tout le reste. Ajoutez l’accès Read pour Charges pour voir de quel client provient un litige.
2. Trouvez l’identifiant de votre compte (acct_...) sous Paramètres, Informations sur l’entreprise.
3. Ouvrez Stripe comme indiqué ci-dessus (ou exécutez `assistant connect stripe`), ouvrez **Ou collez une clé restreinte**, collez l’identifiant du compte et la clé, puis appuyez sur **Connecter**.

Sur votre ordinateur, si la connexion avec Stripe n’est pas encore disponible, Connexions vous l’indique et ouvre directement ce formulaire.

## Connecter Stripe une seule fois pour votre équipe

Dans une Fleet Travail, un propriétaire ou un administrateur connecte Stripe une seule fois et le partage avec l’équipe :

1. Connectez Stripe sur votre Machine (voir ci-dessus). La section **Connexions partagées** de l’onglet Fleet comprend aussi **Connecter Stripe**.
2. Dans l’onglet Fleet, ouvrez **Partager Stripe**. Tout le monde est sélectionné. Désélectionnez les personnes qui ne doivent pas y avoir accès. Appuyez sur **Partager**.

Les Machines des collègues peuvent alors aussi lire les données. Connexions indique qui les a partagées. Seuls les administrateurs de la Fleet peuvent modifier ou arrêter le partage. Votre Machine renouvelle leur accès toutes les heures. Tant qu’elle est éteinte, l’accès à Stripe est suspendu. Personne n’a accès à vos identifiants. Si vous vous reconnectez avec Stripe, le partage reste actif. Pour en savoir plus : [Fleets](fleet.md).

Vous avez partagé une clé collée ? Les collègues peuvent toujours la détenir. Se connecter avec Stripe ajoute donc cette connexion à la clé, qui reste partagée. Pour changer de méthode, appuyez sur **Arrêter le partage**, révoquez la clé dans Stripe, puis partagez la connexion Stripe.

Si un collègue connecte aussi lui-même le même compte Stripe, celui-ci n’est lu qu’une fois : la connexion partagée reste inactive.

Une connexion Stripe établie par l’intermédiaire d’un service dont la clé donne aussi accès à d’autres applications ne peut pas être partagée. Connectez plutôt Stripe directement pour l’équipe.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Stripe, puis **Détails** et **Déconnecter**. Les données déjà importées restent.
  Reconnectez le même compte pour reprendre là où vous en étiez : rien ne sera importé deux fois.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Stripe sur la page de configuration.
- Si la connexion est partagée avec une Fleet, choisissez d’abord **Arrêter le partage** dans l’onglet Fleet.

## Révoquer l’accès dans Stripe

- Si vous vous êtes connecté avec Stripe : dans Stripe, ouvrez Paramètres, Applications installées, puis désinstallez The Machine. L’accès prend fin immédiatement. Sur une Machine hébergée, Stripe se déconnecte alors automatiquement, généralement en quelques minutes. Sur votre ordinateur, ou si vous partagez la connexion avec une Fleet, elle reste dans la liste et vous demande de vous reconnecter jusqu’à ce que vous la déconnectiez.
- Si vous utilisez une clé restreinte : dans Stripe, ouvrez Développeurs, Clés API, puis supprimez la clé ou renouvelez-la.
