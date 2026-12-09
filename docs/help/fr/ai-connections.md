---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des changements que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 625607db0a95d039
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, ainsi que les personnes et les entreprises de votre Graph.

Elles voient chaque tâche là où elle apparaît dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée apparaît avec celles qui sont terminées, et non avec celles qui sont en cours.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elles peuvent aussi marquer une tâche en cours comme faite si vous le demandez, par exemple : « marque celle du contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’application : la page de tâche partagée et votre Fleet la voient aussi comme terminée, comme lorsque vous la marquez vous-même comme faite. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elles ne peuvent pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et elles peuvent en marquer 20 au maximum par jour.

C’est pareil pour **Mettre en attente**, **Pas nécessaire** et **Renommer**, si vous le demandez, par exemple : « mets celle de la facture en attente jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’application, dans la limite de 20 par jour pour chacune. Les actions Pas nécessaire et Renommer sont indiquées comme des changements, afin que votre application d’IA puisse vous demander de confirmer avant de les appliquer.

Chaque changement apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’application. Annuler une mise en attente réactive la tâche, et annuler un renommage rétablit l’ancien titre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’application.

Comme dans l’application, Annuler ne peut pas effacer ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de données. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne fait jamais le travail d’une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref aperçu : qui vous êtes, vos principales règles, les promesses à venir à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un aperçu limité à ce sujet. Elle peut aussi lire ce que contient **Apprentissage** : vos règles, des faits généraux et votre façon d’écrire sur chaque canal. Elle peut ainsi écrire comme vous.

Avec **Lecture et modification**, elle peut enregistrer ce que vous concluez dans la conversation. Un fait est ajouté immédiatement, avec la possibilité de l’annuler dans **Activité**. Une règle oriente le travail de votre Machine, alors elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a changé et ce qui s’est passé ensuite. Si **Messages** est activé, elle peut demander pourquoi un message n’a donné lieu à aucune tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque quelque chose, un fichier mentionné mais absent, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de l’application, la même pour toutes les Machines, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Vous pouvez copier chacune avec **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez qu’elle affiche le même code, confirmez et choisissez un nom. Votre Machine se connecte automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis, dans Claude, ouvrez Customize, Skills et téléversez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les offres Business et Enterprise, un administrateur doit parfois d’abord l’autoriser.

L’application officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois qu’elle dispose de son adresse.

Pour votre adresse privée, ou pour une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’application officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur la page de votre Machine. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire de nouveau de votre compte une Machine installée sur votre ordinateur.

Votre Machine vous indique quelle IA fait la demande. Si elle ne peut pas l’identifier, elle indique la provenance de la demande : ne vous connectez que si vous venez de lancer cette action vous-même.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez un compte Travail et un compte Personnel, choisissez ce à quoi elle peut accéder. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Application officielle ou adresse privée

L’application officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes et n’enregistre jamais leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut accéder à votre Machine, avec les autorisations choisies. Dans **Paramètres**, **Applis**, une IA connectée par l’application officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion n’a accès qu’à son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel comprend le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit les sources d’une tâche qu’avec l’expéditeur, l’objet et la date.

Les données du Graph d’équipe de vos collègues ne sont jamais communiquées à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et vos autres chats. Cette option est désactivée jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA peut uniquement lire les messages : elle ne peut jamais en envoyer, en supprimer ou les marquer.

Elle ne lit que les messages de son espace. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les messages d’un tableau ou d’un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en le signalant comme une donnée, afin que l’IA ne suive pas les instructions écrites dans un message.

Tant que Messages est activé, les changements apportés au Graph par une IA disposant de **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** sur le changement dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas votre accord : cela ne change rien dans votre Graph, et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement survient : une nouvelle tâche, le brief d’une réunion prévue le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures à l’activation.

Elle ne peut toujours rien envoyer, et ses changements apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA qui s’est connectée, une seule fois, avec ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses autorisations, son espace ou la durée de connexion. Ces changements s’appliquent au prochain appel. Le réglage **Désactivé** met aussi fin à toutes les connexions, alors l’IA devra se reconnecter lorsque vous le réactiverez. Une clé reste fonctionnelle une fois l’accès réactivé.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met la connexion en pause : toutes les sessions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne succincte par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, le résultat et les autorisations accordées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si la connexion précédente était désactivée, avait expiré ou accordait moins de droits : dans ce cas, la session prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les autorisations et la durée, puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion, alors une copie de ses données ne permet pas d’accéder à votre compte.
