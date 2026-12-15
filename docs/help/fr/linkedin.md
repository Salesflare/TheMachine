---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine, connecté à votre compte. Elle ne répond qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 872f6de61a76c8b5
---
## Ce que la connexion lit

Vos messages LinkedIn. Votre Machine les lit de temps en temps, pendant vos heures d’éveil, dans son propre navigateur connecté à votre compte. Elle ne marque aucun message comme lu. Les réponses aux conversations que vous avez archivées et les demandes de message sont aussi incluses. Les spams sont exclus.

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. Votre Machine utilise uniquement les accusés de lecture reçus de LinkedIn lors de sa synchronisation habituelle. Si LinkedIn ne lui transmet pas d’accusé, l’indicateur **Vu** n’apparaît pas.

## Intitulés de poste et entreprises

Votre Machine met aussi à jour les intitulés de poste et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand l’intitulé de poste ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Maintenant responsable des ventes chez Acme, auparavant responsable commercial chez Acme ».

L’intitulé de poste vient de son titre de profil, par exemple « Responsable des ventes chez Acme » ou « VP des ventes et de la stratégie », jamais d’un slogan. Votre Machine retrouve les personnes grâce au lien de leur profil, ou à leur nom et leur entreprise. S’il n’y a pas d’entreprise pour vérifier, un nom complet suffit si une seule personne de votre Graph le porte. Leur page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, et uniquement pendant la journée. Pour environ 3 000 relations, comptez près de quatre jours. Si LinkedIn s’y oppose, la lecture s’interrompt jusqu’au lendemain.

## Ce que la connexion peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. Pour lancer une réponse, appuyez sur **Envoyer**, depuis la Boîte de réception ou une tâche. Les réponses sont envoyées dans l’ordre depuis le navigateur de votre Machine connecté à votre compte. Votre Machine peut réutiliser un onglet en arrière-plan pendant qu’elle lit les anciens messages. Si LinkedIn ne confirme pas une réponse, votre Machine vérifie si elle a été envoyée sans la renvoyer.

Lorsqu’un brouillon est adressé à un profil, l’aperçu d’envoi renvoie vers le nom d’utilisateur public du destinataire ou affiche **Profil LinkedIn** si ce nom est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé les textes.

LinkedIn ne propose pas de méthode officielle pour faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne devraient pas poser de problème. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Les réactions apparaissent sur le message concerné. Utilisez LinkedIn pour réagir à un message. Cette connexion ne peut pas envoyer de réactions.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle accueille les personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une demande de connexion accompagnée d’une note, puis un message 2 heures après leur acceptation et un autre 3 jours plus tard.

1. Sur la fiche LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn**, puis appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Ajoutez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, sélectionnez la clé qui ajoute des personnes. Si vous n’avez pas de clé Lecture et modification, suivez les indications de **Ajouter une clé** dans **Paramètres**, puis **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, votre Machine envoie ces messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec lesquelles vous êtes déjà en relation ou auxquelles vous avez déjà envoyé une invitation. Elle s’arrête si une personne vous écrit ou si le nom de son profil a changé. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez de nouveau. Une erreur peut aussi la mettre en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. La fiche **Message de bienvenue LinkedIn** indique alors que votre intervention est nécessaire et en précise la raison. Les options **Mettre en pause** et **Arrêter** sont également disponibles.

La clé lance l’action pour une personne avec l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Séquences LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Lorsqu’elle l’est, le message de bienvenue LinkedIn ci-dessus devient l’une de vos séquences, avec les textes, les personnes et les approbations déjà configurés. Une séquence envoie automatiquement à chaque personne que vous ajoutez les étapes que vous avez approuvées, dans le respect de ses limites.

Sur la fiche LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Lorsqu’elle est fermée, cette section indique combien de séquences sont actives ou en pause, ainsi que la date du prochain envoi. Elle s’ouvre automatiquement si une séquence nécessite votre intervention. Sinon, elle reste dans l’état où vous l’avez laissée.

Appuyez sur **Nouvelle séquence** et choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un deuxième plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : une étape **Message ou invitation**, puis un message de remerciement dans l’heure suivant l’acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape consiste à envoyer une invitation, une demande de connexion avec une note facultative ou un message. Une étape **Message ou invitation** comporte un seul texte : il est envoyé comme message aux personnes avec lesquelles vous êtes en relation, et comme note de demande de connexion aux autres. Le compteur en dessous indique donc la place disponible pour la note. Le type d’envoi est déterminé au moment de l’envoi : si une personne s’est connectée avec vous entre-temps, elle reçoit le message.

Une étape définie pour suivre leur acceptation s’enchaîne naturellement après celle-ci. Pour chaque autre étape, choisissez les destinataires : tout le monde, uniquement les personnes avec lesquelles vous êtes en relation, ou uniquement celles avec lesquelles vous ne l’êtes pas. Choisissez aussi si l’envoi doit avoir lieu immédiatement, ou quelques minutes, heures ou jours après l’étape précédente ou après leur acceptation. Vous pouvez ajouter, supprimer et réorganiser les étapes.

Ajoutez `first_name`, `name`, `company` ou `personal_line` entre accolades pour insérer ces informations. Les personnes pour lesquelles l’une de ces informations est inconnue sont ignorées, et la raison apparaît dans la liste.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique quoi corriger et dans quel champ. Vos textes restent enregistrés. Un espace réservé doit être entre accolades : sans elles, `first_name` serait envoyé tel quel et ne sera donc pas accepté. Si vous fermez la fenêtre sans enregistrer les modifications, une confirmation vous sera demandée.

Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez de nouveau.

