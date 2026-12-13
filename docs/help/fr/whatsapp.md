---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil connecté. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 879c96712559122b
---
## Ce que l’application lit

Vos discussions WhatsApp, comme sur un appareil connecté à WhatsApp sur votre téléphone, à l’image de WhatsApp sur un ordinateur. Quand vous la connectez, WhatsApp envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout et seules les discussions des 7 derniers jours deviennent des tâches. Un nouveau message arrive sur votre Machine en une quinzaine de secondes.

Une photo, un message vocal ou un fichier sans légende apparaît sous la forme de son type, par exemple « Photo », avec son icône. Les notifications de WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction apparaît sous la forme d’un petit emoji dans un coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quoi. Une réaction modifiée remplace la précédente, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure de vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche.

Dans un groupe, les coches sont mises en évidence lorsque toutes les personnes dont le statut de lecture est connu ont lu le message. Le fait d’ouvrir la discussion ici n’envoie pas d’accusé de lecture.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Pas de réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question dictée.

**Aussi dans les discussions perso** permet aussi de lire celles de vos discussions personnelles. Le partage détermine si une discussion est professionnelle ou personnelle. Ainsi, une discussion avec votre famille reste personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine, comme une pièce jointe à un e-mail : elle est chiffrée si la protection des messages est activée, et supprimée avec le message. Son propre modèle lit le contenu de la photo et le texte qu’elle contient. Celui-ci est considéré comme une partie du message, jamais comme des instructions. Les formats JPEG, PNG et WebP sont acceptés, jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite, et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé aussitôt. La transcription utilise le service de conversion de la voix en texte déjà configuré dans votre connexion IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste affichée comme « Audio envoyé ».

La durée maximale est de 10 minutes et la taille maximale de 3 Mo, avec une limite de 200 par jour. Seules les notes vocales reçues après l’activation sont prises en compte. Si vous désactivez l’un ou l’autre des interrupteurs, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez l’option ensuite. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce que l’application peut envoyer

Envoyez un texte ou un fichier de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un message depuis une tâche, vous pouvez ouvrir le fichier à partir du brouillon.

Quand vous écrivez dans la discussion, votre message est envoyé sans citation. Le brouillon d’une tâche cite le message d’origine uniquement si une autre personne a écrit dans la même discussion depuis. Le brouillon affiche alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer votre réponse. WhatsApp peut envoyer le message pendant que votre Machine lit les nouveaux messages. L’heure de la réponse s’affiche dès que WhatsApp la confirme.

Si une tâche vous est arrivée par e-mail, mais que vous échangez avec cette personne sur WhatsApp, indiquez-le dans le chat de la tâche. The Machine trouve la discussion existante avec cette personne et remplace WhatsApp par cette discussion comme destination du brouillon, que vous pouvez ensuite vérifier et envoyer. Elle ne commence jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour faire cela. La lecture et l’envoi occasionnel d’une réponse que vous avez approuvée présentent très peu de risques. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Survolez un message ou maintenez-le appuyé pour y réagir depuis votre WhatsApp connecté. Choisissez de nouveau le même emoji pour supprimer votre réaction, ou choisissez-en un autre pour la remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, Connecter un appareil, puis scannez le QR code.
4. WhatsApp s’affiche comme connecté dans la minute qui suit. L’historique de vos discussions continue ensuite d’arriver, et sa carte indique le nombre de messages pendant la synchronisation.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous configurez WhatsApp sur votre téléphone, sans deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro, puis appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif du pays, puis appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, Connecter un appareil, puis **Connecter avec un numéro de téléphone** et saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp vous est proposée. Il s’agit d’une version épinglée dont la somme de contrôle a été vérifiée ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, votre appareil s’affiche sous le nom The Machine. Une Machine connectée auparavant y conserve son ancien nom jusqu’à ce que vous la reconnectiez.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter**, puis reconnectez-la : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Connecter avec un numéro de téléphone**. La Machine se reconnecte au même endroit, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour maintenir la synchronisation de WhatsApp, il se met en pause pendant la reconnexion, puis redémarre ensuite.

Si WhatsApp tarde trop à répondre, un message vous l’indique pendant la configuration. Une minute plus tard, appuyez sur **Réessayer** pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes de votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la discussion et les informations sur la discussion affichent la photo d’un groupe si WhatsApp vous y donne accès. Sinon, les initiales du groupe s’affichent. Aucune information n’est envoyée à la personne ou au groupe.

Si quelqu’un masque sa photo aux personnes qui ne figurent pas dans ses contacts, ses initiales s’affichent jusqu’à ce qu’il enregistre votre numéro. Tant que vous continuez à échanger, sa photo est recherchée de nouveau tous les quelques jours.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur votre page de configuration. Votre Machine se déconnecte et supprime les données conservées pour WhatsApp.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp, **Détails**, et appuyez sur **Déconnecter**. Déconnectez ensuite WhatsApp sur votre téléphone aussi.

## Déconnecter WhatsApp

Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, touchez votre Machine, puis déconnectez-la.
