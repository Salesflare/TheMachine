---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil connecté. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c764b00eed020d94
---
## Ce que l’application lit

Vos discussions WhatsApp sont lues comme sur un appareil connecté à WhatsApp sur votre téléphone, comme WhatsApp sur un ordinateur. Quand vous la connectez, WhatsApp envoie aussi vos anciennes discussions, parfois des années d’historique. Votre Machine conserve tout, mais seules les tâches issues des messages des 7 derniers jours sont créées. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Une photo, un message vocal ou un fichier sans légende apparaît sous sa forme, par exemple « Photo », avec son icône. Les avis de WhatsApp, comme l’avis de chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorés.

Une réaction apparaît sous forme de petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quoi. Une réaction modifiée remplace l’ancienne, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure affichée sur vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche.

Quand une personne est mentionnée dans un groupe, le message affiche « @ » et son nom, comme dans WhatsApp, et renvoie vers sa fiche si The Machine la connaît. Si aucun nom n’est enregistré, son numéro s’affiche.

Dans un groupe, les coches sont mises en évidence quand toutes les personnes dont le statut de lecture est connu ont lu le message. Ouvrir la conversation ici n’envoie pas de confirmation de lecture.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lit alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question orale.

L’option **Aussi dans les discussions perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon les paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une fois et la conserve sur votre Machine, comme une pièce jointe à un e-mail : elle est chiffrée si la protection des messages est activée, et supprimée avec le message correspondant. Son propre modèle lit ce que montre la photo et le texte qu’elle contient. Ces éléments sont traités comme une partie du message, jamais comme des instructions. Formats acceptés : JPEG, PNG et WebP jusqu’à 5 Mo. Les codes à usage unique présents dans une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite : le message affiche sa durée, **Transcription** et le texte prononcé. Seul le texte est conservé, chiffré comme le message. L’audio est supprimé juste après. La transcription utilise le service de conversion de la parole en texte déjà configuré pour votre connexion IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste affichée comme « Audio envoyé ».

Si The Machine n’utilise plus OpenClaw, la transcription est effectuée par un modèle de conversion de la parole en texte que vous avez configuré. Si vous n’en avez pas, votre Machine transcrit elle-même la note vocale, sans que l’enregistrement la quitte.

Avec l’IA incluse, vos notes vocales sont envoyées à Microsoft Azure OpenAI pour être transcrites, comme le texte de vos messages. Elles comptent dans votre utilisation mensuelle, jusqu’à un quart de celle-ci. Les requêtes peuvent aussi être traitées en dehors de l’UE.

Les notes vocales peuvent durer jusqu’à 10 minutes et peser jusqu’à 3 Mo. La limite est de 200 par jour. Seules les notes vocales reçues après l’activation sont prises en compte. Si vous désactivez l’un ou l’autre des interrupteurs, les photos et les notes vocales en attente sont supprimées, même si vous réactivez l’option ensuite. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce qu’elle peut envoyer

Envoyez un texte ou un fichier de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un fichier depuis une tâche, vous pouvez l’ouvrir depuis le brouillon.

Quand vous écrivez dans la conversation, votre message ne cite aucun message. Un brouillon de tâche cite le message d’origine uniquement si une autre personne a écrit dans la même discussion depuis. Le brouillon affiche alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer la réponse. WhatsApp peut envoyer le message pendant que votre Machine lit les nouveaux messages. L’heure de la réponse s’affiche quand WhatsApp confirme son envoi.

Pour mentionner une personne dans un groupe, saisissez **@** et choisissez-la dans la liste des membres du groupe, ou continuez à écrire pour filtrer la liste. Utilisez les touches fléchées, puis Entrée ou Tabulation, ou touchez un nom. Le nom est mis en évidence dans votre message. Appuyez sur Retour arrière pour le supprimer entièrement. À l’envoi, la personne reçoit une véritable mention, comme si vous l’aviez faite depuis votre téléphone. Les brouillons rédigés par The Machine mentionnent les membres de la même façon.

La liste affiche les membres du groupe que WhatsApp présente sur votre Machine. Si deux membres ont le même nom, aucun des deux ne s’affiche. Une mention dans la légende d’un fichier est envoyée comme texte brut.

Si une tâche reçue par e-mail concerne une personne avec qui vous discutez sur WhatsApp, dites-le dans le chat de la tâche. The Machine trouve la discussion existante avec cette personne et prépare la réponse sur WhatsApp, pour que vous puissiez la vérifier et l’envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse approuvée ne devraient pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Survolez un message ou maintenez-le appuyé pour y ajouter une réaction depuis votre WhatsApp connecté. Choisissez à nouveau le même emoji pour le supprimer, ou choisissez-en un autre pour le remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Connecter un appareil. Scannez le QR code.
4. WhatsApp s’affiche comme connecté dans la minute. L’historique de vos discussions continue ensuite d’arriver, et sa carte indique le nombre de messages pendant la synchronisation.
   Si la connexion prend trop de temps, un message vous le signale après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous configurez WhatsApp sur votre téléphone sans avoir un deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera alors ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif du pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil et **Associer avec un numéro de téléphone**. Saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. Lors de la première utilisation, l’application propose d’installer le connecteur WhatsApp, une version fixe dont la somme de contrôle a été vérifiée ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, l’appareil s’affiche sous le nom The Machine. Une Machine connectée auparavant conserve son ancien nom jusqu’à sa prochaine connexion.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et reconnectez-la : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Associer avec un numéro de téléphone**. La connexion se fait au même emplacement qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il se met en pause pendant la connexion, puis reprend ensuite.

Si WhatsApp tarde à répondre, un message s’affiche pendant la configuration. Attendez une minute, puis appuyez sur **Réessayer** pour obtenir un nouveau code.

## Photos

La synchronisation WhatsApp recherche les photos des personnes de votre Graph et des groupes actifs, dans la limite de 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la conversation et les informations sur la conversation affichent la photo d’un groupe si WhatsApp vous la propose. Sinon, les initiales du groupe s’affichent. Rien n’est envoyé à la personne ni au groupe.

Si une personne masque sa photo aux contacts qu’elle n’a pas enregistrés, ses initiales s’affichent jusqu’à ce qu’elle enregistre votre numéro. Tant que vous continuez à discuter, sa photo est recherchée à nouveau tous les quelques jours.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur la page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle a conservées.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp et **Détails**, et appuyez sur **Déconnecter**. Déconnectez aussi WhatsApp sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-la.
