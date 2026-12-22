---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, consultés comme appareil lié à votre téléphone. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: aeff4b209d06c870
---
## Ce qui est lu

Vos chats et groupes, comme sur un appareil lié à votre téléphone, à l’image de Signal Desktop. Signal ne transmet aucun ancien message à un nouvel appareil lié. La lecture commence donc au moment où vous le liez. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Dans la [Boîte de réception](inbox.md), des coches cerclées apparaissent à côté de l’heure des messages que vous envoyez. Une coche signifie que le message a été envoyé, deux qu’il a été distribué, et deux coches pleines qu’il a été lu. Dans un groupe, ces confirmations peuvent provenir d’un seul membre. Signal ne partage les confirmations de lecture que si les deux personnes les ont activées.

Les photos, les messages vocaux et les fichiers s’affichent sous forme descriptive (« Photo envoyée »), jamais avec leur contenu. Les médias à vue unique ne laissent aucun contenu. Les modifications et les suppressions suivent ce qui s’est passé sur votre téléphone, et les messages éphémères disparaissent de votre Machine à la fin de leur délai.

Dans un groupe, une personne identifiée apparaît sous la forme « @ » suivie de son nom, ou de son numéro si le chat ne lui attribue pas de nom.

Les stories, les appels et Note to Self sont ignorés. Rien n’est marqué comme lu.

## Ce qui peut être envoyé

Envoyez un texte dans un chat existant. Quand vous saisissez un message dans la conversation, il est envoyé sans citation. Un brouillon de tâche ne cite son message d’origine que si quelqu’un d’autre a écrit dans le même chat depuis. Les messages sont envoyés un par un, avec une pause entre chacun.

Si une tâche arrive par e-mail, mais que vous échangez avec cette personne sur Signal, dites-le dans le chat de la tâche. The Machine retrouve le chat existant avec cette personne et remplace Signal par le brouillon, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

Les réactions apparaissent sur le message. Survolez-le ou maintenez-le appuyé pour réagir depuis votre compte Signal lié. Choisissez à nouveau le même emoji pour supprimer votre réaction, ou choisissez-en un autre pour la remplacer.

## Connecter Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez les chats Signal.
2. Sur votre téléphone, dans Signal, ouvrez Paramètres, **Linked devices**, **Link new device**, puis scannez le code.

Pour scanner le code, il vous faut un deuxième écran : Signal ne permet de lier un appareil qu’à l’aide d’un QR code. Vous pouvez aussi exécuter `assistant connect signal` dans un terminal, puis scanner le code qui s’affiche.

Votre Machine conserve ses clés d’appareil lié sur elle. Elles ne la quittent jamais.

## En cas d’interruption

Cette fonctionnalité utilise signal-cli, un client Signal non officiel. Votre Machine télécharge une version précise et vérifie sa somme de contrôle avant de l’exécuter. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone, ou Signal a mis fin à la liaison. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez à jour The Machine.

## Supprimer la connexion

Ouvrez **Connexions**, sélectionnez les chats Signal, puis **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Supprimez-la aussi sur votre téléphone : dans Signal, ouvrez Paramètres, **Linked devices**, appuyez sur The Machine, puis dissociez-la.
