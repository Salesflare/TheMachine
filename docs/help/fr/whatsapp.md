---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil connecté. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c08fc559f5da2b4a
---
## Ce que WhatsApp lit

Vos discussions WhatsApp, comme sur un appareil connecté à WhatsApp sur votre téléphone, à l’image de WhatsApp sur un ordinateur. Quand vous connectez WhatsApp, l’application envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les 7 derniers jours de messages deviennent des tâches. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Une photo, un message vocal ou un fichier sans légende apparaît sous la forme de son type, par exemple « Photo », avec son icône. Les notifications de WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction apparaît sous la forme d’un petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quoi. Une réaction modifiée remplace l’ancienne, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure sur vos messages. Une coche grise indique que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches en surbrillance qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche.

Quand une personne est mentionnée dans un groupe, le message affiche « @ » et son nom, comme dans WhatsApp. Le nom renvoie à sa page si The Machine la connaît. Si aucun nom n’est enregistré, son numéro s’affiche.

Dans un groupe, les coches sont mises en surbrillance quand toutes les personnes dont le statut de lecture est connu ont lu le message. Ouvrir la discussion ici n’envoie pas de confirmation de lecture.

Les appels s’affichent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche et il n’y a pas de bouton d’appel.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, une photo de lettre ou de formulaire, une question à l’oral.

**Aussi dans les discussions perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon les paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe d’e-mail : elle est chiffrée lorsque la protection des messages est activée, et supprimée en même temps que le message. Son propre modèle lit ce que la photo montre et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. Formats JPEG, PNG et WebP jusqu’à 5 Mo. Les codes à usage unique figurant sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé juste après. La transcription utilise le service de reconnaissance vocale déjà associé à votre IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste affichée comme « Audio envoyé ».

La durée maximale est de 10 minutes et la taille maximale de 3 Mo, avec une limite de 200 par jour. Seules les notes vocales reçues après l’activation sont traitées. Si vous désactivez l’un des interrupteurs, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez l’option ensuite. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce qui peut être envoyé

Envoyez un texte ou un fichier de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un fichier depuis une tâche, vous pouvez l’ouvrir depuis le brouillon.

Quand vous écrivez dans une discussion, votre message est envoyé sans citation. Le brouillon d’une tâche cite son message d’origine uniquement si une autre personne a écrit dans la même discussion depuis. Le brouillon affiche alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer votre réponse. WhatsApp peut envoyer le message pendant que votre Machine lit de nouveaux messages. L’heure de la réponse s’affiche dès que WhatsApp la confirme.

Si une tâche vient d’un e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine trouve votre discussion existante avec cette personne et prépare un brouillon WhatsApp, que vous pouvez vérifier et envoyer. Elle ne crée jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. Lire les messages et envoyer occasionnellement une réponse que vous avez approuvée ne devrait pas poser de problème. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Survolez un message ou maintenez-le appuyé pour y réagir depuis votre WhatsApp connecté. Choisissez à nouveau le même emoji pour retirer votre réaction, ou choisissez-en un autre pour la remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, Connecter un appareil, puis scannez le QR code.
4. WhatsApp apparaît comme connecté en moins d’une minute. L’historique de vos discussions continue d’arriver ensuite, et sa fiche compte les messages pendant ce temps.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous faites la configuration sur votre téléphone, sans deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro, puis appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec son indicatif de pays, puis appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, Connecter un appareil, puis **Connecter avec un numéro de téléphone** et saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp vous est proposée. Il s’agit d’une version épinglée, vérifiée à l’aide de sa somme de contrôle ([code source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, l’appareil apparaît sous le nom The Machine. Une Machine déjà connectée conserve son ancien nom jusqu’à ce que vous la reconnectiez.

Si WhatsApp déconnecte votre Machine, sa fiche affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et reconnectez-la : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Connecter avec un numéro de téléphone**. La connexion se fait au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour maintenir WhatsApp synchronisé, il est mis en pause pendant la connexion, puis redémarre ensuite.

Si WhatsApp tarde à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes dans votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la discussion et les informations sur la discussion affichent la photo d’un groupe si WhatsApp vous y donne accès. Sinon, les initiales du groupe s’affichent. Rien n’est envoyé à la personne ni au groupe.

Si une personne masque sa photo aux personnes qu’elle n’a pas enregistrées, ses initiales s’affichent jusqu’à ce qu’elle enregistre votre numéro. Tant que vous continuez à discuter, sa photo est recherchée de nouveau tous les quelques jours.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur la page de configuration. Votre Machine se déconnecte et supprime les données conservées pour WhatsApp.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp et **Détails**, puis appuyez sur **Déconnecter**. Déconnectez aussi WhatsApp sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, touchez votre Machine, puis déconnectez-la.
