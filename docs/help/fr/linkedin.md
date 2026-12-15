---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine, connecté à votre compte. Elle ne répond qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 00be4c664004ad20
---
## Ce que LinkedIn lit

Vos messages LinkedIn. Votre Machine les lit de temps à autre pendant vos heures d’éveil dans son propre navigateur, connecté à votre compte. Elle ne marque aucun message comme lu. Les réponses aux conversations que vous avez archivées et les demandes de message sont aussi incluses. Le spam est exclu.

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. The Machine n’utilise que les confirmations de lecture que LinkedIn lui communique lors de ses synchronisations habituelles. Si LinkedIn ne lui en fournit pas, aucun indicateur **Vu** n’apparaît.

## Titres et entreprises

Votre Machine tient aussi à jour les titres et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de Connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Responsable des ventes chez Acme, auparavant responsable commercial chez Acme ».

Le titre provient de son titre de profil, par exemple « Responsable des ventes chez Acme » ou « Vice-président, ventes et stratégie », jamais d’un slogan. Votre Machine retrouve les personnes grâce au lien vers leur profil, ou à leur nom et leur entreprise. Si aucune entreprise ne permet de les distinguer, un nom complet suffit s’il n’est associé qu’à une seule personne dans votre Graph. Leur page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, et uniquement pendant la journée. Environ 3 000 relations prennent près de quatre jours. Si LinkedIn s’y oppose, votre Machine s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. Pour lancer une réponse, appuyez sur **Envoyer**, depuis la Boîte de réception comme depuis une tâche. Les réponses sont envoyées dans l’ordre, depuis le navigateur de votre Machine connecté à votre compte. Votre Machine peut réutiliser un onglet en arrière-plan pendant qu’elle lit des messages plus anciens. Si LinkedIn ne confirme pas une réponse, votre Machine vérifie si elle a été envoyée sans la renvoyer.

Quand un brouillon est adressé à un profil, l’aperçu de son envoi contient un lien vers le nom d’utilisateur public du destinataire, ou affiche **Profil LinkedIn** si ce nom d’utilisateur est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé les textes.

LinkedIn ne propose pas de méthode officielle pour faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé risquent très peu de poser problème. En revanche, les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions apparaissent sur le message concerné. Pour réagir à un message, utilisez LinkedIn. Cette connexion ne peut pas envoyer de réactions.

## Message de bienvenue LinkedIn

Cette option n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes qu’une de vos relations ajoute, comme lors d’une inscription via Zapier : une demande de connexion avec une note, puis un message 2 heures après l’acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn**, puis appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Placez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en utilisant un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez les instructions sous **Ajouter une clé**, dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, votre Machine envoie ces messages toute seule, pendant vos heures de travail. Elle ignore les personnes avec lesquelles vous êtes déjà en relation ou que vous avez déjà invitées, et s’arrête pour une personne si elle vous écrit ou si son profil porte un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez de nouveau. Un problème la met aussi en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. **Message de bienvenue LinkedIn** sur la carte vous indique alors que votre intervention est nécessaire et pourquoi. Vous pouvez aussi **Mettre en pause** ou **Arrêter** la séquence.

La clé démarre le processus pour une personne avec l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Séquences LinkedIn

Cette option n’est pas encore disponible sur toutes les Machines. Lorsqu’elle l’est, le message de bienvenue LinkedIn ci-dessus devient l’une de vos séquences, avec les textes, les personnes et les approbations déjà définis. Une séquence envoie automatiquement à chaque personne que vous ajoutez les étapes que vous avez approuvées, dans les limites définies.

Sur la carte LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Quand la liste est fermée, elle indique le nombre de séquences actives ou en pause, ainsi que la date du prochain envoi. Elle s’ouvre automatiquement quand une séquence a besoin de vous. Sinon, elle reste dans l’état où vous l’avez laissée.

Appuyez sur **Nouvelle séquence**, puis choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un deuxième plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : un message si vous êtes en relation. Sinon, une demande de connexion avec une note, puis un remerciement dans l’heure qui suit l’acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape peut être une invitation, une demande de connexion avec une note facultative ou un message. Elle peut être envoyée à tout le monde, uniquement aux personnes avec lesquelles vous êtes en relation ou uniquement à celles avec lesquelles vous ne l’êtes pas. Elle peut partir immédiatement, après un certain nombre de minutes, d’heures ou de jours suivant l’étape précédente, ou après l’acceptation. Vous pouvez ajouter, supprimer et réorganiser les étapes.

