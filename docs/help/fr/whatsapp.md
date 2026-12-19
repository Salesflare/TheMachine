---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil associé. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a9979fb740bab47f
---
## Ce que The Machine lit

Vos discussions WhatsApp sont lues comme sur un appareil associé à WhatsApp sur votre téléphone, comme WhatsApp sur un ordinateur. Quand vous connectez WhatsApp, l’application envoie aussi vos anciennes discussions, parfois plusieurs années d’historique. Votre Machine conserve tout, mais seules les discussions des 7 derniers jours deviennent des tâches. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Une photo, un message vocal ou un fichier sans légende s’affiche avec son type, par exemple « Photo », et son icône. Les notifications de WhatsApp, comme celle concernant le chiffrement ou l’arrivée d’une personne dans un groupe, n’ont pas de texte et sont ignorées.

Une réaction s’affiche sous forme de petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quoi. Une réaction modifiée remplace l’ancienne. Une réaction retirée disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure de vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué et deux coches en surbrillance qu’il a été lu. Si l’état est inconnu, seule l’heure s’affiche.

Quand une personne est identifiée dans un groupe, le message affiche « @ » et son nom, comme dans WhatsApp, avec un lien vers sa page si The Machine la connaît. Si son nom n’est pas enregistré, son numéro s’affiche.

Dans un groupe, les coches sont mises en surbrillance quand toutes les personnes dont l’accusé de lecture est connu ont lu le message. Ouvrir la discussion ici n’envoie pas d’accusé de lecture.

Les appels s’affichent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, ou une question orale.

**Aussi dans les discussions perso** permet aussi de lire les photos et les notes vocales de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon les paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine, comme une pièce jointe à un e-mail : elle est chiffrée lorsque la protection des messages est activée, et supprimée lorsque son message l’est. Le modèle intégré lit ce que montre la photo et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. Les formats JPEG, PNG et WebP sont acceptés, jusqu’à 5 Mo. Les codes à usage unique dans les photos sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite, et seul son texte est conservé, chiffré comme le message. Le fichier audio est supprimé aussitôt après. La transcription utilise le service de conversion de la parole en texte déjà configuré pour votre IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste affichée comme « Audio envoyé ».

La durée maximale est de 10 minutes et la taille maximale de 3 Mo, avec une limite de 200 par jour. Seules les notes vocales reçues après l’activation de l’option sont prises en charge. Si vous désactivez l’un des deux paramètres, les photos et notes vocales encore en attente sont supprimées, même si vous réactivez l’option ensuite. Les codes à usage unique dans les photos ou les notes vocales sont ignorés.

## Ce que vous pouvez envoyer

Envoyez dans une discussion existante un texte ou un fichier de 18 Mo maximum, avec une légende facultative. Avant d’envoyer un fichier depuis une tâche, vous pouvez l’ouvrir depuis le brouillon.

Lorsque vous écrivez dans une discussion, votre message est envoyé sans citation. Le brouillon d’une tâche cite le message d’origine uniquement si une autre personne a écrit dans la même discussion depuis. Le brouillon affiche alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer votre réponse. WhatsApp peut envoyer des messages pendant que votre Machine lit les nouveaux messages. L’heure de la réponse s’affiche une fois que WhatsApp l’a confirmée.

Pour identifier une personne dans un groupe, saisissez **@** et sélectionnez-la dans la liste des membres du groupe, ou continuez à saisir du texte pour filtrer la liste. Utilisez les touches fléchées, puis Entrée ou Tab, ou touchez un nom. Le nom est mis en surbrillance dans votre message. Retour arrière le supprime en entier. Quand vous envoyez le message, la personne reçoit une véritable identification, comme si vous l’aviez envoyée depuis votre téléphone. Les brouillons rédigés par The Machine identifient les membres de la même façon.

La liste affiche les membres du groupe que WhatsApp répertorie sur votre Machine. Si deux membres ont le même nom, aucun des deux ne s’affiche. Une identification dans la légende d’un fichier est envoyée en texte brut.

Si vous avez reçu une tâche par e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine trouve votre discussion existante avec cette personne et remplace WhatsApp dans le brouillon, pour que vous puissiez le vérifier et l’envoyer. Elle ne crée jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. La lecture des messages et l’envoi occasionnel d’une réponse approuvée ne devraient pas poser de problème. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Survolez un message ou maintenez-le appuyé pour y ajouter une réaction depuis votre WhatsApp associé. Sélectionnez à nouveau votre emoji pour le retirer, ou choisissez-en un autre pour le remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Connecter un appareil, et scannez le QR code.
4. WhatsApp s’affiche comme connecté en moins d’une minute. L’historique de vos discussions continue ensuite à être importé, et sa carte indique le nombre de messages importés.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où vous en étiez.

Vous configurez WhatsApp sur votre téléphone et n’avez pas de deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, sélectionnez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif du pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil, puis **Associer avec un numéro de téléphone**, et saisissez le code.

Vous pouvez aussi exécuter `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installateur vous propose d’installer le connecteur WhatsApp, une version épinglée dont la somme de contrôle a été vérifiée ([source](https://github.com/Salesflare/wacli)).

Dans la liste des appareils connectés, le nom The Machine s’affiche. Une Machine associée auparavant conserve son ancien nom jusqu’à ce que vous l’associiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Associer avec un numéro de téléphone**. La Machine est associée au même emplacement qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, celui-ci se met en pause pendant l’association, puis redémarre ensuite.

Si WhatsApp tarde trop à répondre, un message s’affiche pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos des personnes de votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la discussion et les informations de la conversation affichent la photo d’un groupe si WhatsApp vous la communique. Sinon, les initiales du groupe s’affichent. Aucune information n’est envoyée à la personne ni au groupe.

La photo d’une personne qui la masque aux personnes dont le numéro n’est pas enregistré ne s’affiche pas, jusqu’à ce qu’elle enregistre votre numéro. Tant que vous continuez à échanger avec elle, sa photo est recherchée à nouveau tous les quelques jours.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp dans la page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle a conservées.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp et **Détails**, puis appuyez sur **Déconnecter**. Déconnectez aussi WhatsApp sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-la.
