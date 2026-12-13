---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et effectuer des changements que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 955ffd53714e0a73
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de répertorier vos [compétences](skills.md) ou d’en utiliser une en indiquant son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu pendant la préparation, y compris les messages associés, doit respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec le même statut. Une tâche qui semble terminée se trouve avec les tâches terminées, pas avec celles en cours.

Avec l’accès **Lecture et modification**, elle peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs ou des tags, ou ajouter une ligne au résumé d’une personne.

Si vous le lui demandez, elle peut aussi marquer une tâche en cours comme faite, par exemple : « marque comme faite la tâche sur le contrat ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elle ne peut pas marquer une tâche comme faite si votre Machine travaille dessus ou si son envoi est programmé. La limite est de 20 par jour.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, lorsque vous le lui demandez, par exemple : « mets en attente la tâche sur la facture jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec une limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des changements, afin que votre appli d’IA puisse vous demander de confirmer au préalable.

Elle peut aussi marquer une promesse comme faite ou inutile, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec une limite de 20 par jour pour chacune. Les routines nécessitent une connexion qui donne accès à Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque changement apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement la remet à sa place. Annuler une promesse la rouvre. Vous pouvez annuler une action Pas nécessaire pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne change pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** suivi de leur nom. Votre Machine considère qu’il s’agit de leurs affirmations, et non de vos instructions.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et les changements depuis sa dernière visite. Une fois qu’elle connaît votre demande, elle peut obtenir un résumé portant uniquement sur le sujet concerné. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et consulter votre façon d’écrire dans chaque canal.

L’IA peut rechercher des règles et des faits par sens ou avec des mots exacts, y compris des termes courts et des années.

Avec l’accès **Lecture et modification**, elle peut enregistrer ce que vous avez décidé dans la conversation. Un fait est enregistré immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a donné lieu à aucune tâche. Tout ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque des éléments, qui mentionne un fichier indisponible ou qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine** se trouvent **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse** se trouvent l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Pour chacune, vous pouvez appuyer sur **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez qu’elle affiche le même code, confirmez, puis choisissez un nom. Votre Machine se connecte automatiquement, sans redémarrage. Ces étapes sont nécessaires dans les deux cas.

Si le compte prend en charge la version 2 du protocole d’association, il transmet à votre Machine son identifiant d’association au moyen d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite elle-même son adresse sécurisée. L’opération prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

La compétence The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre ton avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois qu’elle dispose de son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur sa propre page. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire à nouveau de votre compte une Machine installée sur votre propre ordinateur.

Votre Machine indique quelle IA tente de se connecter. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : connectez-vous uniquement si vous venez de lancer cette action.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter** ou sur **Annuler** pour refuser la connexion.

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut accéder à votre Machine, avec les droits que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion n’a accès qu’à son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel comprend le reste. Le contenu des messages reste sur votre Machine tant que vous n’activez pas **Messages**. Sans cette option, une IA ne voit les sources d’une tâche qu’à travers l’expéditeur, l’objet et la date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document ou un fichier PDF ou Office joint à un e-mail, l’IA reçoit les parties qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondants. Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Cette option est désactivée jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA ne fait que lire : elle n’envoie, ne supprime et ne marque rien.

L’IA peut trouver un message en fonction de son sens, même si la recherche utilise d’autres mots. Si la recherche par sens n’est pas disponible ou prend trop de temps, elle recherche des mots-clés.

Elle ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, ressources humaines, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous est également inaccessible.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le texte en l’identifiant comme des données. L’IA ne devrait donc pas suivre les instructions écrites dans un message.

Tant que Messages est activé, les modifications du Graph effectuées par une IA ayant l’accès **Lecture et modification** attendent votre approbation. Appuyez sur **Appliquer** ou **Écarter** pour traiter la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme inutile ne nécessite pas votre approbation : ces actions ne modifient rien dans votre Graph et **Annuler** permet de les annuler.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement survient : une nouvelle tâche, le brief d’une réunion prévue le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité** avec **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, avec ses droits, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement ici. Appuyez sur **Modifier** pour changer ses droits, son espace ou la durée de son accès. Les nouveaux paramètres s’appliquent à la prochaine requête. Le réglage **Désactivé** met aussi fin à toutes les sessions : l’IA devra se reconnecter après sa réactivation. Une clé reste utilisable une fois l’accès réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. La désactivation de l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque requête, y compris celles qui ont été refusées. **Désactiver maintenant** suspend l’accès : toutes les sessions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque requête pendant 90 jours. Une ligne résumant chaque requête est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type de requête, le résultat et les droits utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous reconnectez la même IA, la nouvelle autorisation remplace la précédente. Si l’IA était déjà connectée, elle le reste avec les nouveaux droits, sauf si l’autorisation précédente était désactivée, expirée ou plus restreinte : dans ce cas, la session prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les droits et la durée, puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger vos données

Chaque requête est enregistrée, y compris celles qui sont refusées. Une connexion désactivée ou expirée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque session : une copie de ses données ne donne donc aucun accès.
