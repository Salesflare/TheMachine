---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine où vous êtes connecté. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 36d0692b0a6698c9
---
## Ce que l’intégration lit

Vos messages LinkedIn. Votre Machine les lit de temps en temps pendant vos heures d’éveil, dans son propre navigateur où vous êtes connecté. Elle ne marque aucun message comme lu. Les réponses aux conversations que vous avez archivées et les demandes de message sont également récupérées. Les spams sont ignorés.

Si votre Machine reçoit d’abord un message LinkedIn par les [Notifications Android](android.md), elle peut consulter LinkedIn plus tôt pendant vos heures d’éveil. Elle effectue au maximum une vérification supplémentaire toutes les cinq minutes par connexion. Si le navigateur est occupé, elle réessaie peu après. Le message complet remplace l’aperçu dans la [Boîte de réception](inbox.md).

Dans la [Boîte de réception](inbox.md), **Vu** indique que LinkedIn signale comme lu le dernier message. Votre Machine utilise uniquement les confirmations que LinkedIn lui transmet lors de sa synchronisation habituelle. Si LinkedIn ne transmet aucune confirmation, le marqueur **Vu** n’apparaît pas.

## Titres et entreprises

Votre Machine actualise aussi les titres et les entreprises de vos connexions LinkedIn déjà présentes dans votre Graph, à partir de votre liste de connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Si le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Désormais Head of Sales chez Acme, auparavant Sales Lead chez Acme ».

Le titre provient de son titre de profil, par exemple « Head of Sales chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. Votre Machine retrouve la personne grâce au lien de son profil, ou à son nom et à son entreprise. Si aucune entreprise n’est indiquée, un nom complet présent pour une seule personne dans votre Graph suffit. Sa page indique aussi depuis quand vous êtes connectés.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, et quelques dizaines de pages par jour, uniquement pendant la journée. Pour environ 3 000 connexions, comptez quatre jours. Si LinkedIn bloque les accès, votre Machine s’arrête jusqu’au lendemain.

## Ce que l’intégration peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. La réponse est envoyée dès que vous appuyez sur **Envoyer**, depuis la Boîte de réception ou une tâche. Les réponses sont envoyées dans l’ordre, à l’aide du navigateur de votre Machine où vous êtes connecté. Les réponses peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit les anciens messages. Si LinkedIn ne confirme pas l’envoi d’une réponse, votre Machine vérifie qu’elle est bien partie sans la renvoyer.

Lorsqu’un brouillon est associé à un profil, l’aperçu d’envoi renvoie vers le nom d’utilisateur public du destinataire, ou affiche **Profil LinkedIn** si ce nom est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois ses textes approuvés.

LinkedIn ne propose pas de méthode officielle pour faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne devraient pas poser de problème. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Les réactions apparaissent sur le message correspondant. Survolez un message ou maintenez-le appuyé pour réagir depuis votre compte LinkedIn connecté. Sélectionnez à nouveau l’émoji pour retirer votre réaction.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos connexions, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message 2 heures après l’acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn** et appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Ajoutez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez **Ajouter une clé** dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, votre Machine envoie ces messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec qui vous êtes déjà en contact ou à qui vous avez déjà envoyé une invitation. Elle s’arrête pour une personne si celle-ci vous écrit ou si son profil affiche un autre nom. Chaque invitation et chaque message apparaît dans Activité.

Toute modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez de nouveau. Un ralentissement la met également en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. **Message de bienvenue LinkedIn** sur la carte indique alors qu’une intervention est nécessaire et en précise la raison. Les options **Mettre en pause** et **Arrêter** sont également disponibles.

La clé lance l’action pour une personne avec l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Séquences LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Lorsqu’elle l’est, le message de bienvenue LinkedIn ci-dessus devient l’une de vos séquences, avec les textes, les personnes et l’approbation déjà configurés. Une séquence envoie automatiquement à chaque personne que vous ajoutez les étapes que vous avez approuvées, dans les limites définies.

