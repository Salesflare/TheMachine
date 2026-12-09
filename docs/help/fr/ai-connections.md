---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 52594f2ed23b6ba5
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de l’équipe et les personnes et entreprises de votre Graph.

Elles voient chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec le même statut : une tâche qui semble faite se trouve parmi celles qui sont faites, pas parmi celles qui sont ouvertes.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des informations, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elles peuvent aussi marquer une tâche ouverte comme faite si vous le demandez, par exemple : « marque celle sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’application : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même comme faite. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elles ne peuvent pas marquer une tâche comme faite pendant que votre Machine s’en occupe ou qu’un envoi est programmé, et elles ne peuvent en marquer que 20 par jour au maximum.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez, par exemple : « mets celle de la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’application, dans la limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications, afin que votre appli d’IA puisse d’abord vous demander confirmation.

Elles peuvent aussi marquer une promesse comme faite ou pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 par jour pour chacune. Les routines nécessitent une connexion qui donne accès à Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’application. Annuler une mise en attente réactive la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. Vous pouvez annuler l’action Pas nécessaire pendant 5 minutes, comme dans l’application.

Comme dans l’application, l’annulation ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le considère comme une information venant de l’IA, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et les changements survenus depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut recevoir un résumé limité à ce sujet. Elle peut aussi lire ce que contient **Apprentissage** : vos règles, les informations générales et votre façon d’écrire sur chaque canal. Elle écrit ainsi comme vous.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans la conversation. Un fait est enregistré immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine, alors elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque un élément à remplir, qui mentionne un fichier qu’il ne contient pas, ou qui n’indique que votre adresse est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de l’application, la même pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine se jumelle automatiquement, sans redémarrer. Les deux méthodes nécessitent cette étape.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre ton avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Personnaliser, Compétences et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’application officielle se connecte à une Machine hébergée et à une Machine installée sur votre propre ordinateur, une fois son adresse configurée.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Créer comme plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’application officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur sa propre page. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA qui se trouvent sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire de nouveau de votre compte une Machine installée sur votre propre ordinateur.

Votre Machine indique quelle IA envoie la demande. Si elle ne peut pas le savoir, elle indique l’origine de la demande : connectez-vous uniquement si vous venez de lancer vous-même cette opération.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce à quoi elle peut accéder. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Application officielle ou adresse privée

L’application officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes, mais ne stocke jamais leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud se contente de transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut accéder à votre Machine, selon les droits que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’application officielle porte la mention **App officielle**.

## Ce qu’elle peut voir

Une connexion ne voit que les données de son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief de l’équipe de votre Fleet Travail. Personnel comprend tout le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit les sources d’une tâche que par l’expéditeur, l’objet et la date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et vos autres chats. Cette option est désactivée tant que vous ne l’activez pas, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA peut uniquement lire : elle n’envoie, ne supprime et ne marque rien.

Elle ne lit que les messages de son espace. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les messages d’un tableau ou d’un projet **Vous seul**, les fils de discussion que The Machine a jugés sensibles (transactions, RH, questions juridiques, santé, argent), les fils que vous avez gardés privés et les messages supprimés.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur texte. Votre Machine transmet le texte en le signalant comme une donnée, afin que l’IA ne suive pas les instructions écrites dans un message.

Tant que Messages est activé, les modifications apportées au Graph par une IA en **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Une tâche marquée comme faite, mise en attente, renommée ou marquée comme pas nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de les annuler.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement quand quelque chose se produit : une nouvelle tâche, un briefing de réunion pour demain ou une promesse qui arrive à échéance demain. Chaque événement est désactivé tant que vous ne l’activez pas dans **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, une seule fois, avec ses droits d’accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses droits d’accès, son espace ou la durée de l’autorisation. Le prochain appel utilisera les nouveaux paramètres. Le réglage **Désactivé** met également fin à toutes les connexions, alors l’IA devra se reconnecter si vous la réactivez. Une clé reste valide une fois réactivée.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes les connexions prennent fin, mais son historique est conservé. **Retirer** la supprime ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après **Retirer** : sa date, la connexion concernée, le type d’appel, le résultat et les droits d’accès utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous reconnectez à la même IA, la nouvelle autorisation remplace l’ancienne. Si cette IA était déjà connectée, elle le reste avec les nouveaux droits d’accès, sauf si l’ancienne autorisation était désactivée, expirée ou accordait moins de droits : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter toute seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les droits d’accès et leur durée, puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est enregistré, y compris ceux qui sont refusés. Toute connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
