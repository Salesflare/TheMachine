---
title: Chats Signal
area: connections
summary: Vos chats et groupes Signal, lus comme sur un appareil associé à votre téléphone. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 394f040be6187ec4
---
## Ce que Signal lit

Vos chats et groupes, comme sur Signal Desktop, depuis un appareil associé à votre téléphone. Signal ne transmet aucun ancien message à un nouvel appareil associé. La lecture commence donc au moment où vous l’associez. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Les photos, messages vocaux et fichiers sont signalés par leur type (« A envoyé une photo »), sans que leur contenu soit accessible. Les médias à vue unique ne conservent aucun contenu. Les modifications et suppressions sont répercutées comme sur votre téléphone, et les messages éphémères disparaissent de votre Machine à la fin de leur délai.

Les stories, réactions, appels et notes personnelles sont ignorés. Rien n’est marqué comme lu.

## Ce qu’elle peut envoyer

Un message texte dans un chat existant, uniquement après votre approbation dans la tâche. Une réponse cite le message auquel elle répond, si c’est utile. Les messages sont envoyés un par un, avec une pause entre chacun.

Si une tâche arrive par e-mail, mais que vous échangez avec cette personne sur Signal, indiquez-le dans le chat de la tâche. The Machine trouve votre chat existant avec cette personne et bascule le brouillon vers Signal, pour que vous puissiez le vérifier et l’envoyer. Elle ne commence jamais de nouveau chat.

## Associer Signal

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez Chats Signal.
2. Sur votre téléphone, dans Signal, ouvrez Paramètres, **Appareils associés**, **Associer un nouvel appareil**, puis scannez le code.

Pour scanner le code, vous avez besoin d’un deuxième écran : Signal associe un appareil uniquement par QR code. Vous pouvez aussi exécuter `assistant connect signal` dans un terminal et scanner le code qui s’y affiche.

Votre Machine conserve sur elle les clés de l’appareil associé. Elles ne la quittent jamais.

## Si la connexion est interrompue

The Machine utilise signal-cli, un client Signal non officiel. Votre Machine télécharge une version précise et vérifie sa somme de contrôle avant de l’exécuter. Signal peut cesser de l’accepter à tout moment.

- **Signal a dissocié cette Machine** : vous l’avez supprimée sur votre téléphone, ou Signal a mis fin à l’association. Appuyez sur **Reconnecter** dans **Connexions**, puis scannez un nouveau code.
- **Mettez à jour The Machine pour Signal** : Signal n’accepte plus le client Signal de cette Machine. Mettez à jour The Machine.

## Supprimer Signal

Dans **Connexions**, ouvrez Chats Signal, puis **Détails** et **Déconnecter**. Votre Machine supprime les clés et les données conservées pour Signal. Supprimez aussi l’association sur votre téléphone : ouvrez Signal, Paramètres, **Appareils associés**, appuyez sur The Machine, puis dissociez-la.
