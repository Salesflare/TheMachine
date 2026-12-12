---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, consultés depuis un appareil associé à votre téléphone. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: a507ab1e3671faa1
---
## Ce que Signal lit

Vos chats et groupes, comme sur un appareil associé à votre téléphone, à l’image de Signal Desktop. Signal ne transmet aucun ancien message à un nouvel appareil associé. La lecture commence donc au moment où vous l’associez. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Dans la [Boîte de réception](inbox.md), des coches entourées apparaissent à côté de l’heure des messages que vous envoyez. Une coche signifie que le message a été envoyé, deux qu’il a été distribué, et deux coches remplies qu’il a été lu. Dans un groupe, ces confirmations peuvent provenir d’un seul membre. Signal partage les confirmations de lecture uniquement si les deux personnes les ont activées.

Les photos, messages vocaux et fichiers sont indiqués tels quels ("A envoyé une photo"), sans en afficher le contenu. Les médias à vue unique ne conservent aucun contenu. Les modifications et suppressions reflètent ce qui s’est passé sur votre téléphone. Les messages éphémères disparaissent de votre Machine à la fin de leur délai.

Les stories, les appels et Note to Self sont ignorés. Rien n’est marqué comme lu.

## Ce que Signal peut envoyer

Envoyez un texte dans un chat existant. Quand vous écrivez dans la conversation, votre message est envoyé sans citation. Un brouillon de tâche cite son message d’origine uniquement si quelqu’un d’autre a écrit dans le même chat depuis. Les messages sont envoyés un par un, avec une pause entre chacun.

Si une tâche vient d’un e-mail, mais que vous échangez avec cette personne sur Signal, indiquez-le dans le chat de la tâche. The Machine retrouve votre chat existant avec cette personne et bascule le brouillon sur Signal, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

Les réactions apparaissent sur le message. Survolez-le ou maintenez-le appuyé pour réagir depuis votre compte Signal associé. Sélectionnez à nouveau votre emoji pour le retirer, ou choisissez-en un autre pour le remplacer.

## Connecter Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez Chats Signal.
2. Sur votre téléphone, ouvrez Signal, puis Paramètres, **Appareils associés**, **Associer un nouvel appareil**, et scannez le code.

Le scan nécessite un deuxième écran : Signal associe un appareil uniquement avec un QR code. Vous pouvez aussi exécuter `assistant connect signal` dans un terminal et scanner le code qui s’y affiche.

Votre Machine conserve ses clés d’appareil associé sur elle. Elles ne la quittent jamais.

## En cas d’interruption

The Machine utilise signal-cli, un client Signal non officiel. Votre Machine télécharge une version précise et en vérifie la somme de contrôle avant de l’exécuter. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone, ou Signal a mis fin à l’association. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez The Machine à jour.

## Supprimer Signal

Dans **Connexions**, ouvrez Chats Signal, puis **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Supprimez-la aussi sur votre téléphone : dans Signal, ouvrez Paramètres, puis **Appareils associés**, touchez The Machine et dissociez-la.
