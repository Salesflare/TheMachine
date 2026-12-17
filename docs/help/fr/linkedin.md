---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine où votre compte est connecté. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0a794613ad97357f
---
## Ce que la fonctionnalité lit

Vos messages LinkedIn. Votre Machine les lit de temps en temps pendant vos heures d’éveil dans son propre navigateur, où votre compte est connecté. Elle ne marque aucun message comme lu. Les réponses aux conversations archivées et les demandes de message sont également prises en compte, mais pas les spams.

Les fichiers, photos, GIF, vidéos et messages vocaux apparaissent sous le message dans [Boîte de réception](inbox.md) et dans les tâches. Touchez une pièce jointe pour ouvrir la conversation dans LinkedIn. Les personnes qui vérifient les messages et les IA connectées peuvent voir les pièces jointes. Votre Machine ne les télécharge pas.

Quand LinkedIn fournit leur nom et leur taille, ceux-ci s’affichent pour les fichiers. Les publications partagées, les profils et les messages transférés sont identifiés par leur titre lorsque LinkedIn le fournit.

Si votre Machine reçoit d’abord un message LinkedIn par [Notifications Android](android.md), elle peut consulter LinkedIn plus tôt pendant vos heures d’éveil. Elle effectue au maximum une vérification supplémentaire toutes les cinq minutes par connexion. Si le navigateur est occupé, elle réessaie peu après. Le message complet remplace l’aperçu dans la [Boîte de réception](inbox.md).

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. Votre Machine utilise uniquement les confirmations que LinkedIn lui fournit lors de sa synchronisation habituelle. Si LinkedIn ne fournit pas de confirmation, l’indicateur **Vu** n’apparaît pas.

## Titres et entreprises

Votre Machine tient également à jour les titres et les entreprises de vos relations LinkedIn qui figurent déjà dans votre Graph, à partir de votre liste Connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, son historique l’indique, par exemple : « Est maintenant responsable des ventes chez Acme, était responsable des ventes chez Acme ».

Le titre vient de son résumé, par exemple « Responsable des ventes chez Acme » ou « VP des ventes et de la stratégie », jamais d’un slogan. Votre Machine retrouve la personne grâce au lien de son profil, ou à son nom et son entreprise. Sans entreprise à comparer, il suffit que son nom complet ne corresponde qu’à une seule personne dans votre Graph. Sa page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, et uniquement pendant la journée. Pour environ 3 000 relations, comptez quatre jours. Si LinkedIn s’y oppose, votre Machine s’arrête jusqu’au lendemain.

## Ce que votre Machine peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. Pour envoyer une réponse, appuyez sur **Envoyer**, depuis la Boîte de réception ou une tâche. Les réponses sont envoyées dans l’ordre, depuis le navigateur de votre Machine où votre compte est connecté. Elles peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit les anciens messages. Si LinkedIn ne confirme pas l’envoi, votre Machine vérifie que la réponse est bien partie sans la renvoyer.

Quand un brouillon est adressé à un profil, l’aperçu d’envoi renvoie vers le nom d’utilisateur public du destinataire, ou affiche **Profil LinkedIn** si ce nom est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois ses textes approuvés.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message approuvé par vos soins ne devraient pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions s’affichent sur le message concerné. Survolez un message ou maintenez votre doigt dessus pour réagir depuis le compte LinkedIn connecté. Sélectionnez à nouveau votre emoji pour retirer la réaction.

## Message de bienvenue LinkedIn

Le modèle **Bienvenue aux nouveaux inscrits** dans les **Séquences LinkedIn** accueille les personnes ajoutées par l’une de vos relations. Il fonctionne comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message 2 heures après l’acceptation, et un autre 3 jours plus tard.

Utilisez **Bienvenue aux nouveaux inscrits** dans **Séquences LinkedIn** pour le configurer. Si les séquences sont désactivées, utilisez le message de bienvenue indépendant :

