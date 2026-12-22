---
title: Chats Telegram
area: connections
summary: Vos chats Telegram et petits groupes, consultés comme un appareil connecté à votre compte. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: f7bce3034a1358aa
---
## Ce que la Machine lit

Vos chats privés et groupes de 50 personnes maximum, comme sur un appareil connecté à votre compte Telegram, à l’image de Telegram Desktop. À la connexion, elle lit les 7 derniers jours, puis les nouveaux messages. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Dans la [Boîte de réception](inbox.md), une coche signifie que Telegram a reçu le message. Deux coches signifient que quelqu’un l’a lu. Dans un groupe, il peut s’agir de n’importe quel autre membre. Telegram n’affiche pas de coche distincte pour la remise du message.

Elle ne lit jamais les chaînes, les bots, les Messages enregistrés ni les messages de service de Telegram. Les chats en sourdine et archivés sont également ignorés.

Elle ne modifie pas votre statut de lecture ni votre statut en ligne : aucun message n’est marqué comme lu, et votre téléphone affiche toujours les nouveaux messages comme tels.

Cette connexion est distincte de [Telegram](telegram.md), où votre propre bot vous envoie vos tâches.

## Ce qu’elle peut envoyer

Un message texte dans un chat existant, uniquement après votre approbation sur la tâche. Les messages sont envoyés un par un, avec une pause entre chacun.

Si une tâche arrive par e-mail, mais que vous échangez avec cette personne sur Telegram, dites-le dans le chat de la tâche. The Machine trouve votre chat existant avec cette personne et bascule le brouillon vers Telegram, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

Survolez un message ou maintenez le doigt dessus pour réagir depuis votre compte Telegram associé. Choisissez à nouveau le même emoji pour le retirer, ou choisissez-en un autre pour le remplacer. Le chat peut limiter les emojis acceptés.

## Connexion

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez Chats Telegram.
2. Choisissez **Scanner un QR code avec Telegram sur un autre appareil**.
3. Sur votre téléphone, dans Telegram, ouvrez Paramètres, Appareils, **Lier un appareil de bureau**, puis scannez le code.
4. Si votre compte a un mot de passe cloud, saisissez-le quand vous y êtes invité. Il est transmis à Telegram et n’est jamais enregistré.

Sur un téléphone, le formulaire propose d’abord **Recevoir un code pour votre numéro de téléphone**, car vous ne pouvez pas scanner un QR code depuis le même écran. Il indique où Telegram a envoyé le code : dans votre application Telegram sur un autre appareil, par SMS ou à l’adresse e-mail de connexion. Vous n’avez pas reçu de code ? Appuyez sur **Renvoyer le code**.

Sur votre ordinateur, vous avez également besoin de votre propre ID d’application Telegram. Créez-en un sur [my.telegram.org](https://my.telegram.org), dans API development tools, puis saisissez l’App ID (api_id) et l’App hash (api_hash) dans le formulaire.

Vous pouvez aussi exécuter `assistant connect telegram` dans un terminal et scanner le code qui s’y affiche.

## En cas d’interruption

- **Déconnectée de Telegram** : Telegram a mis fin à la connexion de cet appareil, ou vous l’avez déconnecté sur votre téléphone. Appuyez sur **Reconnecter** dans **Connexions**.
- **Telegram n’accepte plus l’ID d’app** : Telegram n’accepte plus l’ID d’application utilisé par cette Machine. Rien n’est lu ni envoyé tant que vous n’appuyez pas sur **Reconnecter** et n’ajoutez pas votre propre ID d’application.

Telegram peut limiter ou interrompre les connexions depuis des applications comme The Machine.

## Photos

The Machine demande à Telegram les photos de profil des personnes de votre Graph qui n’en ont pas, dans la limite de 50 par jour. Elle utilise la même connexion que pour lire vos chats, et ne demande des photos que pour les personnes présentes dans les chats qu’elle lit. Rien ne leur est envoyé. Les personnes qui vous cachent leur photo n’en auront toujours pas.

## Supprimer la connexion

Dans **Connexions**, ouvrez Chats Telegram, puis **Détails** et **Déconnecter**. Votre Machine se déconnecte de Telegram et supprime les données Telegram qu’elle avait enregistrées.

Vous pouvez aussi mettre fin à la connexion depuis votre téléphone : dans Telegram, ouvrez Paramètres, Appareils, touchez The Machine, puis mettez fin à la session.
