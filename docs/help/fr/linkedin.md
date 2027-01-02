---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur connecté de votre Machine. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_catch_up.py, machine/app/linkedin_catch_up.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0bc5fd26d15bee23
---
## Ce que la connexion lit

Vos messages LinkedIn. Votre Machine les lit de temps en temps, pendant vos heures d’éveil, dans son propre navigateur où vous êtes connecté·e. Elle ne marque aucun message comme lu. Les réponses aux conversations archivées et les demandes de message sont également prises en compte. Les spams sont ignorés.

Les fichiers, photos, GIF, vidéos et messages vocaux apparaissent sous le message dans [Boîte de réception](inbox.md) et dans les tâches. Touchez une pièce jointe pour ouvrir la conversation dans LinkedIn. Les personnes qui vérifient les messages et les IA connectées peuvent voir les pièces jointes. Votre Machine ne les télécharge pas.

Les fichiers affichent leur nom et leur taille lorsque LinkedIn les fournit. Les publications partagées, les profils et les messages transférés sont accompagnés de leur titre lorsque LinkedIn l’inclut.

Si votre Machine reçoit d’abord un message LinkedIn par les [Notifications Android](android.md), elle peut vérifier LinkedIn plus tôt pendant vos heures d’éveil. Elle effectue au maximum une vérification supplémentaire toutes les cinq minutes par connexion. Si le navigateur est occupé, elle réessaie peu après. Le message complet remplace l’aperçu dans la [Boîte de réception](inbox.md).

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. Votre Machine utilise uniquement les confirmations que LinkedIn lui transmet pendant la synchronisation habituelle. Si LinkedIn ne transmet pas de confirmation, aucun indicateur **Vu** n’apparaît.

## Titres et entreprises

Votre Machine tient également à jour les titres et les entreprises de vos connexions LinkedIn déjà présentes dans votre Graph, à partir de votre liste de connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple « Maintenant Head of Sales chez Acme, auparavant Sales Lead chez Acme ». La première fois qu’elle lit les informations d’une personne, elle se contente de compléter son profil.

Le titre provient de son accroche, par exemple « Responsable des ventes chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. Votre Machine identifie la personne à partir du lien de son profil, ou de son nom et de son entreprise. Sans entreprise à comparer, un nom complet suffit si une seule personne de votre Graph le porte. Sa page indique également depuis quand vous êtes en contact.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, uniquement pendant la journée. Il faut environ quatre jours pour traiter 3 000 connexions. Si LinkedIn bloque l’accès, votre Machine s’arrête jusqu’au lendemain.

## Changements de poste et anniversaires

Cette fonctionnalité est encore en test et désactivée. Sur une Machine que vous gérez vous-même, `linkedin_catch_up` dans `config.json` l’active.

Une fois par jour, elle consulte aussi la page Catch up de LinkedIn : les personnes qui ont changé de poste et celles qui fêtent leur anniversaire. Ces informations sont ajoutées aux personnes déjà présentes dans votre Graph. Les anniversaires professionnels sont exclus.

Un changement de poste crée une tâche uniquement si une personne avec qui vous êtes réellement en contact a changé d’entreprise et que vous n’avez pas échangé depuis. La tâche comprend un court brouillon à l’endroit où vous lui écrivez habituellement. Le message n’est envoyé que lorsque vous l’envoyez. Il y en a au maximum un par jour et deux par semaine, mais la plupart des semaines, aucun.

Le nouvel employeur est indiqué dans l’accroche de la personne : la tâche peut donc arriver jusqu’à une semaine plus tard. La première fois que votre Machine consulte cette page, rien ne crée de tâche.

Si LinkedIn refuse l’accès trois jours de suite, votre Machine cesse de consulter cette page. La carte LinkedIn, dans **Connexions**, l’indique alors avec **Réactiver**. Si LinkedIn vous demande de vous connecter, elle attend que vous le fassiez.

Un anniversaire compte pour la routine **Anniversaires** dans [Routines](routines.md), comme un anniversaire de votre agenda. Il ne remplace jamais un anniversaire que vous avez ajouté vous-même.

## Ce que la connexion peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. Pour envoyer une réponse, appuyez sur **Envoyer**, dans la Boîte de réception ou dans une tâche. Les réponses sont envoyées dans l’ordre depuis le navigateur connecté de votre Machine. Elles peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit les messages plus anciens. Si LinkedIn ne confirme pas l’envoi, votre Machine vérifie si le message est bien parti, sans le renvoyer.

