---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 41653e248bd5f7cc
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, ainsi que les personnes et les entreprises de votre Graph.

Elles voient chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée apparaît avec celles qui sont faites, et non avec celles qui sont encore ouvertes.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des informations, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elles peuvent aussi marquer une tâche ouverte comme faite si vous le leur demandez, par exemple : « marque comme faite celle du contrat ». Comme avec **Marquer comme fait** dans l’application, la page de tâche partagée et votre Fleet la voient aussi comme faite. La tâche indique quelle IA l’a marquée comme faite, pour que vous sachiez que ce n’était pas vous. Elles ne peuvent pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et elles sont limitées à 20 par jour.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le leur demandez, par exemple : « mets en attente celle de la facture jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’application, dans la limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, afin que votre application d’IA puisse vous demander confirmation avant de les appliquer.

Elles peuvent aussi marquer une promesse comme faite ou pas nécessaire, modifier sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, dans la limite de 20 par jour pour chacune. Pour les routines, la connexion doit avoir accès à Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’application. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’application.

Comme dans l’application, Annuler ne reprend pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Ces IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le considère comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne fait jamais le travail d’une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses à venir à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut recevoir un résumé limité à ce sujet. Elle peut aussi lire ce que contient **Apprentissage** : vos règles, les informations générales et votre façon d’écrire dans chaque canal. Elle peut ainsi écrire comme vous.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans la conversation. Un fait est enregistré tout de suite, avec la possibilité de l’annuler dans **Activité**. Une règle oriente le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne change jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque une information, qui mentionne un fichier qu’elle n’a pas ou qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de l’application, la même pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec un bouton **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez qu’elle affiche le même code, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association à votre Machine au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite elle-même son adresse sécurisée. L’opération prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le résumé, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis, dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’application officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur une fois que celle-ci a son adresse.

Pour utiliser votre adresse privée, ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse, puis choisissez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’application officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur sa propre page. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA présentes sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, permet de retirer de votre compte une Machine installée sur votre propre ordinateur.

Votre Machine vous indique quelle IA fait la demande. Si elle ne peut pas le savoir, elle indique l’origine de la demande : ne connectez l’IA que si vous venez de lancer cette opération vous-même.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut consulter. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Application officielle ou adresse privée

L’application officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais en stocker le contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut y accéder, avec les droits que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’application officielle affiche **App officielle**.

## Ce qu’elle peut voir

Une connexion ne voit que son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel comprend le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit que l’expéditeur, l’objet et la date des messages liés à une tâche.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et vos autres chats. Cette option est désactivée jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. Elle permet uniquement de lire : l’IA n’envoie, ne supprime et ne marque jamais rien.

Elle ne lit que les messages de son espace. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les messages d’un tableau ou d’un projet **Vous seul**, les fils de discussion que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en le signalant comme une donnée : l’IA ne devrait donc pas suivre les instructions écrites dans un message.

Tant que Messages est activé, les modifications apportées au Graph par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et vous pouvez les annuler avec **Annuler**.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer automatiquement quand quelque chose se produit : une nouvelle tâche, un brief de réunion pour demain ou une promesse qui arrive à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une courte explication, rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité** avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, une seule fois, avec ses droits, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement ici. Appuyez sur **Modifier** pour changer ses droits, son espace ou la durée de son accès. La modification s’applique au prochain appel. Le réglage **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter lorsque vous le réactiverez. Une clé continue de fonctionner dès qu’elle est réactivée.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’accès : toutes les connexions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne sommaire par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, le résultat et les droits accordés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous reconnectez la même IA, la nouvelle autorisation remplace l’ancienne. Là où l’IA était déjà connectée, elle le reste avec les nouveaux droits, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée : dans ce cas, cette connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter elle-même peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les droits et la durée, puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est consigné, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
