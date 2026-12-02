---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp sont lues comme sur un appareil associé. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: ea1b918ba5a97a62
---
## Messages lus

Vos discussions WhatsApp sont lues comme sur un appareil associé à WhatsApp sur votre téléphone, comme WhatsApp sur un ordinateur. Quand vous connectez WhatsApp, l’application envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les tâches issues des messages des 7 derniers jours sont créées.

Une photo, un message vocal ou un fichier sans légende s’affiche avec son nom, par exemple « Photo », et son icône. Les notifications de WhatsApp, comme celles sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine pourra alors lire les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, une photo de lettre ou de formulaire, ou une question orale.

L’option **Aussi dans les discussions perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Le partage détermine si une discussion est professionnelle ou personnelle. Ainsi, une discussion avec votre famille reste personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe à un e-mail : elle est chiffrée lorsque la protection des messages est activée, puis supprimée avec le message. Son propre modèle analyse le contenu de la photo et le texte qui s’y trouve. Celui-ci fait partie du message et n’est jamais traité comme une instruction. Formats acceptés : JPEG, PNG et WebP, jusqu’à 5 Mo. Les codes à usage unique figurant sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite, et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé aussitôt. La transcription utilise le service de reconnaissance vocale déjà configuré pour votre IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, la note vocale reste affichée comme « Audio envoyé ».

Les notes vocales doivent durer 10 minutes maximum et faire 3 Mo maximum. La limite est de 200 par jour, et seules les notes vocales reçues après l’activation sont prises en compte. Si vous désactivez l’une des options, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez l’option ensuite. Les codes à usage unique qu’elles contiennent sont ignorés.

## Messages envoyés

Un texte ou un fichier avec une légende facultative peut être envoyé dans une discussion existante, uniquement après votre approbation dans la tâche. Avant l’envoi, la tâche affiche le fichier, que vous pouvez ouvrir. La taille maximale d’un fichier est de 18 Mo. Si une réponse à un message WhatsApp à l’origine d’une tâche reprend ce message, c’est parce qu’un autre message a été envoyé après, ou que la discussion est un groupe. Le brouillon porte alors la mention **En réponse**.

Si une tâche provient d’un e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et bascule le brouillon sur WhatsApp pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée ne devraient pas poser de problème. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, et scannez le QR code.
4. WhatsApp apparaît comme connecté en moins d’une minute. L’historique de vos discussions continue ensuite de se synchroniser. La carte indique le nombre de messages reçus pendant la synchronisation.
   Si la connexion prend trop de temps, un message s’affiche après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous configurez WhatsApp sur votre téléphone et n’avez pas de deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro, puis appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, sélectionnez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif du pays, puis appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, **Associer avec un numéro de téléphone**, et saisissez le code.

Vous pouvez aussi exécuter `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp vous est proposée. Il s’agit d’une version épinglée, vérifiée à l’aide de sa somme de contrôle ([source](https://github.com/Salesflare/wacli)).

The Machine apparaît dans Appareils connectés. Une Machine déjà associée y conserve son ancien nom jusqu’à ce que vous l’associiez de nouveau.

Si WhatsApp déconnecte votre Machine, sa carte indique **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter**, puis associez-la de nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Associer avec un numéro de téléphone**. La Machine est associée au même emplacement qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il se met en pause pendant l’association, puis redémarre ensuite.

Si WhatsApp met trop de temps à répondre, un message s’affiche pendant la configuration. Une minute plus tard, appuyez sur **Réessayer** pour obtenir un nouveau code.

## Photos de profil

The Machine demande à WhatsApp les photos de profil des personnes de votre Graph qui n’en ont pas, jusqu’à 50 par jour, via la synchronisation qui maintient WhatsApp à jour. Aucun message ne leur est envoyé. Les personnes qui vous cachent leur photo de profil n’en auront pas.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp dans la page de configuration. Votre Machine se dissocie et supprime les données WhatsApp qu’elle avait conservées.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp, **Détails**, et appuyez sur **Déconnecter**. Dissociez aussi WhatsApp de votre téléphone.

## Dissocier WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, touchez votre Machine et déconnectez-la.