Sur la carte LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Lorsque la liste est fermée, elle indique le nombre de séquences actives ou en pause, ainsi que la date du prochain envoi. Elle s’ouvre automatiquement lorsqu’une séquence nécessite votre intervention. Sinon, elle reste dans l’état où vous l’avez laissée.

Appuyez sur **Nouvelle séquence** et choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un deuxième plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : une étape **Message ou invitation**, puis un message de remerciement dans l’heure suivant l’acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape est une invitation, une demande de connexion avec une note facultative, ou un message. Une étape **Message ou invitation** comprend un seul texte : il est envoyé comme message à une personne avec qui vous êtes en contact, et comme note de demande de connexion aux autres. Le compteur en dessous indique donc la place disponible pour la note. Le type d’envoi est déterminé au moment de l’envoi : une personne qui s’est connectée avec vous entre-temps recevra le message.

Une étape qui suit leur acceptation s’enchaîne naturellement. Pour les autres étapes, vous pouvez choisir de les envoyer à tout le monde, uniquement aux personnes avec qui vous êtes en contact ou uniquement à celles avec qui vous ne l’êtes pas. Elles peuvent partir immédiatement, ou après un délai de quelques minutes, heures ou jours suivant l’étape précédente ou leur acceptation. Vous pouvez ajouter, supprimer et réorganiser les étapes.

Ajoutez `first_name`, `name`, `company` ou `personal_line` entre accolades pour insérer ces informations. Si une information n’est pas connue pour une personne, celle-ci est ignorée et la raison est indiquée dans la liste.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique ce qu’il faut corriger et dans quel champ. Vos textes restent enregistrés. Un espace réservé doit être entouré d’accolades : sans elles, `first_name` serait envoyé tel quel et ne sera donc pas accepté. Si vous fermez la fenêtre avec des modifications non enregistrées, une confirmation vous sera demandée.

Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez de nouveau.

Une limite supérieure à celle de votre compte ne sera pas acceptée. Augmentez-la d’abord dans **Limites**, sur la carte LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes** et collez des liens de profils LinkedIn, un par ligne, ou appuyez sur **Importer un fichier CSV** pour importer un fichier contenant un lien, un nom et une entreprise par ligne. Vous pouvez ajouter jusqu’à 500 personnes à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence d’une personne. **Retirer** la supprime de la liste.

La liste indique lorsqu’une étape a été ignorée parce que sa condition n’était pas remplie, par exemple « Étape 1 ignorée : pas connecté » : aucun message n’a été envoyé pour cette étape. Pour une personne ajoutée sans ligne personnalisée requise par ses messages, la mention **Aucune ligne personnalisée : ajoutez-en une pour envoyer** s’affiche immédiatement.

Une séquence s’arrête pour une personne si celle-ci vous écrit, si elle a déjà reçu une invitation, si son profil est introuvable, si son profil affiche un autre nom, ou si vous appuyez sur **Arrêter**.

Une forme courte du prénom est considérée comme identique, par exemple Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom avec lequel la personne a été ajoutée. Si la séquence d’une personne s’est arrêtée parce que son profil affiche un autre nom, ajoutez-la de nouveau avec le nom indiqué sur son profil. La séquence reprend là où elle s’était arrêtée et aucun message déjà envoyé ne l’est une seconde fois.

### Une ligne personnalisée

Ajoutez `personal_line` entre accolades dans une note d’invitation ou un message pour personnaliser le texte pour chaque personne. Sous la note, la fenêtre indique le nombre de caractères restants.

La personne qui ajoute quelqu’un rédige sa ligne : vous, dans un fichier CSV avec l’en-tête `link,name,company,personal_line`, ou une clé, pour chaque personne. Vous approuvez une seule fois les textes qui l’entourent. La ligne elle-même est envoyée telle quelle, sans approbation distincte.