1. Sur la carte LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn**, puis appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Ajoutez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, sélectionnez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez **Ajouter une clé** dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, les messages sont envoyés automatiquement pendant vos heures de travail. Votre Machine ignore les personnes avec lesquelles vous êtes déjà en relation ou que vous avez déjà invitées, et s’arrête si une personne vous écrit ou si son profil affiche un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Modifier un texte met le processus en pause jusqu’à ce que vous l’approuviez de nouveau. Une pause manuelle le met également en pause, tout comme la déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. **Message de bienvenue LinkedIn** sur la carte vous indique alors que votre intervention est nécessaire et pourquoi. Vous pouvez aussi choisir **Mettre en pause** ou **Arrêter**.

La clé démarre le processus pour une personne à l’aide de l’outil `start_linkedin_welcome`, en lui fournissant `name` et `linkedin_url`.

## Séquences LinkedIn

Les séquences LinkedIn sont disponibles dès que vous connectez LinkedIn. Chaque nouvelle séquence reste désactivée jusqu’à ce que vous l’approuviez. Si vous avez déjà configuré le message de bienvenue, ses textes, ses personnes et son approbation sont conservés.

Sur la carte LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Quand elle est fermée, la carte indique le nombre de séquences actives ou en pause, ainsi que la date du prochain envoi. Elle s’ouvre automatiquement lorsqu’une séquence a besoin de vous. Sinon, elle reste dans l’état où vous l’avez laissée.

Appuyez sur **Nouvelle séquence**, puis choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un second plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : une étape **Message ou invitation**, puis un remerciement dans l’heure qui suit l’acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape consiste à envoyer une invitation, une demande de connexion avec une note facultative, ou un message. Une étape **Message ou invitation** utilise un seul texte : il est envoyé comme message aux personnes avec lesquelles vous êtes en relation, et comme note de demande de connexion aux autres. Le compteur affiché en dessous indique donc l’espace disponible pour la note. Le type d’envoi est déterminé au moment de l’envoi : une personne qui s’est connectée avec vous entre-temps reçoit le message.

Une étape configurée après l’acceptation suit naturellement cette acceptation. Pour les autres étapes, vous pouvez cibler tout le monde, uniquement les personnes avec lesquelles vous êtes en relation, ou uniquement celles avec lesquelles vous ne l’êtes pas. L’étape peut être envoyée immédiatement, quelques minutes, heures ou jours après l’étape précédente, ou après l’acceptation. Vous pouvez ajouter, supprimer et réorganiser les étapes.

Ajoutez `first_name`, `name`, `company` ou `personal_line` entre accolades pour les insérer. Toute personne dont une valeur est inconnue est ignorée, et la raison est indiquée dans la liste.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique ce qu’il faut corriger, à côté du champ concerné. Vos textes restent enregistrés. Un espace réservé doit être entouré d’accolades : sans elles, `first_name` serait envoyé tel quel et ne serait donc pas accepté. Si vous fermez la fenêtre alors que des modifications ne sont pas enregistrées, une confirmation s’affiche.

Modifier un texte ou une étape met la séquence en pause jusqu’à ce que vous l’approuviez de nouveau.

Une limite supérieure à celle de votre compte est refusée. Augmentez-la d’abord avec **Limites** sur la carte LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes**, puis collez les liens de profils LinkedIn, un par ligne, ou **Importer un fichier CSV** contenant un lien, un nom et une entreprise par ligne. Vous pouvez en ajouter jusqu’à 500 à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence d’une personne, et **Retirer** la supprime de la liste.

La liste indique quand une étape a été ignorée parce que sa condition n’était pas remplie, par exemple « Étape 1 ignorée : pas en relation ». Aucun message n’a alors été envoyé. Si une personne est ajoutée sans la ligne personnalisée requise par ses textes, **Aucune ligne personnalisée : ajoutez-en une pour envoyer** s’affiche immédiatement.

Le processus s’arrête pour une personne si elle vous écrit, si elle a déjà été invitée, si son profil est introuvable, si son profil affiche un autre nom, ou si vous appuyez sur **Arrêter**.

Une forme abrégée du prénom est considérée comme le même prénom, comme Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom fourni lors de l’ajout de la personne. Si le processus s’est arrêté parce que le profil affiche un autre nom, ajoutez la personne à nouveau avec le nom indiqué sur son profil. La séquence reprend là où elle s’était arrêtée et aucun message déjà envoyé ne sera renvoyé.

