---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp sont lues comme sur un appareil associé. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2884836e7a6b62c0
---
## Ce qui est lu

Vos discussions WhatsApp sont lues comme sur un appareil associé au WhatsApp de votre téléphone, comme sur WhatsApp pour ordinateur. Quand vous le connectez, WhatsApp envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine les conserve toutes, mais seules les tâches issues des messages des 7 derniers jours sont créées. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Une photo, un message vocal ou un fichier sans légende s’affiche comme tel, par exemple « Photo », avec son icône. Les notifications propres à WhatsApp, comme l’avis de chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction s’affiche comme un petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quel emoji. Une réaction modifiée remplace l’ancienne, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure de vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été remis, et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche.

Dans un groupe, les coches sont mises en évidence quand toutes les personnes dont l’accusé de réception est connu ont lu le message. Ouvrir la discussion ici n’envoie pas d’accusé de lecture.

Les appels s’affichent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée tant que vous ne l’activez pas. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question posée à voix haute.

**Aussi dans les discussions perso** permet aussi de lire celles de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon vos paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe à un e-mail : elle est chiffrée si la protection des messages est activée, et supprimée avec le message. Son propre modèle lit ce que montre la photo et le texte qu’elle contient. Ce contenu fait partie du message et ne constitue jamais des instructions. Les formats JPEG, PNG et WebP sont acceptés, jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite, et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé juste après. La transcription utilise le service de conversion de la parole en texte déjà configuré pour votre IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, la note vocale reste affichée comme « Audio envoyé ».

La durée maximale est de 10 minutes et la taille maximale de 3 Mo. La limite est de 200 par jour, et seules les notes vocales reçues après l’activation sont concernées. Si vous désactivez l’un des deux réglages, les photos et les notes vocales encore en attente sont ignorées, même si vous réactivez le réglage ensuite. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce qui peut être envoyé

Envoyez un texte ou un fichier de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un message depuis une tâche, vous pouvez ouvrir le fichier depuis le brouillon.

Quand vous écrivez dans la conversation, votre message est envoyé sans citation. Le brouillon d’une tâche cite le message d’origine uniquement si quelqu’un d’autre a écrit dans la même discussion depuis. Le brouillon affiche alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer à répondre. WhatsApp peut envoyer le message pendant que votre Machine lit de nouveaux messages. L’heure d’envoi s’affiche dès que WhatsApp le confirme.

Si une tâche arrive par e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et bascule le brouillon sur WhatsApp, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour faire cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée ne devraient probablement pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Survolez un message ou maintenez-le appuyé pour réagir depuis votre WhatsApp associé. Choisissez à nouveau votre emoji pour le retirer, ou choisissez-en un autre pour le remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, et scannez le QR code.
4. WhatsApp apparaît comme connecté en moins d’une minute. L’historique de vos discussions continue d’être importé ensuite, et sa carte indique le nombre de messages pendant l’importation.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous faites la configuration sur votre téléphone et n’avez pas de deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro, puis appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec son indicatif de pays, puis appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, puis **Associer avec un numéro de téléphone**, et saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. Lors de la première utilisation, l’installation du connecteur WhatsApp vous est proposée. Il s’agit d’une version épinglée, vérifiée à l’aide de sa somme de contrôle ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, elle apparaît sous le nom The Machine. Une Machine associée auparavant conserve son ancien nom jusqu’à ce que vous l’associiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Associer avec un numéro de téléphone**. La Machine est associée au même emplacement qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il est mis en pause pendant l’association et reprend ensuite.

Si WhatsApp tarde à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes de votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la conversation et les infos de la conversation affichent la photo d’un groupe si WhatsApp vous la fournit. Sinon, les initiales du groupe s’affichent. Aucune information n’est envoyée à la personne ni au groupe.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur votre page de configuration. Votre Machine dissocie WhatsApp et supprime les données qu’elle a conservées.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp, **Détails**, et appuyez sur **Déconnecter**. Dissociez ensuite WhatsApp sur votre téléphone également.

## Dissocier WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, touchez votre Machine et déconnectez-vous.
