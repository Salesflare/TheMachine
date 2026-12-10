---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil associé. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a0c1871aa01c8062
---
## Ce que la Machine lit

Vos discussions WhatsApp, comme sur un appareil associé au WhatsApp de votre téléphone, à l’image de WhatsApp sur un ordinateur. Lorsque vous connectez WhatsApp, celui-ci envoie aussi vos anciennes discussions, parfois celles de plusieurs années. Votre Machine les conserve toutes, mais seules les 7 derniers jours de messages deviennent des tâches. Un nouveau message arrive sur votre Machine en 15 secondes environ.

Une photo, un message vocal ou un fichier sans légende apparaît sous son type, par exemple « Photo », avec son icône. Les avis de WhatsApp, comme celui sur le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorés.

Une réaction apparaît sous forme de petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quoi. Si une réaction est modifiée, elle remplace la précédente. Si elle est retirée, elle disparaît. Une réaction ne nécessite jamais de réponse et ne devient jamais une tâche.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Pas de réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche, et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, une photo de lettre ou de formulaire, une question prononcée à voix haute.

**Aussi dans les discussions perso** permet aussi de lire celles de vos discussions personnelles. La distinction entre discussion professionnelle et personnelle dépend du partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine, comme une pièce jointe à un e-mail. Elle est chiffrée si la protection des messages est activée et supprimée avec le message. Le modèle de The Machine lit le contenu de la photo et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. Formats JPEG, PNG et WebP jusqu’à 5 Mo. Les codes à usage unique présents dans une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Les photos déjà lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite, et seul le texte est conservé, chiffré comme le message. L’audio est supprimé immédiatement après. La transcription utilise le service de conversion de la voix en texte déjà disponible dans votre connexion IA : une clé OpenAI ou une connexion à ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, une note vocale reste affichée comme « Audio envoyé ».

Durée maximale de 10 minutes et taille maximale de 3 Mo, dans la limite de 200 par jour. Seules les notes vocales reçues après l’activation de l’option sont prises en charge. Si vous désactivez l’un des deux réglages, les photos et les notes vocales encore en attente sont supprimées, même si vous réactivez l’option ensuite. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce que la Machine peut envoyer

Un texte ou un fichier avec une légende facultative, dans une discussion existante, uniquement après votre approbation dans la tâche. Avant l’envoi, la tâche affiche le fichier et vous pouvez l’ouvrir. La taille maximale d’un fichier est de 18 Mo. Si la tâche répond à un message WhatsApp, celui-ci est cité lorsque d’autres messages ont été envoyés après lui ou si la réponse est publiée dans un groupe. Le brouillon porte la mention **En réponse**.

Si une tâche vous est parvenue par e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve la discussion existante avec cette personne et y bascule le brouillon WhatsApp pour que vous puissiez le vérifier et l’envoyer. Elle ne crée jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour faire cela. La lecture et l’envoi occasionnel d’une réponse que vous avez approuvée présentent très peu de risques. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Connecter un appareil. Scannez le QR code.
4. WhatsApp apparaît comme connecté en moins d’une minute. L’historique de vos discussions continue ensuite d’arriver, et sa carte indique le nombre de messages reçus pendant la synchronisation.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où la procédure s’est arrêtée.

Vous configurez WhatsApp sur votre téléphone et n’avez pas de deuxième écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif du pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Connecter un appareil et **Se connecter avec un numéro de téléphone**. Saisissez le code.

Vous pouvez aussi exécuter `assistant connect whatsapp` et scanner le code affiché dans le terminal. La première fois, l’installation du connecteur WhatsApp vous est proposée. Il s’agit d’une version épinglée, dont la somme de contrôle a été vérifiée ([source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, le nom affiché est The Machine. Une Machine associée précédemment conserve son ancien nom jusqu’à ce que vous l’associiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa carte affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés et **Se connecter avec un numéro de téléphone**. La Machine se reconnecte au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il se met en pause pendant l’association et redémarre ensuite.

Si WhatsApp met trop de temps à répondre, un message s’affiche pendant la configuration. Attendez une minute, puis appuyez sur **Réessayer** pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes de votre Graph et des groupes actifs, jusqu’à 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la conversation et les informations sur la conversation affichent la photo d’un groupe si WhatsApp vous y donne accès. Sinon, ses initiales s’affichent. Rien n’est envoyé à la personne ni au groupe.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur la page de configuration. Votre Machine se dissocie de WhatsApp et supprime les données conservées.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp et **Détails**, puis appuyez sur **Déconnecter**. Dissociez ensuite WhatsApp sur votre téléphone.

## Dissocier WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-la.
