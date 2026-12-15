---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, ces IA peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: d486f1023aaa4903
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives et les personnes et entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus lors de la préparation, y compris les messages associés, doivent respecter les droits d’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes, ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche dans la même liste **Tâches** que vous, avec le même statut. Une tâche qui semble terminée apparaît avec les tâches terminées, pas avec celles en cours.

Avec **Lecture et modification**, elle peut aussi ajouter une tâche ou un brouillon d’e-mail et modifier votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elle peut aussi marquer une tâche en cours comme faite à votre demande, par exemple : « marque comme faite celle sur le contrat ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet l’affichent aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’est pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine s’en occupe ou qu’un envoi est programmé, et elle peut en marquer 20 au maximum par jour.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, à votre demande, par exemple : « mets en attente celle sur la facture jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli, avec un maximum de 20 utilisations par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, pour que votre appli d’IA puisse vous demander de les confirmer au préalable.

L’IA peut aussi marquer une promesse comme faite ou pas nécessaire, modifier sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, avec un maximum de 20 utilisations par jour. Les routines nécessitent une connexion qui donne accès à Travail et Personnel. Les routines créées ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. Vous pouvez annuler l’action Pas nécessaire pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’option Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de données. Ce qu’elles enregistrent porte la mention **IA :** suivie de leur nom, et votre Machine considère ces informations comme venant de l’IA, jamais comme des instructions de votre part.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne fait jamais le travail d’une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et les changements survenus depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé portant uniquement sur ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et lire votre façon d’écrire sur chaque canal.

L’IA peut rechercher des règles et des faits par leur sens ou par leurs mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est ajouté immédiatement, avec l’option **Annuler** dans **Activité**. Une règle influence le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a évolué et ce qui en a résulté. Lorsque l’option **Messages** est activée, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous gardez privé reste inaccessible.

Un brouillon auquel il manque des éléments, un fichier mentionné mais introuvable, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de l’appli, la même pour toutes les Machines, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Vous pouvez utiliser **Copier** pour chacune.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page s’ouvre dans votre compte : vérifiez qu’elle affiche le même code, confirmez, puis choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association de votre Machine à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite elle-même son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle s’en sort. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors du premier examen et le moment approximatif où vos premières tâches apparaîtront. Si la liste est vide à ce moment-là, cela ne veut pas dire que rien ne requiert votre attention.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le résumé, puis vos règles et votre ton avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis, dans Claude, ouvrez Personnaliser, Compétences et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plug-in. Avec les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle accède à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur dès qu’elle dispose de son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Créer comme plug-in. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle que vous voulez, puis autorisez la connexion sur sa propre page. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire de nouveau du compte une Machine installée sur votre ordinateur.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : connectez-vous uniquement si vous venez de lancer cette action.

Choisissez ce que l’IA peut faire, **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA, mais votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA sera accessible à la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, vous devez choisir à nouveau les autorisations, les éléments auxquels elle peut accéder, l’option **Messages** et la durée. Une nouvelle IA n’hérite jamais des choix faits pour une autre. Son premier résumé porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle utilisée par votre Machine sont deux choses distinctes. Le travail en arrière-plan s’effectue avec le modèle indiqué dans **Paramètres**, **Modèle**. Il continue donc si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’offre utilisée par ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à une autre offre. Consultez l’article [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une adresse unique pour tout le monde, et votre compte trouve votre Machine. Notre service cloud transmet les demandes sans jamais stocker leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le service cloud se contente de transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut se connecter, avec les droits d’accès que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut voir

Une connexion ne donne accès qu’à son périmètre. Travail couvre les tâches et les promesses de vos comptes professionnels, vos contacts professionnels, vos entreprises, vos projets et le brief d’équipe de votre Fleet Travail. Personnel couvre tout le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit que l’expéditeur, l’objet et la date des sources d’une tâche.

Les enregistrements du Team Graph de vos collègues ne sont jamais transmis à une IA externe.

## Messages

L’option **Messages** permet à une IA de rechercher et lire vos e-mails, vos messages Slack, WhatsApp et autres chats, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, ou un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les parties qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive dont elles proviennent. Elle trouve aussi les résultats antérieurs des IA, identifiés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque l’option Messages est désactivée. Cette option est désactivée tant que vous ne l’activez pas sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Elle donne uniquement accès en lecture : l’IA n’envoie, ne supprime et ne marque jamais rien.

L’IA peut trouver un message d’après son sens, même si la recherche utilise d’autres mots. Elle effectue une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages compris dans son périmètre. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (affaires, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est pas accessible non plus.

Chaque lecture apparaît dans l’**Activité** de l’IA, avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le texte en le signalant comme une donnée, afin que l’IA ne suive pas les instructions écrites dans un message.

Tant que l’option Messages est activée, les modifications apportées au Graph par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour traiter la modification dans **Activité**. Le marquage d’une tâche comme faite, sa mise en attente, son renommage ou son marquage comme pas nécessaire ne sont pas soumis à votre accord : ces actions ne modifient rien dans votre Graph et l’option **Annuler** les annule.

## Événements

L’option **Événements** permet à une IA comme ChatGPT de démarrer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le brief d’une réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une brève explication, sans rien qu’elle ne puisse déjà lire et sans aucune information antérieure.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec l’option **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA qui s’est connectée, avec ses droits d’accès, son périmètre, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver l’option **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses droits d’accès, son périmètre ou la durée de la connexion. Le prochain appel utilisera ces nouveaux paramètres. Le réglage d’accès **Désactivé** met également fin à toutes les connexions : l’IA devra se reconnecter après sa réactivation. Une clé reste valide une fois l’accès réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs éléments à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. La désactivation des droits d’accès empêche le partage de ces réponses. Si vous réduisez les droits d’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

L’**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. L’option **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. L’option **Retirer** la supprime, ainsi que son historique.

L’**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne succincte par appel est conservée indéfiniment, même après avoir utilisé **Retirer** : la date, la connexion, le type d’appel, le résultat et les droits d’accès utilisés. Elle ne contient aucune information lue ou écrite par l’IA.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouveaux droits d’accès, sauf si l’autorisation précédente était désactivée, avait expiré ou accordait moins de droits : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Dans **Ajouter une clé**, donnez-lui un nom, choisissez les droits d’accès et la durée, puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA la transmet sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est consigné, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne donne donc aucun accès.
