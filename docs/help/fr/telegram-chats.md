---
title: Chats Telegram
area: connections
summary: Vos chats Telegram et petits groupes, lus depuis un appareil connecté à votre compte. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 2ef46f47031fad61
---
## Ce qui est lu

Vos chats privés et les groupes de 50 personnes maximum, comme sur Telegram Desktop, depuis un appareil connecté à votre compte Telegram. À la connexion, les 7 derniers jours sont lus, puis les nouveaux messages. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Les chaînes, les bots, les Messages enregistrés et les messages de service de Telegram ne sont jamais lus. Les chats masqués et archivés sont également ignorés.

Votre statut de lecture et de présence en ligne n’est pas modifié : aucun message n’est marqué comme lu, et votre téléphone affiche toujours les nouveaux messages comme tels.

Cette connexion est distincte de [Telegram](telegram.md), où votre propre bot vous envoie vos tâches.

## Ce qui peut être envoyé

Un message texte dans un chat existant, uniquement après votre approbation dans la tâche. Les messages sont envoyés un par un, avec une pause entre chacun.

Si une tâche arrive par e-mail, mais que vous communiquez avec la personne sur Telegram, dites-le dans le chat de la tâche. The Machine retrouve le chat existant avec cette personne et bascule le brouillon sur Telegram, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

## Connecter Telegram

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez les chats Telegram.
2. Choisissez **Scanner un QR code avec Telegram sur un autre appareil**.
3. Sur votre téléphone, dans Telegram, ouvrez Paramètres, Appareils, **Lier un appareil de bureau**, puis scannez le code.
4. Si votre compte est protégé par un mot de passe cloud, saisissez-le quand vous y êtes invité. Il est transmis à Telegram et n’est jamais enregistré.

Sur un téléphone, le formulaire propose d’abord **Recevoir un code sur votre numéro de téléphone**, car vous ne pouvez pas scanner un QR code depuis le même écran. Il indique où Telegram a envoyé le code : dans votre application Telegram sur un autre appareil, par SMS ou à votre adresse e-mail de connexion. Vous n’avez pas reçu de code ? Appuyez sur **Renvoyer le code**.

Sur votre propre ordinateur, vous avez aussi besoin de votre propre ID d’application Telegram. Créez-en un sur [my.telegram.org](https://my.telegram.org), dans les outils de développement d’API, puis renseignez son api_id et son api_hash dans le formulaire.

Vous pouvez aussi lancer `assistant connect telegram` dans un terminal et scanner le code qui s’y affiche.

## En cas de déconnexion

- **Déconnectée de Telegram** : Telegram a mis fin à la connexion de cet appareil, ou vous l’avez déconnecté depuis votre téléphone. Appuyez sur **Reconnecter** dans **Connexions**.
- **Telegram n’accepte plus l’ID d’app** : Telegram n’accepte plus l’ID d’application utilisé par cette Machine. Rien n’est lu ni envoyé tant que vous n’appuyez pas sur **Reconnecter** et n’ajoutez pas votre propre ID d’application.

Telegram peut limiter ou interrompre les connexions d’applications comme The Machine.

## Photos

The Machine demande à Telegram les photos de profil des personnes de votre Graph qui n’en ont pas, jusqu’à 50 par jour, en utilisant la même connexion que pour lire vos chats, et uniquement pour les personnes dans les chats lus. Aucun message ne leur est envoyé. Les personnes qui vous cachent leur photo n’en auront pas.

## Supprimer la connexion

Ouvrez **Connexions**, puis les chats Telegram, **Détails**, et enfin **Déconnecter**. Votre Machine se déconnecte de Telegram et supprime les données Telegram qu’elle avait conservées.

Vous pouvez aussi mettre fin à la connexion depuis votre téléphone : dans Telegram, ouvrez Paramètres, Appareils, appuyez sur The Machine, puis mettez fin à la session.
