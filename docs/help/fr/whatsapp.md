---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, consultées comme sur un appareil associé. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 666d8f17b34cd80f
---
## Ce que The Machine lit

Vos discussions WhatsApp, comme sur un appareil associé à WhatsApp sur votre téléphone, à l’image de WhatsApp sur un ordinateur. Quand vous connectez votre Machine, WhatsApp lui envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les conversations des 7 derniers jours deviennent des tâches. Les nouveaux messages arrivent sur votre Machine en 15 secondes environ.

Une photo, une note vocale ou un fichier sans légende apparaît sous la forme de son type, comme « Photo », avec son icône. Les notifications de WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction apparaît comme un petit emoji dans un coin du message concerné, comme dans WhatsApp. Touchez-le pour voir qui a réagi et avec quel emoji. Une réaction modifiée remplace la précédente, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure de vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été remis, et deux coches mises en évidence qu’il a été lu. Si l’état est inconnu, seule l’heure apparaît.

Dans un groupe, les coches sont mises en évidence une fois que toutes les personnes dont l’état de lecture est connu ont lu le message. Ouvrir la discussion ici n’envoie pas de confirmation de lecture.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Pas de réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et il n’y a pas de bouton d’appel.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question orale.

L’option **Aussi dans les discussions perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon les paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe d’e-mail : elle est chiffrée si la protection des messages est activée, et supprimée avec le message. Son propre modèle lit ce que montre la photo ainsi que le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. Les formats JPEG, PNG et WebP sont acceptés, jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite et seul le texte est conservé, chiffré comme le message. L’audio est supprimé juste après. La transcription utilise le service de conversion de la parole en texte déjà configuré pour votre IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste affichée comme « Audio envoyé ».

Les notes vocales peuvent durer jusqu’à 10 minutes et faire 3 Mo. La limite est de 200 par jour. Seules les notes vocales reçues après l’activation de l’option sont traitées. Si vous désactivez l’un des deux réglages, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez l’option ensuite. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce que The Machine peut envoyer

Envoyez un texte ou un fichier de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un fichier depuis une tâche, vous pouvez l’ouvrir à partir du brouillon.

Quand vous écrivez dans une discussion, votre message est envoyé sans citation. Le brouillon d’une tâche cite le message d’origine uniquement si quelqu’un d’autre a écrit dans la même discussion depuis. Le brouillon indique alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer votre réponse. WhatsApp peut envoyer le message pendant que votre Machine lit les nouveaux messages. L’heure de la réponse apparaît dès que WhatsApp confirme son envoi.

Si une tâche vous est arrivée par e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et bascule le brouillon sur WhatsApp pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse approuvée par vous ne devraient pas poser de problème. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez Paramètres dans WhatsApp, puis Appareils connectés, Connecter un appareil, et scannez le QR code.
4. WhatsApp apparaît comme connecté en moins d’une minute. L’historique de vos discussions continue d’arriver ensuite, et la fiche indique le nombre de messages reçus pendant ce temps.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous configurez WhatsApp sur votre téléphone et n’avez pas d’autre écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, entrez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, entrez votre numéro de téléphone avec son indicatif de pays, puis appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez Paramètres dans WhatsApp, puis Appareils connectés, Connecter un appareil, ensuite **Lier avec un numéro de téléphone à la place**, et entrez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, la commande vous propose d’installer le connecteur WhatsApp, une version figée dont la somme de contrôle a été vérifiée ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, elle apparaît sous le nom The Machine. Une Machine déjà associée conserve son ancien nom jusqu’à ce que vous la reconnectiez.

Si WhatsApp déconnecte votre Machine, sa fiche indique **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : entrez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Lier avec un numéro de téléphone à la place**. Elle se reconnecte au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour maintenir la synchronisation avec WhatsApp, il se met en pause pendant l’association et redémarre ensuite.

Si WhatsApp tarde à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos

La synchronisation WhatsApp recherche les photos des personnes de votre Graph et des groupes actifs, dans la limite de 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la discussion et les informations sur la discussion affichent la photo d’un groupe si WhatsApp vous y donne accès. Sinon, ses initiales s’affichent. Aucune photo n’est envoyée à la personne ni au groupe.

## Retirer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur votre page de configuration. Votre Machine se dissocie et supprime les données WhatsApp qu’elle a conservées.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp et **Détails**, puis appuyez sur **Déconnecter**. Dissociez aussi l’appareil sur votre téléphone.

## Dissocier votre Machine dans WhatsApp

Sur votre téléphone, ouvrez Paramètres dans WhatsApp, puis Appareils connectés, touchez votre Machine et déconnectez-la.
