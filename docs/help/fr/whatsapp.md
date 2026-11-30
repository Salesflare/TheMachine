---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil associé. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fe885fc79f89424e
---
## Ce qui est lu

Vos discussions WhatsApp sont lues comme sur un appareil associé à WhatsApp sur votre téléphone, comme WhatsApp sur un ordinateur. Quand vous connectez votre compte, WhatsApp envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les tâches créées à partir des messages des 7 derniers jours sont prises en compte.

Une photo, un message vocal ou un fichier sans légende s’affiche selon son type, par exemple « Photo », avec son icône. Les notifications de WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lit alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question à l’oral.

L’option **Aussi dans les discussions perso** permet aussi de lire les photos et notes vocales de vos discussions personnelles. Le caractère professionnel ou personnel d’une discussion dépend de vos paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine, comme une pièce jointe à un e-mail : elle est chiffrée si la protection des messages est activée, puis supprimée lorsque le message l’est. Son propre modèle lit le contenu de la photo et le texte qu’elle contient. Ces éléments sont traités comme faisant partie du message, jamais comme des instructions. Formats acceptés : JPEG, PNG et WebP, jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé juste après. La transcription utilise le service de reconnaissance vocale déjà configuré pour votre IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, la note vocale reste affichée comme « Audio envoyé ».

Les notes vocales peuvent durer jusqu’à 10 minutes et peser jusqu’à 3 Mo. La limite est de 200 par jour. Seules les notes reçues après l’activation de l’option sont prises en compte. Si vous désactivez l’un des deux réglages, les photos et notes vocales en attente sont supprimées, même si vous réactivez ensuite l’option. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce qui peut être envoyé

Un texte ou un fichier avec une légende facultative peut être envoyé dans une discussion existante, uniquement après votre approbation dans la tâche. Avant l’envoi, la tâche affiche le fichier et vous pouvez l’ouvrir. La taille maximale d’un fichier est de 18 Mo. Lorsqu’une réponse à un message WhatsApp à l’origine d’une tâche cite ce message parce que d’autres éléments ont été envoyés après ou qu’il s’agit d’un groupe, le brouillon porte la mention **En réponse**.

Si une tâche vient d’un e-mail, mais que vous échangez avec cette personne sur WhatsApp, indiquez-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et prépare le brouillon sur WhatsApp pour que vous puissiez le vérifier et l’envoyer. Elle ne crée jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée ne devraient poser aucun problème. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Connecter un appareil, et scannez le QR code.
4. WhatsApp s’affiche comme connecté en moins d’une minute. L’historique de vos discussions continue ensuite d’arriver, et sa carte indique le nombre de messages reçus.
   Si la connexion prend trop de temps, un message s’affiche après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous configurez WhatsApp sur votre téléphone et n’avez pas d’autre écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro, puis appuyez sur **Obtenir un code**. WhatsApp vous demandera alors ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif de votre pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, et choisissez **Se connecter avec un numéro de téléphone**. Saisissez ensuite le code.

Vous pouvez aussi exécuter `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp est proposée. Il s’agit d’une version épinglée, vérifiée à l’aide de sa somme de contrôle ([code source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, elle apparaît sous le nom The Machine. Une Machine déjà associée conserve son ancien nom jusqu’à ce que vous la reconnectiez.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter**, puis associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés et **Se connecter avec un numéro de téléphone**. Elle se reconnecte au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, celui-ci s’interrompt pendant la reconnexion et reprend ensuite.

Si WhatsApp tarde à répondre, un message s’affiche pendant la configuration. Attendez une minute, puis appuyez sur **Réessayer** pour obtenir un nouveau code.

## Photos de profil

The Machine demande à WhatsApp les photos de profil des personnes de votre Graph qui n’en ont pas, dans la limite de 50 par jour, via la synchronisation qui maintient WhatsApp à jour. Rien ne leur est envoyé. Si une personne masque sa photo, elle reste sans photo pour vous.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur la page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle avait conservées.
- Sur votre propre ordinateur : dans **Connexions**, ouvrez WhatsApp, puis **Détails** et **Déconnecter**. Déconnectez aussi WhatsApp de votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-la.
