---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, consultés dans le navigateur connecté de votre Machine. Elle ne répond qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 4b79ce58bc211945
---
## Ce qu’elle lit

Vos messages LinkedIn. Elle les consulte de temps en temps, pendant vos heures d’éveil, dans le navigateur de votre Machine, connecté à votre compte. Elle ne marque aucun message comme lu. Les réponses dans les conversations que vous avez archivées et les demandes de message sont aussi prises en compte. Les spams sont ignorés.

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. The Machine n’utilise que les accusés de lecture transmis par LinkedIn lors de ses synchronisations habituelles. Si LinkedIn ne transmet pas d’accusé, aucun indicateur **Vu** n’apparaît.

## Titres et entreprises

Elle met aussi à jour les titres et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de connexions. Elle n’ouvre pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Désormais responsable des ventes chez Acme, auparavant responsable commercial chez Acme ».

Le titre vient de son titre de profil, par exemple « Responsable des ventes chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. Elle retrouve la personne grâce au lien de son profil, ou à son nom et à son entreprise. Sans entreprise pour faire la comparaison, un nom complet que seule une personne de votre Graph porte suffit. Sa page indique aussi depuis quand vous êtes en relation.

Elle consulte les profils très lentement : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, uniquement pendant la journée. Pour environ 3 000 relations, il faut compter quatre jours. Si LinkedIn la bloque, elle s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. L’envoi d’une réponse commence lorsque vous appuyez sur **Envoyer**, depuis la boîte de réception comme depuis une tâche. Les réponses sont envoyées dans l’ordre, avec le navigateur connecté de votre Machine. Les réponses peuvent réutiliser un onglet en arrière-plan pendant que votre Machine consulte les anciens messages. Si LinkedIn ne confirme pas l’envoi, votre Machine vérifie sans renvoyer le message.

Lorsqu’un brouillon est adressé à un profil, l’aperçu de l’envoi renvoie vers le nom d’utilisateur public du destinataire ou affiche **Profil LinkedIn** si son nom d’utilisateur est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé les textes.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne devraient pas poser de problème. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

Les réactions apparaissent sur le message concerné. Pour réagir à un message, utilisez LinkedIn. Cette connexion ne peut pas envoyer de réactions.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message 2 heures après son acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Placez `first_name` entre accolades dans l’une des trois zones pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, sélectionnez la clé qui ajoute des personnes. Si vous n’avez pas de clé Lecture et modification, suivez les instructions de **Ajouter une clé** dans **Paramètres**, puis **Applis**.
4. Appuyez sur **Approuver et activer**.

Ensuite, elle envoie ces messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec lesquelles vous êtes déjà en relation ou que vous avez déjà invitées. Elle s’arrête aussi si une personne vous écrit ou si un autre nom apparaît sur son profil. Chaque invitation et chaque message apparaissent dans Activité.

Modifier un texte met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau. Le mode prudent la met aussi en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. La carte indique la raison. Vous trouverez **Mettre en pause** et **Arrêter** sur la carte.

La clé la lance pour une personne disposant de l’outil `start_linkedin_welcome`, en lui donnant `name` et `linkedin_url`.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez LinkedIn.
2. Sélectionnez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : ouvrez **Autres sources**, sélectionnez LinkedIn, connectez-vous lorsque c’est demandé, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

La première fois que votre Machine se connecte, LinkedIn envoie souvent un code par e-mail. Saisissez-le dans la boîte de dialogue de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification anti-robot, effectuez-la dans le navigateur de votre Machine.

## Supprimer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, sélectionnez LinkedIn, puis **Détails** et **Déconnecter**. Elle cesse de lire vos messages. Les informations déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
