---
title: Connecter d’autres IA
area: connections
summary: Autorisez Claude, ChatGPT, Cursor, Codex ou GBrain à consulter vos tâches et votre Graph. Avec l’accès Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: c54400d736559e41
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent consulter vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages consultés pendant la préparation, y compris les messages associés, doivent respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle apparaît dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée apparaît parmi les tâches faites, pas parmi celles en cours.

Avec l’accès **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail, et modifier votre Graph : enregistrer une information, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Si vous le demandez, elle peut aussi marquer une tâche en cours comme faite, par exemple « marquer la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même comme telle. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et elle peut en marquer au maximum 20 par jour.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez, par exemple : « mets la tâche sur la facture en attente jusqu’à lundi ». Chacune de ces actions fonctionne comme le bouton correspondant dans l’appli, dans la limite de 20 par jour pour chaque action. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, pour que votre appli d’IA puisse vous demander de confirmer avant de les appliquer.

L’IA peut aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 par jour pour chaque action. Les routines nécessitent une connexion qui a accès à Travail et à Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre, et annuler un déplacement replace la tâche à son emplacement précédent. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’option Annuler ne peut pas retirer ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment ni ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** suivi de leur nom, et votre Machine le traite comme une information venant de l’IA, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais le travail d’une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos règles les plus importantes, les promesses à échéance prochaine et les changements survenus depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé limité à ce sujet. Elle peut aussi rechercher les règles et les informations pertinentes dans **Apprentissage**, et consulter votre façon d’écrire sur chaque canal.

L’IA peut rechercher des règles et des informations par leur sens ou par des termes exacts, y compris des termes courts et des années.

Avec l’accès **Lecture et modification**, elle peut enregistrer les éléments que vous avez établis dans la conversation. Une information est enregistrée immédiatement, avec l’option **Annuler** dans **Activité**. Une règle guide le travail effectué par votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a donné lieu à aucune tâche. Tout ce que vous gardez privé reste inaccessible.

Un brouillon auquel il manque des éléments, qui mentionne un fichier absent ou qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse** se trouvent l’adresse de l’appli officielle, identique pour toutes les Machines, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le même code y apparaît, confirmez, puis choisissez un nom. Votre Machine se connecte automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine son identifiant d’association à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, l’ajout doit être effectué par un propriétaire dans les paramètres de l’organisation.

La compétence The Machine indique à Claude quand utiliser votre Machine : elle lui demande d’abord de consulter le brief, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, puis Skills, et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, puis Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur une fois son adresse configurée.

Pour utiliser votre adresse privée, ou une Machine qui ne se trouve pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur la page de votre Machine. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, en bas de **Paramètres**, puis **Compte**, retire de nouveau de votre compte une Machine installée sur votre propre ordinateur.

Votre Machine affiche quelle IA envoie la demande. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : ne connectez l’IA que si vous venez de lancer vous-même la connexion.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut consulter. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud se contente de transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut se connecter, avec les accès que vous avez choisis. Dans **Paramètres**, puis **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut consulter

Une connexion ne voit que son espace. Travail donne accès aux tâches et aux promesses de vos comptes professionnels, aux personnes, aux entreprises et aux projets professionnels, ainsi qu’au brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit les sources d’une tâche qu’avec l’expéditeur, l’objet et la date.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et autres chats, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, l’IA reçoit les passages qui répondent à sa question, ainsi que la page, le titre ou les cellules d’où ils proviennent. Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Cette option est désactivée jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, puis **Applis**. L’IA peut uniquement lire : elle n’envoie, ne supprime et ne marque rien.

L’IA peut trouver un message à partir de son sens, même si la recherche utilise d’autres mots. Elle fait une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son espace. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, finances), les fils que vous gardez privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque consultation apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le texte en le marquant comme une donnée, afin que l’IA ne suive pas les instructions écrites dans un message.

Tant que Messages est activé, les modifications apportées au Graph par une IA disposant de l’accès **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour traiter la modification dans **Activité**. Le marquage d’une tâche comme faite, sa mise en attente, son renommage ou son marquage comme non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et l’option **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un brief de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une brève explication, sans rien qu’elle ne puisse déjà consulter, et jamais d’informations antérieures à son activation.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec l’option **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA connectée, avec son accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer les accès, l’espace ou la durée. Ces changements s’appliquent à la prochaine demande. L’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter une fois l’accès réactivé. Une clé reste utilisable dès que l’accès est réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs choses en même temps, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque demande, y compris celles qui ont été refusées. **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve les détails de chaque demande pendant 90 jours. Une ligne récapitulative par demande est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type de demande, le résultat et les accès utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace l’ancienne. Si cette IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’ancienne autorisation était désactivée, expirée ou accordait moins d’accès : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration ; si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et la durée, puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Sécurité

Chaque demande est enregistrée, y compris celles qui sont refusées. Toute connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
