---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn sont lus dans le navigateur de votre Machine, connecté à votre compte. Elle ne répond qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 3584d889370abf25
---
## Ce que LinkedIn lit

Vos messages LinkedIn. Votre Machine les consulte de temps en temps, pendant vos heures d’éveil, dans son propre navigateur connecté à votre compte. Elle ne marque rien comme lu. Les messages des conversations archivées et les demandes de message sont également récupérés, mais pas les spams.

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. The Machine utilise uniquement les confirmations reçues de LinkedIn lors de sa synchronisation habituelle. Si LinkedIn ne lui transmet pas de confirmation, aucun marqueur **Vu** ne s’affiche.

## Titres et entreprises

The Machine met également à jour les titres et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de relations. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, son fil d’activité l’indique, par exemple : « Responsable des ventes chez Acme, auparavant responsable commercial chez Acme ».

Le titre provient de son titre de profil, comme « Responsable des ventes chez Acme » ou « Vice-président des ventes et de la stratégie », jamais d’un slogan. The Machine retrouve la personne grâce au lien de son profil, ou à son nom et à son entreprise. Sans entreprise à comparer, un nom complet suffit si une seule personne dans votre Graph le porte. Sa page indique aussi depuis quand vous êtes en relation.

The Machine consulte les pages très lentement : une à la fois, à quelques minutes d’intervalle, quelques dizaines par jour, uniquement en journée. Environ 3 000 relations prennent près de quatre jours. Si LinkedIn réagit, elle s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md) quand vous appuyez sur **Envoyer**, ou un message que vous approuvez dans une tâche. Les réponses de la boîte de réception sont envoyées dans l’ordre, depuis le navigateur de votre Machine connecté à votre compte. Si LinkedIn ne confirme pas l’envoi d’une réponse, votre Machine vérifie qu’elle est bien partie sans la renvoyer.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé les textes.

LinkedIn ne propose pas de méthode officielle pour faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé risquent très peu de poser problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes qu’une de vos relations ajoute, comme une étape d’inscription dans Zapier : une invitation avec un mot, puis un message 2 heures après l’acceptation et un autre 3 jours plus tard.

1. Sur la fiche LinkedIn dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez le mot et les deux messages. Écrivez first_name entre accolades à l’emplacement du prénom de la personne. Rien d’autre ne change.
3. Choisissez le nombre d’invitations par jour et la clé qui ajoute des personnes (**Paramètres**, **Applis**, **Ajouter une clé**, avec l’autorisation « Lire et modifier »).
4. Appuyez sur **Approuver et activer**.

Ensuite, elle envoie ces messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec qui vous êtes déjà en relation ou que vous avez déjà invitées, et s’arrête si une personne vous écrit ou si un autre nom apparaît sur son profil. Chaque invitation et chaque message s’affichent dans Activité.

Modifier un texte met la fonctionnalité en pause jusqu’à ce que vous l’approuviez à nouveau. Le mode prudent la met également en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. La fiche indique la raison. Les boutons **Mettre en pause** et **Arrêter** se trouvent sur la fiche.

La clé lance la fonctionnalité pour une personne disposant de l’outil `start_linkedin_welcome`, en lui transmettant son `name` et son `linkedin_url`.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration à l’adresse app.themachine.computer/setup : ouvrez **Autres sources**, choisissez LinkedIn, connectez-vous lorsqu’on vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` fait la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail lors de la première connexion de votre Machine. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant la saisie.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, choisissez LinkedIn, puis **Détails** et **Déconnecter**. The Machine cesse de lire vos messages. Les données déjà récupérées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre compte sur LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
