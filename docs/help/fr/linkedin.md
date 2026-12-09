---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine, connecté à votre compte. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 39e672638573ec11
---
## Ce qu’elle lit

Vos messages LinkedIn. Elle les lit de temps à autre, pendant vos heures d’éveil, dans le navigateur de votre Machine, connecté à votre compte. Elle ne marque aucun message comme lu. Les réponses aux conversations que vous avez archivées et les demandes de message sont aussi incluses. Le spam est exclu.

## Titres et entreprises

Elle met aussi à jour les titres et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Maintenant directrice commerciale chez Acme, auparavant responsable des ventes chez Acme ».

Le titre vient de son résumé, par exemple « Directrice commerciale chez Acme » ou « Vice-présidente des ventes et de la stratégie », jamais d’un slogan. Elle retrouve la personne grâce au lien de son profil, ou à son nom et à son entreprise. S’il n’y a pas d’entreprise à comparer, un nom complet qui n’appartient qu’à une seule personne dans votre Graph suffit. Sa page indique aussi depuis quand vous êtes en contact.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, et uniquement pendant la journée. Pour environ 3 000 relations, comptez quelque quatre jours. Si LinkedIn intervient, elle s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse à un message ou un nouveau message à un profil que vous indiquez, et uniquement après votre approbation dans les tâches. Jusque-là, elle se contente de rédiger des brouillons. La seule exception est le message de bienvenue LinkedIn ci-dessous, une fois que vous avez approuvé ses textes.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne devraient pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible pour chaque Machine. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une invitation avec une note, puis un message 2 h après l’acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Placez first_name entre accolades à l’endroit où le prénom doit apparaître. Rien d’autre ne change.
3. Choisissez le nombre d’invitations par jour et la clé qui ajoute des personnes (**Paramètres**, **Applis**, **Ajouter une clé**, avec l’autorisation Lecture et modification).
4. Appuyez sur **Approuver et activer**.

À partir de là, elle les envoie automatiquement pendant vos heures de travail. Elle ignore les personnes avec lesquelles vous êtes déjà en contact ou que vous avez déjà invitées. Elle s’arrête pour une personne si celle-ci vous écrit ou si son profil affiche un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met la fonctionnalité en pause jusqu’à ce que vous l’approuviez de nouveau. L’option Attention la met aussi en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. La carte indique la raison. Les options **Mettre en pause** et **Arrêter** se trouvent sur la carte.

La clé la lance pour une personne qui utilise l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration à l’adresse app.themachine.computer/setup : allez dans **Autres sources**, ouvrez LinkedIn, connectez-vous quand le système vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail la première fois que votre Machine se connecte. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant la saisie.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche un test anti-robot, effectuez-le dans le navigateur de votre Machine.

## Retirer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez LinkedIn, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les informations déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
