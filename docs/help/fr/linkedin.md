---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine où vous êtes connecté·e. Elle ne répond qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 43ca56f62af73100
---
## Ce qu’elle lit

Vos messages LinkedIn. Votre Machine les lit de temps en temps pendant vos heures d’éveil, dans son propre navigateur où vous êtes connecté·e. Elle ne les marque pas comme lus. Les réponses aux conversations que vous avez archivées et les demandes de message sont également incluses. Les spams sont exclus.

Si votre Machine reçoit d’abord un message LinkedIn par [Notifications Android](android.md), elle peut consulter LinkedIn plus tôt pendant vos heures d’éveil. Elle effectue au maximum une vérification supplémentaire toutes les cinq minutes par connexion. Si le navigateur est occupé, elle réessaie peu après. Le message complet remplace l’aperçu dans la [Boîte de réception](inbox.md).

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. Votre Machine utilise uniquement les accusés de lecture que LinkedIn lui transmet lors de sa synchronisation habituelle. Si LinkedIn ne transmet pas d’accusé de lecture, aucun indicateur **Vu** ne s’affiche.

## Titres et entreprises

Elle tient aussi à jour les titres et les entreprises de vos connexions LinkedIn déjà présentes dans votre Graph, à partir de votre liste de connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Est maintenant Head of Sales chez Acme, était Sales Lead chez Acme ».

Le titre vient de son titre de profil, par exemple « Head of Sales chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. Elle retrouve les personnes grâce au lien vers leur profil, ou à leur nom et leur entreprise. Sans entreprise à comparer, un nom complet porté par une seule personne de votre Graph suffit. Leur page indique aussi depuis quand vous êtes connecté·e.

Elle lit les profils très lentement : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, et uniquement pendant la journée. Pour environ 3 000 connexions, comptez quatre jours. Si LinkedIn la bloque, elle s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. Une réponse est lancée quand vous appuyez sur **Envoyer**, depuis la Boîte de réception comme depuis une tâche. Les réponses sont envoyées dans l’ordre avec le navigateur où votre Machine est connectée. Les réponses peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit des messages plus anciens. Si LinkedIn ne confirme pas une réponse, votre Machine vérifie si elle a été envoyée sans la renvoyer.

Quand un brouillon est destiné à un profil, son aperçu d’envoi contient un lien vers le nom d’utilisateur public du destinataire, ou affiche **Profil LinkedIn** si son nom d’utilisateur est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier, une fois ses textes approuvés.

LinkedIn ne propose aucun moyen officiel de faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne devraient très probablement pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions s’affichent sur le message concerné. Survolez un message ou maintenez-le appuyé pour réagir depuis votre compte LinkedIn connecté. Sélectionnez à nouveau l’emoji pour retirer votre réaction.

## Message de bienvenue LinkedIn

Le préréglage **Bienvenue aux nouveaux inscrits** dans **Séquences LinkedIn** souhaite la bienvenue aux personnes ajoutées par l’une de vos connexions, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message deux heures après l’acceptation et un autre trois jours plus tard.

Utilisez **Bienvenue aux nouveaux inscrits** dans **Séquences LinkedIn** pour le configurer. Si les séquences sont désactivées, utilisez le message de bienvenue indépendant :

1. Sur la carte LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn**, puis appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Ajoutez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur à partir d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez les instructions de **Ajouter une clé** dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, elle envoie ces messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec qui vous êtes déjà connecté·e ou à qui vous avez déjà envoyé une invitation. Elle s’arrête pour une personne si celle-ci vous écrit ou si son profil porte un autre nom. Chaque invitation et message apparaît dans Activité.

La modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau. Une pause manuelle la met également en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. **Message de bienvenue LinkedIn** sur la carte indique alors que votre intervention est nécessaire et pourquoi. Vous pouvez aussi utiliser **Mettre en pause** et **Arrêter**.

La clé la lance pour une personne avec l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Séquences LinkedIn

Les séquences LinkedIn sont disponibles dès que vous connectez LinkedIn. Chaque nouvelle séquence reste désactivée jusqu’à ce que vous l’approuviez. Si vous avez déjà configuré le message de bienvenue, ses textes, ses personnes et son approbation sont conservés.

Sur la carte LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Lorsqu’elle est fermée, la carte indique le nombre de séquences actives ou en pause et l’heure du prochain envoi. Elle s’ouvre automatiquement lorsqu’une séquence nécessite votre intervention. Sinon, elle reste dans l’état où vous l’avez laissée.

Appuyez sur **Nouvelle séquence**, puis choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un second plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : une étape **Message ou invitation**, puis un message de remerciement dans l’heure qui suit l’acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape est une invitation, une demande de connexion avec une note facultative ou un message. Une étape **Message ou invitation** contient un seul texte : elle envoie un message aux personnes avec qui vous êtes connecté·e, et sert de note à la demande de connexion pour les autres. Le compteur en dessous indique donc l’espace disponible pour la note. Le choix se fait au moment de l’envoi : une personne qui s’est connectée avec vous entre-temps reçoit le message.

Une étape définie pour suivre son acceptation s’enchaîne naturellement. Chaque autre étape peut s’adresser à tout le monde, uniquement aux personnes avec qui vous êtes connecté·e, ou uniquement à celles avec qui vous ne l’êtes pas. Elle peut être envoyée immédiatement, ou quelques minutes, heures ou jours après l’étape précédente ou après l’acceptation. Vous pouvez ajouter, supprimer et réorganiser les étapes.

