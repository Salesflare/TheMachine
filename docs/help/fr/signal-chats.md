---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, lus comme sur un appareil associé à votre téléphone. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: 79a5eb335203c5b4
---
## Ce que lit votre Machine

Vos chats et groupes, comme sur Signal Desktop, en tant qu’appareil associé à votre téléphone. Signal n’envoie pas les anciens messages à un nouvel appareil associé. La lecture commence donc au moment de l’association. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Dans la [Boîte de réception](inbox.md), des coches entourées s’affichent à côté de l’heure des messages que vous envoyez. Une coche signifie que le message a été envoyé, deux qu’il a été distribué et deux coches pleines qu’il a été lu. Dans un groupe, ces confirmations peuvent provenir d’un seul membre. Signal ne partage les confirmations de lecture que si les deux personnes les ont activées.

Les photos, messages vocaux et fichiers sont indiqués par leur type ("A envoyé une photo"), sans afficher leur contenu. Les médias à vue unique ne conservent aucun contenu. Les modifications et suppressions reflètent ce qui s’est passé sur votre téléphone, et les messages éphémères disparaissent de votre Machine à la fin du délai défini.

Un chat porte le nom de la personne ou du groupe. Si Signal découvre le nom plus tard, il l’ajoute aussi aux anciens messages.

Dans un groupe, une personne mentionnée apparaît avec "@" et son nom, ou avec son numéro si le chat n’a pas de nom pour elle.

Les stories, les appels et les notes à soi-même sont ignorés. Aucun message n’est marqué comme lu.

## Ce qu’elle peut envoyer

Envoyer un texte dans un chat existant. Quand vous écrivez dans la conversation, votre message est envoyé sans citation. Un brouillon de tâche cite son message d’origine uniquement si quelqu’un d’autre a écrit dans le même chat depuis. Les messages sont envoyés un par un, avec une pause entre chacun.

Si une tâche est arrivée par e-mail, mais que vous échangez avec cette personne sur Signal, dites-le dans le chat associé à la tâche. The Machine trouve votre chat existant avec cette personne et remplace Signal par le canal du brouillon, pour que vous puissiez le vérifier et l’envoyer. Elle ne crée jamais de nouveau chat.

Les réactions s’affichent sur le message. Survolez-le ou maintenez-le appuyé pour réagir depuis votre compte Signal associé. Choisissez à nouveau votre emoji pour le supprimer, ou choisissez-en un autre pour le remplacer.

## Associer Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez Chats Signal.
2. Sur votre téléphone, dans Signal, ouvrez Paramètres, **Appareils associés**, **Associer un nouvel appareil**, puis scannez le code.

Le scan nécessite un deuxième écran : Signal associe un appareil uniquement avec un QR code. Vous pouvez aussi exécuter `assistant connect signal` dans un terminal et scanner le code qui s’affiche.

Votre Machine conserve les clés de l’appareil associé sur elle-même. Elles ne la quittent jamais.

## En cas d’interruption

Cette connexion utilise signal-cli, un client Signal non officiel. Votre Machine télécharge une version précise et vérifie sa somme de contrôle avant de l’exécuter. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone, ou Signal a mis fin à l’association. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez à jour The Machine.

## Supprimer Signal

Dans **Connexions**, ouvrez Chats Signal, puis **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Dissociez-la aussi sur votre téléphone : dans Signal, ouvrez Paramètres, **Appareils associés**, touchez The Machine, puis dissociez-la.
