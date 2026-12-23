---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp sont lues comme sur un appareil associé. Les réponses sont envoyées seulement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f2f0ede5e9f022d6
---
## Ce que la Machine lit

Vos discussions WhatsApp, comme sur un appareil associé au WhatsApp de votre téléphone, à l’image de WhatsApp sur un ordinateur. Quand vous connectez WhatsApp, l’application envoie aussi vos anciennes discussions, parfois des années d’historique. Votre Machine les conserve toutes, mais seules les tâches issues des messages des 7 derniers jours sont créées. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Une photo, un message vocal ou un fichier sans légende apparaît sous forme d’élément, comme « Photo », avec son icône. Les notifications WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, n’ont pas de texte et sont ignorées.

Une réaction apparaît sous forme de petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quel emoji. Une réaction modifiée remplace l’ancienne, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure sur vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été remis, et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure apparaît.

Quand une personne est mentionnée dans un groupe, le message affiche « @ » suivi de son nom, comme dans WhatsApp, et renvoie à sa page si The Machine la connaît. Si aucun nom n’est enregistré, son numéro s’affiche.

Dans un groupe, les coches sont mises en évidence une fois que toutes les personnes dont le statut de lecture est connu ont lu le message. Ouvrir la conversation ici n’envoie pas de confirmation de lecture.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 sec », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question orale.

L’option **Aussi dans les discussions perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Le partage détermine si une discussion est professionnelle ou personnelle. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe d’e-mail : elle est chiffrée si la protection des messages est activée, puis supprimée avec le message. Son propre modèle lit le contenu de la photo et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. JPEG, PNG et WebP jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite : le message indique sa durée, **Transcription** et le texte prononcé. Seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé immédiatement après. La transcription utilise le service de conversion de la parole en texte déjà disponible avec votre connexion d’IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans aucun de ces services, une note vocale reste indiquée comme « Audio envoyé ».

Avec l’IA incluse, vos notes vocales sont transcrites par Microsoft Azure OpenAI, comme le texte de vos messages. Elles comptent dans votre utilisation mensuelle, jusqu’à un quart de celle-ci. Les requêtes peuvent aussi être traitées hors de l’UE.

La durée maximale est de 10 minutes et la taille maximale de 3 Mo, avec une limite de 200 par jour. Seules les notes vocales reçues après l’activation sont concernées. Si vous désactivez l’un ou l’autre des deux réglages, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez le réglage ensuite. Les codes à usage unique présents dans une note vocale sont ignorés.

## Ce qu’elle peut envoyer

Envoyez un texte ou un fichier de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un fichier depuis une tâche, vous pouvez l’ouvrir depuis le brouillon.

Quand vous écrivez dans la conversation, votre message est envoyé sans citation. Un brouillon de tâche cite le message d’origine uniquement si une autre personne a écrit dans la même discussion depuis. Le brouillon indique alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer à répondre. WhatsApp peut envoyer la réponse pendant que votre Machine lit de nouveaux messages. L’heure d’envoi apparaît dès que WhatsApp confirme l’envoi.

Pour mentionner une personne dans un groupe, saisissez **@**, puis sélectionnez-la dans la liste des membres du groupe, ou continuez à taper pour filtrer la liste. Utilisez les flèches et Entrée ou Tab, ou touchez un nom. Le nom est mis en évidence dans votre message, et la touche Retour arrière le supprime en entier. À l’envoi, la personne reçoit une véritable mention, comme si elle venait de votre téléphone. Un brouillon rédigé par The Machine mentionne les membres de la même façon.

La liste affiche les membres du groupe indiqués par WhatsApp sur votre Machine. Si deux membres ont le même nom, aucun des deux n’apparaît. Une mention dans la légende d’un fichier est envoyée sous forme de texte brut.

Si une tâche vient d’un e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine trouve votre discussion existante avec cette personne et remplace WhatsApp par le canal du brouillon, pour que vous puissiez le vérifier et l’envoyer. Elle ne crée jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée présentent très peu de risques. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Survolez un message ou maintenez le doigt dessus pour y ajouter une réaction depuis votre WhatsApp associé. Sélectionnez de nouveau le même emoji pour le retirer, ou choisissez-en un autre pour le remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Connecter un appareil, et scannez le QR code.
4. WhatsApp apparaît comme connecté au bout d’une minute. L’historique de vos discussions continue d’arriver ensuite, et sa carte affiche le nombre de messages reçus pendant ce temps.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous configurez WhatsApp sur votre téléphone, sans deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro, puis appuyez sur **Obtenir un code**. WhatsApp vous demandera alors ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, sélectionnez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif du pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, puis **Associer avec un numéro de téléphone plutôt**, et saisissez le code.

Vous pouvez aussi exécuter `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp vous est proposée. Il s’agit d’une version verrouillée, vérifiée à l’aide de sa somme de contrôle ([source](https://github.com/Salesflare/wacli)).

Dans la liste Appareils connectés, l’appareil apparaît sous le nom The Machine. Une Machine associée auparavant garde son ancien nom jusqu’à ce que vous l’associiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Associer avec un numéro de téléphone plutôt**. La reconnexion se fait au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il se met en pause pendant l’association et reprend ensuite.

Si WhatsApp tarde trop à répondre, un message vous l’indique lors de la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes de votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la conversation et les informations sur la conversation affichent la photo d’un groupe si WhatsApp vous la rend disponible. Sinon, les initiales du groupe s’affichent. Rien n’est envoyé à la personne ni au groupe.

Si une personne masque sa photo aux personnes qu’elle n’a pas enregistrées, ses initiales s’affichent jusqu’à ce qu’elle enregistre votre numéro. Tant que vous continuez à discuter avec elle, sa photo est recherchée de nouveau tous les quelques jours.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp, sur la page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle a conservées.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez WhatsApp, puis **Détails** et **Déconnecter**. Déconnectez aussi WhatsApp sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-la.
