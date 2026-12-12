---
title: Chats Telegram
area: connections
summary: Vos chats Telegram et petits groupes, lus depuis un appareil connecté à votre propre compte. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 08acb70bc3207c6a
---
## Ce qu’elle lit

Vos chats privés et groupes de 50 personnes maximum, comme sur un appareil connecté à votre compte Telegram, par exemple Telegram Desktop. Lors de la connexion, elle lit les 7 derniers jours, puis les nouveaux messages. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Dans la [Boîte de réception](inbox.md), une coche signifie que Telegram a reçu le message. Deux coches signifient que quelqu’un l’a lu. Dans un groupe, il peut s’agir de n’importe quel autre membre. Telegram n’affiche pas de coche distincte pour la livraison.

Elle ne lit jamais les chaînes, les bots, les messages enregistrés ni les messages de service de Telegram. Les chats mis en sourdine ou archivés sont également ignorés.

Elle ne modifie pas vos statuts de lecture et de connexion : rien n’est marqué comme lu, et votre téléphone affiche toujours les nouveaux messages comme tels.

Cette connexion est distincte de [Telegram](telegram.md), où votre propre bot vous envoie vos tâches.

## Ce qu’elle peut envoyer

Un message texte dans un chat existant, uniquement après votre approbation dans la tâche. Les messages sont envoyés un par un, avec une pause entre chacun.

Si une tâche arrive par e-mail, mais que vous échangez avec cette personne sur Telegram, dites-le dans le chat de la tâche. The Machine retrouve votre chat existant avec cette personne et bascule le brouillon sur Telegram, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

Survolez un message ou appuyez longuement dessus pour envoyer une réaction depuis votre compte Telegram associé. Sélectionnez à nouveau votre emoji pour le retirer, ou choisissez-en un autre pour le remplacer. Le chat peut limiter les emoji acceptés.

## Connecter Telegram

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez Chats Telegram.
2. Choisissez **Scanner un QR code avec Telegram sur un autre appareil**.
3. Sur votre téléphone, ouvrez Telegram, puis Paramètres, Appareils, **Lier un appareil de bureau**, et scannez le code.
4. Si votre compte a un mot de passe cloud, saisissez-le quand on vous le demande. Il est transmis à Telegram et n’est jamais enregistré.

Sur un téléphone, le formulaire affiche d’abord **Recevoir un code sur votre numéro de téléphone**, car il est impossible de scanner un QR code depuis le même écran. Il indique où Telegram a envoyé le code : dans votre application Telegram sur un autre appareil, par SMS ou à votre adresse e-mail de connexion. Vous n’avez pas reçu de code ? Appuyez sur **Renvoyer le code**.

Sur votre ordinateur, vous avez aussi besoin de votre propre ID d’application Telegram. Créez-en un sur [my.telegram.org](https://my.telegram.org), dans la section API development tools, puis renseignez api_id et api_hash dans le formulaire.

Vous pouvez aussi exécuter `assistant connect telegram` dans un terminal et scanner le code qui s’affiche.

## En cas de déconnexion

- **Déconnectée de Telegram** : Telegram a mis fin à la connexion de cet appareil, ou vous l’avez déconnecté depuis votre téléphone. Appuyez sur **Reconnecter** dans **Connexions**.
- **Telegram n’accepte plus l’ID d’app** : Telegram n’accepte plus l’ID d’application utilisé par cette Machine. Rien n’est lu ni envoyé tant que vous n’avez pas appuyé sur **Reconnecter** et ajouté votre propre ID d’application.

Telegram peut limiter ou interrompre les connexions d’applications comme The Machine.

## Photos

The Machine demande à Telegram les photos de profil des personnes de votre Graph qui n’en ont pas, dans la limite de 50 par jour, via la même connexion que celle utilisée pour lire vos chats, et uniquement pour les personnes présentes dans les chats qu’elle lit. Rien ne leur est envoyé. Les personnes qui vous cachent leur photo n’en auront pas.

## Supprimer la connexion

Dans **Connexions**, ouvrez Chats Telegram, puis **Détails** et **Déconnecter**. Votre Machine ferme sa session Telegram et supprime ce qu’elle a conservé pour Telegram.

Vous pouvez aussi mettre fin à la session depuis votre téléphone : dans Telegram, ouvrez Paramètres, Appareils, touchez The Machine, puis mettez fin à la session.
