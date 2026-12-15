---
title: Connecter d’autres IA
area: connections
summary: Autorisez Claude, ChatGPT, Cursor, Codex ou GBrain à lire vos tâches et votre Graph. Avec Lecture et modification, ils peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des changements que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 3d3365c32d8a65f9
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu pendant la préparation, y compris les messages associés, doit respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles viennent de notes, ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil de discussion est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec son statut actuel. Une tâche qui semble terminée apparaît donc avec les tâches faites, et non avec les tâches ouvertes.

Avec **Lecture et modification**, elle peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Si vous le lui demandez, elle peut aussi marquer une tâche ouverte comme faite, par exemple : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, tout comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer 20 au maximum par jour.

C’est aussi valable pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, si vous le lui demandez. Par exemple : « mets en attente la tâche sur la facture jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, dans la limite de 20 actions de chaque type par jour. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications, pour que votre appli d’IA puisse vous demander de confirmer avant de les appliquer.

L’IA peut aussi marquer une promesse comme faite ou pas nécessaire, modifier sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 actions de chaque type par jour. Pour les routines, la connexion doit avoir accès à Travail et Personnel. Les routines créées ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à son emplacement d’origine. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’annulation ne peut pas effacer ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom. Votre Machine traite cela comme une affirmation de l’IA, jamais comme une instruction de votre part.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses à venir et les changements depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut recevoir un résumé portant uniquement sur ce sujet. Elle peut aussi consulter les règles et les faits pertinents dans **Apprentissage**, et lire votre façon d’écrire dans chaque canal.

L’IA peut rechercher des règles et des faits par leur sens ou par des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans la conversation. Un fait est ajouté immédiatement, avec l’option **Annuler** dans **Activité**. Une règle influence le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi rechercher l’origine d’une tâche : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque des éléments, qui mentionne un fichier inaccessible ou qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous ne le recevez qu’une fois.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de l’appli, `https://mcp.themachine.computer/mcp`, commune à toutes les Machines, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez, puis choisissez un nom. Votre Machine se connecte automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` permet de faire la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association à votre Machine au moyen d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association reste possible avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur **Connecter**. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indiquera ce qui est connecté, combien de messages elle a lus lors de sa première analyse et quand vos premières tâches devraient apparaître. Une liste vide à ce stade ne signifie pas que rien ne requiert encore votre attention.

La compétence de The Machine indique à Claude quand utiliser votre Machine : commencer par le brief, puis consulter vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis, dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude, ouvrez plutôt Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur **Installer le plug-in**. Avec les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée. Elle peut aussi se connecter à une Machine installée sur votre propre ordinateur, une fois que celle-ci a une adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur la page de votre Machine. Si vous débutez, choisissez ce que Claude ou ChatGPT peut faire sur la page où vous lancez votre Machine. L’IA ne vous le redemandera pas. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA utilisées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, au bas de **Paramètres**, **Compte**, permet de retirer de votre compte une Machine installée sur votre propre ordinateur.

Votre Machine indique quelle IA envoie la demande. Si elle ne peut pas le déterminer, elle indique d’où vient la demande. Ne connectez l’IA que si vous venez de lancer vous-même cette opération.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour revenir en arrière sans rien envoyer.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA, mais votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus. Elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, choisissez à nouveau le niveau d’accès, ce qu’elle peut voir, l’accès à **Messages** et la durée. Une nouvelle IA ne reprend jamais ces réglages d’une autre. Son premier brief porte sur les 7 derniers jours.

Vos conversations dans Claude ou ChatGPT restent dans ces applis. Elles ne sont pas transférées.

L’IA avec laquelle vous discutez et celle qui fait fonctionner votre Machine sont deux choses distinctes. Les tâches en arrière-plan utilisent le modèle indiqué dans **Paramètres**, **Modèle**. Elles continuent donc même si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’abonnement utilisé par ce modèle, les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : tout le monde utilise la même adresse et votre compte trouve votre Machine. Notre service cloud transmet les demandes sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le service cloud se contente de transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut accéder à votre Machine, selon le niveau d’accès choisi. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut voir

Une connexion ne voit que son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel comprend tout le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, l’IA ne voit que l’expéditeur, l’objet et la date des sources d’une tâche.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

L’option **Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, ou un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive dont ils proviennent. Elle trouve aussi les résultats d’IA précédents, clairement indiqués comme tels.

L’IA peut lire vos notes Obsidian même lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA ne fait que lire : elle n’envoie, ne supprime et ne marque rien.

L’IA peut trouver un message selon son sens, même si la recherche utilise d’autres mots. Elle recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, finances), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en l’indiquant comme une donnée. L’IA ne devrait donc pas suivre les instructions écrites dans un message.

Lorsque Messages est activé, les modifications du Graph effectuées par une IA ayant l’accès **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** sur la modification dans **Activité**. Le fait de marquer une tâche comme faite, de la mettre en attente, de la renommer ou de la marquer comme pas nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et vous pouvez les annuler avec **Annuler**.

## Événements

Les **Événements** permettent à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le brief d’une réunion prévue demain ou une promesse arrivant à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une courte explication, sans rien de plus que ce qu’elle peut déjà lire, et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec l’option **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA qui s’est connectée, une seule fois, avec son niveau d’accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer son niveau d’accès, son espace ou sa durée. Le nouvel accès s’applique à la prochaine demande. Le réglage **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter si vous le réactivez. Une clé reste utilisable une fois l’accès réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux réglages avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux réglages restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne récapitulative par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, le résultat et le niveau d’accès utilisé. Elle ne contient aucune information lue ou écrite par l’IA.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec le nouvel accès, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée. Dans ces cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter automatiquement peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez le niveau d’accès et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre Machine

Chaque appel est consigné, y compris ceux qui ont été refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne permet donc pas d’y accéder.
