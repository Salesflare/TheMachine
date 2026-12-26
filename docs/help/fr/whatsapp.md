---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp sont lues comme sur un appareil associé. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 8549be5d91b5a0dc
---
## Ce que The Machine lit

Vos discussions WhatsApp, comme sur un appareil associé au WhatsApp de votre téléphone, à l’image de WhatsApp sur un ordinateur. Lorsque vous le connectez, WhatsApp envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les tâches des messages des 7 derniers jours sont créées. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Une photo, un message vocal ou un fichier sans légende s’affiche selon son type, par exemple « Photo », avec son icône. Les notifications de WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, n’ont pas de texte et sont ignorées.

Une photo ou une vidéo envoyée en HD compte comme un seul message, comme dans WhatsApp, et une photo s’affiche dans sa version haute résolution. Une ancienne photo HD peut toutefois s’afficher deux fois. Après avoir été affichées toutes les deux, elles ne forment plus qu’une seule photo à la prochaine ouverture de la discussion.

Une réaction s’affiche sous la forme d’un petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quel emoji. Une réaction modifiée remplace l’ancienne, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure de vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches en surbrillance qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche.

Quand une personne est mentionnée dans un groupe, le message affiche « @ » et son nom, comme dans WhatsApp, et renvoie vers sa page si The Machine la connaît. Si aucun nom n’est enregistré, son numéro s’affiche.

Dans un groupe, les coches sont mises en surbrillance quand toutes les personnes dont le statut de lecture est connu ont lu le message. Ouvrir la discussion ici n’envoie pas de confirmation de lecture.

Les appels s’affichent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette fonction est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question à l’oral.

**Aussi dans les discussions perso** permet aussi de lire celles de vos discussions personnelles. Le partage détermine si une discussion est professionnelle ou personnelle. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe à un e-mail : elle est chiffrée si la protection des messages est activée, puis supprimée avec son message. Son propre modèle analyse ce que montre la photo et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. Formats JPEG, PNG et WebP jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

Les photos des discussions exclues ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite : le message affiche sa durée, **Transcription** et le texte prononcé. Seul le texte est conservé, chiffré comme le message. L’audio est supprimé aussitôt. La transcription utilise le service de conversion de la parole en texte déjà associé à votre IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste indiquée comme « Audio envoyé ».

Si The Machine n’utilise plus OpenClaw, la transcription est effectuée par le modèle de conversion de la parole en texte que vous avez configuré. Si vous n’en avez pas, votre Machine transcrit elle-même la note et l’enregistrement ne la quitte jamais.

Avec l’IA incluse, vos notes vocales sont envoyées à Microsoft Azure OpenAI pour être transcrites, comme le texte de vos messages. Elles sont prises en compte dans votre consommation mensuelle, jusqu’à un quart de celle-ci. Les requêtes peuvent aussi être traitées en dehors de l’UE.

Les notes vocales peuvent durer jusqu’à 10 minutes et peser jusqu’à 3 Mo, avec une limite de 200 par jour. Seules les notes vocales reçues après l’activation sont concernées. Si vous désactivez l’un ou l’autre des interrupteurs, les photos et notes vocales encore en attente sont supprimées, même si vous réactivez ensuite la fonction. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce qu’elle peut envoyer

Envoyez un texte ou un fichier unique de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un fichier depuis une tâche, vous pouvez l’ouvrir depuis le brouillon.

Quand vous écrivez dans la discussion, votre message ne cite aucun autre message. Un brouillon de tâche ne cite son message d’origine que si une autre personne a écrit dans la même discussion depuis. Le brouillon indique alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer à répondre. WhatsApp peut envoyer votre réponse pendant que votre Machine lit de nouveaux messages. L’heure de la réponse s’affiche dès que WhatsApp en confirme l’envoi.

Pour mentionner une personne dans un groupe, saisissez **@** et choisissez-la dans la liste des membres du groupe, ou continuez à écrire pour filtrer la liste. Utilisez les touches fléchées puis Entrée ou Tab, ou touchez un nom. Le nom est mis en surbrillance dans votre message. Appuyez sur Retour arrière pour le supprimer entièrement. À l’envoi, la personne reçoit une véritable mention, comme si vous l’aviez faite sur votre téléphone. Les mentions ajoutées par The Machine dans un brouillon fonctionnent de la même manière.

La liste affiche les membres du groupe que WhatsApp répertorie sur votre Machine. Si deux membres portent le même nom, aucun des deux ne s’affiche. Une mention dans la légende d’un fichier est envoyée sous forme de texte brut.

Si une tâche vient d’un e-mail, mais que vous échangez avec la personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et prépare la réponse sur WhatsApp, pour que vous puissiez la vérifier et l’envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée présentent très peu de risques. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Survolez un message ou maintenez-le appuyé pour y ajouter une réaction depuis votre WhatsApp associé. Choisissez à nouveau votre emoji pour le retirer, ou choisissez-en un autre pour le remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Associer un appareil, et scannez le QR code.
4. WhatsApp s’affiche comme connecté en moins d’une minute. L’historique de vos discussions continue ensuite d’arriver, et sa carte indique le nombre de messages reçus pendant la synchronisation.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où la connexion s’est interrompue.

Vous configurez WhatsApp sur votre téléphone, sans deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera alors ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec son indicatif de pays, puis appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Associer un appareil, puis **Associer avec un numéro de téléphone**, et saisissez le code.

Vous pouvez aussi exécuter `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, le connecteur WhatsApp vous propose de s’installer. Il s’agit d’une version épinglée, vérifiée à l’aide de sa somme de contrôle ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, elle apparaît sous le nom The Machine. Une Machine déjà associée conserve son ancien nom jusqu’à ce que vous l’associiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa carte indique **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Associer avec un numéro de téléphone**. La Machine est associée au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, celui-ci se met en pause pendant l’association et redémarre ensuite.

Si WhatsApp tarde trop à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes de votre Graph et des groupes actifs, dans la limite de 50 par jour au total. Les photos sont conservées sur votre Machine. La boîte de réception, l’en-tête de la discussion et les infos de la discussion affichent la photo d’un groupe si WhatsApp vous la rend accessible. Sinon, les initiales du groupe s’affichent. Aucune information n’est envoyée à la personne ou au groupe.

Si une personne masque sa photo aux personnes qu’elle n’a pas enregistrées, ses initiales s’affichent jusqu’à ce qu’elle enregistre votre numéro. Tant que vous continuez à discuter, sa photo est recherchée à nouveau tous les quelques jours.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur votre page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle avait conservées.
- Sur votre propre ordinateur : ouvrez WhatsApp dans **Connexions**, puis **Détails**, et appuyez sur **Déconnecter**. Déconnectez aussi WhatsApp sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés. Touchez votre Machine et déconnectez-la.
