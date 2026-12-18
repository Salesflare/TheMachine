---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine, connecté à votre compte. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: dcd941fe557c4f75
---
## Ce que l’application lit

Vos messages LinkedIn. Votre Machine les lit de temps à autre pendant vos heures d’éveil dans son propre navigateur, connecté à votre compte. Elle ne marque aucun message comme lu. Les réponses aux conversations archivées et les invitations par message sont aussi incluses, mais pas les spams.

Les fichiers, photos, GIF, vidéos et messages vocaux s’affichent sous le message dans [Boîte de réception](inbox.md) et dans les tâches. Touchez une pièce jointe pour ouvrir la conversation dans LinkedIn. Les validations et les IA connectées peuvent voir les pièces jointes. Votre Machine ne les télécharge pas.

Les fichiers affichent leur nom et leur taille quand LinkedIn fournit ces informations. Les publications partagées, les profils et les messages transférés sont identifiés par leur titre quand LinkedIn l’inclut.

Si votre Machine reçoit d’abord un message LinkedIn par les [Notifications Android](android.md), elle peut vérifier LinkedIn plus tôt pendant vos heures d’éveil. Elle effectue au maximum une vérification supplémentaire toutes les cinq minutes par connexion. Si le navigateur est occupé, elle réessaie peu après. Le message complet remplace l’aperçu dans la [Boîte de réception](inbox.md).

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. Votre Machine n’utilise que les confirmations reçues de LinkedIn lors de sa synchronisation habituelle. Si LinkedIn ne fournit pas de confirmation, aucun indicateur **Vu** ne s’affiche.

## Titres et entreprises

Votre Machine met aussi à jour les titres et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de relations. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Désormais responsable des ventes chez Acme, auparavant responsable commercial chez Acme ».

Le titre vient de son titre de profil, par exemple « Responsable des ventes chez Acme » ou « Vice-président, ventes et stratégie », jamais d’un slogan. Votre Machine trouve la personne à partir du lien de son profil, ou de son nom et de son entreprise. Si aucune entreprise ne permet de vérifier, un nom complet porté par une seule personne de votre Graph suffit. Sa page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, uniquement pendant la journée. Environ 3 000 relations prennent quelque quatre jours. Si LinkedIn bloque l’accès, votre Machine s’arrête jusqu’au lendemain.

## Ce que votre Machine peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. Une réponse est lancée lorsque vous appuyez sur **Envoyer**, depuis la Boîte de réception comme depuis une tâche. Les réponses sont envoyées dans l’ordre à l’aide du navigateur de votre Machine connecté à votre compte. Les réponses peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit d’anciens messages. Si LinkedIn ne confirme pas l’envoi, votre Machine vérifie sans renvoyer le message.

Quand un brouillon est adressé à un profil, l’aperçu d’envoi contient un lien vers le nom d’utilisateur public du destinataire, ou affiche **Profil LinkedIn** si son nom d’utilisateur est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé ses textes.

LinkedIn ne propose pas de méthode officielle pour faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé présentent très peu de risques. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Les réactions s’affichent sur le message concerné. Survolez un message ou maintenez-le appuyé pour réagir depuis le compte LinkedIn que vous avez connecté. Sélectionnez à nouveau votre emoji pour retirer la réaction.

## Message de bienvenue LinkedIn

Le modèle **Bienvenue aux nouveaux inscrits** des **Séquences LinkedIn** souhaite la bienvenue aux personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une invitation avec une note, puis un message deux heures après l’acceptation et un autre trois jours plus tard.

Utilisez **Bienvenue aux nouveaux inscrits** dans **Séquences LinkedIn** pour le configurer. Si les séquences sont désactivées, utilisez le message de bienvenue autonome :

1. Sur la carte LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn**, puis appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Dans l’un des trois champs, placez `first_name` entre accolades pour insérer le prénom de la personne. Le compteur de caractères de la note estime sa longueur avec un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, sélectionnez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez **Ajouter une clé** dans **Paramètres**, puis **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, votre Machine envoie ces messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec lesquelles vous êtes déjà en relation ou à qui vous avez déjà envoyé une invitation. Elle s’arrête pour une personne si celle-ci vous écrit ou si son profil porte un autre nom. Chaque invitation et chaque message apparaît dans Activité.

