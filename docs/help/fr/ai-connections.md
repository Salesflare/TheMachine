---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, ils peuvent aussi apporter des changements que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cf81ddf599c72107
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs d’équipe, ainsi que les personnes et les entreprises de votre Graph.

Elles voient chaque tâche à l’endroit où elle apparaît dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée apparaît parmi celles qui sont faites, et non parmi celles qui sont en cours.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des étiquettes, ou ajouter une ligne au résumé d’une personne.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Elles ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent porte la mention **IA :** suivie de leur nom. Votre Machine le considère comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et appuyiez vous-même sur **Envoyer**. Une IA connectée n’envoie rien et n’agit jamais à votre place.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles et les changements survenus depuis sa dernière visite. Elle peut aussi consulter ce qui se trouve dans **Apprentissage** : vos règles, des informations générales et votre façon d’écrire dans chaque canal. Elle écrit ainsi comme vous.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est ajouté immédiatement, avec l’option **Annuler** dans **Activité**. Une règle guide le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque des informations, un fichier mentionné mais absent, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous ne le recevez qu’une seule fois.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse de l’app officielle, la même pour chaque Machine, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Vous pouvez copier chacune avec **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page s’ouvre dans votre compte : vérifiez que le même code y apparaît, confirmez, puis choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrer. Ces étapes sont nécessaires dans les deux cas.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connect. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger**, à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude, ouvrez plutôt Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur doit parfois l’autoriser au préalable.

L’app officielle peut accéder à une Machine hébergée et à une Machine installée sur votre ordinateur, une fois son adresse configurée.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’app officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur la page de votre Machine. Avec l’adresse privée, l’IA accède directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire du compte une Machine installée sur votre ordinateur.

Votre Machine vous indique quelle IA fait la demande. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : ne vous connectez que si vous venez de lancer cette opération vous-même.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut consulter. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## App officielle ou adresse privée

L’app officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes, sans jamais stocker leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut y accéder, avec les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, une IA connectée via l’app officielle porte la mention **App officielle**.

## Ce qu’elle peut consulter

Une connexion ne voit que son espace. L’espace Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. L’espace Personnel comprend tout le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit les sources d’une tâche qu’avec l’expéditeur, l’objet et la date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack et WhatsApp, ainsi que vos autres chats. Cette option est désactivée tant que vous ne l’activez pas, soit sur la page où vous connectez l’IA, soit plus tard dans **Paramètres**, **Applis**. Elle permet uniquement de lire : l’IA n’envoie rien, ne supprime rien et ne marque aucun élément.

L’IA ne lit que les messages de son espace. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les messages d’un tableau ou d’un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le contenu en l’identifiant comme une donnée, pour que l’IA ne suive pas les instructions écrites dans un message.

Tant que Messages est activé, les modifications apportées au Graph par une IA ayant **Lecture et modification** restent en attente de votre accord. Appuyez sur **Appliquer** ou **Écarter** pour valider ou refuser la modification dans **Activité**.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement quand quelque chose se produit : une nouvelle tâche, le brief d’une réunion prévue demain ou une promesse qui arrive à échéance demain. Chaque événement est désactivé tant que vous ne l’activez pas sous **Modifier**. L’IA reçoit alors son titre et une courte explication, sans rien obtenir qu’elle ne pouvait pas déjà consulter, ni aucune information antérieure à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec l’option **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, avec ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses autorisations, son espace ou la durée de son accès. Le changement s’applique dès l’appel suivant. L’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter après sa réactivation. Une clé reste utilisable une fois l’accès réactivé.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’accès : toutes les connexions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : elle indique quand l’appel a eu lieu, la connexion concernée, son type, le résultat et les autorisations utilisées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les autorisations et la durée, puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre accès

Tous les appels sont consignés, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
