---
title: LinkedIn
area: connections
summary: Lisez vos messages LinkedIn dans le navigateur connecté de votre Machine. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: da88eff9942fa35b
---
## Ce qu’elle lit

Vos messages LinkedIn. Elle les lit dans le navigateur de votre Machine, connecté à votre compte, de temps à autre pendant vos heures d’éveil. Elle ne marque aucun message comme lu. Les réponses dans les conversations archivées et les demandes de message sont aussi incluses. Les spams sont exclus.

Dans la [Boîte de réception](inbox.md), **Vu** marque le dernier message que LinkedIn indique comme lu. The Machine utilise uniquement les accusés de lecture que LinkedIn lui transmet lors de sa synchronisation habituelle. Si LinkedIn ne transmet aucun accusé, aucun marqueur **Vu** ne s’affiche.

## Titres et entreprises

Elle tient aussi à jour les titres et les entreprises de vos connexions LinkedIn déjà présentes dans votre Graph, à partir de votre liste de Connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, son historique l’indique, par exemple : « Maintenant Head of Sales chez Acme, auparavant Sales Lead chez Acme ».

Le titre provient de son titre de profil, par exemple « Head of Sales chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. Elle identifie les personnes grâce au lien de leur profil, ou à leur nom et à leur entreprise. Si aucune entreprise ne permet de les distinguer, un nom complet porté par une seule personne dans votre Graph suffit. Leur page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, uniquement en journée. Pour environ 3 000 connexions, il faut compter quatre jours. Si LinkedIn réagit, elle s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. Une réponse est envoyée lorsque vous appuyez sur **Envoyer**, depuis la boîte de réception comme depuis une tâche. Les réponses sont envoyées dans l’ordre, avec le navigateur connecté de votre Machine. Elles peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit d’anciens messages. Si LinkedIn ne confirme pas une réponse, votre Machine vérifie si elle a été envoyée sans la renvoyer.

Quand un brouillon est adressé à un profil, l’aperçu d’envoi renvoie vers l’identifiant public du destinataire ou affiche **Profil LinkedIn** si cet identifiant est inconnu.

Après approbation des textes, l’accueil LinkedIn ci-dessous suit son propre calendrier.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne devraient quasiment pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions s’affichent sur les messages concernés. Pour réagir à un message, utilisez LinkedIn. Cette connexion ne peut pas envoyer de réactions.

## Accueil LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos connexions, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message 2 heures après leur acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn, dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Insérez `first_name` entre accolades dans l’un des trois champs pour inclure le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez les étapes de **Ajouter une clé** dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, elle envoie automatiquement ces messages pendant vos heures de travail. Elle ignore les personnes avec qui vous êtes déjà en relation ou que vous avez déjà invitées, et s’arrête si une personne vous écrit ou si son profil affiche un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau. Une vérification attentive la met aussi en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. La carte en indique la raison. **Mettre en pause** et **Arrêter** se trouvent sur la carte.

La clé lance la séquence pour une personne avec l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Séquences LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Lorsqu’elle l’est, l’accueil LinkedIn ci-dessus devient l’une de vos séquences, avec les mêmes textes, personnes et approbations. Une séquence envoie automatiquement à chaque personne que vous ajoutez les étapes que vous avez approuvées, dans les limites définies.

Sur la carte LinkedIn, dans **Connexions**, sous **Séquences LinkedIn**, appuyez sur **Nouvelle séquence**. Choisissez l’un des trois modèles :

- **Message aux connexions existantes (2 messages)** : un message, puis un deuxième plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : un message si vous êtes déjà en relation. Sinon, une demande de connexion avec une note, puis un remerciement dans l’heure suivant son acceptation.
- **Souhaiter la bienvenue aux nouvelles inscriptions** : l’accueil LinkedIn.

Chaque étape consiste en une invitation, une demande de connexion avec une note facultative, ou un message. Elle peut s’adresser à tout le monde, uniquement aux personnes avec qui vous êtes en relation, ou uniquement aux personnes avec qui vous ne l’êtes pas. Elle peut être envoyée immédiatement, quelques minutes, heures ou jours après l’étape précédente, ou après l’acceptation de l’invitation. Vous pouvez ajouter, retirer et réorganiser les étapes. Insérez `first_name`, `name` ou `company` entre accolades pour les remplir. Si une personne n’a pas de valeur connue pour l’un de ces champs, elle est ignorée et la liste en indique la raison.

Appuyez sur **Approuver et activer**. Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau.

Sous **Personnes**, appuyez sur **Ajouter des personnes** et collez les liens de profils LinkedIn, un par ligne, ou **Importer un fichier CSV** contenant un lien, un nom et une entreprise par ligne. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence pour une personne, et **Retirer** la supprime de la liste.

La séquence s’arrête pour une personne si elle vous écrit, si vous l’avez déjà invitée, si son profil est introuvable ou si vous appuyez sur **Arrêter**.

### Limites et heures d’envoi

Les **Limites** de la liste des séquences s’appliquent à l’ensemble de votre compte LinkedIn, toutes séquences confondues. Les réponses envoyées depuis la boîte de réception sont aussi comptabilisées :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi ses propres limites quotidiennes et horaires pour les nouvelles personnes. Elles ne dépassent jamais celles du compte.

Une séquence envoie les messages pendant ses heures d’envoi, vos heures de travail sauf si vous en choisissez d’autres. Les envois sont répartis uniformément sur cette plage, sans envoi par rafales. Une étape prévue pour partir immédiatement attend aussi ces heures. En dehors de cette plage, l’état d’une personne indique « Envoi à 09:00 ». Lorsque la limite est atteinte, l’état indique « En attente de la limite horaire » ou « En attente de la limite de demain ». Aucun envoi n’est supprimé. Chaque séquence indique le prochain envoi prévu.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peuvent ajouter des personnes avec une clé Read & edit. Créez-en une dans **Paramètres**, **Applis**, cochez-la sous **Ajouter des personnes avec votre clé API** dans la séquence, puis approuvez à nouveau. Envoyez ensuite une requête par personne :

- `POST` vers l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer` et votre clé, ainsi que `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company"}}}`
- `name` et `company` sont facultatifs. Ajouter deux fois la même personne ne change rien.

`list_linkedin_sequences` renvoie les noms de vos séquences. Une IA connectée dans Ask peut utiliser les deux mêmes outils.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur Se connecter à LinkedIn, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois votre session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration à app.themachine.computer/setup : allez dans **Autres sources**, ouvrez LinkedIn, connectez-vous à l’invite, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` fait la même chose dans un terminal.

Un deuxième compte LinkedIn utilise son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail lors de la première connexion de votre Machine. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, terminez-la dans le navigateur de votre Machine.

## Supprimer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, **Détails**, et enfin **Déconnecter**. La lecture s’arrête. Les informations déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session sur LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
