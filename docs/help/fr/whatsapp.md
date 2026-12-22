---
title: WhatsApp
area: connections
summary: Vos discussions WhatsApp, lues comme sur un appareil associé. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 0bc7c678d1cfc802
---
## Ce que The Machine lit

Vos discussions WhatsApp, comme sur un appareil associé à WhatsApp sur votre téléphone, à la manière de WhatsApp sur ordinateur. Quand vous connectez WhatsApp, l’application envoie aussi vos anciennes discussions, parfois celles de plusieurs années. Votre Machine les conserve toutes, mais seules les 7 derniers jours de messages deviennent des tâches. Un nouveau message arrive sur votre Machine en environ 15 secondes.

Une photo, un message vocal ou un fichier sans légende apparaît sous son type, par exemple « Photo », avec son icône. Les notifications propres à WhatsApp, comme celle concernant le chiffrement ou l’arrivée d’une personne dans un groupe, ne contiennent pas de texte et sont ignorées.

Une réaction apparaît sous la forme d’un petit emoji dans le coin du message concerné, comme dans WhatsApp. Touchez-la pour voir qui a réagi et avec quoi. Une réaction modifiée remplace l’ancienne, et une réaction retirée disparaît. Une réaction n’appelle jamais de réponse et ne devient jamais une tâche.

Dans la boîte de réception et la fenêtre de réponse, regardez à côté de l’heure sur vos messages. Une coche grise signifie que le message a été envoyé, deux coches grises qu’il a été distribué, et deux coches mises en évidence qu’il a été lu. Si son état est inconnu, seule l’heure s’affiche.

Quand une personne est mentionnée dans un groupe, le message affiche « @ » suivi de son nom, comme dans WhatsApp. Le nom renvoie à sa page si The Machine la connaît. Si aucun nom n’est enregistré, son numéro s’affiche.

Dans un groupe, les coches sont mises en évidence une fois que toutes les personnes dont l’état de lecture est connu ont lu le message. Ouvrir la conversation ici n’envoie pas d’accusé de lecture.

Les appels apparaissent dans la discussion où ils ont eu lieu, comme dans WhatsApp : « Appel vocal · 19 s », « Appel vocal manqué » en orange ou « Appel vocal · Sans réponse » pour un appel que vous avez passé. Un appel ne devient jamais une tâche et aucun bouton d’appel n’est disponible.

## Lire les photos et les notes vocales

Cette option est désactivée jusqu’à ce que vous l’activiez. Dans **Connexions**, ouvrez WhatsApp, puis **Détails**, et activez **Lire les photos et les notes vocales**. The Machine lira alors les photos et les notes vocales de vos discussions professionnelles : un reçu, une capture d’écran, la photo d’une lettre ou d’un formulaire, une question orale.

**Aussi dans les discussions perso** permet aussi de lire celles de vos discussions personnelles. Une discussion est considérée comme professionnelle ou personnelle selon vos paramètres de partage. Une discussion avec votre famille reste donc personnelle.

The Machine télécharge chaque photo une seule fois et la conserve sur votre Machine, comme une pièce jointe à un e-mail : elle est chiffrée si la protection des messages est activée, puis supprimée lorsque le message est supprimé. Son propre modèle lit ce que montre la photo et le texte qu’elle contient. Ces éléments sont considérés comme faisant partie du message, jamais comme des instructions. JPEG, PNG et WebP jusqu’à 5 Mo. Les codes à usage unique présents sur une photo sont ignorés.

Les photos des discussions que vous excluez ne sont jamais téléchargées ni lues. Celles qui ont déjà été lues sont supprimées avec leurs messages.

La tâche et le message affichent la photo. Touchez-la pour l’agrandir.

Une note vocale est transcrite, et seul le texte est conservé, chiffré comme le message. Le fichier audio est supprimé juste après. La transcription utilise le service de reconnaissance vocale déjà configuré pour votre IA : une clé OpenAI ou une connexion ChatGPT, une clé Google ou une clé Deepgram. Sans l’un de ces services, la note vocale reste affichée comme « Audio envoyé ».

La durée maximale est de 10 minutes et la taille maximale de 3 Mo, avec une limite de 200 par jour. Seules les notes vocales reçues après l’activation sont traitées. Si vous désactivez l’un ou l’autre des interrupteurs, les photos et notes vocales encore en attente sont supprimées, même si vous réactivez ensuite l’option. Les codes à usage unique qu’elles contiennent sont ignorés.

## Ce que The Machine peut envoyer

Envoyez un texte ou un fichier de 18 Mo maximum, avec une légende facultative, dans une discussion existante. Avant d’envoyer un fichier depuis une tâche, vous pouvez l’ouvrir à partir du brouillon.

Quand vous écrivez dans la conversation, votre message est envoyé sans citation. Le brouillon d’une tâche cite le message d’origine uniquement si quelqu’un a écrit dans la même discussion depuis. Le brouillon affiche alors **En réponse**.

Dans la boîte de réception, appuyez sur **Envoyer** pour commencer votre réponse. WhatsApp peut envoyer le message pendant que votre Machine lit les nouveaux messages. L’heure de la réponse s’affiche dès que WhatsApp confirme son envoi.

