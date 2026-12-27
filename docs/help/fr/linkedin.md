---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine, où votre session est ouverte. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 9900d0d2cebeedc5
---
## Ce que la connexion lit

Vos messages LinkedIn. Votre Machine les lit de temps en temps pendant vos heures d’éveil, dans son propre navigateur où votre session est ouverte. Elle ne marque aucun message comme lu. Les réponses aux conversations archivées et les demandes de message sont aussi prises en compte, mais pas les spams.

Les fichiers, photos, GIF, vidéos et messages vocaux s’affichent sous le message dans [Boîte de réception](inbox.md) et dans les tâches. Touchez une pièce jointe pour ouvrir la conversation dans LinkedIn. Les personnes qui vérifient les messages et les IA connectées peuvent voir les pièces jointes. Votre Machine ne les télécharge pas.

Quand LinkedIn fournit leur nom et leur taille, ces informations s’affichent pour les fichiers. Les publications partagées, les profils et les messages transférés sont identifiés par leur titre lorsque LinkedIn le fournit.

Si votre Machine reçoit d’abord un message LinkedIn par les [Notifications Android](android.md), elle peut vérifier LinkedIn plus tôt pendant vos heures d’éveil. Elle effectue au maximum une vérification supplémentaire toutes les cinq minutes par connexion. Si le navigateur est occupé, elle réessaie peu après. Le message complet remplace l’aperçu dans la [Boîte de réception](inbox.md).

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. The Machine utilise uniquement les confirmations que LinkedIn lui transmet lors de sa synchronisation habituelle. Si LinkedIn ne transmet pas de confirmation, aucun indicateur **Vu** ne s’affiche.

## Titres et entreprises

Votre Machine tient aussi à jour les titres et les entreprises de vos connexions LinkedIn déjà présentes dans votre Graph, à partir de votre liste Connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Maintenant Head of Sales chez Acme, auparavant Sales Lead chez Acme ».

Le titre provient de son en-tête, par exemple « Head of Sales chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. Votre Machine identifie la personne grâce au lien vers son profil, ou à son nom et à son entreprise. Si aucune entreprise n’est indiquée pour faire la comparaison, un nom complet que porte une seule personne de votre Graph suffit. Sa page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, uniquement pendant la journée. La lecture d’environ 3 000 connexions prend quatre jours. Si LinkedIn bloque l’accès, votre Machine s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. L’envoi d’une réponse commence quand vous appuyez sur **Envoyer**, que ce soit dans la Boîte de réception ou dans une tâche. Les réponses sont envoyées dans l’ordre depuis le navigateur de votre Machine, où votre session est ouverte. Elles peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit d’anciens messages. Si LinkedIn ne confirme pas l’envoi, votre Machine vérifie si la réponse est bien partie, sans la renvoyer.

Lorsqu’un brouillon est destiné à un profil, son aperçu d’envoi contient un lien vers l’identifiant public du destinataire ou affiche **Profil LinkedIn** si cet identifiant est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé les textes.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne risquent pas de causer de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions s’affichent sur le message concerné. Survolez un message ou maintenez votre doigt dessus pour réagir depuis le compte LinkedIn connecté. Choisissez à nouveau le même emoji pour retirer votre réaction.

## Message de bienvenue LinkedIn

Le modèle **Bienvenue aux nouveaux inscrits** des **Séquences LinkedIn** souhaite la bienvenue aux personnes ajoutées par l’une de vos connexions, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message deux heures après l’acceptation et un autre trois jours plus tard.

Utilisez **Bienvenue aux nouveaux inscrits** dans **Séquences LinkedIn** pour le configurer. Si les séquences sont désactivées, utilisez le message de bienvenue autonome :

1. Sur la fiche LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn**, puis appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Ajoutez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez les indications de **Ajouter une clé** dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, les messages sont envoyés automatiquement pendant vos heures de travail. Le système ignore les personnes avec qui vous êtes déjà en relation ou que vous avez déjà invitées, et s’arrête si une personne vous écrit ou si son profil indique un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met le processus en pause jusqu’à ce que vous l’approuviez à nouveau. Une pause manuelle fait de même, tout comme la déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. **Message de bienvenue LinkedIn** sur la fiche vous indique alors que votre intervention est nécessaire et pourquoi. Vous pouvez aussi choisir **Mettre en pause** ou **Arrêter**.

