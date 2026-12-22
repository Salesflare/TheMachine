---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, consultés dans le navigateur de votre Machine, où vous êtes connecté. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 5c1d33bb537cbeb2
---
## Ce qui est consulté

Vos messages LinkedIn. Votre Machine les consulte de temps en temps pendant vos heures d’éveil, dans son propre navigateur, où vous êtes connecté. Elle ne marque aucun message comme lu. Les réponses aux conversations archivées et les demandes de messages sont aussi prises en compte. Les spams sont ignorés.

Les fichiers, photos, GIF, vidéos et messages vocaux apparaissent sous le message dans [Boîte de réception](inbox.md) et dans les tâches. Touchez une pièce jointe pour ouvrir la conversation dans LinkedIn. Les personnes qui vérifient vos messages et les IA connectées peuvent voir les pièces jointes. Votre Machine ne les télécharge pas.

Lorsque LinkedIn les fournit, les fichiers affichent leur nom et leur taille. Les publications partagées, les profils et les messages transférés sont accompagnés de leur titre lorsque LinkedIn le fournit.

Si votre Machine reçoit d’abord un message LinkedIn par les [Notifications Android](android.md), elle peut consulter LinkedIn plus rapidement pendant vos heures d’éveil. Elle effectue au maximum une vérification supplémentaire toutes les cinq minutes par connexion. Si le navigateur est occupé, elle réessaie peu après. Le message complet remplace l’aperçu dans la [Boîte de réception](inbox.md).

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. Votre Machine utilise uniquement les confirmations de lecture que LinkedIn lui transmet lors de la synchronisation habituelle. Si LinkedIn ne transmet aucune confirmation, aucun indicateur **Vu** n’apparaît.

## Titres et entreprises

Votre Machine met également à jour les titres et les entreprises de vos connexions LinkedIn déjà présentes dans votre Graph, à partir de votre liste de Connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Si le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Head of Sales chez Acme, était Sales Lead chez Acme ».

Le titre est tiré de son titre de profil, par exemple « Head of Sales chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. Votre Machine trouve la personne à partir du lien de son profil, ou de son nom et de son entreprise. En l’absence d’entreprise pour faire la comparaison, il suffit que cette personne soit la seule de votre Graph à porter ce nom complet. Sa page indique aussi depuis quand vous êtes en connexion.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, uniquement en journée. Pour environ 3 000 connexions, comptez près de quatre jours. Si LinkedIn bloque l’accès, votre Machine s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message à approuver dans une tâche. Pour lancer une réponse, appuyez sur **Envoyer**, depuis la Boîte de réception ou une tâche. Les réponses sont envoyées dans l’ordre avec le navigateur de votre Machine, où vous êtes connecté. Votre Machine peut réutiliser un onglet en arrière-plan pendant qu’elle consulte d’anciens messages. Si LinkedIn ne confirme pas une réponse, votre Machine vérifie si elle a été envoyée sans la renvoyer.

Lorsqu’un brouillon est destiné à un profil, l’aperçu d’envoi renvoie vers le nom d’utilisateur public du destinataire ou affiche **Profil LinkedIn** si ce nom est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier après approbation de vos textes.

LinkedIn ne propose aucun moyen officiel de faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé risquent très peu de poser problème. En revanche, les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions apparaissent sur le message concerné. Survolez un message ou maintenez le doigt dessus pour réagir depuis le compte LinkedIn connecté. Choisissez à nouveau votre emoji pour retirer la réaction.

## Message de bienvenue LinkedIn

Le modèle **Bienvenue aux nouveaux inscrits** des **Séquences LinkedIn** souhaite la bienvenue aux personnes qu’une de vos connexions ajoute, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message 2 heures après l’acceptation et un autre 3 jours plus tard.

Utilisez **Bienvenue aux nouveaux inscrits** dans **Séquences LinkedIn** pour le configurer. Si les séquences sont désactivées, utilisez le message de bienvenue autonome :

1. Sur la fiche LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn** et appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Placez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez les instructions de **Ajouter une clé** dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, les messages sont envoyés automatiquement pendant vos heures de travail. Le système ignore les personnes avec lesquelles vous êtes déjà en connexion ou que vous avez déjà invitées. Il s’arrête pour une personne si elle vous écrit ou si son profil indique un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau. Une vérification de sécurité la met aussi en pause, tout comme une déconnexion de votre Machine par LinkedIn. La fiche indique alors, sous **Message de bienvenue LinkedIn**, que votre intervention est nécessaire et en précise la raison. Vous pouvez aussi utiliser **Mettre en pause** et **Arrêter**.

