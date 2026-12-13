---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur de votre Machine, connecté à votre compte. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 13113164f80d026a
---
## Ce que LinkedIn lit

Vos messages LinkedIn. Votre Machine les lit de temps à autre pendant vos heures d’éveil, dans son propre navigateur connecté à votre compte. Elle ne marque aucun message comme lu. Les conversations archivées et les demandes de message sont aussi prises en compte, mais pas les spams.

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. The Machine utilise uniquement les confirmations reçues de LinkedIn lors de sa synchronisation habituelle. Si LinkedIn ne fournit pas de confirmation, aucun indicateur **Vu** ne s’affiche.

## Titres et entreprises

Votre Machine met aussi à jour les titres et les entreprises de vos relations LinkedIn qui figurent déjà dans votre Graph, à partir de votre liste Connexions. Elle ne consulte pas leurs profils et n’ajoute personne. Si le titre ou l’entreprise d’une personne change, cela apparaît dans sa chronologie, par exemple : « Maintenant responsable des ventes chez Acme, était responsable commercial chez Acme ».

Le titre vient de son intitulé, par exemple « Responsable des ventes chez Acme » ou « Vice-président des ventes et de la stratégie », jamais d’un slogan. Votre Machine retrouve les personnes grâce au lien de leur profil, ou à leur nom et leur entreprise. Si aucune entreprise n’est indiquée, un nom complet que porte une seule personne dans votre Graph suffit. Leur page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, avec plusieurs minutes d’intervalle, quelques dizaines de pages par jour, et seulement pendant la journée. Lire environ 3 000 relations prend quelque quatre jours. Si LinkedIn s’y oppose, votre Machine s’arrête jusqu’au lendemain.

## Ce que votre Machine peut envoyer

Une réponse dans la [Boîte de réception](inbox.md) lorsque vous appuyez sur **Envoyer**, ou un message que vous approuvez dans une tâche. Les réponses de la Boîte de réception sont envoyées dans l’ordre depuis le navigateur de votre Machine, connecté à votre compte. Elles peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit d’anciens messages. Si LinkedIn ne confirme pas l’envoi d’une réponse, votre Machine vérifie qu’elle a bien été envoyée sans la renvoyer.

Lorsqu’un brouillon est adressé à un profil, l’aperçu de l’envoi renvoie vers l’identifiant public du destinataire ou affiche **Profil LinkedIn** si cet identifiant est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier, une fois que vous avez approuvé les textes.

LinkedIn ne propose pas de méthode officielle pour faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne devraient pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions s’affichent sur le message concerné. Pour réagir à un message, utilisez LinkedIn. Cette connexion ne peut pas envoyer de réactions.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machine. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message 2 heures après l’acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Ajoutez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en prenant en compte un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez **Ajouter une clé** dans **Paramètres**, puis **Applis**.
4. Appuyez sur **Approuver et activer**.

Ensuite, votre Machine envoie les messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec qui vous êtes déjà en relation ou à qui vous avez déjà envoyé une invitation, et s’arrête pour une personne si elle vous écrit ou si son profil affiche un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met l’envoi en pause jusqu’à ce que vous l’approuviez de nouveau. Le mode prudent le met aussi en pause. LinkedIn peut également déconnecter votre Machine ou lui demander une vérification de sécurité. La carte indique la raison. Les boutons **Mettre en pause** et **Arrêter** se trouvent sur la carte.

La clé lance le processus pour une personne avec l’outil `start_linkedin_welcome`, en lui donnant `name` et `linkedin_url`.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec l’entreprise correspondante) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn** et connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : accédez à **Autres sources**, ouvrez LinkedIn, connectez-vous lorsque la page vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` fait la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail la première fois que votre Machine se connecte. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début, ou si rien ne se passe au bout de deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, choisissez LinkedIn, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre Machine de LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
