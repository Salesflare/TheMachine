---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, consultés comme sur un appareil associé à votre téléphone. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 608a541188a59407
---
## Ce que votre Machine lit

Vos chats et groupes, comme sur Signal Desktop, en tant qu’appareil associé à votre téléphone. Signal ne transmet pas les anciens messages à un nouvel appareil associé : la lecture commence donc au moment de l’association. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Dans la [Boîte de réception](inbox.md), une coche entourée signifie que le message a été envoyé, deux coches qu’il a été distribué et deux coches pleines qu’il a été lu. Dans un groupe, ces accusés de réception peuvent provenir d’un seul membre. Signal ne partage les accusés de lecture que si les deux personnes les ont activés.

Les photos, messages vocaux et fichiers s’affichent sous forme de description (« A envoyé une photo »), jamais avec leur contenu. Les médias à vue unique ne conservent aucun contenu. Les modifications et suppressions reflètent ce qui s’est passé sur votre téléphone. Les messages éphémères disparaissent de votre Machine à la fin du délai.

Les stories, réactions, appels et notes personnelles sont ignorés. Rien n’est marqué comme lu.

## Ce que votre Machine peut envoyer

Un message texte dans un chat existant, uniquement après votre approbation dans la tâche. Une réponse cite le message auquel elle répond lorsque c’est utile. Les messages sont envoyés un par un, avec une pause entre chacun.

Si une tâche vous est parvenue par e-mail, mais que vous échangez avec cette personne sur Signal, indiquez-le dans le chat de la tâche. Votre Machine retrouve le chat existant avec cette personne et bascule le brouillon sur Signal, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouveau chat.

## Connecter Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez Chats Signal.
2. Sur votre téléphone, dans Signal, ouvrez Paramètres, **Appareils associés**, **Associer un nouvel appareil**, puis scannez le code.

Le scan nécessite un deuxième écran : Signal associe un appareil uniquement par QR code. Vous pouvez aussi exécuter `assistant connect signal` dans un terminal et scanner le code affiché.

Votre Machine conserve les clés de l’appareil associé. Elles ne quittent jamais votre Machine.

## En cas de déconnexion

Votre Machine utilise signal-cli, un client Signal non officiel. Elle télécharge une version précise et en vérifie la somme de contrôle avant de la lancer. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone, ou Signal a mis fin à l’association. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez à jour The Machine.

## Supprimer la connexion

Dans **Connexions**, ouvrez Chats Signal, puis **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Supprimez-la aussi sur votre téléphone : dans Signal, ouvrez Paramètres, **Appareils associés**, touchez The Machine, puis dissociez-la.
