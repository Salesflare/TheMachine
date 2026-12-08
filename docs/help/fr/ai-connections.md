---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, ces IA peuvent aussi ajouter des tâches, les marquer comme faites et effectuer des changements que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 4b66213f942bb116
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, ainsi que les personnes et les entreprises de votre Graph.

Elles voient chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec le même statut : une tâche qui semble faite apparaît parmi les tâches terminées, et non parmi les tâches en cours.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elles peuvent aussi marquer une tâche en cours comme faite si vous le leur demandez, par exemple « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : la page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elles ne peuvent pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et elles ne peuvent en marquer que 20 par jour au maximum.

Chaque changement apparaît dans **Activité**, avec la possibilité de l’**Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Comme dans l’appli, cela ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment ni ne partagent jamais de fiches. Ce qu’elles enregistrent porte la mention **IA :** suivie de leur nom, et votre Machine considère toujours ces informations comme venant de l’IA, jamais comme des instructions de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais le travail d’une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut obtenir un résumé consacré à ce sujet. Elle peut aussi lire les informations d’**Apprentissage** : vos règles, des faits généraux et votre façon d’écrire sur chaque canal. Elle écrit ainsi comme vous.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré tout de suite, et vous pouvez l’**Annuler** dans **Activité**. Une règle guide le travail de votre Machine, alors elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en est ressorti. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque des éléments, qui mentionne un fichier absent ou qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour toutes les Machines, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Chaque adresse a un bouton **Copier**.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le même code y apparaît, confirmez, puis choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrer. Cette étape est nécessaire dans les deux cas.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

La compétence The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger**, à côté de **Compétence Claude**, puis, dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur doit parfois d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois qu’elle a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur la page de votre Machine. Avec une adresse privée, l’IA se connecte directement à votre Machine.

Les IA utilisées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord, suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, puis **Compte**, retire de nouveau de votre compte une Machine installée sur votre ordinateur.

Votre Machine indique quelle IA tente de se connecter. Si elle ne peut pas le déterminer, elle indique l’origine de la demande : connectez-vous uniquement si vous venez de lancer cette action.

Choisissez les autorisations : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et personnels, choisissez ce qu’elle peut voir. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser sans rien envoyer.

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud relaie les demandes et n’enregistre jamais leur contenu.

Avec votre adresse privée, les données sont chiffrées de bout en bout jusqu’à votre Machine. Le cloud ne fait que les relayer et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut accéder à votre Machine, avec les autorisations que vous avez choisies. Dans **Paramètres**, puis **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel comprend tout le reste. Le texte de vos messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit les sources d’une tâche que par expéditeur, objet et date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et vos autres chats. Cette option est désactivée jusqu’à ce que vous l’activiez, sur la page de connexion ou plus tard dans **Paramètres**, puis **Applis**. L’IA peut uniquement lire : elle n’envoie rien, ne supprime rien et ne marque rien.

Elle ne lit que les messages de son espace. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les messages d’un tableau ou d’un projet en mode **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en l’identifiant comme une donnée. L’IA ne devrait donc pas suivre les instructions écrites dans un message.

Tant que Messages est activé, les modifications du Graph proposées par une IA en mode **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** sur la modification dans **Activité**. Le marquage d’une tâche comme faite n’attend pas : il ne modifie rien dans votre Graph, et **Annuler** rouvre la tâche.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un brief de réunion pour demain ou une promesse qui arrive à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne pouvait déjà lire, et aucune information antérieure à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec la possibilité de les **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, une seule fois, avec ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses autorisations, son espace ou la durée de l’accès. Le prochain appel utilisera les nouveaux paramètres. Régler l’accès sur **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter après sa réactivation. Une clé reste utilisable lorsqu’elle est réactivée.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’accès : toutes les connexions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les autorisations accordées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à sa date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter toute seule peut utiliser une clé. Dans **Ajouter une clé**, donnez-lui un nom, choisissez les autorisations et la durée, puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre accès

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous changiez ses paramètres. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’y accéder.