La clé lance le processus pour une personne avec l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Séquences LinkedIn

Les séquences LinkedIn sont disponibles lorsque vous connectez LinkedIn. Chaque nouvelle séquence reste désactivée jusqu’à ce que vous l’approuviez. Si vous avez déjà configuré le message de bienvenue, ses textes, ses personnes et son approbation sont conservés.

Sur la fiche LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Quand la liste est fermée, elle indique le nombre de séquences actives ou en pause et la date du prochain envoi. Elle s’ouvre automatiquement lorsqu’une séquence nécessite votre intervention. Sinon, elle reste dans l’état où vous l’avez laissée.

Si le navigateur de votre Machine est occupé ou redémarre, une séquence attend et réessaie automatiquement. Elle se met en pause uniquement si vous devez intervenir : ouvrez-la avec **Modifier** pour comprendre pourquoi, puis appuyez sur **Reprendre** une fois le problème réglé.

Appuyez sur **Nouvelle séquence** et choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un deuxième plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : une étape **Message ou invitation**, puis un message de remerciement dans l’heure qui suit l’acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape consiste à envoyer une invitation, une demande de connexion avec une note facultative, ou un message. Une étape **Message ou invitation** utilise un seul texte : elle l’envoie comme message aux personnes avec qui vous êtes en relation et comme note de demande de connexion aux autres. Le compteur en dessous indique donc la limite de caractères de la note. Le choix se fait au moment de l’envoi : une personne qui est entrée en relation avec vous entre-temps reçoit le message.

Une étape qui suit l’acceptation est déclenchée naturellement après celle-ci. Pour toutes les autres étapes, choisissez les destinataires : tout le monde, les personnes avec qui vous êtes déjà en relation ou celles avec qui vous ne l’êtes pas. Choisissez aussi si l’étape est envoyée immédiatement, quelques minutes, quelques heures ou quelques jours après l’étape précédente, ou après l’acceptation. Vous pouvez ajouter, retirer et réorganiser les étapes.

Ajoutez `first_name`, `name`, `company` ou `personal_line` entre accolades pour les remplacer par les informations correspondantes. Si une information est inconnue pour une personne, celle-ci est ignorée et la raison est indiquée dans la liste.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique quoi corriger, au niveau du champ concerné. Vos textes restent enregistrés. Les accolades sont nécessaires autour d’un espace réservé : sans elles, `first_name` serait envoyé comme un mot, et n’est donc pas accepté. Si vous fermez la fenêtre avec des modifications non enregistrées, une confirmation vous est demandée.

Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau.

Une limite supérieure à celle de votre compte n’est pas acceptée. Augmentez d’abord cette limite avec **Limites** sur la fiche LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes** et collez des liens vers des profils LinkedIn, un par ligne, ou **Importer un fichier CSV** contenant un lien, un nom et une entreprise par ligne. Vous pouvez en ajouter jusqu’à 500 à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence pour une personne, et **Retirer** la supprime de la liste.

La liste indique quand une étape a été ignorée parce que sa condition n’était pas remplie, par exemple « Étape 1 ignorée : pas en relation ». Aucun message n’a été envoyé pour cette étape. Si une personne a été ajoutée sans la ligne personnalisée requise pour ses messages, **Aucune ligne personnalisée : ajoutez-en une pour envoyer** s’affiche immédiatement.

La séquence s’arrête pour une personne si elle vous écrit, si elle a déjà été invitée, si son profil est introuvable, si son profil indique un autre nom ou si vous appuyez sur **Arrêter**.

Une forme courte du prénom est considérée comme le même nom, par exemple Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom indiqué lors de l’ajout. Si la séquence s’est arrêtée parce que le profil indique un autre nom, ajoutez de nouveau la personne en utilisant le nom indiqué sur son profil. La séquence reprend là où elle s’était arrêtée et aucun message déjà envoyé ne l’est à nouveau.