La clé lance le processus pour une personne avec l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Séquences LinkedIn

Les séquences LinkedIn sont disponibles lorsque vous connectez LinkedIn. Chaque nouvelle séquence reste désactivée jusqu’à ce que vous l’approuviez. Si le message de bienvenue est déjà configuré, il conserve ses textes, ses personnes et son approbation.

Sur la fiche LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Lorsque la section est fermée, elle indique le nombre de séquences actives ou en pause et la date du prochain envoi. Elle s’ouvre automatiquement lorsqu’une séquence requiert votre intervention. Sinon, elle reste dans l’état où vous l’avez laissée.

Si le navigateur de votre Machine est occupé ou redémarre, une séquence attend et réessaie automatiquement. Elle se met en pause uniquement si vous devez intervenir. Ouvrez-la avec **Modifier** pour voir pourquoi, puis appuyez sur **Reprendre** une fois le problème résolu.

Appuyez sur **Nouvelle séquence** et choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un deuxième plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : une étape **Message ou invitation**, puis un message de remerciement dans l’heure suivant l’acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape consiste à envoyer une invitation, une demande de connexion avec une note facultative ou un message. Une étape **Message ou invitation** comporte un seul texte : il est envoyé comme message à une personne avec laquelle vous êtes en connexion, et comme note de demande de connexion à toute autre personne. Le compteur en dessous indique donc la longueur maximale de la note. Le type d’envoi est déterminé au moment de l’envoi : une personne qui s’est connectée avec vous entre-temps reçoit le message.

Une étape qui suit l’acceptation s’exécute naturellement après celle-ci. Pour les autres étapes, vous pouvez choisir de les envoyer à tout le monde, uniquement aux personnes avec lesquelles vous êtes en connexion ou uniquement à celles avec lesquelles vous ne l’êtes pas. L’envoi peut avoir lieu immédiatement, quelques minutes, heures ou jours après l’étape précédente, ou après l’acceptation. Vous pouvez ajouter, supprimer et réorganiser les étapes.

Placez `first_name`, `name`, `company` ou `personal_line` entre accolades pour les remplacer par les informations correspondantes. Une personne dont la valeur est inconnue pour l’un de ces champs est ignorée. La raison est indiquée dans la liste.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique ce qu’il faut corriger, au niveau du champ concerné, et vos textes restent enregistrés. Un espace réservé doit être entouré d’accolades : sans elles, `first_name` serait envoyé comme un mot, ce qui n’est pas autorisé. Si vous fermez la fenêtre après avoir apporté des modifications non enregistrées, une confirmation s’affiche.

Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau.

Une limite supérieure à celle de votre compte n’est pas acceptée. Augmentez d’abord la limite avec **Limites** sur la fiche LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes** et collez des liens de profils LinkedIn, un par ligne, ou **Importer un fichier CSV** contenant un lien, un nom et une entreprise par ligne. Vous pouvez en ajouter jusqu’à 500 à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence d’une personne, et **Retirer** la supprime de la liste.

La liste indique quand une étape a été ignorée parce que sa condition n’était pas remplie, par exemple « Étape 1 ignorée : pas en connexion ». Aucun message n’a été envoyé pour cette étape. Si une personne est ajoutée sans la ligne personnalisée nécessaire à ses messages, l’indication **Aucune ligne personnalisée : ajoutez-en une pour envoyer** s’affiche immédiatement.

La séquence d’une personne s’arrête si elle vous écrit, si elle a déjà été invitée, si son profil est introuvable, si son profil indique un autre nom ou si vous appuyez sur **Arrêter**.

Un diminutif est considéré comme le même prénom, par exemple Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom avec lequel la personne a été ajoutée. Si la séquence d’une personne s’est arrêtée parce que son profil indique un autre nom, ajoutez-la à nouveau avec le nom figurant sur son profil. La séquence reprend là où elle s’était arrêtée, et aucun message déjà envoyé ne sera renvoyé.

### Une ligne personnalisée

Placez `personal_line` entre accolades dans une note d’invitation ou un message pour écrire un texte différent à chaque personne. Sous la note, la fenêtre indique le nombre de caractères disponibles.

