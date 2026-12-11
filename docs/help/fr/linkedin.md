---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur connecté de votre Machine. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: ada624dcd6942f0d
---
## Ce que l’assistante lit

Vos messages LinkedIn. Elle les lit de temps en temps, pendant vos heures d’éveil, dans le navigateur de votre Machine où vous êtes connecté. Elle ne marque rien comme lu. Les conversations archivées et les demandes de message sont aussi prises en compte, mais pas les spams.

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. Votre Machine utilise uniquement les confirmations que LinkedIn lui transmet lors de ses synchronisations habituelles. Si LinkedIn ne transmet aucune confirmation, l’indicateur **Vu** n’apparaît pas.

## Titres et entreprises

L’assistante met aussi à jour les titres et les entreprises de vos relations LinkedIn déjà présentes dans votre Graph, à partir de votre liste de relations. Elle ne consulte pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, sa chronologie l’indique, par exemple : « Est maintenant Head of Sales chez Acme, était Sales Lead chez Acme ».

Le titre vient de son titre de profil, par exemple « Head of Sales chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. L’assistante retrouve la personne grâce au lien de son profil, ou à son nom et à son entreprise. Si aucune entreprise ne permet de vérifier l’identité, un nom complet que porte une seule personne dans votre Graph suffit. Sa page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, uniquement pendant la journée. Pour environ 3 000 relations, comptez quatre jours. Si LinkedIn bloque l’accès, l’assistante s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md) lorsque vous appuyez sur **Envoyer**, ou un message que vous approuvez dans une tâche. Les réponses de la boîte de réception sont envoyées dans l’ordre, depuis le navigateur connecté de votre Machine. Elles peuvent réutiliser un onglet en arrière-plan pendant que votre Machine lit les anciens messages. Si LinkedIn ne confirme pas une réponse, votre Machine vérifie qu’elle a bien été envoyée sans la renvoyer.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois que vous avez approuvé les textes.

LinkedIn ne propose aucun moyen officiel de faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé ne devraient pas poser de problème, mais l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos relations, comme une étape d’inscription dans Zapier : une invitation avec une note, puis un message deux heures après l’acceptation et un autre trois jours plus tard.

1. Sur la fiche LinkedIn dans **Connexions**, appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Dans l’un des trois champs, ajoutez `first_name` entre accolades pour insérer le prénom de la personne. Le compteur de la note estime sa longueur en supposant un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, sélectionnez la clé qui ajoute des personnes. Si vous n’avez pas de clé Lecture et modification, suivez les indications de **Ajouter une clé** dans **Paramètres**, puis **Applis**.
4. Appuyez sur **Approuver et activer**.

L’assistante enverra ensuite ces messages automatiquement, pendant vos heures de travail. Elle ignore les personnes avec lesquelles vous êtes déjà en relation ou à qui vous avez déjà envoyé une invitation. Elle s’arrête pour une personne si celle-ci vous écrit ou si son profil porte un autre nom. Chaque invitation et chaque message apparaissent dans l’activité.

Toute modification d’un texte met la fonctionnalité en pause jusqu’à ce que vous l’approuviez de nouveau. Une vérification de sécurité ou une déconnexion de votre Machine par LinkedIn la met également en pause. La fiche en indique la raison. Les boutons **Mettre en pause** et **Arrêter** se trouvent sur la fiche.

La clé lance cette fonction pour une personne disposant de l’outil `start_linkedin_welcome`, en lui attribuant `name` et `linkedin_url`.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et sélectionnez LinkedIn.
2. Sélectionnez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn**, puis connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois la session ouverte.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : accédez à **Autres sources**, ouvrez LinkedIn, connectez-vous lorsque vous y êtes invité, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` permet de faire la même chose dans un terminal.

Un deuxième compte LinkedIn utilise son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez l’article [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail lors de la première connexion de votre Machine. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant que vous saisissez le code.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche une vérification antirobot, terminez-la dans le navigateur de votre Machine.

## Retirer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, appuyez sur **Détails**, puis sur **Déconnecter**. L’assistante cesse de lire les messages. Les informations déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre session LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