Quand un brouillon est adressé à un profil, l’aperçu d’envoi renvoie vers l’identifiant public du destinataire ou affiche **Profil LinkedIn** si son identifiant est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois ses textes approuvés.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé présentent très peu de risques. Les envois en masse ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions apparaissent sur le message concerné. Survolez un message ou maintenez-le appuyé pour y réagir depuis votre compte LinkedIn connecté. Appuyez sur **Supprimer la réaction** sur ce message pour la retirer.

## Message de bienvenue LinkedIn

Le modèle **Accueillir les nouveaux inscrits** des **Séquences LinkedIn** accueille les personnes ajoutées par l’une de vos connexions, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message deux heures après son acceptation et un autre trois jours plus tard.

Utilisez **Accueillir les nouveaux inscrits** dans **Séquences LinkedIn** pour le configurer. Si les séquences sont désactivées, utilisez le message de bienvenue autonome :

1. Sur la carte LinkedIn, dans **Connexions**, ouvrez **Message de bienvenue LinkedIn** et appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Insérez `first_name` entre accolades dans l’un des trois champs pour ajouter le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, sélectionnez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez les étapes indiquées dans **Ajouter une clé**, sous **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, les messages sont envoyés automatiquement pendant vos heures de travail. Votre Machine ignore les personnes avec lesquelles vous êtes déjà en contact ou que vous avez déjà invitées. Elle s’arrête pour une personne si celle-ci vous écrit ou si son profil porte un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau. Une pause manuelle l’interrompt également, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. La carte affiche alors **Message de bienvenue LinkedIn** avec la raison et indique qu’une action est nécessaire. Vous pouvez aussi appuyer sur **Mettre en pause** ou **Arrêter**.

La clé lance le processus pour une personne à l’aide de l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Séquences LinkedIn

Les séquences LinkedIn sont disponibles lorsque vous connectez LinkedIn. Chaque nouvelle séquence reste désactivée jusqu’à ce que vous l’approuviez. Si vous avez déjà configuré le message de bienvenue, ses textes, ses personnes et son approbation sont conservés.

Sur la carte LinkedIn, dans **Connexions**, ouvrez **Séquences LinkedIn**. Lorsqu’elle est fermée, la section indique le nombre de séquences actives ou en pause, ainsi que l’heure du prochain envoi. Elle s’ouvre automatiquement lorsqu’une séquence nécessite votre intervention. Sinon, elle reste dans l’état où vous l’avez laissée.

Si le navigateur de votre Machine est occupé ou si LinkedIn est inaccessible, une séquence réessaie automatiquement après une demi-heure, deux heures, puis le jour ouvré suivant. Elle ne se met en pause qu’après ces tentatives. Aucun message n’est jamais envoyé deux fois : en cas de doute sur l’envoi, le message n’est pas renvoyé.

### Quand une séquence s’arrête automatiquement

Un jour ouvré, elle vous prévient une seule fois avec une tâche et une notification. Vous y trouverez la séquence concernée, la raison de l’arrêt, le nombre de personnes en attente et le bouton pour résoudre le problème. Un rappel est envoyé après trois jours ouvrés. La tâche se ferme automatiquement lorsque la séquence reprend. La ligne LinkedIn dans **Connexions** l’indique aussi, par exemple : « 2 séquences en pause ».

- LinkedIn est inaccessible depuis un jour ouvré : votre Machine réessaie une fois par jour et reprend dès que l’accès est rétabli. **Reprendre** relance la séquence immédiatement.
- Votre session LinkedIn est déconnectée : appuyez sur **Se connecter à LinkedIn**. La séquence reprend automatiquement dans les quelques heures qui suivent votre connexion.
- La limite imposée par LinkedIn est atteinte : la séquence reprend automatiquement après une semaine. La limite quotidienne du compte est d’abord réduite de moitié. Augmentez-la de nouveau avec **Limites**.
- LinkedIn demande une vérification de sécurité : appuyez sur **Ouvrir LinkedIn**, effectuez la vérification, puis appuyez sur **Reprendre**. La séquence ne reprend jamais sans vous. Toutes les séquences de ce compte LinkedIn sont en attente, tout comme la lecture des changements de poste et des anniversaires, jusqu’à ce que LinkedIn fonctionne à nouveau normalement.
- Une séquence qui reprend automatiquement indique quand. Pour la laisser en pause jusqu’à ce que vous appuyiez sur **Reprendre**, ouvrez-la avec **Modifier**, puis appuyez sur **La garder en pause**.
- L’option **Envoyer les messages après votre approbation** était désactivée pour LinkedIn, sous **Détails**. Elle se réactive dès que vous la réactivez.
- Le compte LinkedIn associé n’est plus connecté : reconnectez LinkedIn, puis approuvez de nouveau la séquence avec **Modifier**.

