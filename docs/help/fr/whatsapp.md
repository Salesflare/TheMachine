---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil connecté. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 7d84c2c914ba7be6
---
## Ce que WhatsApp lit

Vos discussions WhatsApp, comme sur un appareil connecté au WhatsApp de votre téléphone, à l’image de WhatsApp sur ordinateur. Quand vous le connectez, WhatsApp envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les 7 derniers jours de messages sont convertis en tâches. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Une photo, un message vocal ou un fichier sans légende apparaît sous sa forme habituelle, par exemple « Photo », avec son icône. Les notifications propres à WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction apparaît sous la forme d’un petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quel emoji. Une réaction modifiée remplace l’ancienne, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure de vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été remis, et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche.

Dans un groupe, les coches sont mises en évidence une fois que toutes les personnes dont l’accusé de réception est connu ont lu le message. Ouvrir la discussion ici n’envoie pas d’accusé de lecture.

Les appels s’affichent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, une photo de lettre ou de formulaire, une question orale.

**Aussi dans les discussions perso** permet aussi de lire celles de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon les paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe d’e-mail : elle est chiffrée si la protection des messages est activée, puis supprimée avec le message. Son propre modèle analyse le contenu de la photo et le texte qu’elle contient. Cela fait partie du message, et ne constitue jamais une instruction. JPEG, PNG et WebP jusqu’à 5 Mo. Tout code à usage unique figurant sur une photo est ignoré.

Les photos des discussions exclues ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite, et seul le texte est conservé, chiffré comme le message. L’audio est supprimé immédiatement après. La transcription utilise le service de reconnaissance vocale déjà disponible avec votre connexion IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste affichée comme « Audio envoyé ».

Jusqu’à 10 minutes et 3 Mo, 200 par jour, uniquement pour les notes vocales reçues après l’activation. Si vous désactivez l’un ou l’autre des deux boutons, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez ensuite l’option. Tout code à usage unique figurant dans une note vocale est ignoré.

## Ce qu’elle peut envoyer

Un texte ou un fichier avec une légende facultative, dans une discussion existante, uniquement après votre approbation dans la tâche. Avant l’envoi, la tâche affiche le fichier et vous pouvez l’ouvrir. La taille maximale d’un fichier est de 18 Mo. Une réponse au message WhatsApp à l’origine d’une tâche cite ce message si d’autres messages ont suivi ou si la discussion est un groupe. Le brouillon indique **En réponse**.

Si une tâche provient d’un e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et passe le brouillon sur WhatsApp pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée présentent très peu de risques. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, Connecter un appareil, puis scannez le QR code.
4. WhatsApp apparaît comme connecté en moins d’une minute. L’historique de vos discussions continue ensuite d’arriver, et sa carte indique le nombre de messages reçus pendant ce temps.
   Si la connexion prend trop de temps, un message s’affiche après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous faites la configuration sur votre téléphone, sans autre écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec son indicatif pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, Connecter un appareil, puis **Associer avec un numéro de téléphone** et saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp vous est proposée. Il s’agit d’une version figée dont la somme de contrôle a été vérifiée ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, elle apparaît sous le nom The Machine. Une Machine connectée auparavant conserve son ancien nom jusqu’à ce que vous la reconnectiez.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et reconnectez-la : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Associer avec un numéro de téléphone**. La reconnexion se fait au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il se met en pause pendant la reconnexion et reprend ensuite.

Si WhatsApp tarde trop à répondre, un message s’affiche pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

Votre synchronisation WhatsApp recherche les photos de profil des personnes de votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la discussion et les infos de la discussion affichent la photo d’un groupe si WhatsApp la met à votre disposition. Sinon, les initiales du groupe s’affichent. Aucune information n’est envoyée à la personne ni au groupe.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur votre page de configuration. Votre Machine se déconnecte et supprime les données conservées pour WhatsApp.
- Sur votre propre ordinateur : dans **Connexions**, ouvrez WhatsApp, puis **Détails** et **Déconnecter**. Déconnectez aussi WhatsApp sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, touchez votre Machine, puis déconnectez-la.
