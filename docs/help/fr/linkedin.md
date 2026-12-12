---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur connecté de votre Machine. Les réponses ne partent qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 53b043f7998fb2b5
---
## Messages lus

Vos messages LinkedIn. Votre Machine les lit de temps à autre pendant vos heures d’éveil dans son propre navigateur, où vous êtes connecté. Elle ne les marque jamais comme lus. Les conversations archivées et les demandes de message sont aussi prises en compte, mais pas les spams.

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. The Machine utilise uniquement les confirmations reçues de LinkedIn lors de ses synchronisations habituelles. Si LinkedIn ne transmet pas de confirmation, aucun indicateur **Vu** ne s’affiche.

## Postes et entreprises

The Machine met aussi à jour les postes et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de relations. Elle n’ouvre pas leurs profils et n’ajoute personne. Si le poste ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Responsable des ventes chez Acme, après avoir été responsable commercial chez Acme ».

Le poste est tiré de son titre, par exemple « Responsable des ventes chez Acme » ou « VP des ventes et de la stratégie », jamais d’un slogan. The Machine retrouve les personnes grâce au lien de leur profil, ou à leur nom et leur entreprise. Si elle n’a pas d’entreprise pour comparer, il suffit que cette personne soit la seule dans votre Graph à porter ce nom complet. Sa page indique aussi depuis quand vous êtes en relation.

The Machine procède très lentement : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, uniquement en journée. Pour environ 3 000 relations, il faut compter quatre jours. Si LinkedIn la bloque, elle s’arrête jusqu’au lendemain.

## Messages envoyés

Une réponse dans la [Boîte de réception](inbox.md) lorsque vous appuyez sur **Envoyer**, ou un message que vous approuvez pour une tâche. Les réponses de la Boîte de réception sont envoyées dans l’ordre depuis le navigateur connecté de votre Machine. Elles peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit des messages plus anciens. Si LinkedIn ne confirme pas l’envoi d’une réponse, votre Machine vérifie qu’elle est bien partie sans la renvoyer.

Lorsqu’un brouillon est adressé à un profil, l’aperçu d’envoi affiche un lien vers son nom d’utilisateur public, ou **Profil LinkedIn** si celui-ci est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier après l’approbation de vos textes.

LinkedIn ne propose pas de méthode officielle pour cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé présentent très peu de risques. Les envois massifs ou automatisés peuvent entraîner le blocage d’un compte.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une invitation avec une note, puis un message 2 heures après l’acceptation, et un autre 3 jours plus tard.

1. Sur la fiche LinkedIn dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Dans l’un des trois champs, insérez `first_name` entre accolades pour ajouter le prénom de la personne. Le compteur de la note estime sa longueur en tenant compte d’un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé avec les droits de lecture et de modification, suivez les instructions de **Ajouter une clé** dans **Paramètres**, puis **Applis**.
4. Appuyez sur **Approuver et activer**.

À partir de là, les messages sont envoyés automatiquement pendant vos heures de travail. The Machine ignore les personnes avec lesquelles vous êtes déjà en relation ou que vous avez déjà invitées. Elle cesse aussi les envois pour une personne si celle-ci vous écrit ou si son profil porte un autre nom. Chaque invitation et chaque message apparaissent dans Activité.

Toute modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez de nouveau. Le mode prudent la met aussi en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. La fiche en indique la raison. Les boutons **Mettre en pause** et **Arrêter** se trouvent sur la fiche.

La clé lance la séquence pour une personne disposant de l’outil `start_linkedin_welcome`, en lui donnant son `name` et son `linkedin_url`.

## Connexion

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion se fait automatiquement une fois connecté.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : ouvrez **Plus de sources**, choisissez LinkedIn, connectez-vous lorsque vous y êtes invité, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail la première fois que votre Machine se connecte. Saisissez-le dans la boîte de dialogue de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche un test anti-robot, effectuez-le dans le navigateur de votre Machine.

## Suppression

- Dans le tableau de bord : ouvrez **Connexions**, choisissez LinkedIn, puis **Détails** et **Déconnecter**. The Machine cesse alors de lire vos messages. Les données déjà importées restent disponibles.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