Une séquence que vous avez mise en pause vous-même reste en pause jusqu’à ce que vous la repreniez.

Si le profil d’une seule personne reste inaccessible, la séquence reprend sans cette personne. Dans **Personnes**, son statut indique « Inaccessible, 2 tentatives ». Ajoutez de nouveau le lien de son profil pour réessayer une fois.

Appuyez sur **Nouvelle séquence** et choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un deuxième plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : une étape **Message ou invitation**, puis un remerciement dans l’heure qui suit l’acceptation.
- **Accueillir les nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape consiste à envoyer une invitation, une demande de connexion avec une note facultative, ou un message. Une étape **Message ou invitation** comporte un seul texte : il est envoyé comme message aux personnes avec lesquelles vous êtes en contact, et comme note de demande de connexion aux autres. Le compteur en dessous indique donc la place disponible pour la note. Le choix se fait au moment de l’envoi : si une personne est entrée en contact avec vous entre-temps, elle reçoit le message.

Une étape suivant l’acceptation est envoyée juste après celle-ci. Pour chaque autre étape, choisissez d’envoyer le message à n’importe qui, uniquement aux personnes avec lesquelles vous êtes en contact ou uniquement aux personnes avec lesquelles vous ne l’êtes pas. Vous pouvez choisir de l’envoyer immédiatement, ou quelques minutes, heures ou jours après l’étape précédente ou après l’acceptation. Ajoutez, supprimez et réorganisez les étapes.

Insérez `first_name`, `name`, `company` ou `personal_line` entre accolades pour les remplacer par les informations correspondantes. Les personnes pour lesquelles aucune valeur n’est connue sont ignorées, et la raison est indiquée dans la liste.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique quoi corriger et dans quel champ. Vos textes restent enregistrés. Les accolades sont nécessaires autour d’un espace réservé : `first_name` sans accolades serait envoyé comme un mot, et n’est donc pas accepté. Si vous fermez la fenêtre avec des modifications non enregistrées, une confirmation vous est demandée.

Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau.

Une limite supérieure à celle de votre compte n’est pas acceptée. Augmentez d’abord la limite avec **Limites** sur la carte LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes** et collez des liens de profils LinkedIn, un par ligne, ou utilisez **Importer un fichier CSV** avec un lien, un nom et une entreprise par ligne. Vous pouvez en ajouter jusqu’à 500 à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence d’une personne. **Retirer** la supprime de la liste.

La liste indique lorsqu’une étape a été ignorée parce que sa condition n’était pas remplie, par exemple « Étape 1 ignorée : la personne n’est pas une connexion ». Aucun message n’a été envoyé pour cette étape. Si une personne ajoutée n’a pas la ligne personnalisée nécessaire à ses messages, la liste affiche immédiatement **Aucune ligne personnalisée : ajoutez-en une pour envoyer**.

La séquence d’une personne s’arrête si elle vous écrit, si elle a déjà été invitée, si son profil est introuvable, si son profil porte un autre nom ou si vous appuyez sur **Arrêter**.

Une forme abrégée du prénom est considérée comme le même prénom, par exemple Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom indiqué lors de l’ajout de la personne. Si la séquence d’une personne s’arrête parce que le profil porte un autre nom, ajoutez-la de nouveau avec le nom de son profil. La séquence reprend là où elle s’était arrêtée, sans renvoyer les messages déjà envoyés.

### Une ligne personnalisée

Insérez `personal_line` entre accolades dans une note d’invitation ou un message pour écrire un texte différent à chaque personne. Sous la note, la fenêtre indique le nombre de caractères disponibles.