Toute modification d’un texte met le processus en pause jusqu’à ce que vous l’approuviez à nouveau. Une pause prudente le met également en pause, tout comme la déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. **Message de bienvenue LinkedIn** sur la carte indique alors que votre intervention est nécessaire et en explique la raison. Vous pouvez aussi **Mettre en pause** ou **Arrêter**.

La clé le lance pour une personne avec l’outil `start_linkedin_welcome`, en lui fournissant `name` et `linkedin_url`.

## Séquences LinkedIn

Les séquences LinkedIn sont disponibles dès que vous connectez LinkedIn. Chaque nouvelle séquence reste désactivée jusqu’à ce que vous l’approuviez. Si vous avez déjà configuré le message de bienvenue, ses textes, ses destinataires et son approbation sont conservés.

Sur la carte LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Quand la liste est fermée, elle indique le nombre de séquences actives ou en pause et la date du prochain envoi. Elle s’ouvre automatiquement quand une séquence nécessite votre intervention. Sinon, elle reste dans l’état où vous l’avez laissée.

Si le navigateur de votre Machine est occupé ou redémarre, une séquence attend puis réessaie automatiquement. Elle se met en pause uniquement si vous devez intervenir. Ouvrez-la avec **Modifier** pour voir pourquoi, puis appuyez sur **Reprendre** une fois le problème résolu.

Appuyez sur **Nouvelle séquence**, puis choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un deuxième plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : une étape **Message ou invitation**, puis un remerciement dans l’heure qui suit l’acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape consiste à envoyer une invitation, une demande de connexion avec une note facultative, ou un message. Une étape **Message ou invitation** contient un seul texte : il est envoyé comme message aux personnes avec lesquelles vous êtes en relation et comme note de demande de connexion aux autres. Le compteur indique donc la place disponible pour la note. Le type d’envoi est déterminé au moment de l’envoi : une personne qui est devenue votre relation entre-temps reçoit le message.

Une étape qui suit une acceptation s’enchaîne naturellement. Chaque autre étape peut s’adresser à tout le monde, uniquement aux personnes avec lesquelles vous êtes en relation, ou uniquement aux autres. Elle peut être envoyée immédiatement ou quelques minutes, heures ou jours après l’étape précédente, ou après l’acceptation. Vous pouvez ajouter, supprimer et réorganiser les étapes.

Placez `first_name`, `name`, `company` ou `personal_line` entre accolades pour insérer ces informations. Les personnes dont une information est inconnue sont ignorées, et la raison est indiquée dans la liste.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique quoi corriger, au niveau du champ concerné, et vos textes restent enregistrés. Un espace réservé doit être entouré d’accolades : `first_name` sans accolades serait envoyé tel quel, donc il n’est pas accepté. Si vous fermez la fenêtre avec des modifications non enregistrées, une confirmation vous est d’abord demandée.

Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau.

Une limite supérieure à celle de votre compte n’est pas acceptée. Augmentez-la d’abord avec **Limites** sur la carte LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes**, puis collez des liens vers des profils LinkedIn, un par ligne, ou choisissez **Importer un fichier CSV** contenant un lien, un nom et une entreprise par ligne. Vous pouvez en ajouter jusqu’à 500 à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence pour une personne et **Retirer** la supprime de la liste.

La liste indique quand une étape a été ignorée parce que sa condition n’était pas remplie, par exemple « Étape 1 ignorée : pas en relation ». Aucun message n’a été envoyé pour cette étape. Si une personne est ajoutée sans la ligne personnalisée requise pour ses messages, **Aucune ligne personnalisée : ajoutez-en une pour envoyer** s’affiche immédiatement.

La séquence s’arrête pour une personne si elle vous écrit, si vous lui avez déjà envoyé une invitation, si son profil est introuvable ou porte un autre nom, ou si vous appuyez sur **Arrêter**.

Une forme courte du prénom est considérée comme le même nom, par exemple Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom avec lequel la personne a été ajoutée. Si la séquence s’est arrêtée parce que le profil porte un autre nom, ajoutez à nouveau la personne avec le nom indiqué sur son profil. La séquence reprend là où elle s’était arrêtée et aucun message déjà envoyé ne sera renvoyé.

