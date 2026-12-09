---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil lié. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fbbc0ddf84e377ba
---
## Ce qui est lu

Vos discussions WhatsApp sont lues comme sur un appareil lié au WhatsApp de votre téléphone, comme WhatsApp sur un ordinateur. Quand vous connectez WhatsApp, l’application envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les tâches issues des messages des 7 derniers jours sont créées. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Une photo, un message vocal ou un fichier sans légende s’affiche comme tel, par exemple « Photo », avec son icône. Les notifications de WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction s’affiche sous forme de petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quel emoji. Si une réaction est modifiée, elle remplace l’ancienne. Si elle est retirée, elle disparaît. Une réaction n’appelle jamais de réponse et ne devient jamais une tâche.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, une photo de lettre ou de formulaire, une question orale.

**Aussi dans les discussions perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon le partage, donc une discussion avec votre famille reste personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe d’e-mail : elle est chiffrée si la protection des messages est activée et supprimée en même temps que son message. Son propre modèle lit ce que montre la photo et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. JPEG, PNG et WebP jusqu’à 5 Mo. Les codes à usage unique figurant sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite et seul le texte est conservé, chiffré comme le message. L’audio est supprimé juste après. La transcription utilise le service de reconnaissance vocale déjà disponible dans votre connexion à l’IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste affichée comme « Audio envoyé ».

La durée est limitée à 10 minutes et la taille à 3 Mo, avec un maximum de 200 par jour. Seules les notes vocales reçues après l’activation sont prises en charge. Si vous désactivez l’un des deux interrupteurs, les photos et les notes vocales encore en attente sont supprimées, même si vous le réactivez ensuite. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce qui peut être envoyé

Un texte ou un fichier, avec une légende facultative, dans une discussion existante, et uniquement après votre approbation sur la tâche. Avant l’envoi, la tâche affiche le fichier et vous pouvez l’ouvrir. La taille maximale d’un fichier est de 18 Mo. Une réponse au message WhatsApp à l’origine d’une tâche cite ce message si d’autres messages ont été envoyés après, ou si la discussion est un groupe. Le brouillon affiche **En réponse**.

Si une tâche vous est arrivée par e-mail, mais que vous échangez avec cette personne sur WhatsApp, indiquez-le dans le chat de la tâche. The Machine retrouve la discussion existante et bascule le brouillon vers WhatsApp pour que vous puissiez le vérifier et l’envoyer. The Machine ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour faire cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée ne devraient pas poser de problème. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Sélectionnez **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Connecter un appareil. Scannez le QR code.
4. WhatsApp s’affiche comme connecté dans la minute. Votre historique de discussion continue d’arriver ensuite, et sa carte indique le nombre de messages reçus pendant l’opération.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Sélectionnez **Réessayer** pour reprendre là où la connexion s’était arrêtée.

Vous configurez WhatsApp sur votre téléphone, sans deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et sélectionnez **Obtenir un code**. WhatsApp vous demandera alors ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec son indicatif de pays et sélectionnez **Connecter**. Un code s’affiche. Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, Connecter un appareil, puis **Associer plutôt avec un numéro de téléphone**, et saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’application propose d’installer le connecteur WhatsApp, une version épinglée dont la somme de contrôle a été vérifiée ([code source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, le nom affiché est The Machine. Une Machine déjà liée conserve son ancien nom jusqu’à ce que vous la liiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Sélectionnez **Reconnecter** et liez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Associer plutôt avec un numéro de téléphone**. La Machine se connecte au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour garder WhatsApp synchronisé, il se met en pause pendant la reconnexion et reprend ensuite.

Si WhatsApp tarde trop à répondre, un message s’affiche pendant la configuration. Une minute plus tard, sélectionnez **Réessayer** pour obtenir un nouveau code.

## Photos de profil

The Machine demande à WhatsApp les photos de profil des personnes de votre Graph qui n’en ont pas, jusqu’à 50 par jour, lors de la synchronisation qui maintient WhatsApp à jour. Aucun message ne leur est envoyé. Les personnes qui vous cachent leur photo n’en auront pas.

## Supprimer la connexion

- Sur une Machine hébergée : sélectionnez **Retirer** à côté de WhatsApp sur la page de configuration. Votre Machine se déconnecte et supprime les données conservées pour WhatsApp.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp et **Détails**, puis sélectionnez **Déconnecter**. Déconnectez aussi WhatsApp sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-vous.
