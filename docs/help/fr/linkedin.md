---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, consultés dans le navigateur de votre Machine où votre session est ouverte. Les réponses ne partent qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: f8232df6843b2bc8
---
## Ce que lit votre Machine

Vos messages LinkedIn. Votre Machine les consulte de temps en temps pendant vos heures d’éveil, dans son propre navigateur où votre session est ouverte. Elle ne marque rien comme lu. Les réponses aux conversations que vous avez archivées et les demandes de message sont également prises en compte. Les spams sont ignorés.

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. Votre Machine utilise uniquement les accusés de lecture que LinkedIn lui transmet lors de la synchronisation habituelle. Si LinkedIn ne transmet aucun accusé, l’indicateur **Vu** n’apparaît pas.

## Intitulés de poste et entreprises

Votre Machine tient également à jour les intitulés de poste et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de relations. Elle ne consulte pas leurs profils et n’ajoute personne. Si l’intitulé ou l’entreprise d’une personne change, la chronologie l’indique, par exemple : « Responsable des ventes chez Acme, auparavant responsable commercial chez Acme ».

L’intitulé provient de son titre de profil, par exemple « Responsable des ventes chez Acme » ou « VP ventes et stratégie », jamais d’un slogan. Votre Machine retrouve les personnes grâce au lien vers leur profil, ou à leur nom et leur entreprise. Si aucune entreprise ne permet de vérifier l’identité, un nom complet que seule une personne de votre Graph porte suffit. Sa page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à plusieurs minutes d’intervalle, quelques dizaines de pages par jour, et uniquement en journée. Pour environ 3 000 relations, comptez quatre jours. Si LinkedIn bloque la progression, votre Machine s’arrête jusqu’au lendemain.

## Ce que votre Machine peut envoyer

Une réponse dans la [Boîte de réception](inbox.md) lorsque vous appuyez sur **Envoyer**, ou un message que vous approuvez pour une tâche. Les réponses de la boîte de réception sont envoyées dans l’ordre, depuis le navigateur où la session de votre Machine est ouverte. Si LinkedIn ne confirme pas l’envoi, votre Machine vérifie si le message est bien parti sans le renvoyer.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé les textes.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé présentent très peu de risques. En revanche, les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message 2 heures après leur acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn, dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Ajoutez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Lecture et modification, suivez les instructions de **Ajouter une clé** dans **Paramètres**, puis **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, votre Machine envoie les messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec qui vous êtes déjà en relation ou à qui vous avez déjà envoyé une invitation, et s’arrête pour une personne si celle-ci vous écrit ou si son profil affiche un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met la fonctionnalité en pause jusqu’à une nouvelle approbation. Elle se met aussi en pause si vous la mettez en pause manuellement, si LinkedIn déconnecte votre Machine ou lui demande une vérification de sécurité. La carte indique la raison. Les commandes **Mettre en pause** et **Arrêter** se trouvent sur la carte.

La clé lance la fonctionnalité pour une personne avec l’outil `start_linkedin_welcome`, en lui fournissant son `name` et son `linkedin_url`.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois votre session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration à l’adresse app.themachine.computer/setup : accédez à **Autres sources**, ouvrez LinkedIn, connectez-vous lorsque la page vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` fait la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

La première fois que votre Machine se connecte, LinkedIn envoie souvent un code par e-mail. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche un test de vérification anti-robot, effectuez-le dans le navigateur de votre Machine.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà importées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
