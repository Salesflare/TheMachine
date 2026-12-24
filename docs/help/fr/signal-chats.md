---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, consultés comme appareil associé à votre téléphone. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: e184ede095f018e8
---
## Ce que The Machine lit

Vos chats et groupes, comme sur un appareil associé à votre téléphone, à l’image de Signal Desktop. Signal ne transmet aucun ancien message à un nouvel appareil associé. The Machine commence donc à lire vos messages au moment où vous l’associez. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Dans la [Boîte de réception](inbox.md), des coches entourées apparaissent à côté de l’heure des messages que vous envoyez. Une coche signifie que le message a été envoyé, deux qu’il a été distribué, et deux coches pleines qu’il a été lu. Dans un groupe, ces confirmations peuvent venir d’un seul membre. Signal ne transmet les confirmations de lecture que si les deux personnes les ont activées.

Les photos, messages vocaux et fichiers sont indiqués par leur type (« A envoyé une photo »), sans afficher leur contenu. Les médias à vue unique ne conservent aucun contenu. Les modifications et suppressions reflètent ce qui s’est passé sur votre téléphone, et les messages éphémères disparaissent de votre Machine à la fin de leur délai.

Dans un groupe, une personne mentionnée apparaît sous la forme « @ » suivie de son nom, ou de son numéro si le chat ne contient pas son nom.

Les stories, appels et messages Note to Self sont ignorés. Rien n’est marqué comme lu.

## Ce qu’elle peut envoyer

Envoyez un texte dans un chat existant. Quand vous écrivez dans la conversation, votre message part sans citation. Un brouillon de tâche cite le message d’origine uniquement si quelqu’un d’autre a écrit dans le même chat depuis. Les messages sont envoyés un par un, avec une pause entre chaque envoi.

Si une tâche arrive par e-mail, mais que vous échangez avec cette personne sur Signal, dites-le dans le chat de la tâche. The Machine retrouve le chat existant avec cette personne et bascule le brouillon sur Signal, pour que vous puissiez le vérifier et l’envoyer. Elle ne commence jamais de nouveau chat.

Les réactions apparaissent sur le message. Survolez-le ou maintenez-le appuyé pour réagir depuis votre compte Signal associé. Sélectionnez à nouveau l’emoji pour le supprimer, ou choisissez-en un autre pour le remplacer.

## Associer Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez Chats Signal.
2. Sur votre téléphone, ouvrez Signal, puis **Paramètres**, **Appareils associés**, **Associer un nouvel appareil**, et scannez le code.

Pour scanner le code, il vous faut un deuxième écran : Signal associe un appareil uniquement par QR code. Vous pouvez aussi exécuter `assistant connect signal` dans un terminal et scanner le code qui s’affiche.

Votre Machine conserve les clés de l’appareil associé. Elles ne la quittent jamais.

## En cas d’interruption

Cette intégration utilise signal-cli, un client Signal non officiel. Votre Machine télécharge une version précise et vérifie sa somme de contrôle avant de l’exécuter. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone, ou Signal a mis fin à l’association. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez à jour The Machine.

## Supprimer Signal

Ouvrez **Connexions**, sélectionnez Chats Signal, puis **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Supprimez aussi l’association sur votre téléphone : dans Signal, ouvrez **Paramètres**, **Appareils associés**, appuyez sur The Machine, puis dissociez-la.