Placez `first_name`, `name`, `company` ou `personal_line` entre accolades pour les remplacer par les valeurs correspondantes. Si une valeur est inconnue pour une personne, elle est ignorée et la liste indique pourquoi.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique ce qu’il faut corriger, au niveau du champ concerné, et vos textes restent enregistrés. Un espace réservé doit être entouré d’accolades : `first_name` sans accolades serait envoyé tel quel, donc il n’est pas accepté. Si vous fermez la fenêtre avec des modifications non enregistrées, une confirmation vous est demandée.

Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez de nouveau.

Une limite supérieure à celle de votre compte n’est pas acceptée. Augmentez-la d’abord à l’aide de **Limites** sur la carte LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes** et collez des liens vers des profils LinkedIn, un par ligne, ou sur **Importer un fichier CSV** pour importer un fichier contenant un lien, un nom et une entreprise par ligne. Vous pouvez ajouter jusqu’à 500 personnes à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence pour une personne. **Retirer** la supprime de la liste.

La séquence s’arrête pour une personne si elle vous écrit, si elle a déjà été invitée, si son profil est introuvable, si son profil porte un autre nom, ou si vous appuyez sur **Arrêter**.

Une forme courte d’un prénom est considérée comme le même prénom, par exemple Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom avec lequel la personne a été ajoutée. Si une personne a été arrêtée parce que le profil porte un autre nom, ajoutez-la à nouveau avec le nom indiqué sur son profil. La séquence reprend à l’étape où elle s’était arrêtée et aucun message déjà envoyé ne l’est à nouveau.

### Une ligne personnalisée

Placez `personal_line` entre accolades dans une note d’invitation ou un message pour écrire un texte différent pour chaque personne. Sous la note, la fenêtre indique le nombre de caractères restants.

La personne qui ajoute la personne rédige cette ligne : vous, dans un fichier CSV dont l’en-tête est `link,name,company,personal_line`, ou une clé, avec chaque personne. Vous approuvez une seule fois les textes qui l’entourent. La ligne est envoyée telle quelle, sans approbation distincte.

**Personnes** affiche les messages de chaque personne tels qu’ils seront envoyés, avec sa ligne en gras. Les personnes qui ont besoin d’une ligne apparaissent d’abord, suivies de celles qui passent ensuite. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la modifier jusqu’à son envoi, sans interrompre la séquence. **Arrêter** met fin à la séquence pour cette personne. Si une personne n’a pas de ligne, elle est ignorée. Appuyez sur **Rédiger une ligne** pour qu’elle continue. Activité indique ce qui a été envoyé.

Une ligne doit être un texte brut sur une seule ligne, de 300 caractères maximum, sans espace réservé ni lien. Dans une note d’invitation, elle doit tenir dans la limite de 200 caractères de LinkedIn, avec le reste du texte. Cette limite est vérifiée quand vous l’ajoutez.

### Limites et heures d’envoi

Les **Limites** de la liste des séquences s’appliquent à tout votre compte LinkedIn, toutes séquences confondues. Les réponses envoyées depuis la Boîte de réception comptent aussi :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi sa propre limite quotidienne et horaire pour les nouvelles personnes, qui ne peut jamais dépasser celle du compte.

Une séquence envoie les messages pendant ses heures d’envoi, c’est-à-dire pendant vos heures de travail, sauf si vous en choisissez d’autres. Les envois sont répartis uniformément sur cette période pour éviter les envois groupés. Une étape configurée pour partir immédiatement attend aussi ces heures. En dehors de cette période, une personne voit le message « Envoi à 09:00 ». Si une limite est dépassée, elle voit « En attente de la limite horaire » ou « En attente de la limite de demain ». Aucun envoi n’est supprimé. Chaque séquence indique la date de son prochain envoi prévu.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peut ajouter des personnes à l’aide d’une clé Read & edit. Créez une clé dans **Paramètres**, **Applis**, cochez-la sous **Ajouter des personnes avec votre clé API** dans la séquence, puis approuvez de nouveau. Envoyez ensuite une requête par personne :

- `POST` à l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, et `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Si c’est le cas, les personnes qui n’ont pas cette valeur sont ignorées et la réponse l’indique.
- L’ajout d’une même personne plusieurs fois ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Les personnes déjà présentes ne sont pas comptabilisées. Au-delà de cette limite, la réponse indique quand vous pourrez recommencer.

`list_linkedin_sequences` fournit les noms de vos séquences, et `needs_personal_line` fournit celui de la séquence dont les textes l’utilisent. Une IA connectée dans Ask peut utiliser les deux mêmes outils.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : accédez à **Autres sources**, ouvrez LinkedIn, connectez-vous quand la page vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` fait la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail la première fois que votre Machine se connecte. Saisissez-le dans la boîte de dialogue de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, patientez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez LinkedIn, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà importées restent présentes.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre Machine de LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