La personne qui ajoute le contact rédige la ligne : vous, dans un CSV dont l’en-tête est `link,name,company,personal_line`, ou une clé, pour chaque personne. Vous approuvez une seule fois les textes qui l’entourent. La ligne est envoyée telle quelle, sans approbation séparée.

Dans **Personnes**, chaque personne voit ses messages tels qu’ils seront envoyés, avec sa ligne en gras. L’ordre d’affichage suit celui des envois : d’abord les personnes qui ont besoin d’une ligne, puis celles qui suivent. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la changer jusqu’à son envoi, sans interrompre la séquence. **Arrêter** met fin à la séquence de cette personne. Une personne sans ligne est ignorée. Appuyez sur **Rédiger une ligne** pour qu’elle puisse continuer. Activité indique ce qui a été envoyé.

Une ligne est un texte brut sur une seule ligne, d’au plus 300 caractères, sans espace réservé ni lien. Dans une note d’invitation, elle doit tenir dans la limite de 200 caractères de LinkedIn, avec le reste du texte. Cette limite est vérifiée au moment de son ajout.

### Limites et heures d’envoi

Les **Limites** de la liste des séquences s’appliquent à tout votre compte LinkedIn, pour l’ensemble des séquences. Les réponses envoyées depuis la Boîte de réception sont également comptabilisées :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi ses propres limites quotidiennes et horaires pour l’ajout de personnes. Elles ne peuvent pas dépasser celles du compte.

Une séquence répartit les envois sur ses heures d’envoi, qui correspondent à vos heures de travail, sauf si vous en choisissez d’autres. Même une étape configurée pour partir immédiatement attend que les heures et les limites le permettent. Chaque séquence indique la date de son prochain envoi prévu.

Dans **Personnes**, seule la personne dont l’envoi est prévu en premier affiche « Envoi prévu ». Pour les suivantes, une estimation s’affiche : arrondie à cinq minutes pour aujourd’hui ou demain, et indiquant uniquement le jour de la semaine pour les dates plus éloignées. Les estimations peuvent changer si des personnes répondent ou acceptent, ou si d’autres envois utilisent les limites du compte. Aucune estimation ne s’affiche pour une personne qui a besoin d’une ligne, attend une acceptation ou dont l’envoi est prévu trop loin dans le futur.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peuvent ajouter des personnes avec une clé Read & edit. Dans la séquence, sous **Qui peut ajouter des personnes**, appuyez sur **Nouvelle clé**. Une clé Read & edit nommée d’après la séquence est créée pour un an, et sélectionnée. Copiez-la tout de suite : elle ne s’affiche qu’une seule fois. Enregistrez la séquence ou, si elle est active, approuvez-la à nouveau. Les clés créées dans **Paramètres**, **Applis** apparaissent aussi dans cette liste. Envoyez ensuite une requête par personne :

- `POST` à l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` contenant votre clé et `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. N’indiquez pas `personal_line` si les textes ne l’utilisent pas. Dans le cas contraire, les personnes pour qui cette valeur manque sont ignorées et la réponse le précise.
- Ajouter une personne deux fois ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Les personnes qui figurent déjà dans la séquence ne sont pas comptabilisées. Au-delà de cette limite, la réponse indique quand vous pourrez recommencer.

`list_linkedin_sequences` fournit les noms de vos séquences, et `needs_personal_line` le nom d’une séquence dont les textes l’utilisent. Une IA connectée dans Ask peut utiliser les mêmes deux outils. Les IA connectées avec les autorisations Read & edit, comme ChatGPT ou Claude, apparaissent aussi sous **Qui peut ajouter des personnes**. Lorsqu’elles sont sélectionnées, elles peuvent ajouter des personnes de la même manière.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec le nom de l’entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. Une fois connecté, LinkedIn est automatiquement associé.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration à l’adresse app.themachine.computer/setup : accédez à **Autres sources**, ouvrez LinkedIn, connectez-vous lorsque la page vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Déconnecté d’un site](signed-out.md).

## Si LinkedIn demande un code

La première fois que votre Machine se connecte, LinkedIn envoie souvent un code par e-mail. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, terminez-la dans le navigateur de votre Machine.

## Supprimer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, **Détails**, et enfin **Déconnecter**. La lecture s’arrête. Les informations déjà importées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
