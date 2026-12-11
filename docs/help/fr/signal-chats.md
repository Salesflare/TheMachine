---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, lus comme sur un appareil associé à votre téléphone. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 6906f86b0c6fbbfd
---
## Ce que lit votre Machine

Vos chats et groupes, comme sur un appareil associé à votre téléphone, à l’image de Signal Desktop. Signal ne transmet pas les anciens messages à un nouvel appareil associé. La lecture commence donc au moment de l’association. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Dans la [Boîte de réception](inbox.md), des coches entourées s’affichent à côté de l’heure des messages que vous envoyez. Une coche signifie que le message est envoyé, deux qu’il est distribué et deux coches pleines qu’il est lu. Dans un groupe, ces accusés de réception peuvent venir d’un seul membre. Signal ne partage les accusés de lecture que si les deux personnes les ont activés.

Les photos, messages vocaux et fichiers s’affichent sous forme d’indication ("A envoyé une photo"), jamais avec leur contenu. Les médias à vue unique ne conservent aucun contenu. Les modifications et suppressions sont répercutées comme sur votre téléphone, et les messages éphémères disparaissent de votre Machine à la fin de leur délai.

Les Stories, réactions, appels et notes personnelles sont ignorés. Aucun message n’est marqué comme lu.

## Ce que votre Machine peut envoyer

Envoyez un texte dans un chat existant. Si vous écrivez dans la conversation, votre message n’inclut aucune citation. Un brouillon de tâche cite son message d’origine uniquement si quelqu’un d’autre a écrit dans le même chat depuis. Les messages sont envoyés un par un, avec une pause entre chaque envoi.

Si une tâche est arrivée par e-mail, mais que vous échangez avec cette personne sur Signal, dites-le dans le chat de la tâche. The Machine trouve votre chat existant avec cette personne et bascule le brouillon sur Signal, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

## Associer Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez **Chats Signal**.
2. Sur votre téléphone, dans Signal, ouvrez **Paramètres**, **Appareils associés**, **Associer un nouvel appareil**, puis scannez le code.

Le scan nécessite un deuxième écran : Signal associe un appareil uniquement par QR code. Vous pouvez aussi exécuter `assistant connect signal` dans un terminal et scanner le code qui s’y affiche.

Votre Machine conserve les clés de l’appareil associé sur elle-même. Elles ne la quittent jamais.

## En cas d’interruption

The Machine utilise signal-cli, un client Signal non officiel. Votre Machine télécharge une version épinglée et vérifie sa somme de contrôle avant de l’exécuter. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone, ou Signal a mis fin à l’association. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez The Machine à jour.

## Déconnecter Signal

Dans **Connexions**, ouvrez Chats Signal, puis **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Supprimez aussi l’appareil sur votre téléphone : dans Signal, ouvrez **Paramètres**, **Appareils associés**, touchez The Machine, puis dissociez-la.
