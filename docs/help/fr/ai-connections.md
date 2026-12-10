---
title: Connecter d’autres IA
area: connections
summary: Autorisez Claude, ChatGPT, Cursor, Codex ou GBrain à lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et effectuer des changements que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2c7ef6b8baeb9ee2
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de répertorier vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu pendant la préparation, y compris les messages associés, doit respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes, ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

L’IA voit chaque tâche là où votre liste **Tâches** l’affiche, avec le même statut : une tâche qui semble terminée figure parmi celles qui sont faites, et non parmi celles qui sont ouvertes.

Avec **Lecture et modification**, elle peut aussi ajouter une tâche ou un brouillon d’e-mail, et modifier votre Graph : enregistrer un fait, corriger des détails, des champs ou des tags, ou ajouter une ligne au résumé d’une personne.

Elle peut aussi marquer une tâche ouverte comme faite si vous le lui demandez, par exemple : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, tout comme lorsque vous la marquez vous-même comme faite. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et elle peut en marquer 20 au maximum par jour.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, si vous le lui demandez : « mets la tâche sur la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec un maximum de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des changements, afin que votre appli d’IA puisse vous demander de confirmer avant de les effectuer.

Elle peut aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec un maximum de 20 par jour pour chacune. Les routines nécessitent une connexion qui a accès à Travail et Personnel. Les nouvelles routines ou celles qui ont été modifiées restent dans The Machine.

Chaque changement apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. Vous avez 5 minutes pour annuler une action Pas nécessaire, comme dans l’appli.

Comme dans l’appli, l’annulation ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment ni ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** suivi de leur nom, et votre Machine considère qu’il s’agit de leur affirmation, jamais d’une instruction de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref aperçu : qui vous êtes, vos principales règles, les promesses à échéance et les nouveautés depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut obtenir un aperçu portant uniquement sur ce sujet. Elle peut aussi consulter ce qui se trouve dans **Apprentissage** : vos règles, les faits généraux et votre façon d’écrire dans chaque canal. Elle écrit ainsi comme vous.

Avec **Lecture et modification**, elle peut enregistrer ce que vous avez décidé dans la conversation. Un fait est enregistré immédiatement, avec l’option **Annuler** dans **Activité**. Une règle guide le travail de votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Tout ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque des éléments, un fichier mentionné mais absent, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse de l’appli officielle, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec l’option **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le même code s’affiche, confirmez, puis choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrer. Les deux méthodes nécessitent cette étape.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine ses identifiants d’association au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez la compétence.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les offres Business et Enterprise, un administrateur doit parfois l’autoriser au préalable.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois qu’elle possède son adresse.

Pour votre adresse privée, ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur sa propre page. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, au bas de **Paramètres**, puis **Compte**, retire de nouveau de votre compte une Machine installée sur votre ordinateur.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : ne vous connectez que si vous venez de lancer vous-même cette opération.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut consulter. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais stocker leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut accéder à votre Machine, avec les droits que vous avez choisis. Dans **Paramètres**, puis **Applis**, une IA connectée par l’appli officielle affiche **App officielle**.

## Ce qu’elle voit

Une connexion n’accède qu’à son périmètre. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief de l’équipe de votre Fleet Travail. Personnel comprend le reste. Le contenu des messages reste sur votre Machine tant que vous n’activez pas **Messages** : sans cette option, l’IA ne voit que l’expéditeur, l’objet et la date associés aux sources d’une tâche.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et d’autres conversations. Cette option est désactivée jusqu’à ce que vous l’activiez, sur la page de connexion ou plus tard dans **Paramètres**, puis **Applis**. L’IA ne fait que lire : elle n’envoie, ne supprime et ne marque rien.

Elle ne lit que les messages de son périmètre. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils liés à un tableau ou un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, finances), les fils que vous avez gardés privés et les messages supprimés.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le contenu sous forme de données, afin que l’IA ne suive pas les instructions figurant dans un message.

Tant que Messages est activé, les modifications apportées au Graph par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour le changement dans **Activité**. Le marquage d’une tâche comme faite, sa mise en attente, son renommage ou son marquage comme non nécessaire ne nécessite pas d’attente : aucune modification n’est apportée à votre Graph et **Annuler** rétablit l’état précédent.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement survient : une nouvelle tâche, le brief d’une réunion prévue le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, sans rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec l’option **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA qui s’est connectée, avec ses accès, son périmètre, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses accès, son périmètre ou la durée de la connexion. Le prochain appel utilisera ces paramètres. L’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter lorsque vous le réactiverez. Une clé continue de fonctionner après sa réactivation.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes les connexions prennent fin, mais l’historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne sommaire par appel est conservée indéfiniment, même après **Retirer** : sa date, la connexion utilisée, le type d’appel, le résultat et les accès associés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’autorisation précédente était désactivée, expirée ou moins permissive : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demande de vous reconnecter.

Une IA qui ne peut pas se connecter par elle-même peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et la durée, puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie comme `Authorization: Bearer <key>`.

## Protéger votre compte

Tous les appels sont enregistrés, y compris ceux qui ont été refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
