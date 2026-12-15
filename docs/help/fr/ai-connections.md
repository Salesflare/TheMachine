---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 077a7d6eec828b50
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu lors de la préparation, y compris les messages associés, doit respecter les accès Work ou Personal de la connexion.

Les compétences restent sur votre Machine si elles viennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle apparaît dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée se trouve avec les tâches faites, pas avec celles en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur quelqu’un : l’IA voit les faits et les phrases de synthèse que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée à Work ou Personal ne voit que cette partie. Tout ce qui repose sur un message que vous avez gardé privé reste inaccessible.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et modifier votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une phrase à la synthèse d’une personne.

Si vous le lui demandez, elle peut aussi marquer une tâche en cours comme faite, par exemple : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : la page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elle ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer 20 au maximum par jour.

Dites « passons en revue mes tâches » pour les examiner une par une, en commençant par la plus urgente, avec son brouillon intégral. Vous décidez quoi faire de chacune.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Work et Personal, si vous le demandez : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec une limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications. Votre appli d’IA peut donc vous demander de les confirmer.

L’IA peut aussi marquer une promesse comme faite ou comme non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec une limite de 20 par jour pour chacune. Pour les routines, la connexion doit avoir accès à Work et Personal. Les routines créées ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. Vous avez 5 minutes pour annuler l’action Pas nécessaire, comme dans l’appli.

Comme dans l’appli, Annuler ne revient pas sur ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime et ne partage jamais de fiches. Ce qu’elle enregistre porte la mention **IA :** suivie de son nom. Votre Machine considère ces informations comme des déclarations de l’IA, jamais comme vos instructions.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne fait jamais le travail d’une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes The Machine directement dans le chat. Chaque carte propose **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire**, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose que si vous le demandiez à l’IA : mêmes limites, et chaque modification apparaît dans **Activité**, avec **Annuler**.

**Faire** lance la tâche comme le bouton correspondant dans The Machine. Le résultat préparé vous attend dans The Machine. Rien n’est envoyé. Annuler arrête le traitement s’il est toujours en cours.

Après avoir appuyé sur un bouton, la carte indique ce qui s’est passé et affiche **Annuler**. Vos actions sur la carte ne sont pas comptabilisées dans la limite quotidienne de l’IA.

Cette fonctionnalité est en test : `ai_apps` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous lui demandez, elle peut obtenir un résumé ciblé sur ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et lire votre style d’écriture dans chaque canal.

L’IA peut rechercher des règles et des faits par leur sens ou avec des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est ajouté immédiatement et peut être annulé dans **Activité**. Une règle influence le travail de votre Machine. Elle attend donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre style d’écriture.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque un élément, un fichier mentionné mais indisponible ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de chaque Machine, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Vous pouvez copier chacune de ces adresses avec **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte est compatible avec la version 2 du protocole d’association, il envoie les informations d’identification de votre Machine au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment ça se passe. Elle vous indique ce qui est connecté, combien de messages ont été lus jusqu’ici lors de la première analyse et à peu près quand vos premières tâches seront prêtes. Si la liste est encore vide, cela ne veut pas dire que rien ne nécessite votre attention.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le résumé, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Personnaliser, Compétences et importez-la.

Pour utiliser une adresse dans Claude, ouvrez plutôt Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis installez l’extension dans VS Code.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée. Elle peut aussi se connecter à une Machine installée sur votre propre ordinateur, une fois que celle-ci a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Créer comme plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle que vous voulez, puis approuvez la connexion sur la page de votre Machine. Vous débutez ? Choisissez ce que Claude ou ChatGPT peut faire sur la page qui s’affiche lorsque vous lancez votre Machine. L’IA ne vous le demandera plus. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA utilisées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, puis **Compte**, retire de nouveau de votre compte une Machine installée sur votre propre ordinateur.

Votre Machine vous indique quelle IA fait la demande. Si elle ne peut pas l’identifier, elle indique l’origine de la demande. Connectez-vous seulement si vous venez d’en lancer une vous-même.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Work et Personal, choisissez ce qu’elle peut consulter. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA, mais votre Machine reste la même. Utilisez plusieurs IA en même temps ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle fonctionnera avec la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré avec une IA est disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, choisissez de nouveau l’accès, ce qu’elle peut consulter, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais les réglages d’une autre. Son premier résumé porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle que votre Machine utilise sont deux choses distinctes. Les tâches exécutées en arrière-plan utilisent le modèle indiqué sous **Paramètres**, puis **Modèle**. Elles continuent donc si vous supprimez une IA sous **Paramètres**, puis **Applis**. Si vous résiliez le forfait de ce modèle, les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes, mais ne stocke jamais leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut se connecter, avec les accès que vous avez choisis. Sous **Paramètres**, puis **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Work donne accès aux tâches et aux promesses de vos comptes professionnels, aux personnes, aux entreprises et aux projets professionnels, ainsi qu’au brief de l’équipe de votre Fleet Travail. Personal donne accès au reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, l’IA ne voit que l’expéditeur, l’objet et la date des sources d’une tâche.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et autres chats, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec les pages, les titres, les cellules ou les diapositives correspondants. Elle retrouve aussi les résultats antérieurs des IA, signalés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque **Messages** est désactivé. L’option Messages est désactivée jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard sous **Paramètres**, puis **Applis**. Elle permet uniquement de lire : l’IA n’envoie, ne supprime et ne marque rien.

L’IA peut retrouver un message en fonction de son sens, même si la recherche utilise d’autres mots. Elle effectue une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son espace. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est pas accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le contenu en tant que données, pour que l’IA ne suive pas les instructions écrites dans un message.

Tant que Messages est activé, les modifications apportées à votre Graph par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** sur la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un briefing de réunion pour le lendemain ou une promesse à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, mais rien qu’elle ne puisse déjà lire, et aucune information antérieure à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA connectée, avec ses accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** sur cette page. Appuyez sur **Modifier** pour changer les accès, l’espace ou la durée. Le changement s’applique au prochain appel. L’option d’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter lorsque vous réactiverez l’accès. Une clé reste utilisable une fois l’accès réactivé.

Si une recherche attend des résultats basés sur le sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux réglages avant de renvoyer les réponses. La désactivation d’un accès empêche ces réponses de partager vos données. Si vous restreignez un accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux réglages restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve le détail de chaque appel pendant 90 jours. Une ligne récapitulative par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, le résultat et les accès accordés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée ailleurs, elle reste connectée avec les nouveaux accès, sauf si les précédents étaient désactivés, expirés ou plus limités : dans ce cas, cette connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, nommez-la, choisissez les accès et la durée (1 an par défaut, mais vous pouvez choisir une durée plus courte), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affichera qu’une seule fois. L’IA l’envoie comme `Authorization: Bearer <key>`.

## Protéger vos données

Chaque appel est consigné, y compris ceux qui ont été refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne permet donc pas d’accéder à votre compte.
