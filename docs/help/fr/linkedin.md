---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine, où votre session est ouverte. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 85753d5501fe6ba0
---
## Ce que la connexion lit

Vos messages LinkedIn. Elle les lit de temps à autre pendant vos heures d’éveil dans le navigateur de votre Machine, où votre session est ouverte. Elle ne marque aucun message comme lu. Les réponses dans les conversations que vous avez archivées et les demandes de message sont aussi incluses. Les spams sont ignorés.

Dans la [Boîte de réception](inbox.md), **Vu** marque le dernier message que LinkedIn indique comme lu. The Machine utilise uniquement les confirmations que LinkedIn lui transmet lors de la synchronisation habituelle. Si LinkedIn ne transmet aucune confirmation, l’indicateur **Vu** n’apparaît pas.

## Titres et entreprises

La connexion actualise aussi les titres et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de Connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Maintenant responsable des ventes chez Acme, auparavant chef des ventes chez Acme ».

Le titre vient de son titre de profil, comme « Responsable des ventes chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. La connexion retrouve les personnes grâce au lien de leur profil, ou à leur nom et leur entreprise. Sans entreprise à comparer, le nom complet suffit si une seule personne de votre Graph le porte. Leur page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, et seulement pendant la journée. Environ 3 000 relations prennent près de quatre jours. Si LinkedIn bloque la connexion, elle s’arrête jusqu’au lendemain.

## Ce que la connexion peut envoyer

Une réponse dans la [Boîte de réception](inbox.md) lorsque vous appuyez sur **Envoyer**, ou un message que vous approuvez dans une tâche. Les réponses de la boîte de réception sont envoyées dans l’ordre à l’aide du navigateur de votre Machine, où votre session est ouverte. Les réponses peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit d’anciens messages. Si LinkedIn ne confirme pas l’envoi d’une réponse, votre Machine vérifie qu’elle a bien été envoyée sans la renvoyer.

Quand un brouillon est adressé à un profil, l’aperçu de l’envoi contient un lien vers le nom d’utilisateur public du destinataire, ou affiche **Profil LinkedIn** si ce nom est inconnu.

L’accueil LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé les textes.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé présentent très peu de risques. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Utilisez LinkedIn pour réagir à un message. Cette connexion ne peut pas envoyer de réactions.

## Accueil LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une demande de connexion accompagnée d’une note, puis un message 2 heures après son acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Insérez `first_name` entre accolades dans l’un des trois champs pour ajouter le prénom de la personne. Le compteur de caractères de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, sélectionnez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez les indications de **Ajouter une clé** dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

Ensuite, ces messages sont envoyés automatiquement pendant vos heures de travail. La connexion ignore les personnes avec qui vous êtes déjà en relation ou à qui vous avez déjà envoyé une invitation. Elle cesse d’écrire à une personne si celle-ci vous écrit ou si son profil affiche un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Modifier un texte met la fonctionnalité en pause jusqu’à ce que vous l’approuviez de nouveau. Elle se met aussi en pause si vous choisissez **Mettre en pause**, si vous l’arrêtez, ou si LinkedIn déconnecte votre Machine ou demande une vérification de sécurité. La carte indique la raison. Les commandes **Mettre en pause** et **Arrêter** se trouvent sur la carte.

La clé la démarre pour une personne à l’aide de l’outil `start_linkedin_welcome`, en lui donnant `name` et `linkedin_url`.

## Connecter la connexion

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez LinkedIn.
2. Sélectionnez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : accédez à **More sources**, ouvrez LinkedIn, connectez-vous lorsque le site vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

La première fois que votre Machine se connecte, LinkedIn envoie souvent un code par e-mail. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, patientez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez LinkedIn, puis **Détails** et **Déconnecter**. La connexion cesse de lire vos messages. Les données qu’elle a déjà importées restent en place.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