Pour mentionner une personne dans un groupe, saisissez **@**, puis choisissez-la dans la liste des membres du groupe. Vous pouvez aussi continuer à écrire pour filtrer la liste. Utilisez les flèches et les touches Entrée ou Tabulation, ou touchez un nom. Le nom est mis en évidence dans votre message, et la touche Retour arrière le supprime entièrement. Quand vous envoyez le message, la personne reçoit une véritable mention, comme si vous l’aviez envoyée depuis votre téléphone. Un brouillon rédigé par The Machine mentionne les membres de la même façon.

La liste affiche les membres du groupe que WhatsApp répertorie sur votre Machine. Si deux membres ont le même nom, aucun des deux ne s’affiche. Une mention dans la légende d’un fichier est envoyée en texte brut.

Si une tâche vient d’un e-mail, mais que vous échangez avec cette personne sur WhatsApp, dites-le dans le chat de la tâche. The Machine retrouve votre discussion existante avec cette personne et choisit WhatsApp pour le brouillon, que vous pourrez vérifier et envoyer. Elle ne crée jamais de nouvelle discussion.

WhatsApp ne propose pas de méthode officielle pour cela. Lire les messages et envoyer de temps en temps une réponse approuvée présente très peu de risques. En revanche, les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Survolez un message ou maintenez-le appuyé pour y réagir depuis votre WhatsApp associé. Choisissez à nouveau le même emoji pour supprimer votre réaction, ou choisissez-en un autre pour la remplacer.

## Connecter WhatsApp

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez WhatsApp.
2. Appuyez sur **Afficher le QR code**.
3. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés et Associer un appareil. Scannez le QR code.
4. WhatsApp s’affiche comme connecté dans la minute qui suit. L’historique de vos discussions continue ensuite d’arriver, et sa fiche indique le nombre de messages reçus pendant la synchronisation.
   Si la connexion prend trop de temps, un message vous l’indique après quelques minutes. Appuyez sur **Réessayer** pour reprendre là où la connexion s’est arrêtée.

Vous configurez WhatsApp sur votre téléphone, sans autre écran pour scanner le code ? Ouvrez **Sur votre téléphone ? Connectez-vous plutôt avec un code**, saisissez votre numéro et appuyez sur **Obtenir un code**. WhatsApp vous demandera ensuite ce code.

Sur votre propre ordinateur : ouvrez **Connexions**, puis **Chat**, choisissez WhatsApp, saisissez votre numéro de téléphone avec l’indicatif du pays et appuyez sur **Connecter**. Un code s’affiche. Sur votre téléphone, ouvrez WhatsApp, puis Paramètres, Appareils connectés, Associer un appareil et **Associer avec un numéro de téléphone**. Saisissez le code.

Vous pouvez aussi lancer `assistant connect whatsapp` et scanner le code affiché dans le terminal. Lors de la première utilisation, l’installation du connecteur WhatsApp vous est proposée, avec une version figée dont la somme de contrôle a été vérifiée ([code source](https://github.com/Salesflare/wacli)).

Dans Appareils connectés, l’appareil apparaît sous le nom The Machine. Si une Machine a été associée auparavant, elle conserve son ancien nom dans cette liste jusqu’à ce que vous l’associiez à nouveau.

Si WhatsApp déconnecte votre Machine, sa fiche affiche **WhatsApp a déconnecté cette Machine**. Appuyez sur **Reconnecter** et associez-la à nouveau : saisissez votre numéro de téléphone, puis le code affiché dans WhatsApp, sous Appareils connectés, **Associer avec un numéro de téléphone**. La Machine est associée au même endroit qu’avant, vos discussions sont donc conservées. Si vous avez configuré votre propre service pour synchroniser WhatsApp, il est mis en pause pendant l’association et redémarre ensuite.

Si WhatsApp tarde à répondre, un message vous l’indique pendant la configuration. Appuyez sur **Réessayer** une minute plus tard pour obtenir un nouveau code.

## Photos de profil

La synchronisation WhatsApp recherche les photos de profil des personnes de votre Graph et des groupes actifs, dans la limite de 50 par jour au total. Les photos restent sur votre Machine. La boîte de réception, l’en-tête de la conversation et les infos de la conversation affichent la photo d’un groupe si WhatsApp vous la fournit. Sinon, les initiales du groupe s’affichent. Aucune information n’est envoyée à la personne ni au groupe.

Si une personne masque sa photo aux personnes qu’elle n’a pas enregistrées, ses initiales s’affichent jusqu’à ce qu’elle enregistre votre numéro. Tant que vous continuez à discuter avec elle, sa photo est recherchée à nouveau tous les quelques jours.

## Supprimer WhatsApp

- Sur une Machine hébergée : appuyez sur **Retirer** à côté de WhatsApp sur votre page de configuration. Votre Machine se déconnecte et supprime les données WhatsApp qu’elle avait conservées.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis WhatsApp et **Détails**, et appuyez sur **Déconnecter**. Déconnectez aussi WhatsApp sur votre téléphone.

## Déconnecter WhatsApp

Sur votre téléphone, ouvrez WhatsApp, puis Paramètres et Appareils connectés. Touchez votre Machine et déconnectez-la.