Ajoutez `first_name`, `name`, `company` ou `personal_line` entre accolades pour insérer ces valeurs. Si une valeur est inconnue pour une personne, celle-ci est ignorée et la liste en indique la raison.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique quoi corriger et dans quel champ. Vos textes restent enregistrés. Un espace réservé doit être entre accolades : sans elles, `first_name` serait envoyé tel quel et ne sera donc pas accepté. Si vous fermez la fenêtre avec des modifications non enregistrées, une confirmation s’affiche.

La modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau.

Une limite supérieure à celle de votre compte n’est pas acceptée. Augmentez d’abord la limite avec **Limites** sur la carte LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes** et collez des liens de profils LinkedIn, un par ligne, ou choisissez **Importer un fichier CSV** contenant un lien, un nom et une entreprise par ligne. Vous pouvez en ajouter jusqu’à 500 à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence d’une personne. **Retirer** la supprime de la liste.

La liste indique quand une étape a été ignorée parce que sa condition n’était pas remplie, par exemple « Étape 1 ignorée : pas connecté·e » : aucun message n’a été envoyé pour cette étape. Si les textes d’une personne ajoutée nécessitent une ligne personnalisée, **Aucune ligne personnalisée : ajoutez-en une pour envoyer** s’affiche immédiatement.

La séquence d’une personne s’arrête si elle vous écrit, si elle a déjà reçu une invitation, si son profil est introuvable, si son profil porte un autre nom ou si vous appuyez sur **Arrêter**.

Une forme courte du prénom est considérée comme le même prénom, par exemple Alex pour Alexander ou Bob pour Robert. Les messages utilisent le nom avec lequel la personne a été ajoutée. Si la séquence d’une personne s’est arrêtée parce que son profil porte un autre nom, ajoutez-la à nouveau avec le nom indiqué sur son profil. La séquence reprend où elle s’était arrêtée et aucun message déjà envoyé ne l’est à nouveau.

### Une ligne personnalisée

Ajoutez `personal_line` entre accolades dans une note d’invitation ou un message pour écrire un texte différent à chaque personne. Sous la note, la fenêtre indique le nombre de caractères disponibles.

La personne qui ajoute le profil rédige la ligne : vous, dans un CSV dont l’en-tête est `link,name,company,personal_line`, ou une clé qui ajoute chaque personne. Vous approuvez une seule fois les textes qui l’entourent. La ligne elle-même est envoyée telle quelle, sans approbation distincte.

**Personnes** affiche les messages de chaque personne tels qu’ils seront envoyés, avec sa ligne en gras : d’abord ceux qui ont besoin d’une ligne, puis les suivants. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de la modifier jusqu’à son envoi, sans interrompre la séquence. **Arrêter** met fin à la séquence de cette personne. Les personnes sans ligne sont ignorées. Appuyez sur **Rédiger une ligne** pour leur permettre de continuer. Activité indique les messages envoyés.

Une ligne doit être un texte brut d’une seule ligne, de 300 caractères maximum, sans espace réservé ni lien. Dans une note d’invitation, elle doit tenir dans la limite de 200 caractères de LinkedIn avec le reste du texte. Cette limite est vérifiée quand vous l’ajoutez.

### Limites et heures d’envoi

Les **Limites** de la liste Séquences s’appliquent à tout votre compte LinkedIn, toutes séquences confondues. Les réponses de la Boîte de réception comptent aussi :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi sa propre limite quotidienne et horaire de nouvelles personnes, qui ne peut jamais dépasser celle du compte.

Une séquence envoie les messages pendant ses heures d’envoi, qui correspondent à vos heures de travail, sauf si vous en choisissez d’autres. Les envois sont répartis sur ces heures pour éviter les envois en rafale. Une étape définie pour partir immédiatement attend elle aussi ces heures : en dehors de celles-ci, une personne voit « Envoi à 09:00 ». Lorsque la limite est atteinte, une personne voit « En attente de la limite horaire » ou « En attente de la limite de demain ». Aucun envoi n’est supprimé. Chaque séquence indique le prochain envoi prévu.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peut ajouter des personnes avec une clé Read & edit. Dans la séquence, sous **Qui peut ajouter des personnes**, appuyez sur **Nouvelle clé**. Cela crée une clé Read & edit portant le nom de la séquence, valable un an, et la coche. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. Enregistrez ou, si la séquence est active, approuvez-la à nouveau. Une clé créée dans **Paramètres**, **Applis** apparaît aussi dans cette liste. Envoyez ensuite une requête par personne :

- `POST` vers l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, ainsi que `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Sinon, les personnes sans cette valeur sont ignorées et la réponse l’indique.
- Ajouter deux fois la même personne ne change rien, pas même sa ligne.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Les personnes déjà présentes ne sont pas comptabilisées. Au-delà, la réponse indique quand vous pourrez recommencer.

`list_linkedin_sequences` renvoie les noms de vos séquences, et `needs_personal_line` pour celles dont les textes l’utilisent. Une IA connectée dans Ask peut utiliser les mêmes deux outils. Les IA connectées avec Read & edit, comme ChatGPT ou Claude, apparaissent aussi sous **Qui peut ajouter des personnes**. Une fois cochées, elles peuvent ajouter des personnes de la même façon.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn** et connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois que vous êtes connecté·e.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : ouvrez **Plus de sources**, choisissez LinkedIn, connectez-vous quand cela vous est demandé, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail lors de la première connexion de votre Machine. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant la saisie.

Si LinkedIn revient au début, ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, **Détails** et enfin **Déconnecter**. La lecture s’arrête. Les messages déjà importés restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre Machine de LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté·e, puis déconnectez la session du navigateur de votre Machine.