### Une ligne personnalisée

Ajoutez `personal_line` entre accolades dans une note d’invitation ou un message pour personnaliser le texte pour chaque personne. Sous la note, la fenêtre indique le nombre de caractères qu’il vous reste.

La personne qui ajoute le destinataire rédige la ligne : vous, dans un fichier CSV dont l’en-tête est `link,name,company,personal_line`, ou une clé, avec chaque personne. Vous approuvez une seule fois les textes qui l’entourent. La ligne elle-même est envoyée telle qu’elle a été écrite, sans approbation distincte.

**Personnes** affiche les messages de chaque personne tels qu’ils seront envoyés, avec sa ligne en gras : d’abord les personnes qui en ont besoin, puis celles qui suivront. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la changer jusqu’à son envoi, sans interrompre la séquence. **Arrêter** met fin à la séquence pour cette personne. Les personnes sans ligne sont ignorées : appuyez sur **Rédiger une ligne** pour les inclure. Activité indique ce qui a été envoyé.

Une ligne doit être composée d’une seule ligne de texte brut, de 300 caractères maximum, sans espace réservé ni lien. Dans une note d’invitation, elle doit tenir dans la limite de 200 caractères de LinkedIn avec le reste du texte. Cette limite est vérifiée lors de l’ajout.

### Limites et heures d’envoi

Les **Limites** de la liste Séquences s’appliquent à l’ensemble de votre compte LinkedIn, toutes séquences confondues. Les réponses envoyées depuis la Boîte de réception sont aussi comptabilisées :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi sa propre limite quotidienne et horaire de nouveaux destinataires, qui ne peut jamais dépasser celle du compte.

Une séquence répartit les envois sur ses heures d’envoi, qui correspondent à vos heures de travail, sauf si vous en choisissez d’autres. Même une étape configurée pour partir immédiatement attend que les heures et les limites le permettent. Chaque séquence indique la date prévue du prochain envoi.

Dans **Personnes**, seule la personne qui doit recevoir le prochain message voit la mention « Envoi prévu ». Pour les suivantes, une estimation s’affiche : arrondie à cinq minutes pour aujourd’hui et demain, et au jour de la semaine pour les dates plus éloignées. Les estimations peuvent changer si des personnes répondent ou acceptent, ou si d’autres envois utilisent les limites du compte. Aucune estimation ne s’affiche pour une personne qui doit fournir une ligne, qui attend une acceptation ou dont l’envoi est prévu trop loin dans le temps.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peuvent ajouter des personnes avec une clé Read & edit. Dans la séquence, sous **Qui peut ajouter des personnes**, appuyez sur **Nouvelle clé**. Une clé Read & edit d’un an est créée au nom de la séquence et cochée. Copiez-la tout de suite : elle ne s’affiche qu’une seule fois. Enregistrez, ou approuvez de nouveau si la séquence est active. Une clé créée dans **Paramètres**, **Applis** apparaît aussi dans la même liste. Envoyez ensuite une requête par personne :

- `POST` à l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, et `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Dans le cas contraire, les personnes sans cette information sont ignorées et la réponse l’indique.
- Ajouter une personne deux fois ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Une personne déjà dans la séquence n’est pas comptabilisée. Au-delà de cette limite, la réponse indique quand vous pourrez recommencer.

`list_linkedin_sequences` fournit les noms de vos séquences, et `needs_personal_line` permet d’en ajouter une lorsque ses textes utilisent cette information. Une IA connectée dans Ask peut utiliser les deux mêmes outils. Les IA connectées avec une clé Read & edit, comme ChatGPT ou Claude, apparaissent aussi sous **Qui peut ajouter des personnes**. Une fois cochées, elles peuvent ajouter des personnes de la même façon.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn** et ouvrez votre session dans le navigateur de votre Machine. La connexion se fait automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : accédez à **Autres sources**, ouvrez LinkedIn, ouvrez votre session lorsque vous y êtes invité, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Votre Machine a été déconnectée d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail lors de la première connexion de votre Machine. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn et **Détails**, puis appuyez sur **Déconnecter**. La lecture s’arrête. Les informations déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session sur LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
