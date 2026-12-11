---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil associé. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 91091da39132d38c
---
## Ce que The Machine lit

Vos discussions WhatsApp, comme sur un appareil associé au WhatsApp de votre téléphone, à la manière de WhatsApp sur ordinateur. Lorsque vous connectez WhatsApp, l’application envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les tâches issues des messages des 7 derniers jours sont créées. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Une photo, un message vocal ou un fichier sans légende apparaît sous la forme de son contenu, par exemple « Photo », avec son icône. Les notifications WhatsApp, comme celles sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction apparaît sous la forme d’un petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quel emoji. Si une réaction est modifiée, elle remplace l’ancienne. Si elle est retirée, elle disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure sur vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches en couleur qu’il a été lu.

Dans un groupe, les coches changent de couleur une fois que toutes les personnes dont l’accusé de lecture est connu ont lu le message. Sans accusé de lecture, les coches restent grises. Ouvrir la conversation ici n’envoie pas d’accusé de lecture.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée tant que vous ne l’activez pas. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, une photo de lettre ou de formulaire, ou une question orale.

**Aussi dans les discussions perso** permet aussi de lire celles de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon les paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine, comme une pièce jointe à un e-mail : elle est chiffrée lorsque la protection des messages est activée, puis supprimée lorsque le message l’est. Son propre modèle lit le contenu de la photo et le texte qui s’y trouve. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. Formats JPEG, PNG et WebP, jusqu’à 5 Mo. Les codes à usage unique présents dans une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé immédiatement après. La transcription utilise le service de conversion de la parole en texte déjà disponible via votre connexion IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, la note vocale reste affichée comme « Audio envoyé ».

Jusqu’à 10 minutes et 3 Mo, et 200 par jour. Seules les notes vocales reçues après l’activation sont prises en charge. Si vous désactivez l’un ou l’autre des interrupteurs, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez ensuite l’option. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce que The Machine peut envoyer

Un texte ou un fichier avec une légende facultative, dans une discussion existante, uniquement après votre approbation dans la tâche. Avant l’envoi, la tâche affiche le fichier, que vous pouvez ouvrir. La taille du fichier peut atteindre 18 Mo. Une réponse au message WhatsApp à l’origine d’une tâche cite ce message si d’autres messages ont été envoyés depuis, ou si la discussion est un groupe. Le brouillon indique **En réponse**.

Si une tâche provient d’un e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et prépare le brouillon dans WhatsApp pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée présentent très peu de risques. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, et scannez le QR code.
4. WhatsApp apparaît comme connecté en moins d’une minute. L’historique de vos discussions continue d’être transféré après cela, et la fiche indique le nombre de messages reçus pendant le transfert.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où le processus s’est arrêté.

Vous configurez WhatsApp sur votre téléphone et n’avez pas de deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif du pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, puis **Se connecter avec un numéro de téléphone**, et saisissez le code.

Vous pouvez aussi exécuter `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, The Machine vous propose d’installer le connecteur WhatsApp, une version verrouillée et vérifiée à l’aide de sa somme de contrôle ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, l’appareil apparaît sous le nom The Machine. Une Machine associée auparavant conserve son ancien nom tant que vous ne l’associez pas à nouveau.

Si WhatsApp déconnecte votre Machine, sa fiche indique **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Se connecter avec un numéro de téléphone**. La connexion se fait au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, celui-ci s’interrompt pendant l’association et redémarre ensuite.

Si WhatsApp met trop de temps à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes de votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la conversation et les informations de la conversation affichent la photo d’un groupe si WhatsApp la met à votre disposition. Sinon, ils affichent les initiales du groupe. Rien n’est envoyé à la personne ou au groupe.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur votre page de configuration. Votre Machine se dissocie elle-même et supprime les données WhatsApp qu’elle avait conservées.
- Sur votre propre ordinateur : ouvrez WhatsApp dans **Connexions**, puis **Détails**, et appuyez sur **Déconnecter**. Dissociez aussi WhatsApp sur votre téléphone.

## Dissocier WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, touchez votre Machine et déconnectez-la.
