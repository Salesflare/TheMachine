---
title: Chats Telegram
area: connections
summary: Vos chats et petits groupes Telegram, lus depuis un appareil associé à votre compte. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, machine/chat_stores/telegram_store.py, next_actions.py
translated: c816861f7d1c3928
---
## Ce que votre Machine lit

Vos chats privés et vos groupes de 50 personnes maximum, depuis une session ouverte sur votre propre compte Telegram, comme avec Telegram Desktop. Une fois connectée, elle lit les messages des 7 derniers jours, puis les nouveaux messages, y compris ceux reçus pendant que votre Machine était éteinte. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Dans la [Boîte de réception](inbox.md), une coche signifie que Telegram a reçu le message. Deux coches signifient qu’une personne l’a lu. Dans un groupe, il peut s’agir de n’importe quel autre membre. Telegram n’affiche pas de confirmation de livraison distincte.

Elle ne lit jamais les chaînes, les bots, les Messages enregistrés ni les messages de service de Telegram. Les chats archivés ou dont les notifications sont désactivées sont également ignorés.

Elle ne modifie pas votre statut de lecture ni votre statut en ligne : aucun message n’est marqué comme lu, et les nouveaux messages restent affichés comme nouveaux sur votre téléphone.

Cette connexion est distincte de [Telegram](telegram.md), où votre propre bot vous envoie vos tâches.

## Ce qu’elle peut envoyer

Un message texte dans un chat existant, uniquement une fois que vous l’avez approuvé dans la tâche. Les messages sont envoyés un par un, avec une pause entre chacun.

Si une tâche arrive par e-mail, mais que vous échangez avec cette personne sur Telegram, dites-le dans le chat de la tâche. The Machine trouve votre chat existant avec cette personne et bascule le brouillon sur Telegram, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

Survolez un message ou maintenez-le appuyé pour y réagir depuis votre compte Telegram associé. Choisissez à nouveau le même emoji pour le supprimer, ou un autre pour le remplacer. Le chat peut limiter les emoji acceptés.

## Connecter Telegram

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez Chats Telegram.
2. Choisissez **Scanner un QR code avec Telegram sur un autre appareil**.
3. Sur votre téléphone, dans Telegram, ouvrez Paramètres, Appareils, **Associer un appareil de bureau**, puis scannez le code.
4. Si votre compte utilise un mot de passe cloud, saisissez-le à l’invite. Il est envoyé à Telegram et n’est jamais enregistré.

Sur un téléphone, le formulaire propose d’abord **Obtenir un code pour votre numéro de téléphone**, car vous ne pouvez pas scanner un QR code sur le même écran. Il indique où Telegram a envoyé le code : dans votre application Telegram sur un autre appareil, par SMS ou à votre adresse e-mail de connexion. Vous n’avez pas reçu de code ? Appuyez sur **Renvoyer le code**.

Sur votre propre ordinateur, vous avez aussi besoin de votre propre ID d’application Telegram. Créez-en un sur [my.telegram.org](https://my.telegram.org), dans API development tools, puis renseignez son App ID (api_id) et son App hash (api_hash) dans le formulaire.

Vous pouvez aussi exécuter `assistant connect telegram` dans un terminal et scanner le code affiché.

## En cas de déconnexion

- **Déconnectée de Telegram** : Telegram a mis fin à la connexion de cet appareil, ou vous l’avez déconnecté sur votre téléphone. Appuyez sur **Reconnecter** dans **Connexions**.
- **Telegram n’accepte plus l’ID d’app** : Telegram n’accepte plus l’ID d’application utilisé par cette Machine. Rien n’est lu ni envoyé tant que vous n’avez pas appuyé sur **Reconnecter** et ajouté votre propre ID d’application.

Telegram peut limiter ou interrompre les connexions depuis des applications comme The Machine.

## Photos

The Machine demande à Telegram les photos de profil des personnes de votre Graph qui n’en ont pas, dans la limite de 50 par jour, via la même connexion que celle utilisée pour lire vos chats, et uniquement pour les personnes dans les chats qu’elle lit. Aucun message ne leur est envoyé. Les personnes qui vous cachent leur photo n’en auront pas.

## Supprimer la connexion

Dans **Connexions**, ouvrez les chats Telegram, puis **Détails** et **Déconnecter**. Votre Machine se déconnecte de Telegram et supprime les données Telegram qu’elle a conservées.

Vous pouvez aussi mettre fin à la connexion depuis votre téléphone : dans Telegram, ouvrez Paramètres, Appareils, touchez The Machine, puis mettez fin à la session.
