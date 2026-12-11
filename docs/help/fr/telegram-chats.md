---
title: Chats Telegram
area: connections
summary: Vos chats et petits groupes Telegram, lus depuis un appareil connecté à votre propre compte. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 474076162fdfb5b2
---
## Ce qui est lu

Vos chats privés et vos groupes de 50 personnes maximum, comme sur Telegram Desktop, depuis un appareil connecté à votre propre compte Telegram. À la connexion, les 7 derniers jours sont lus, puis les nouveaux messages. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Dans la [Boîte de réception](inbox.md), une coche signifie que Telegram a reçu le message. Deux coches signifient qu’une personne l’a lu. Dans un groupe, il peut s’agir de n’importe quel autre membre. Telegram n’affiche pas de coche distincte pour la livraison.

Les chaînes, les bots, les Messages enregistrés et les messages de service de Telegram ne sont jamais lus. Les chats mis en sourdine ou archivés sont également ignorés.

Votre statut de lecture et de connexion reste inchangé : aucun message n’est marqué comme lu et votre téléphone affiche toujours les nouveaux messages comme tels.

Cette fonctionnalité est distincte de [Telegram](telegram.md), où votre propre bot vous envoie vos tâches.

## Ce qui peut être envoyé

Un texte dans un chat existant, uniquement après que vous l’avez approuvé dans la tâche. Les messages sont envoyés un par un, avec une pause entre chaque envoi.

Si une tâche arrive par e-mail, mais que vous échangez avec cette personne sur Telegram, dites-le dans le chat de la tâche. The Machine retrouve votre chat existant avec cette personne et prépare un brouillon pour Telegram, que vous pouvez vérifier et envoyer. Aucun nouveau chat n’est créé.

## Connecter Telegram

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez les chats Telegram.
2. Choisissez **Scanner un QR code avec Telegram sur un autre appareil**.
3. Sur votre téléphone, dans Telegram, ouvrez Paramètres, Appareils, **Associer un appareil de bureau**, puis scannez le code.
4. Si votre compte utilise un mot de passe cloud, saisissez-le lorsque vous y êtes invité. Il est envoyé à Telegram et n’est jamais enregistré.

Sur un téléphone, le formulaire propose d’abord **Recevoir un code sur votre numéro de téléphone**, car vous ne pouvez pas scanner un QR code affiché sur le même écran. Il indique où Telegram a envoyé le code : dans votre application Telegram sur un autre appareil, par SMS ou à votre adresse e-mail de connexion. Vous n’avez pas reçu de code ? Appuyez sur **Renvoyer le code**.

Sur votre propre ordinateur, vous avez également besoin de votre propre identifiant d’application Telegram. Créez-en un sur [my.telegram.org](https://my.telegram.org), dans la section API development tools, puis renseignez son api_id et son api_hash dans le formulaire.

Vous pouvez aussi exécuter `assistant connect telegram` dans un terminal et scanner le code qui s’affiche.

## En cas de déconnexion

- **Déconnectée de Telegram** : Telegram a mis fin à la connexion de cet appareil, ou vous l’avez déconnecté depuis votre téléphone. Appuyez sur **Reconnecter** dans **Connexions**.
- **Telegram n’accepte plus l’ID d’app** : Telegram n’accepte plus l’ID d’application utilisé par cette Machine. Rien n’est lu ni envoyé tant que vous n’avez pas appuyé sur **Reconnecter** et ajouté votre propre ID d’application.

Telegram peut limiter ou interrompre les connexions d’applications comme The Machine.

## Photos

The Machine demande à Telegram les photos de profil des personnes de votre Graph qui n’en ont pas, dans la limite de 50 par jour. La demande passe par la même connexion que celle utilisée pour lire vos chats, et concerne uniquement les personnes dans les chats lus. Aucun message ne leur est envoyé. Les personnes qui vous cachent leur photo n’en auront toujours pas.

## Supprimer la connexion

Ouvrez **Connexions**, puis les chats Telegram, **Détails**, et enfin **Déconnecter**. Votre Machine se déconnecte de Telegram et supprime les données Telegram qu’elle avait conservées.

Vous pouvez aussi mettre fin à la connexion depuis votre téléphone : dans Telegram, ouvrez Paramètres, Appareils, appuyez sur The Machine, puis mettez fin à la session.
