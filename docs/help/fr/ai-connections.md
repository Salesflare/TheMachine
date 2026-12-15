---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph, et, avec Lecture et modification, d’ajouter des tâches, de les mettre en attente ou de les marquer comme faites, ainsi que d’apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 0429939625fb6154
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives et les personnes et entreprises de votre Graph.

Demandez à l’IA de répertorier vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu lors de la préparation, y compris les messages associés, doit respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, introuvables ou n’ont pas été enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée se trouve parmi les tâches terminées, et non parmi celles en cours.

Avec **Lecture et modification**, elle peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elle peut aussi marquer une tâche en cours comme faite si vous le lui demandez, par exemple : « marque celle du contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et peut en marquer 20 au maximum par jour.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez, par exemple : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli et est limitée à 20 utilisations par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, afin que votre appli d’IA puisse vous demander de confirmer avant de les appliquer.

L’IA peut aussi marquer une promesse comme faite ou comme non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine et est limitée à 20 utilisations par jour. Les routines nécessitent une connexion qui a accès à Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre, et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. Comme dans l’appli, l’option Annuler pour une action Pas nécessaire n’est disponible que pendant 5 minutes.

Comme dans l’appli, l’option Annuler ne revient pas sur ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime et ne partage jamais de fiches. Tout ce qu’elle enregistre est identifié par **IA :** et son nom, et votre Machine le considère comme une affirmation de l’IA, jamais comme une instruction de votre part.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses à venir à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut consulter un résumé portant uniquement sur ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et consulter votre façon d’écrire sur chaque canal.

L’IA peut rechercher des règles et des faits par leur sens ou à l’aide de mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans la conversation. Un fait est enregistré immédiatement, avec l’option **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine, alors elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi vous demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a donné lieu à aucune tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque un élément à remplir, un fichier mentionné mais absent, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige d’abord. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine** se trouvent **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’app officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec l’option **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas.

Lorsque votre compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association à votre Machine à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, combien de messages ont été lus jusqu’ici lors de la première analyse et quand vos premières tâches devraient apparaître. Une liste vide ne signifie donc pas forcément qu’aucune tâche ne vous attend.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre ton avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Personnaliser, Compétences et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plug-in. Avec les forfaits Business et Enterprise, un administrateur doit parfois d’abord l’autoriser.

L’app officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur une fois son adresse configurée.

Pour votre adresse privée, ou pour une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Créer en tant que plug-in. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’app officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Choisissez cette Machine si vous en avez plusieurs, puis autorisez-la sur la page de votre Machine. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord, suivie de `/mcp`. L’option **Dissocier cette Machine**, tout en bas de **Paramètres**, **Compte**, déconnecte à nouveau de votre compte une Machine installée sur votre propre ordinateur.

Votre Machine indique quelle IA envoie la demande. Si elle ne peut pas le déterminer, elle indique l’origine de la demande : ne vous connectez que si vous venez de lancer cette opération vous-même.

Choisissez ce que l’IA peut faire, **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## App officielle ou adresse privée

L’app officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre service cloud transmet les demandes et n’enregistre jamais leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le service cloud se contente de transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut accéder à votre Machine, avec les droits que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée via l’app officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion n’accède qu’à son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, entreprises et projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel comprend le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit que l’expéditeur, l’objet et la date des messages associés à une tâche.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, ou un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les parties qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’où elles proviennent. Elle trouve aussi les résultats précédents de l’IA, identifiés comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA ne fait que lire : elle n’envoie, ne supprime et ne marque rien.

L’IA peut trouver un message en fonction de son sens, même si la recherche utilise d’autres mots. Elle fait une recherche par mots-clés si la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils liés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé, ou qui n’est plus partagé avec vous, est également inaccessible.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur texte. Votre Machine transmet le texte en tant que donnée, afin que l’IA ne suive pas les instructions écrites dans un message.

Lorsque Messages est activé, les modifications apportées au Graph par une IA avec **Lecture et modification** restent en attente de votre accord. Appuyez sur **Appliquer** ou **Écarter** sur la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : cela ne modifie rien dans votre Graph, et l’option **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer toute seule lorsqu’un événement se produit : une nouvelle tâche, un brief de réunion pour demain ou une promesse arrivant à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire et aucune information antérieure.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec l’option **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA qui s’est connectée, une seule fois, avec ses droits d’accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses droits d’accès, son espace ou la durée d’autorisation. Le prochain appel appliquera ces changements. Le réglage **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter une fois l’accès réactivé. Une clé reste valide une fois l’accès réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez les droits d’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. **Retirer** la supprime ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une simple ligne récapitulative par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion concernée, le type d’appel, le résultat et les droits d’accès associés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouveaux droits d’accès, sauf si l’autorisation précédente était désactivée, expirée ou plus restrictive : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration ; si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les droits d’accès et la durée, puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre Machine

Chaque appel est consigné, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
