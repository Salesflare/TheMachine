---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6c3c58c2bc4514cd
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs d’équipe, les compétences actives et les personnes et entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les invites MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu pendant la préparation, y compris les messages associés, doit respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles viennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche dans la liste **Tâches** où elle se trouve, avec le même statut : une tâche qui semble terminée figure avec les tâches terminées, et non avec celles à faire.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrites, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, elle voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations qui reposent sur un message que vous avez gardé privé restent inaccessibles.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer comme terminée une tâche en cours, par exemple si vous lui dites « marque celle du contrat comme terminée ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme terminée, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme terminée pendant que votre Machine s’en occupe ou si un envoi est programmé. Elle peut en marquer 20 par jour au maximum.

Dites « passons en revue mes tâches » pour les traiter une par une, en commençant par la plus urgente, avec son brouillon complet. Vous décidez quoi faire pour chacune.

C’est aussi possible pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, lorsque vous le demandez, par exemple : « mets en attente celle de la facture jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli, dans la limite de 20 par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications : votre appli d’IA peut donc vous demander de les confirmer d’abord.

L’IA peut aussi marquer une promesse comme tenue ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, dans la limite de 20 par jour. Les routines nécessitent une connexion qui voit à la fois le Travail et le Personnel. Les routines créées ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité** avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime ni ne partage jamais de fiches. Ce qu’elle enregistre est marqué **IA :** avec son nom, et votre Machine le considère comme une affirmation de sa part, jamais comme une instruction de votre part.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes propres à The Machine, avec les boutons **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA, avec les mêmes limites. Chaque modification apparaît dans **Activité** avec **Annuler**.

**Faire** lance la tâche comme le ferait le bouton dans The Machine. Le résultat de la préparation vous attend dans The Machine. Rien n’est envoyé. Annuler arrête la tâche tant qu’elle est en cours.

Après avoir appuyé sur un bouton, la carte affiche le résultat et **Annuler** juste à côté. Vos propres actions sur la carte ne sont pas comptabilisées dans la limite quotidienne de l’IA.

Dans ChatGPT, un e-mail prêt à envoyer apparaît dans la carte avec **Envoyer**. Il ne part que lorsque vous appuyez sur le bouton, et vous avez quelques secondes pour **Annuler**. L’IA ne peut pas l’envoyer elle-même. Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

Cette fonctionnalité est en test : `ai_apps` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et les changements depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé sur ce sujet précis. Elle peut aussi rechercher les règles et les faits pertinents dans **Apprentissage** et consulter votre style d’écriture sur chaque canal.

L’IA peut rechercher des règles et des faits par leur sens ou par des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle guide le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre style d’écriture.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en est résulté. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque des éléments, un fichier qu’il mentionne mais qu’il ne contient pas, ou un brouillon qui ne comporte que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe toute seule, sans redémarrage. Les deux méthodes nécessitent cette étape. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie l’identifiant d’association à votre Machine au moyen d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite son adresse sécurisée toute seule. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment ça se passe. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors du premier passage et à quel moment vos premières tâches devraient apparaître. Si la liste est vide à ce moment-là, cela ne veut pas dire que vous n’avez encore rien à faire.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le résumé, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger**, à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez le fichier.

Pour utiliser une adresse dans Claude, ouvrez plutôt Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-le The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Install.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois que celle-ci a son adresse.

Pour votre adresse privée, ou pour une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur sa propre page. Vous débutez ? Sur la page où vous lancez votre Machine, vous choisissez ce que Claude ou ChatGPT peut faire. L’IA ne vous le demande pas à nouveau. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire du compte une Machine installée sur votre ordinateur.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas le déterminer, elle indique l’origine de la demande : connectez-vous seulement si vous venez de lancer cette opération vous-même.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** par défaut. Appuyez sur **Connecter**, ou sur **Annuler** pour revenir sans rien envoyer.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine, elle, ne change pas. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA est disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, vous choisissez à nouveau l’accès, ce qu’elle peut voir, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais ces réglages d’une autre. Son premier résumé porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle utilisée par votre Machine sont deux choses distinctes. Les tâches en arrière-plan s’exécutent avec le modèle défini sous **Paramètres**, **Modèle**. Elles continuent donc si vous supprimez une IA sous **Paramètres**, **Applis**. Si vous annulez le forfait utilisé par ce modèle, les tâches en arrière-plan sont mises en pause jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte retrouve votre Machine. Notre cloud transmet les demandes sans jamais stocker leur contenu.

Avec votre adresse privée, tout est chiffré de bout en bout jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut se connecter, avec l’accès que vous avez choisi. Sous **Paramètres**, **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut voir

Une connexion ne voit que son espace. Le Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, entreprises et projets liés au travail, ainsi que le brief d’équipe de votre Fleet Travail. Le Personnel comprend le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, une IA ne voit les sources d’une tâche qu’à travers l’expéditeur, l’objet et la date.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, Slack, WhatsApp et autres chats, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’où ils proviennent. Elle trouve aussi les résultats précédents d’une IA, indiqués comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque **Messages** est désactivé. **Messages** reste désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA ne fait que lire : elle n’envoie rien, ne supprime rien et ne marque rien.

L’IA peut retrouver un message à partir de son sens, même si la recherche utilise d’autres mots. Elle recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou un projet **Vous seul**, les fils jugés sensibles par The Machine (transactions, RH, questions juridiques, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le contenu en le signalant comme une donnée. L’IA ne doit donc pas suivre les instructions contenues dans un message.

Tant que **Messages** est activé, les modifications apportées au Graph par une IA ayant l’accès **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour traiter la modification dans **Activité**. Marquer une tâche comme terminée, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de les annuler.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le brief d’une réunion prévue demain ou une promesse arrivant à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et aucune information antérieure à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité** avec **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA qui s’est connectée, une seule fois, avec son accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer l’accès, l’espace ou la durée. Le prochain appel utilisera ces réglages. L’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter lorsque vous le réactiverez. Une clé reste utilisable une fois l’accès réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux réglages avant de renvoyer les réponses. La désactivation de l’accès empêche ces réponses de transmettre vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux réglages restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses connexions sont interrompues, mais son historique est conservé. **Retirer** la supprime ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une simple ligne par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, le résultat et l’accès dont elle disposait. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec le nouvel accès, sauf si l’autorisation précédente était désactivée, expirée ou plus restrictive : dans ce cas, la connexion est interrompue. Une IA que vous utilisez reste connectée jusqu’à sa date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter toute seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez l’accès et sa durée (1 an, sauf si vous choisissez une durée plus courte), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Sécuriser votre Machine

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
