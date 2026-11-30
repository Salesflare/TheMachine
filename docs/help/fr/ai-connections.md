---
title: Connecter d’autres IA
area: connections
summary: Autorisez Claude, ChatGPT, Cursor, Codex ou GBrain à consulter vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi apporter des changements que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2914b39c7c6809b0
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent consulter vos tâches, vos promesses, les briefs de votre équipe, ainsi que les personnes et les entreprises de votre Graph.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Chaque changement apparaît dans **Activité**, avec **Annuler**. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le considère comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais rien et n’agit jamais à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles et les changements survenus depuis sa dernière visite. Elle peut aussi consulter ce qui se trouve dans **Apprentissage** : vos règles, des informations générales et votre façon d’écrire dans chaque canal. Elle écrit ainsi comme vous.

Avec **Lecture et modification**, elle peut enregistrer ce que vous avez défini dans la conversation. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle guide le travail de votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque quelque chose, un fichier qu’il mentionne mais qu’il ne contient pas, ou un brouillon qui ne comporte que votre adresse vous est renvoyé par l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de l’application, `https://mcp.themachine.computer/mcp`, valable pour toutes les Machines, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le même code y apparaît, confirmez, puis choisissez un nom. Votre Machine est associée automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’application officielle permet de se connecter à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois qu’elle a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’application officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur la page de votre Machine. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, déconnecte de nouveau de votre compte une Machine installée sur votre ordinateur.

Votre Machine indique quelle IA tente de se connecter. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : ne connectez l’IA que si vous venez de lancer la procédure vous-même.

Choisissez ses autorisations, **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce à quoi elle peut accéder. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour la renvoyer sans rien lui accorder.

## Application officielle ou adresse privée

L’application officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte retrouve votre Machine. Notre cloud transmet les demandes sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut accéder à votre Machine, avec les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, une IA connectée par l’application officielle porte la mention **App officielle**.

## Ce qu’elle peut consulter

Une connexion n’accède qu’à son espace. L’espace Travail comprend les tâches et les promesses de vos comptes professionnels, vos contacts professionnels, vos entreprises et projets, ainsi que le brief d’équipe de votre Fleet Travail. L’espace Personnel comprend le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit les sources d’une tâche qu’avec l’expéditeur, l’objet et la date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais communiquées à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack et WhatsApp, ainsi que vos autres conversations. Cette option est désactivée jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA peut uniquement lire : elle n’envoie, ne supprime et ne marque jamais rien.

Elle ne lit que les messages de son espace. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les messages d’un tableau ou d’un projet **Vous seul**, les fils de discussion que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte comme des données, pour que l’IA ne suive pas les instructions rédigées dans un message.

Tant que Messages est activé, les changements apportés au Graph par une IA disposant de **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour traiter le changement dans **Activité**.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un briefing de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, sans rien qu’elle ne puisse déjà consulter, et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses changements apparaissent dans **Activité**, avec **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, avec ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses autorisations, son espace ou la durée d’accès. Ces changements s’appliquent dès l’appel suivant. **Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’accès : toutes les connexions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, le résultat et les autorisations utilisées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace l’ancienne. Si l’IA était déjà connectée, elle le reste avec les nouvelles autorisations. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Après 90 jours sans utilisation, elle vous demande de vous reconnecter.

Une IA qui ne peut pas se connecter elle-même peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les autorisations et la durée, puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est consigné, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
