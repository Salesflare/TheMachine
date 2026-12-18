---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, lus comme appareil associé à votre téléphone. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: eaba119bc76f2a75
---
## Ce que la Machine lit

Vos chats et groupes, comme sur un appareil associé à votre téléphone, à l’image de Signal Desktop. Signal ne transmet aucun ancien message à un nouvel appareil associé. La Machine commence donc à lire vos messages au moment où vous l’associez. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Dans la [Boîte de réception](inbox.md), des coches entourées apparaissent à côté de l’heure des messages que vous envoyez. Une coche signifie que le message a été envoyé, deux qu’il a été remis, et deux coches pleines qu’il a été lu. Dans un groupe, ces confirmations peuvent provenir d’un seul membre. Signal ne partage les confirmations de lecture que si les deux personnes les ont activées.

Les photos, les messages vocaux et les fichiers sont indiqués par leur type (« Photo envoyée »), jamais par leur contenu. Les médias à vue unique ne conservent aucun contenu. Les modifications et suppressions sont répercutées comme sur votre téléphone, et les messages éphémères disparaissent de votre Machine à la fin du délai.

Dans un groupe, une personne mentionnée apparaît sous la forme « @ » suivie de son nom, ou de son numéro si aucun nom ne lui est associé dans le chat.

Les stories, les appels et les messages Note to Self sont ignorés. Rien n’est marqué comme lu.

## Ce qu’elle peut envoyer

Envoyez un texte dans un chat existant. Quand vous écrivez dans la conversation, votre message part sans citation. Un brouillon de tâche ne cite le message d’origine que si quelqu’un d’autre a écrit dans le même chat depuis. Les messages sont envoyés un par un, avec une pause entre chaque.

Si une tâche arrive par e-mail, mais que vous échangez avec cette personne sur Signal, dites-le dans le chat de la tâche. La Machine retrouve le chat existant avec cette personne et passe le brouillon sur Signal, pour que vous puissiez le vérifier et l’envoyer. Elle ne crée jamais de nouveau chat.

Les réactions s’affichent sur le message. Survolez-le, ou maintenez-le appuyé, pour réagir depuis votre compte Signal associé. Choisissez à nouveau votre emoji pour supprimer la réaction, ou choisissez-en un autre pour la remplacer.

## Connecter Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez Chats Signal.
2. Sur votre téléphone, dans Signal, ouvrez Paramètres, **Appareils associés**, **Associer un nouvel appareil**, puis scannez le code.

Pour scanner le code, il vous faut un deuxième écran : Signal associe un appareil uniquement par QR code. Vous pouvez aussi exécuter `assistant connect signal` dans un terminal et scanner le code qui s’y affiche.

Votre Machine conserve les clés de l’appareil associé sur elle-même. Elles ne la quittent jamais.

## En cas d’interruption

La Machine utilise signal-cli, un client Signal non officiel. Elle télécharge une version précise et vérifie sa somme de contrôle avant de l’exécuter. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone ou Signal a mis fin à l’association. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez The Machine à jour.

## Supprimer Signal

Ouvrez **Connexions**, puis Chats Signal, **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Supprimez-la aussi sur votre téléphone : dans Signal, ouvrez Paramètres, **Appareils associés**, touchez The Machine, puis dissociez-la.
