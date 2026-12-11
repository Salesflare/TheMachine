---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine, où votre session est ouverte. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: fadbdf30eeb5ae97
---
## Ce que l’assistante lit

Vos messages LinkedIn. Elle les lit de temps en temps dans le navigateur de votre Machine, où votre session est ouverte, pendant vos heures d’éveil. Elle ne marque aucun message comme lu. Les réponses aux conversations que vous avez archivées et les demandes de message sont aussi prises en compte. Les spams sont ignorés.

## Titres et entreprises

Elle tient aussi à jour les titres et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de Connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Responsable des ventes chez Acme, auparavant responsable des ventes chez Acme ».

Le titre vient de son titre professionnel, par exemple « Responsable des ventes chez Acme » ou « Vice-président des ventes et de la stratégie », jamais d’un slogan. L’assistante retrouve les personnes grâce au lien de leur profil, ou à leur nom et à leur entreprise. Si aucune entreprise ne permet de comparer, un nom complet porté par une seule personne de votre Graph suffit. Leur page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, et uniquement pendant la journée. Environ 3 000 relations prennent à peu près quatre jours. Si LinkedIn s’y oppose, l’assistante s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans [Boîte de réception](inbox.md) lorsque vous appuyez sur **Envoyer**, ou un message que vous approuvez pour une tâche. Les réponses de la boîte de réception sont envoyées dans l’ordre, depuis le navigateur de votre Machine où votre session est ouverte. Si LinkedIn ne confirme pas l’envoi d’une réponse, votre Machine vérifie qu’elle a bien été envoyée sans la renvoyer.

Après votre approbation des textes, le message de bienvenue LinkedIn ci-dessous suit son propre calendrier.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne devraient pas poser de problème. L’envoi massif ou automatisé peut entraîner le blocage d’un compte.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle accueille les personnes ajoutées par l’une de vos relations, comme une étape d’inscription sur Zapier : une invitation avec une note, puis un message 2 heures après l’acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Insérez first_name entre accolades à l’endroit où le prénom doit apparaître. Rien d’autre ne change.
3. Choisissez le nombre d’invitations par jour et la clé qui ajoute des personnes (**Paramètres**, **Applis**, **Ajouter une clé**, avec les droits de lecture et de modification).
4. Appuyez sur **Approuver et activer**.

À partir de là, l’assistante envoie les messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec qui vous êtes déjà en relation ou à qui vous avez déjà envoyé une invitation. Elle cesse les envois à une personne si celle-ci vous écrit ou si son profil affiche un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Modifier un texte met la fonctionnalité en pause jusqu’à votre nouvelle approbation. L’option Attention la met aussi en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. La carte indique la raison. Les options **Mettre en pause** et **Arrêter** se trouvent sur la carte.

La clé lance l’opération pour une personne avec l’outil `start_linkedin_welcome`, en lui fournissant `name` et `linkedin_url`.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : accédez à **Plus de sources**, ouvrez LinkedIn, connectez-vous lorsque la page vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` fait la même chose dans un terminal.

Un deuxième compte LinkedIn utilise son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

La première fois que votre Machine se connecte, LinkedIn envoie souvent un code par e-mail. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe au bout de deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, **Détails**, et enfin **Déconnecter**. La lecture s’arrête. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session sur LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
