---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil connecté. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2f3cdf02f348a5c3
---
## Ce que la Machine lit

Vos discussions WhatsApp, comme sur un appareil connecté à WhatsApp sur votre téléphone, à l’image de WhatsApp sur un ordinateur. Quand vous la connectez, WhatsApp envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine les conserve toutes, mais seules les 7 derniers jours de messages sont transformés en tâches. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Une photo, un message vocal ou un fichier sans légende apparaît sous sa forme, par exemple « Photo », avec son icône. Les notifications de WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, n’ont pas de texte et sont ignorées.

Une réaction apparaît sous la forme d’un petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quel emoji. Si une réaction est modifiée, elle remplace l’ancienne. Si elle est retirée, elle disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure de vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches mises en évidence qu’il a été lu. Si son état est inconnu, seule l’heure apparaît.

Quand une personne est mentionnée dans un groupe, le message affiche « @ » et son nom, comme dans WhatsApp, avec un lien vers sa page si The Machine la connaît. Si son nom n’est pas enregistré, son numéro s’affiche.

Dans un groupe, les coches sont mises en évidence quand toutes les personnes dont l’état de lecture est connu ont lu le message. Ouvrir la conversation ici n’envoie pas d’accusé de lecture.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange, ou « Appel vocal · Pas de réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et il n’y a pas de bouton d’appel.

## Lire les photos et les notes vocales

Cette option est désactivée tant que vous ne l’activez pas. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question prononcée.

**Aussi dans les discussions perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Une discussion est professionnelle ou personnelle selon la façon dont elle est partagée. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe à un e-mail : elle est chiffrée si la protection des messages est activée, et supprimée quand le message disparaît. Son propre modèle lit ce que montre la photo et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. Formats JPEG, PNG et WebP jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues disparaissent avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite : le message affiche sa durée, **Transcription** et le texte prononcé. Seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé juste après. La transcription utilise la connexion IA que vous avez déjà configurée pour la reconnaissance vocale : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans aucun de ces moyens, une note vocale reste affichée comme « Audio envoyé ».

Avec l’IA incluse, vos notes vocales sont envoyées à Microsoft Azure OpenAI pour être transcrites, comme le texte de vos messages. Elles comptent dans votre consommation mensuelle, jusqu’à un quart de celle-ci. Les requêtes peuvent aussi être traitées en dehors de l’UE.

La durée maximale est de 10 minutes et la taille maximale de 3 Mo. La limite est de 200 par jour. Seules les notes vocales reçues après l’activation de l’option sont concernées. Si vous désactivez l’un des deux interrupteurs, les photos et notes vocales encore en attente sont supprimées, même si vous réactivez l’option ensuite. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce qu’elle peut envoyer

Envoyez un texte ou un fichier de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un fichier depuis une tâche, vous pouvez l’ouvrir à partir du brouillon.

Quand vous écrivez dans la conversation, votre message est envoyé sans citation. Le brouillon d’une tâche cite le message d’origine uniquement si une autre personne a écrit dans la même discussion depuis. Le brouillon affiche alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer à répondre. WhatsApp peut envoyer le message pendant que votre Machine lit les nouveaux messages. L’heure d’envoi s’affiche une fois que WhatsApp l’a confirmé.

Pour mentionner une personne dans un groupe, saisissez **@** et choisissez son nom dans la liste des membres du groupe, ou continuez à taper pour filtrer la liste. Utilisez les flèches et Entrée ou Tab, ou touchez un nom. Le nom est mis en évidence dans votre message. Retour arrière le supprime entièrement. Quand vous envoyez le message, la personne reçoit une véritable mention, comme si vous l’aviez envoyée depuis votre téléphone. Les brouillons rédigés par The Machine mentionnent les membres de la même manière.

La liste affiche les membres du groupe que WhatsApp répertorie sur votre Machine. Si deux membres ont le même nom, aucun des deux ne s’affiche. Une mention dans la légende d’un fichier est envoyée en texte brut.

Si une tâche provient d’un e-mail, mais que vous discutez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et bascule le brouillon sur WhatsApp, pour que vous puissiez le vérifier et l’envoyer. Elle ne démarre jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour faire cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée présentent très peu de risques. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Survolez un message ou maintenez-le appuyé pour y réagir depuis votre WhatsApp connecté. Choisissez à nouveau le même emoji pour le retirer, ou choisissez-en un autre pour le remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, Connecter un appareil, puis scannez le QR code.
4. WhatsApp s’affiche comme connecté en moins d’une minute. L’historique de vos discussions continue d’arriver ensuite, et sa carte indique le nombre de messages reçus pendant la synchronisation.
   Si la connexion prend trop de temps, un message vous l’indique au bout de quelques minutes. Appuyez sur **Réessayer** pour reprendre là où elle s’est arrêtée.

Vous configurez WhatsApp sur votre téléphone, sans deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro, puis appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec son indicatif de pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, Connecter un appareil, puis **Lier avec un numéro de téléphone** et saisissez le code.

Vous pouvez aussi exécuter `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’application vous propose d’installer le connecteur WhatsApp, une version épinglée vérifiée à l’aide de sa somme de contrôle ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, elle apparaît sous le nom The Machine. Une Machine déjà connectée y conserve son ancien nom jusqu’à ce que vous la connectiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et connectez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Lier avec un numéro de téléphone**. La connexion se rétablit au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour garder WhatsApp synchronisé, il se met en pause pendant la connexion et redémarre ensuite.

Si WhatsApp tarde trop à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos des personnes de votre Graph et des groupes actifs, dans la limite de 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la conversation et les informations sur la conversation affichent la photo d’un groupe si WhatsApp vous la rend accessible. Sinon, ses initiales s’affichent. Rien n’est envoyé à la personne ni au groupe.

Si une personne masque sa photo aux personnes dont le numéro n’est pas enregistré, ses initiales s’affichent jusqu’à ce qu’elle enregistre votre numéro. Tant que vous continuez à discuter, sa photo est recherchée à nouveau tous les quelques jours.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur la page de configuration. Votre Machine se déconnecte et supprime les données conservées pour WhatsApp.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp et **Détails**, puis appuyez sur **Déconnecter**. Déconnectez également l’appareil depuis votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, dans WhatsApp, ouvrez Paramètres, Appareils connectés, touchez votre Machine, puis déconnectez-la.