La personne qui ajoute la personne rédige la ligne : vous, dans un fichier CSV avec l’en-tête `link,name,company,personal_line`, ou une clé qui ajoute chaque personne. Vous approuvez une seule fois les textes qui l’entourent. La ligne est envoyée telle qu’elle est écrite, sans approbation séparée.

**Personnes** affiche les messages de chaque personne tels qu’ils seront envoyés, avec sa ligne en gras. L’affichage commence par les personnes qui ont besoin d’une ligne, puis indique qui passera ensuite. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la modifier jusqu’à son envoi, sans interrompre la séquence. **Arrêter** met fin à la séquence pour cette personne. Les personnes sans ligne sont ignorées. Appuyez sur **Rédiger une ligne** pour reprendre leur séquence. Activité indique les messages envoyés.

La ligne doit être une seule ligne de texte brut de 300 caractères maximum, sans espace réservé ni lien. Dans une note d’invitation, elle doit tenir dans la limite de 200 caractères de LinkedIn avec le reste du texte. Cette limite est vérifiée lors de son ajout.

### Limites et heures d’envoi

Les **Limites** de la liste des séquences s’appliquent à l’ensemble de votre compte LinkedIn, pour toutes les séquences. Les réponses de la Boîte de réception sont également comptabilisées :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a également ses propres limites quotidiennes et horaires pour les nouvelles personnes. Elles ne peuvent jamais dépasser celles du compte.

Une séquence répartit les envois sur ses heures d’envoi, qui correspondent à vos heures de travail, sauf si vous en choisissez d’autres. Même une étape configurée pour partir immédiatement attend que ses heures et ses limites le permettent. Chaque séquence indique l’heure prévue de son prochain envoi.

Dans **Personnes**, seule la personne prévue pour le prochain envoi affiche « Envoi à ». Pour les suivantes, une estimation est indiquée, arrondie à cinq minutes pour aujourd’hui ou demain, et au jour de la semaine au-delà. Ces estimations peuvent changer en fonction des réponses ou des acceptations, ainsi que des autres envois qui utilisent les limites du compte. Aucune estimation n’est affichée pour une personne qui a besoin d’une ligne, qui attend une acceptation ou dont l’envoi est trop éloigné.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peuvent ajouter des personnes avec une clé Read & edit. Dans la séquence, sous **Qui peut ajouter des personnes**, appuyez sur **Nouvelle clé**. Une clé Read & edit nommée d’après la séquence est créée pour un an et activée. Copiez-la tout de suite : elle ne s’affiche qu’une seule fois. Enregistrez la séquence, ou approuvez-la de nouveau si elle est active. Une clé créée dans **Paramètres**, **Applis** apparaît dans la même liste. Envoyez ensuite une requête par personne :

- `POST` à l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, ainsi que `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Si les textes l’utilisent, les personnes pour lesquelles aucune valeur n’est fournie sont ignorées, et la réponse l’indique.
- Ajouter deux fois la même personne ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Les personnes déjà présentes dans la séquence ne sont pas comptabilisées. Au-delà de cette limite, la réponse indique à quel moment il sera à nouveau possible d’ajouter des personnes.

`list_linkedin_sequences` renvoie les noms de vos séquences, et `needs_personal_line` le nom de celle qui utilise cet espace réservé dans ses textes. Une IA connectée dans Ask peut utiliser les deux mêmes outils. Les IA connectées avec Read & edit, comme ChatGPT ou Claude, apparaissent également sous **Qui peut ajouter des personnes**. Une fois activées, elles peuvent ajouter des personnes de la même façon.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois la session ouverte.

Si votre Machine est hébergée, vous pouvez aussi passer par votre page de configuration sur app.themachine.computer/setup : allez dans **Plus de sources**, ouvrez LinkedIn, connectez-vous lorsque le site vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Votre Machine a été déconnectée d’un site](signed-out.md).

## Si LinkedIn demande un code

La première fois que votre Machine se connecte, LinkedIn envoie souvent un code par e-mail. Saisissez-le dans la boîte de dialogue de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant la saisie.

Si LinkedIn revient à la page de départ, ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, **Détails** et **Déconnecter**. La lecture s’arrête, mais les données déjà importées sont conservées.
- Si votre Machine est hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session sur LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session utilisée par le navigateur de votre Machine.
