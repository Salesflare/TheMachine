---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil associé. Les réponses ne partent qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: bf29edf282ea292c
---
## Ce que la Machine lit

Vos discussions WhatsApp, comme sur un appareil associé au WhatsApp de votre téléphone, à l’image de WhatsApp sur un ordinateur. Quand vous la connectez, WhatsApp envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les discussions des 7 derniers jours deviennent des tâches. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Une photo, un message vocal ou un fichier sans légende apparaît sous son type, par exemple « Photo », avec son icône. Les notifications de WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lit alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, une photo de lettre ou de formulaire, ou une question posée à l’oral.

**Aussi dans les discussions perso** permet aussi de lire celles de vos discussions personnelles. Le partage détermine si une discussion est professionnelle ou personnelle. Ainsi, une discussion avec votre famille reste personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe à un e-mail : elle est chiffrée si la protection des messages est activée, puis supprimée en même temps que le message. Le modèle de The Machine lit ce que montre la photo et le texte qu’elle contient. Ces éléments font partie du message, jamais des instructions. Les formats JPEG, PNG et WebP sont acceptés, jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé immédiatement après. La transcription utilise le service de reconnaissance vocale déjà disponible avec votre connexion IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste affichée comme « Audio envoyé ».

Les notes vocales peuvent durer jusqu’à 10 minutes et peser jusqu’à 3 Mo, dans la limite de 200 par jour. Seules celles reçues après l’activation sont prises en compte. Si vous désactivez l’un ou l’autre des interrupteurs, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez ensuite l’option. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce que la Machine peut envoyer

Un texte ou un fichier, avec une légende facultative, dans une discussion existante, uniquement après votre approbation dans la tâche. Avant l’envoi, la tâche affiche le fichier et vous pouvez l’ouvrir. La taille maximale d’un fichier est de 18 Mo. Si une tâche provient d’un message WhatsApp, une réponse cite ce message lorsque d’autres messages ont suivi ou dans un groupe. Le brouillon affiche alors **En réponse**.

Si une tâche provient d’un e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et choisit WhatsApp pour le brouillon, que vous pouvez vérifier et envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture et l’envoi ponctuel d’une réponse que vous avez approuvée ne devraient pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Connecter un appareil, et scannez le QR code.
4. WhatsApp s’affiche comme connecté au bout d’une minute. L’historique de vos discussions continue ensuite d’arriver, et la fiche indique le nombre de messages reçus pendant ce temps.
   Si la connexion prend trop de temps, un message vous l’indique au bout de quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous faites la configuration sur votre téléphone, sans deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro, puis appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec son indicatif de pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, puis **Lier avec un numéro de téléphone**, et saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp vous est proposée. Il s’agit d’une version épinglée, vérifiée à l’aide de son checksum ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, elle apparaît sous le nom The Machine. Une Machine déjà associée conserve son ancien nom jusqu’à ce que vous l’associiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa fiche affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter**, puis associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Lier avec un numéro de téléphone**. La Machine se connecte au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour garder WhatsApp synchronisé, il se met en pause pendant l’association, puis redémarre ensuite.

Si WhatsApp tarde à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

The Machine demande à WhatsApp les photos de profil des personnes de votre Graph qui n’en ont pas, dans la limite de 50 par jour, via la synchronisation qui maintient WhatsApp à jour. Aucun message ne leur est envoyé. Les personnes qui vous cachent leur photo n’en auront toujours pas.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur votre page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle avait conservées.
- Sur votre propre ordinateur : ouvrez WhatsApp dans **Connexions**, puis **Détails**, et appuyez sur **Déconnecter**. Déconnectez aussi WhatsApp sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-la.
