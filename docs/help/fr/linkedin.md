---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine, où votre compte est connecté. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: d1de85cbbf8f6f49
---
## Ce que la connexion lit

Vos messages LinkedIn. Elle les lit de temps en temps pendant vos heures d’éveil, dans le navigateur de votre Machine, où vous êtes connecté. Elle ne marque aucun message comme lu. Les réponses aux conversations que vous avez archivées et les demandes de message sont également récupérées. Les spams sont ignorés.

Si votre Machine reçoit d’abord un message LinkedIn par les [Notifications Android](android.md), elle peut vérifier LinkedIn plus tôt pendant vos heures d’éveil. Elle effectue au maximum une vérification supplémentaire toutes les cinq minutes par connexion. Si le navigateur est occupé, elle réessaie peu après. Le message complet remplace l’aperçu dans la [Boîte de réception](inbox.md).

Dans la [Boîte de réception](inbox.md), **Vu** indique que LinkedIn a signalé comme lu le dernier message. The Machine utilise uniquement les accusés de lecture que LinkedIn lui transmet lors de sa synchronisation habituelle. Si LinkedIn ne transmet pas d’accusé, aucun indicateur **Vu** ne s’affiche.

## Postes et entreprises

Elle actualise aussi les postes et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le poste ou l’entreprise d’une personne change, son fil d’activité l’indique, par exemple : « Responsable commercial chez Acme, auparavant chef des ventes chez Acme ».

Le poste vient de son titre de profil, par exemple « Responsable commercial chez Acme » ou « Vice-président des ventes et de la stratégie », jamais d’un slogan. Elle identifie les personnes à partir du lien de leur profil, ou de leur nom et de leur entreprise. Si aucune entreprise ne permet de faire la comparaison, un nom complet suffit à condition qu’une seule personne de votre Graph le porte. Sa page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, et uniquement en journée. Il faut environ quatre jours pour parcourir 3 000 relations. Si LinkedIn bloque les requêtes, la lecture s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. Une réponse est envoyée dès que vous appuyez sur **Envoyer**, que ce soit depuis la Boîte de réception ou une tâche. Les réponses sont envoyées dans l’ordre, depuis le navigateur de votre Machine où votre compte est connecté. Les réponses peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit d’anciens messages. Si LinkedIn ne confirme pas une réponse, votre Machine vérifie qu’elle a bien été envoyée sans la renvoyer.

Quand un brouillon est destiné à un profil, l’aperçu d’envoi renvoie vers l’identifiant public du destinataire, ou affiche **Profil LinkedIn** si cet identifiant est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé ses textes.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi ponctuel d’un message que vous avez approuvé ne devraient poser aucun problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions s’affichent sur le message concerné. Survolez un message ou appuyez longuement dessus pour réagir depuis votre compte LinkedIn connecté. Sélectionnez de nouveau le même emoji pour le retirer.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle accueille les personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une invitation avec une note, puis un message deux heures après son acceptation et un autre trois jours plus tard.

1. Sur la carte LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn** et appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Insérez `first_name` entre accolades dans l’un des trois champs pour ajouter le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Lecture et modification, suivez **Ajouter une clé** dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, ces messages sont envoyés automatiquement pendant vos heures de travail. La séquence ignore les personnes avec qui vous êtes déjà en relation ou à qui vous avez déjà envoyé une invitation. Elle s’arrête pour une personne si celle-ci vous écrit ou si son profil affiche un autre nom. Chaque invitation et chaque message apparaît dans Activité.

Toute modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau. Le mode prudent la met aussi en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. **Message de bienvenue LinkedIn** sur la carte indique alors qu’une intervention est nécessaire et en précise la raison. Vous pouvez aussi **Mettre en pause** ou **Arrêter** la séquence.

La clé la démarre pour une personne à l’aide de l’outil `start_linkedin_welcome`, en transmettant son `name` et son `linkedin_url`.

## Séquences LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Là où elle est proposée, le message de bienvenue LinkedIn ci-dessus devient l’une de vos séquences, avec les mêmes textes, personnes et approbations. Une séquence envoie automatiquement à chaque personne que vous ajoutez les étapes que vous avez approuvées, dans les limites définies.

Sur la carte LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Lorsque la liste est fermée, elle indique le nombre de séquences actives ou en pause, ainsi que l’heure du prochain envoi. Elle s’ouvre automatiquement lorsqu’une séquence nécessite votre intervention. Sinon, elle reste dans l’état où vous l’avez laissée.

Appuyez sur **Nouvelle séquence** et choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un second plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : une étape **Message ou invitation**, puis un remerciement dans l’heure qui suit l’acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape consiste à envoyer une invitation, une demande de connexion avec une note facultative, ou un message. Une étape **Message ou invitation** comporte un seul texte : il est envoyé comme message aux personnes avec qui vous êtes en relation, et comme note d’invitation aux autres. Le compteur affiché en dessous indique donc la place disponible pour la note. Le type d’envoi est déterminé au moment de l’envoi : une personne qui s’est connectée avec vous entre-temps reçoit le message.

Une étape prévue après l’acceptation est envoyée à la suite de celle-ci. Chaque autre étape peut être envoyée à tout le monde, uniquement aux personnes avec qui vous êtes en relation, ou uniquement à celles avec qui vous ne l’êtes pas. Vous pouvez la programmer immédiatement, ou quelques minutes, heures ou jours après l’étape précédente ou après l’acceptation. Ajoutez, supprimez et réorganisez les étapes.