### Une ligne personnalisée

Placez `personal_line` entre accolades dans une note d’invitation ou un message pour personnaliser le texte pour chaque personne. Sous la note, la fenêtre indique le nombre de caractères encore disponibles.

La personne qui ajoute le destinataire rédige cette ligne : vous, dans un fichier CSV avec l’en-tête `link,name,company,personal_line`, ou une clé, avec chaque personne. Vous approuvez une seule fois les textes qui l’entourent. La ligne elle-même est envoyée telle quelle, sans approbation distincte.

**Personnes** affiche les messages de chaque destinataire tels qu’ils seront envoyés, avec sa ligne en gras : d’abord la personne qui en a besoin, puis la personne suivante. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la changer tant qu’elle n’a pas été envoyée, sans interrompre la séquence. **Arrêter** met fin à la séquence pour cette personne. Si une personne n’a pas de ligne, son envoi est ignoré. Appuyez sur **Rédiger une ligne** pour reprendre la séquence. Activité indique ce qui a été envoyé.

Une ligne doit tenir sur une seule ligne de texte brut et ne peut pas dépasser 300 caractères. Elle ne peut contenir ni espace réservé ni lien. Dans une note d’invitation, elle doit respecter la limite de 200 caractères de LinkedIn avec le reste du texte. Cette limite est vérifiée au moment où vous ajoutez la ligne.

### Limites et heures d’envoi

Les **Limites** de la liste Séquences s’appliquent à l’ensemble de votre compte LinkedIn, toutes séquences confondues. Les réponses envoyées depuis la Boîte de réception sont également prises en compte :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi sa propre limite quotidienne et horaire de nouveaux destinataires, qui ne peut pas dépasser celle du compte.

Une séquence répartit les envois sur ses heures d’envoi, qui correspondent à vos heures de travail sauf si vous en choisissez d’autres. Même une étape configurée pour partir immédiatement attend que ses heures et ses limites le permettent. Chaque séquence indique la date du prochain envoi prévu.

Dans **Personnes**, seul le destinataire prévu pour le prochain envoi affiche « Envoi à ». Les suivants voient une estimation, arrondie à cinq minutes pour aujourd’hui ou demain, et au jour de la semaine pour les dates plus éloignées. Ces estimations peuvent changer selon les réponses et les acceptations, ou selon les autres envois qui utilisent les limites du compte. Aucune estimation n’est affichée pour les personnes qui ont besoin d’une ligne, attendent une acceptation ou sont trop loin dans la séquence.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peut ajouter des personnes avec une clé Read & edit. Dans la séquence, sous **Qui peut ajouter des personnes**, appuyez sur **Nouvelle clé**. Une clé Read & edit portant le nom de la séquence est créée pour un an et activée. Copiez-la immédiatement : elle ne s’affiche qu’une seule fois. Enregistrez, ou approuvez à nouveau si la séquence est active. Une clé créée dans **Paramètres**, **Applis** figure aussi dans la même liste. Envoyez ensuite une requête par personne :

- `POST` à l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, et `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Sinon, les personnes sans cette information sont ignorées et la réponse l’indique.
- Ajouter deux fois la même personne ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Une personne déjà dans la séquence n’est pas comptabilisée. Au-delà, la réponse indique quand vous pourrez recommencer.

`list_linkedin_sequences` fournit les noms de vos séquences, ainsi que `needs_personal_line` pour une séquence dont les textes l’utilisent. Une IA connectée dans Ask peut utiliser les mêmes deux outils. Les IA connectées avec Read & edit, comme ChatGPT ou Claude, apparaissent aussi sous **Qui peut ajouter des personnes**. Une fois activées, elles peuvent ajouter des personnes de la même façon.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez LinkedIn.
2. Sélectionnez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : accédez à **Plus de sources**, ouvrez LinkedIn, connectez-vous lorsqu’on vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` fait la même chose dans un terminal.

Un deuxième compte LinkedIn utilise son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

La première fois que votre Machine se connecte, LinkedIn envoie souvent un code par e-mail. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification antirobot, effectuez-la dans le navigateur de votre Machine.

## Supprimer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez LinkedIn, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les éléments déjà importés sont conservés.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
