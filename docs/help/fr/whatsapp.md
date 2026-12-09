---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil associé. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 246ba1dfd860d644
---
## Ce qui est lu

Vos discussions WhatsApp, comme sur un appareil associé au WhatsApp de votre téléphone, à l’image de WhatsApp sur ordinateur. Lorsque vous le connectez, WhatsApp envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine les conserve toutes, mais seules les messages des 7 derniers jours deviennent des tâches. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Une photo, un message vocal ou un fichier sans légende s’affiche sous la forme de son contenu, par exemple « Photo », avec son icône. Les notifications propres à WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction s’affiche sous la forme d’un petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quoi. Une réaction modifiée remplace la précédente, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Les appels s’affichent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Pas de réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche et il n’y a pas de bouton d’appel.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, une photo de lettre ou de formulaire, ou une question orale.

**Aussi dans les discussions perso** permet aussi de lire celles de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon les règles de partage. Ainsi, une discussion avec votre famille reste personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe d’e-mail : elle est chiffrée lorsque la protection des messages est activée et supprimée avec le message. Son propre modèle analyse ce que montre la photo et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. JPEG, PNG et WebP jusqu’à 5 MB. Les codes à usage unique figurant sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé juste après. La transcription utilise le service de reconnaissance vocale déjà fourni par votre connexion IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces accès, une note vocale reste affichée comme « Audio envoyé ».

Jusqu’à 10 minutes et 3 MB, 200 par jour, uniquement pour les notes vocales reçues après l’activation. Si vous désactivez l’un des deux réglages, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez le réglage ensuite. Les codes à usage unique qui s’y trouvent sont ignorés.

## Ce qui peut être envoyé

Un texte ou un fichier, avec une légende facultative, dans une discussion existante, uniquement après votre approbation de la tâche. Avant l’envoi, la tâche affiche le fichier et vous pouvez l’ouvrir. La taille maximale d’un fichier est de 18 MB. Lorsqu’une réponse à un message WhatsApp à l’origine d’une tâche fait référence à ce message, parce qu’un autre message a suivi ou parce qu’il s’agit d’un groupe, le brouillon affiche **En réponse**.

Si une tâche est arrivée par e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve la discussion existante avec cette personne et bascule le brouillon vers WhatsApp, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse approuvée ne risquent quasiment pas de poser problème. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, et scannez le QR code.
4. WhatsApp s’affiche comme connecté en moins d’une minute. L’historique de vos discussions continue d’être importé ensuite, et sa carte indique le nombre de messages reçus pendant l’opération.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où le processus s’est arrêté.

Vous configurez WhatsApp sur votre téléphone sans avoir de deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera alors ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec son indicatif de pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, puis **Lier avec un numéro de téléphone**, et saisissez le code.

Vous pouvez aussi exécuter `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp vous est proposée. Il s’agit d’une version figée dont la somme de contrôle a été vérifiée ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, l’appareil apparaît sous le nom The Machine. Une Machine déjà associée conserve son ancien nom jusqu’à ce que vous l’associiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Lier avec un numéro de téléphone**. La Machine est associée au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il est mis en pause pendant l’association et redémarre ensuite.

Si WhatsApp tarde trop à répondre, un message vous l’indique pendant la configuration. Attendez une minute, puis appuyez sur **Réessayer** pour obtenir un nouveau code.

## Photos de profil

The Machine demande à WhatsApp les photos de profil des personnes de votre Graph qui n’en ont pas, dans la limite de 50 par jour, au moyen de la synchronisation qui maintient WhatsApp à jour. Aucun message ne leur est envoyé. Les personnes qui vous cachent leur photo n’en auront toujours pas.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur votre page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle conservait.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp, **Détails** et **Déconnecter**. Déconnectez ensuite WhatsApp sur votre téléphone également.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-la.
