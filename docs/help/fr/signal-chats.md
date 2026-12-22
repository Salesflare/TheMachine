---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, lus comme appareil associé à votre téléphone. Les réponses ne partent qu’après votre validation.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 11a6e47b7b35e32c
---
## Ce qui est lu

Vos chats et groupes sont lus comme sur un appareil associé à votre téléphone, comme Signal Desktop. Signal n’envoie pas les anciens messages à un nouvel appareil associé : la lecture commence au moment où vous l’associez. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Dans la [Boîte de réception](inbox.md), des coches entourées apparaissent à côté de l’heure des messages que vous envoyez. Une coche signifie que le message a été envoyé, deux qu’il a été distribué, et deux coches pleines qu’il a été lu. Dans un groupe, ces confirmations peuvent provenir d’un seul membre. Signal partage les confirmations de lecture uniquement si les deux personnes les ont activées.

Les photos, messages vocaux et fichiers sont indiqués comme tels (« Photo envoyée »), sans en montrer le contenu. Les médias à vue unique ne conservent aucun contenu. Les modifications et suppressions reflètent ce qui s’est passé sur votre téléphone, et les messages éphémères disparaissent de votre Machine à la fin de leur délai.

Une personne mentionnée dans un groupe apparaît sous la forme « @ » suivie de son nom, ou de son numéro si le chat ne contient pas son nom.

Les stories, appels et notes personnelles sont ignorés. Rien n’est marqué comme lu.

## Ce qui peut être envoyé

Envoyer un texte dans un chat existant. Quand vous écrivez dans la conversation, votre message est envoyé sans citation. Un brouillon de tâche cite le message d’origine uniquement si quelqu’un d’autre a écrit dans le même chat entre-temps. Les messages sont envoyés un par un, avec une pause entre chaque envoi.

Si une tâche vient d’un e-mail, mais que vous échangez avec cette personne sur Signal, dites-le dans le chat de la tâche. The Machine retrouve votre chat existant avec cette personne et bascule le brouillon sur Signal, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

Les réactions apparaissent sur le message. Survolez-le ou maintenez-le appuyé pour réagir depuis votre compte Signal associé. Choisissez à nouveau votre émoji pour le retirer, ou choisissez-en un autre pour le remplacer.

## Associer Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez Chats Signal.
2. Sur votre téléphone, dans Signal, ouvrez Paramètres, **Appareils connectés**, **Associer un nouvel appareil**, puis scannez le code.

Le scan nécessite un deuxième écran : Signal associe un appareil uniquement à l’aide d’un QR code. Vous pouvez aussi lancer `assistant connect signal` dans un terminal et scanner le code qui s’y affiche.

Votre Machine conserve les clés de l’appareil associé sur elle. Elles ne la quittent jamais.

## En cas d’interruption

Cette connexion utilise signal-cli, un client Signal non officiel. Votre Machine télécharge une version précise et vérifie sa somme de contrôle avant de l’exécuter. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone, ou Signal a mis fin à l’association. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez The Machine à jour.

## Supprimer la connexion

Ouvrez **Connexions**, sélectionnez Chats Signal, puis **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Supprimez-la aussi sur votre téléphone : dans Signal, ouvrez Paramètres, **Appareils connectés**, touchez The Machine, puis dissociez-la.
