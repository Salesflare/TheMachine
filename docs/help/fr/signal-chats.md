---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, lus comme sur un appareil associé à votre téléphone. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 799a81f9fe51f3cc
---
## Ce qui est lu

Vos chats et groupes, comme sur un appareil associé à votre téléphone, à l’image de Signal Desktop. Signal ne transmet aucun ancien message à un nouvel appareil associé : les messages sont donc lus à partir du moment où vous l’associez. Un nouveau message arrive sur votre Machine en une quinzaine de secondes.

Dans la [Boîte de réception](inbox.md), une coche entourée signifie que le message a été envoyé, deux qu’il a été distribué et deux coches pleines qu’il a été lu. Dans un groupe, ces confirmations peuvent provenir d’un seul membre. Signal ne partage les confirmations de lecture que si les deux personnes les ont activées.

Les photos, messages vocaux et fichiers apparaissent sous forme d’indication (« A envoyé une photo »), jamais avec leur contenu. Les médias à vue unique ne conservent aucun contenu. Les modifications et suppressions reflètent ce qui s’est passé sur votre téléphone, et les messages éphémères disparaissent de votre Machine à la fin du délai défini.

Les stories, réactions, appels et notes personnelles sont ignorés. Rien n’est marqué comme lu.

## Ce qui peut être envoyé

Envoyez un texte dans un chat existant. Si vous écrivez dans la conversation, votre message est envoyé sans citation. Un brouillon de tâche cite le message d’origine uniquement si quelqu’un d’autre a écrit dans le même chat depuis. Les messages sont envoyés un par un, avec une pause entre chaque envoi.

Si une tâche est arrivée par e-mail, mais que vous échangez avec cette personne sur Signal, dites-le dans le chat de la tâche. The Machine trouve votre chat existant avec cette personne et bascule le brouillon sur Signal pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

## Connecter Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez Chats Signal.
2. Sur votre téléphone, dans Signal, ouvrez Paramètres, **Appareils associés**, **Associer un nouvel appareil**, puis scannez le code.

Pour scanner le code, vous avez besoin d’un deuxième écran : Signal associe un appareil uniquement par QR code. Vous pouvez aussi exécuter `assistant connect signal` dans un terminal et scanner le code qui s’affiche.

Votre Machine conserve sur elle-même les clés de l’appareil associé. Elles ne la quittent jamais.

## En cas d’interruption

Cette intégration utilise signal-cli, un client Signal non officiel. Votre Machine télécharge une version précise et vérifie sa somme de contrôle avant de l’exécuter. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone ou Signal a mis fin à l’association. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez à jour The Machine.

## Supprimer la connexion

Ouvrez **Connexions**, puis Chats Signal, **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Supprimez-la aussi sur votre téléphone : dans Signal, ouvrez Paramètres, **Appareils associés**, touchez The Machine, puis dissociez-la.