### Une ligne personnalisée

Ajoutez `personal_line` entre accolades dans une note d’invitation ou un message pour écrire un texte différent à chaque personne. Sous la note, la fenêtre indique le nombre de caractères restants.

La personne qui ajoute la personne rédige cette ligne : vous, dans un fichier CSV avec l’en-tête `link,name,company,personal_line`, ou une clé, pour chaque personne. Vous approuvez une fois les textes qui l’entourent. La ligne est envoyée telle quelle, sans approbation distincte.

**Personnes** affiche les messages de chaque personne tels qu’ils seront envoyés, avec sa ligne en gras. L’affichage commence par les personnes pour lesquelles une ligne est requise, puis indique qui recevra le message ensuite. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la modifier jusqu’à son envoi, sans interrompre la séquence. **Arrêter** met fin au processus pour cette personne. Les personnes sans ligne sont ignorées. Appuyez sur **Rédiger une ligne** pour les faire continuer. Activité indique ce qui a été envoyé.

Une ligne doit être du texte brut sur une seule ligne, de 300 caractères maximum, sans espace réservé ni lien. Dans une note d’invitation, elle doit tenir dans la limite de 200 caractères de LinkedIn avec le reste du texte. Cette limite est vérifiée au moment de l’ajout.

### Limites et heures d’envoi

Les **Limites** de la liste des séquences s’appliquent à l’ensemble de votre compte LinkedIn, toutes séquences confondues. Les réponses envoyées depuis la Boîte de réception sont également comptabilisées :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi sa propre limite quotidienne et horaire de nouvelles personnes, qui ne peut jamais dépasser celle du compte.

Une séquence répartit les envois sur ses heures d’envoi, qui correspondent à vos heures de travail, sauf si vous en choisissez d’autres. Même une étape configurée pour être envoyée immédiatement attend que ses heures et ses limites le permettent. Chaque séquence indique la date du prochain envoi prévu.

Dans **Personnes**, seule la personne dont l’envoi est le prochain affiche « Envoi prévu à ». Pour les personnes suivantes, l’heure est estimée et arrondie à cinq minutes pour aujourd’hui ou demain. Au-delà, seul le jour de la semaine est indiqué. Ces estimations peuvent changer selon les réponses ou les acceptations, ainsi que les autres envois qui utilisent les limites du compte. Aucune estimation n’est affichée pour une personne qui doit fournir une ligne, qui attend une acceptation ou dont l’envoi est trop éloigné.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peut ajouter des personnes avec une clé Read & edit. Dans la séquence, sous **Qui peut ajouter des personnes**, appuyez sur **Nouvelle clé**. Une clé Read & edit portant le nom de la séquence est créée pour un an et activée. Copiez-la tout de suite : elle ne s’affiche qu’une fois. Enregistrez, ou approuvez de nouveau si la séquence est active. Les clés créées dans **Paramètres**, **Applis** apparaissent aussi dans la même liste. Envoyez ensuite une requête par personne :

- `POST` à l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, et `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Si c’est le cas, les personnes qui n’ont pas cette valeur sont ignorées et la réponse l’indique.
- Ajouter deux fois la même personne ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Les personnes déjà dans la séquence ne sont pas comptabilisées. Au-delà, la réponse indique quand vous pourrez recommencer.

`list_linkedin_sequences` renvoie les noms de vos séquences, et `needs_personal_line` renvoie les informations d’une séquence dont les textes l’utilisent. Une IA connectée dans Ask peut utiliser les mêmes deux outils. Les IA connectées avec Read & edit, comme ChatGPT ou Claude, apparaissent aussi sous **Qui peut ajouter des personnes**. Une fois activées, elles peuvent ajouter des personnes de la même manière.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn** et connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois connecté.

Sur une Machine hébergée, vous pouvez aussi utiliser la page de configuration app.themachine.computer/setup : allez dans **Autres sources**, ouvrez LinkedIn, connectez-vous quand la page vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn utilise son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

La première fois que votre Machine se connecte, LinkedIn envoie souvent un code par e-mail. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Déconnecter LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, **Détails**, et enfin **Déconnecter**. La lecture s’arrête. Les données déjà récupérées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre Machine de LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