**Personnes** affiche les messages de chaque personne tels qu’ils seront envoyés, avec sa ligne en gras : d’abord ceux qui ont besoin d’une ligne, puis les autres. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la modifier avant son envoi, sans interrompre la séquence. **Arrêter** met fin à la séquence pour cette personne. Les personnes sans ligne sont ignorées : appuyez sur **Rédiger une ligne** pour reprendre la séquence. Activité indique ce qui a été envoyé.

Une ligne doit être en texte brut, sur une seule ligne, et compter jusqu’à 300 caractères. Elle ne peut contenir ni espaces réservés ni liens. Dans une note d’invitation, elle doit respecter la limite de 200 caractères de LinkedIn, avec le reste du texte. Cette limite est vérifiée lors de son ajout.

### Limites et horaires d’envoi

Les **Limites** de la liste des séquences s’appliquent à l’ensemble de votre compte LinkedIn, toutes séquences confondues. Les réponses envoyées depuis la Boîte de réception sont également comptabilisées :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi sa propre limite quotidienne et horaire de nouvelles personnes. Elle ne peut jamais dépasser celle du compte.

Une séquence envoie les messages pendant les heures d’envoi définies, qui correspondent à vos heures de travail sauf si vous en choisissez d’autres. Les envois sont répartis uniformément sur ces heures, sans envoi par rafale. Une étape configurée pour partir immédiatement attend elle aussi le début de cette plage horaire. En dehors de cette plage, la personne voit « Envoi prévu à 09:00 ». Si une limite est atteinte, la personne voit « En attente de la limite horaire » ou « En attente de la limite de demain ». Aucun envoi n’est abandonné. Chaque séquence indique la date de son prochain envoi prévu.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peut ajouter des personnes avec une clé Read & edit. Dans la séquence, sous **Qui peut ajouter des personnes**, appuyez sur **Nouvelle clé**. Une clé Read & edit d’une durée d’un an est créée avec le nom de la séquence, et la case est cochée. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. Enregistrez, ou approuvez de nouveau si la séquence est active. Une clé créée dans **Paramètres**, **Applis** apparaît dans la même liste. Envoyez ensuite une requête par personne :

- `POST` à l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, et `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Si les textes l’utilisent et que la personne n’a pas de valeur correspondante, elle est ignorée et la réponse le précise.
- Ajouter deux fois la même personne ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Une personne déjà dans la séquence n’est pas comptabilisée. Au-delà, la réponse indique quand il sera de nouveau possible d’ajouter des personnes.

`list_linkedin_sequences` renvoie les noms de vos séquences, et `needs_personal_line` indique les personnes concernées dans une séquence dont les textes l’utilisent. Une IA connectée dans Ask peut utiliser les mêmes deux outils. Les IA connectées avec Read & edit, comme ChatGPT ou Claude, apparaissent aussi sous **Qui peut ajouter des personnes**. Si la case est cochée, elles peuvent ajouter des personnes de la même manière.

## Connecter l’intégration

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn** et connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois connecté.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : allez dans **Plus de sources**, ouvrez LinkedIn, connectez-vous lorsque la page vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Si LinkedIn vous demande un code

LinkedIn envoie souvent un code par e-mail la première fois que votre Machine se connecte. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste ouverte pendant que vous saisissez le code.

Si LinkedIn revient au début, ou si rien ne se passe pendant deux minutes, attendez une minute puis appuyez sur **Réessayer**. Si LinkedIn affiche un contrôle antirobot, effectuez-le dans le navigateur de votre Machine.

## Déconnecter l’intégration

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, **Détails**, et enfin **Déconnecter**. La lecture s’arrête. Les données déjà récupérées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre Machine de LinkedIn

Dans LinkedIn, ouvrez Settings, Sign in and security, Where you're signed in, puis déconnectez la session du navigateur de votre Machine.
