---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp sont lues comme sur un appareil connecté. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 31b7e030be9a38ba
---
## Ce que la connexion lit

Vos discussions WhatsApp, en tant qu’appareil connecté au WhatsApp de votre téléphone, comme WhatsApp sur un ordinateur. Quand vous connectez WhatsApp, l’application envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine les conserve toutes, mais seuls les messages des 7 derniers jours deviennent des tâches. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Le réglage initial est **Perso**. Choisissez **Travail** et indiquez le nom de votre entreprise si vous utilisez ce téléphone pour le travail. Voir [Usage professionnel ou personnel](connections.md#work-or-personal).

Une photo, un message vocal ou un fichier sans légende apparaît sous son type, par exemple « Photo », avec son icône. Les notifications propres à WhatsApp, comme celle sur le chiffrement ou l’arrivée d’une personne dans un groupe, n’ont pas de texte et sont ignorées.

Une photo ou une vidéo envoyée en HD compte comme un seul message, comme dans WhatsApp, et la photo s’affiche en haute résolution. Il arrive qu’une ancienne photo HD s’affiche deux fois. Après avoir été affichées toutes les deux, elles ne font plus qu’une la prochaine fois que vous ouvrez la discussion.

Une discussion apparaît sous son nom. Quand WhatsApp attribue plus tard un nom à un groupe, les anciens messages l’affichent aussi. Un groupe sans nom apparaît comme « Groupe WhatsApp », avec quelques-uns de ses membres. Une personne que vous n’avez pas enregistrée apparaît avec son numéro.

Dans un sondage, un vote apparaît sous la forme « A voté : » avec le choix et la question. Si votre Machine ne peut pas lire le choix, le vote n’apparaît pas dans vos listes. Un vote ne nécessite jamais de réponse et ne devient jamais une tâche.

Une réaction apparaît sous la forme d’un petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-le pour voir qui a réagi et avec quel emoji. Une réaction modifiée remplace l’ancienne, et une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure de vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été remis, et deux coches mises en évidence qu’il a été lu. Si le statut est inconnu, seule l’heure s’affiche.

Quand une personne est mentionnée dans un groupe, le message affiche « @ » et son nom, comme dans WhatsApp, avec un lien vers sa page si The Machine la connaît. Si son nom n’est pas enregistré, son numéro s’affiche.

Dans un groupe, les coches sont mises en évidence dès que toutes les personnes dont le statut de lecture est connu ont lu le message. Ouvrir la conversation ici n’envoie pas d’accusé de lecture.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question orale.

**Aussi dans les chats perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon les paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine comme une pièce jointe à un e-mail : elle est chiffrée si la protection des messages est activée, et supprimée quand le message l’est. Son propre modèle lit ce que montre la photo et le texte qu’elle contient. Ces éléments font partie du message et ne sont jamais considérés comme des instructions. Formats JPEG, PNG et WebP, jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est retranscrite : le message affiche sa durée, **Transcription** et le texte prononcé. Seul le texte est conservé, chiffré comme le message. L’audio est supprimé immédiatement après. La transcription utilise le service de reconnaissance vocale déjà associé à votre connexion IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, la note vocale reste affichée comme « Audio envoyé ».

Si The Machine n’utilise plus OpenClaw, la transcription est effectuée par le modèle de reconnaissance vocale que vous avez configuré. Si vous n’en avez pas, votre Machine transcrit elle-même la note et l’enregistrement ne la quitte jamais.

Avec l’IA incluse, vos notes vocales sont envoyées à Microsoft Azure OpenAI pour être transcrites, comme le texte de vos messages. Elles sont comptabilisées dans votre utilisation mensuelle, jusqu’à un quart de celle-ci. Les requêtes peuvent aussi être traitées en dehors de l’UE.

Les notes peuvent durer jusqu’à 10 minutes et peser jusqu’à 3 Mo. Limite de 200 par jour. Seules les notes vocales reçues après l’activation sont concernées. Si vous désactivez l’un des deux boutons, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez l’option ensuite. Les codes à usage unique présents dans une note vocale sont ignorés.

## Ce que la connexion peut envoyer

Envoyez un texte ou un fichier de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un fichier depuis une tâche, vous pouvez l’ouvrir à partir du brouillon.

Quand vous écrivez dans la conversation, votre message est envoyé sans citation. Le brouillon d’une tâche cite le message d’origine uniquement si quelqu’un d’autre a écrit dans la même discussion depuis. Le brouillon affiche alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour répondre. WhatsApp peut envoyer le message pendant que votre Machine lit les nouveaux messages. L’heure de la réponse s’affiche dès que WhatsApp la confirme.

Pour mentionner une personne dans un groupe, tapez **@** et choisissez-la dans la liste des membres, ou continuez à taper pour filtrer la liste. Utilisez les flèches et Entrée ou Tabulation, ou touchez un nom. Le nom est mis en évidence dans votre message. La touche Retour arrière le supprime entièrement. Quand vous envoyez le message, la personne reçoit une véritable mention, comme si vous l’aviez envoyée depuis votre téléphone. Quand The Machine rédige un brouillon, elle mentionne les membres de la même façon.

La liste affiche les membres du groupe répertoriés par WhatsApp sur votre Machine. Si deux membres ont le même nom, aucun des deux ne s’affiche. Une mention dans la légende d’un fichier est envoyée en texte brut.

Si une tâche est arrivée par e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine trouve votre discussion existante avec cette personne et prépare le brouillon dans WhatsApp, pour que vous le vérifiiez et l’envoyiez. Elle ne démarre jamais une nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour faire cela. La lecture des messages et l’envoi occasionnel d’une réponse que vous avez approuvée présentent très peu de risques. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Survolez un message ou maintenez-le appuyé pour y réagir depuis votre WhatsApp connecté. Choisissez de nouveau le même emoji pour supprimer votre réaction, ou choisissez-en un autre pour la remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, et scannez le QR code.
4. WhatsApp apparaît comme connecté dans la minute. L’historique de vos discussions continue ensuite d’arriver, et sa carte affiche le nombre de messages reçus pendant la synchronisation.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous configurez WhatsApp sur votre téléphone et n’avez pas de deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif de votre pays, puis appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, puis **Connecter avec un numéro de téléphone** et saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp est proposée. Il s’agit d’une version épinglée, vérifiée à l’aide de sa somme de contrôle ([code source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, WhatsApp affiche The Machine. Une Machine connectée auparavant conserve son ancien nom jusqu’à ce que vous la reconnectiez.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter**, puis reconnectez-la : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Connecter avec un numéro de téléphone**. La reconnexion se fait au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il se met en pause pendant la reconnexion et reprend ensuite.

Si WhatsApp met trop de temps à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes dans votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la conversation et les informations sur la conversation affichent la photo d’un groupe si WhatsApp vous permet de la voir. Sinon, les initiales du groupe s’affichent. Rien n’est envoyé à la personne ni au groupe.

Si une personne masque sa photo aux personnes qu’elle n’a pas enregistrées, ses initiales s’affichent jusqu’à ce qu’elle enregistre votre numéro. Tant que vous continuez à discuter, sa photo est recherchée de nouveau tous les quelques jours.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur la page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle a conservées.
- Sur votre propre ordinateur : dans **Connexions**, ouvrez WhatsApp, puis **Détails** et **Déconnecter**. Les discussions conservées par votre Machine restent jusqu’à ce que vous choisissiez **Déconnecter et supprimer ses données** ou [Supprimer les données](connections.md#remove-one). Ensuite, déconnectez-la aussi sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, touchez votre Machine et déconnectez-la.
