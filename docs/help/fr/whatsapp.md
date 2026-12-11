---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, consultées comme sur un appareil associé. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f578507aefb6efc7
---
## Ce que The Machine lit

Vos discussions WhatsApp, comme sur un appareil associé au WhatsApp de votre téléphone, à l’image de WhatsApp sur un ordinateur. Quand vous connectez WhatsApp, l’application envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine les conserve toutes, mais seules les tâches issues des messages des 7 derniers jours sont créées. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Une photo, un message vocal ou un fichier sans légende apparaît sous son type, par exemple « Photo », avec son icône. Les notifications de WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction apparaît sous forme de petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quel emoji. Si une réaction est modifiée, elle remplace l’ancienne. Si elle est retirée, elle disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la Boîte de réception et la fenêtre de réponse, regardez à côté de l’heure de vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches en surbrillance qu’il a été lu. Si le statut est inconnu, seule l’heure apparaît.

Dans un groupe, les coches sont mises en surbrillance lorsque toutes les personnes dont l’accusé de réception est connu ont lu le message. Ouvrir la conversation ici n’envoie pas d’accusé de lecture.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange, ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lit alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question posée à voix haute.

L’option **Aussi dans les discussions perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Le partage détermine si une discussion est professionnelle ou personnelle. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine, comme une pièce jointe à un e-mail : elle est chiffrée lorsque la protection des messages est activée et supprimée avec le message. Son propre modèle analyse ce que montre la photo et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. Les formats JPEG, PNG et WebP sont pris en charge jusqu’à 5 Mo. Tout code à usage unique figurant sur une photo est ignoré.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite, et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé aussitôt. La transcription utilise le service de conversion de la parole en texte déjà disponible avec votre connexion d’IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, la note vocale reste « Audio envoyé ».

Les notes vocales peuvent durer jusqu’à 10 minutes et peser jusqu’à 3 Mo, avec une limite de 200 par jour. Seules celles reçues après l’activation de l’option sont prises en compte. Si vous désactivez l’un des deux réglages, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez l’option. Tout code à usage unique qu’elles contiennent est ignoré.

## Ce que The Machine peut envoyer

Un texte ou un fichier avec une légende facultative, dans une discussion existante et uniquement après votre approbation dans la tâche. Avant l’envoi, la tâche affiche le fichier et vous pouvez l’ouvrir. La taille maximale d’un fichier est de 18 Mo. Si une tâche provient d’un message WhatsApp et que vous y répondez après l’arrivée d’autres messages ou dans un groupe, la réponse cite le message d’origine. Le brouillon indique **En réponse**.

Dans la Boîte de réception, appuyez sur **Envoyer** pour commencer votre réponse. WhatsApp peut envoyer des messages pendant que votre Machine lit les nouveaux messages. L’heure de la réponse s’affiche dès que WhatsApp confirme son envoi.

Si une tâche vous est parvenue par e-mail, mais que vous échangez avec cette personne sur WhatsApp, indiquez-le dans le chat de la tâche. The Machine retrouve la discussion existante et bascule le brouillon sur WhatsApp. Vous pouvez alors le vérifier et l’envoyer. The Machine ne crée jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse approuvée présentent très peu de risques. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Connecter un appareil. Scannez le QR code.
4. WhatsApp apparaît comme connecté au bout d’une minute. L’historique de vos discussions continue ensuite d’arriver, et la carte WhatsApp indique le nombre de messages reçus pendant ce temps.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous configurez WhatsApp sur votre téléphone, sans deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro, puis appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite de saisir ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, sélectionnez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif de votre pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Connecter un appareil. Appuyez ensuite sur **Lier avec un numéro de téléphone** et saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, The Machine vous propose d’installer le connecteur WhatsApp, une version figée dont l’empreinte a été vérifiée ([code source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, l’appareil apparaît sous le nom The Machine. Une Machine associée auparavant conserve son ancien nom jusqu’à ce que vous l’associiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Lier avec un numéro de téléphone**. La connexion se fait au même emplacement qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il se met en pause pendant l’association et reprend ensuite.

Si WhatsApp tarde à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes de votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La Boîte de réception, l’en-tête de la conversation et les informations sur la conversation affichent la photo d’un groupe si WhatsApp vous y donne accès. Sinon, les initiales du groupe s’affichent. Rien n’est envoyé à la personne ni au groupe.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp dans votre page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle a conservées.
- Sur votre propre ordinateur : ouvrez WhatsApp dans **Connexions**, puis **Détails**, et appuyez sur **Déconnecter**. Déconnectez aussi WhatsApp de votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-la.