Une limite supérieure à celle de votre compte n’est pas acceptée. Augmentez d’abord la limite du compte avec **Limites** sur la fiche LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes** et collez des liens de profils LinkedIn, un par ligne, ou **Importer un fichier CSV** contenant un lien, un nom et une entreprise par ligne. Vous pouvez en ajouter jusqu’à 500 à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence pour une personne. **Retirer** la supprime de la séquence.

La liste indique quand une étape a été ignorée parce que sa condition n’était pas remplie, par exemple : « Étape 1 ignorée : pas en relation ». Aucun message n’a alors été envoyé. Pour une personne ajoutée sans ligne personnalisée requise par ses messages, l’indication **Aucune ligne personnalisée : ajoutez-en une pour envoyer** apparaît immédiatement.

La séquence s’arrête pour une personne si elle vous écrit, si vous lui avez déjà envoyé une invitation, si son profil est introuvable, si le nom de son profil a changé ou si vous appuyez sur **Arrêter**.

Un diminutif est considéré comme le même prénom, par exemple Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom avec lequel la personne a été ajoutée. Si la séquence s’est arrêtée parce que le nom de son profil a changé, ajoutez-la de nouveau avec le nom indiqué sur son profil. La séquence reprend là où elle s’était arrêtée et aucun message déjà envoyé ne l’est une deuxième fois.

### Une ligne personnalisée

Ajoutez `personal_line` entre accolades dans une note d’invitation ou un message pour personnaliser le texte envoyé à chaque personne. La fenêtre indique sous la note le nombre de caractères restants.

La personne qui ajoute le contact rédige la ligne : vous, dans un fichier CSV avec l’en-tête `link,name,company,personal_line`, ou une clé, avec chaque personne. Vous approuvez une seule fois les textes qui l’entourent. La ligne est ensuite envoyée telle quelle, sans approbation distincte.

Dans **Personnes**, les messages de chaque personne apparaissent tels qu’ils seront envoyés, avec sa ligne en gras : d’abord la personne qui doit en ajouter une, puis celle dont c’est le tour. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la changer jusqu’à son envoi, sans interrompre la séquence. **Arrêter** met fin à la séquence pour cette personne. Les personnes sans ligne sont ignorées : appuyez sur **Rédiger une ligne** pour reprendre la séquence. Activité indique les messages envoyés.

Une ligne est un texte brut d’une seule ligne, de 300 caractères maximum, sans espace réservé ni lien. Dans une note d’invitation, elle doit tenir dans la limite de 200 caractères de LinkedIn avec le reste du texte. Cette limite est vérifiée lorsque vous ajoutez la ligne.

### Limites et heures d’envoi

Les **Limites** de la liste des séquences s’appliquent à l’ensemble de votre compte LinkedIn, toutes séquences confondues. Les réponses envoyées depuis la Boîte de réception sont aussi comptabilisées :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi ses propres limites quotidiennes et horaires pour les nouvelles personnes, qui ne peuvent jamais dépasser celles du compte.

Une séquence envoie les messages pendant ses heures d’envoi, par défaut vos heures de travail, sauf si vous en choisissez d’autres. Les envois sont répartis uniformément sur cette période et ne sont jamais envoyés en rafale. Une étape configurée pour partir immédiatement attend elle aussi ces heures : en dehors de celles-ci, la personne voit « Envoi à 09:00 ». Si une limite est atteinte, la personne voit « En attente de la limite horaire » ou « En attente de la limite du lendemain ». Aucun envoi n’est supprimé. Chaque séquence indique la date du prochain envoi prévu.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peut ajouter des personnes avec une clé Lecture et modification. Dans la séquence, sous **Qui peut ajouter des personnes**, appuyez sur **Nouvelle clé**. Une clé Lecture et modification portant le nom de la séquence est créée pour un an et activée. Copiez-la tout de suite : elle ne s’affiche qu’une seule fois. Enregistrez, ou approuvez de nouveau si la séquence est active. Une clé créée dans **Paramètres**, puis **Applis**, apparaît aussi dans la même liste. Envoyez ensuite une requête par personne :

- `POST` à l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, et `Content-Type: application/json`.
- Corps de la requête : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Sinon, les personnes qui n’en ont pas sont ignorées et la réponse l’indique.
- Ajouter une personne une deuxième fois ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Les personnes déjà présentes ne sont pas comptabilisées. Au-delà, la réponse indique quand il sera de nouveau possible d’en ajouter.

`list_linkedin_sequences` donne les noms de vos séquences, et `needs_personal_line` ceux d’une séquence dont les textes l’utilisent. Une IA connectée dans Ask peut utiliser ces deux outils. Les IA connectées avec une autorisation Lecture et modification, comme ChatGPT ou Claude, apparaissent aussi sous **Qui peut ajouter des personnes**. Une fois activées, elles peuvent ajouter des personnes de la même façon.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn** et connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois votre session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser la page de configuration app.themachine.computer/setup : allez dans **Autres sources**, ouvrez LinkedIn, connectez-vous lorsque la page vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

La première fois que votre Machine se connecte, LinkedIn envoie souvent un code par e-mail. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche un test anti-robot, effectuez-le dans le navigateur de votre Machine.

## Supprimer la connexion

- Dans le tableau de bord, ouvrez **Connexions**, puis LinkedIn, **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà importées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur la page de configuration.

## Déconnecter votre session LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