Insérez `first_name`, `name`, `company` ou `personal_line` entre accolades pour les remplacer par les informations correspondantes. Les personnes pour lesquelles une information est inconnue sont ignorées, et la raison est indiquée dans la liste.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique ce qu’il faut corriger, dans le champ concerné, et vos textes restent enregistrés. Un espace réservé doit être entouré d’accolades : sans elles, `first_name` serait envoyé tel quel et ne sera donc pas accepté. Si vous fermez la fenêtre avec des modifications non enregistrées, une confirmation vous sera demandée.

Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau.

Une limite supérieure à celle de votre compte n’est pas acceptée. Augmentez-la d’abord avec **Limites** sur la carte LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes**, puis collez des liens de profils LinkedIn, un par ligne, ou sélectionnez **Importer un fichier CSV** contenant un lien, un nom et une entreprise par ligne. Vous pouvez ajouter jusqu’à 500 personnes à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence d’une personne, tandis que **Retirer** la supprime.

La liste indique quand une étape a été ignorée parce que sa condition n’était pas remplie, par exemple : « Étape 1 ignorée : pas en relation ». Aucun message n’a alors été envoyé pour cette étape. Si une personne ajoutée n’a pas la ligne personnalisée requise par ses messages, **Aucune ligne personnalisée : ajoutez-en une pour envoyer** s’affiche immédiatement.

La séquence s’arrête pour une personne si celle-ci vous écrit, si vous lui avez déjà envoyé une invitation, si son profil est introuvable, si son profil affiche un autre nom ou si vous appuyez sur **Arrêter**.

Un diminutif est considéré comme le même prénom, par exemple Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom avec lequel la personne a été ajoutée. Si la séquence s’est arrêtée parce que le profil affiche un autre nom, ajoutez de nouveau la personne avec le nom indiqué sur son profil. La séquence reprend là où elle s’était arrêtée, sans renvoyer les messages déjà envoyés.

### Une ligne personnalisée

Insérez `personal_line` entre accolades dans une note d’invitation ou un message pour envoyer un texte différent à chaque personne. Sous la note, la fenêtre indique le nombre de caractères qu’il reste.

La personne qui ajoute le contact rédige cette ligne : vous, dans un fichier CSV avec l’en-tête `link,name,company,personal_line`, ou une clé, pour chaque personne. Vous approuvez une seule fois les textes qui l’entourent. La ligne est envoyée telle quelle, sans approbation distincte.

**Personnes** affiche les messages de chaque personne comme ils seront envoyés, avec sa ligne en gras : d’abord les personnes pour lesquelles une ligne est requise, puis les autres. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la changer jusqu’à son envoi, sans interrompre la séquence. **Arrêter** met fin à la séquence pour cette personne. Les personnes sans ligne sont ignorées. Appuyez sur **Rédiger une ligne** pour qu’elles reprennent. Activité indique ce qui a été envoyé.

Une ligne doit tenir sur une seule ligne de texte brut, faire au maximum 300 caractères et ne contenir ni espace réservé ni lien. Dans une note d’invitation, elle doit tenir dans la limite de 200 caractères de LinkedIn avec le reste du texte. Cela est vérifié au moment où vous l’ajoutez.

### Limites et heures d’envoi

Les **Limites** définies dans la liste des séquences s’appliquent à tout votre compte LinkedIn, toutes séquences confondues. Les réponses envoyées depuis la Boîte de réception sont également comptabilisées :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi ses propres limites quotidiennes et horaires pour les nouvelles personnes, qui ne peuvent pas dépasser celles du compte.

Une séquence envoie les messages pendant ses heures d’envoi, vos heures de travail sauf si vous en choisissez d’autres. Les envois sont répartis sur cette plage horaire pour éviter les envois groupés. Même une étape prévue pour être envoyée immédiatement attend ces heures. En dehors de cette plage, l’état d’une personne indique « Envoi à 09:00 ». Lorsque la limite est atteinte, l’état indique « En attente de la limite horaire » ou « En attente de la limite de demain ». Aucun envoi n’est supprimé. Chaque séquence indique l’heure de son prochain envoi prévu.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peut ajouter des personnes à l’aide d’une clé Lecture et modification. Dans la séquence, sous **Qui peut ajouter des personnes**, appuyez sur **Nouvelle clé**. Une clé Lecture et modification nommée d’après la séquence est créée pour un an et cochée. Copiez-la tout de suite : elle ne s’affiche qu’une seule fois. Enregistrez, ou approuvez de nouveau si la séquence est active. Une clé créée dans **Paramètres**, **Applis** apparaît dans la même liste. Envoyez ensuite une requête par personne :

- `POST` à l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, ainsi que `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Sinon, les personnes pour qui cette donnée est manquante sont ignorées, et la réponse l’indique.
- Ajouter une personne deux fois ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Les personnes déjà présentes ne sont pas comptabilisées. Au-delà, la réponse indique quand vous pourrez recommencer.

`list_linkedin_sequences` fournit les noms de vos séquences, et `needs_personal_line` pour celles dont les textes l’utilisent. Une IA connectée dans Ask peut utiliser les deux mêmes outils. Les IA connectées avec les droits Lecture et modification, comme ChatGPT ou Claude, apparaissent également sous **Qui peut ajouter des personnes**. Une fois cochées, elles peuvent ajouter des personnes de la même façon.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois connecté.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration à app.themachine.computer/setup : ouvrez **Autres sources**, sélectionnez LinkedIn, connectez-vous lorsque vous y êtes invité, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` fait la même chose dans un terminal.

Un deuxième compte LinkedIn utilise son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail lors de la première connexion de votre Machine. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant la saisie.

Si LinkedIn revient au début, ou si rien ne se passe pendant deux minutes, attendez une minute et appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez LinkedIn, puis **Détails** et **Déconnecter**. La lecture s’arrête, mais les informations déjà récupérées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session sur LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
