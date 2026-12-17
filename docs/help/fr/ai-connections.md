---
title: Connecter d’autres IA
area: connections
summary: Autorisez Claude, ChatGPT, Cursor, Codex ou GBrain à lire vos tâches et votre Graph. Avec l’accès Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et effectuer des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: f4066746558db6a4
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus pendant la préparation, y compris les messages associés, doivent respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

Elles voient chaque tâche à l’endroit où elle apparaît dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée apparaît avec les tâches faites, et non avec celles en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, elles voient aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Tout ce qui repose sur un message que vous avez gardé privé reste inaccessible.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elles peuvent aussi marquer une tâche en cours comme faite si vous le leur demandez, par exemple : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elles ne peuvent pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et la limite est de 20 par jour.

Dites « passons en revue mes tâches » pour les parcourir une par une dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous choisissez quoi faire pour chacune.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez, par exemple : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec une limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications : votre appli d’IA peut donc vous demander de confirmer d’abord.

Elles peuvent aussi marquer une promesse comme faite ou comme non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec une limite de 20 par jour pour chacune. Pour les routines, la connexion doit avoir accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement la remet à sa place. Annuler une promesse la rouvre. L’option Annuler pour Pas nécessaire est disponible pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine traite ces informations comme leurs affirmations, jamais comme vos instructions.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes de The Machine dans le chat, avec les options **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec l’option **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il reste de la place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur cet en-tête pour afficher les tâches restantes en attente dans le résultat. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour voir le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches si elles ne figurent pas dans le résultat.

**Faire** lance la tâche comme le ferait le bouton dans The Machine. Ce que prépare votre Machine vous attend dans The Machine : rien n’est envoyé. L’option Annuler arrête la tâche pendant son exécution.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (dans Plus) propose des modifications rapides. Vous pouvez aussi préciser dans le chat ce que vous voulez changer. The Machine ne réécrit que le texte du brouillon et vous montre la nouvelle version. Les destinataires et les pièces jointes ne changent pas, et vous devez toujours appuyer vous-même sur Envoyer. Annuler rétablit l’ancien brouillon.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste affichée avec son état actuel. L’option **Annuler** apparaît lorsqu’elle est disponible. La carte vérifie les modifications lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour un brouillon d’e-mail prêt. La tâche revient à la liste si vous veniez de celle-ci. L’option **Annuler** apparaît dès que The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler.

La tâche indique **Envoyé** uniquement lorsque l’envoi est confirmé. Si la confirmation tarde, utilisez **Vérifier à nouveau**. Si le message n’a pas été envoyé, la tâche indique la raison d’un envoi effectué depuis cette connexion. Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine. L’IA ne peut pas l’envoyer elle-même.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois votre demande comprise, elle peut obtenir un résumé limité à ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et lire votre façon d’écrire dans chaque canal. Si **Messages** est activé, elle peut aussi consulter ce que vous avez récemment écrit à quelqu’un, pour que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou leurs mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré immédiatement, avec l’option **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée, comment elle a changé et ce qui s’est passé ensuite. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque un élément à remplir, qui mentionne un fichier absent ou qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous ne recevez qu’un seul exemplaire.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse** figurent l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec l’option **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez qu’elle affiche le même code, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association à votre Machine à l’aide d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire l’ajoute dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA où elle en est. Elle vous indique ce qui est connecté, combien de messages ont été lus lors de la première analyse et quand vos premières tâches devraient apparaître. Si la liste est vide à ce moment-là, cela ne signifie pas encore que rien ne nécessite votre attention.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et vous indique où le faire dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Une fois les deux connectés, ou si vous ignorez cette étape depuis le tableau de bord, elle cesse de le signaler.

Demandez à l’IA ce qui figure dans votre agenda et qui vous allez rencontrer, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou un lien pour en ajouter une. Elle peut aussi suggérer une routine ou un changement de paramètre. Vous vérifiez et confirmez toute modification dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal, puis connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis installez l’extension.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les offres Business et Enterprise, un administrateur devra peut-être l’autoriser d’abord.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur une fois son adresse configurée.

Pour votre adresse privée, ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous en avez plusieurs, choisissez cette Machine, puis approuvez la connexion sur sa propre page. Vous débutez ? Choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous lancez votre Machine. L’IA ne vous le demandera pas à nouveau. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA utilisées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, au bas de **Paramètres**, **Compte**, retire du compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine fonctionne et ajoutez une clé d’accès. L’option **Connecter** vous demandera alors cette clé. `assistant passkey reset` la supprime ; les IA connectées restent connectées. Cela n’a pas encore été testé sur Mac ni sur Windows.

Votre Machine indique quelle IA envoie la demande. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : connectez-vous uniquement si vous venez de lancer l’opération vous-même.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir ; sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser sans rien envoyer.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme décrit ci-dessus, et elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré avec une IA sera disponible pour la suivante. Une règle s’applique à toutes une fois que vous l’avez approuvée.

Pour chaque IA, choisissez à nouveau l’accès, ce qu’elle peut voir, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais ces paramètres d’une autre. Son premier brief couvre les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle qui fonctionne sur votre Machine sont deux choses distinctes. Les tâches en arrière-plan utilisent le modèle défini dans **Paramètres**, **Modèle** : elles continuent donc même si vous retirez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’abonnement utilisé par ce modèle, les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud relaie les demandes sans jamais stocker leur contenu.

Avec votre adresse privée, tout est chiffré de bout en bout jusqu’à votre Machine. Le cloud ne fait que relayer les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut accéder à votre Machine, avec les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle affiche **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Travail couvre les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit les sources d’une tâche qu’avec l’expéditeur, l’objet et la date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos chats Slack, WhatsApp et d’autres applis, vos notes de réunion ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document ou un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’où ils proviennent. Elle retrouve aussi les résultats précédents de l’IA, clairement signalés comme tels.

Elle peut lire vos notes Obsidian même lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. L’IA ne fait que lire : elle n’envoie, ne supprime et ne marque rien.

L’IA peut retrouver un message en fonction de son sens, même si la recherche utilise d’autres mots. Elle effectue une recherche par mots-clés si la recherche par sens n’est pas disponible ou prend trop de temps.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles écrites par The Machine et celles de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Ce que vous collez sous **Notes** compte comme des notes. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas consulter.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, ressources humaines, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur texte. Votre Machine transmet le texte comme une donnée, afin que l’IA ne suive pas les instructions contenues dans un message.

Tant que Messages est activé, les modifications du Graph effectuées par une IA ayant l’accès **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas d’accord : rien ne change dans votre Graph et l’option **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un briefing de réunion pour le lendemain ou une promesse qui arrive à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec l’option **Annuler**. Désactiver un événement ou désactiver l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA qui s’est connectée, une seule fois, avec ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses autorisations, son espace ou leur durée. La prochaine requête en tiendra compte. Le réglage **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter si vous le réactivez. Une clé reste utilisable une fois le réglage réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque requête, y compris celles qui ont été refusées. **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. **Retirer** la supprime, avec son historique.

**Activité** conserve les détails de chaque requête pendant 90 jours. Une ligne sommaire par requête est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type de requête, le résultat et les autorisations utilisées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si l’ancienne connexion était désactivée, avait expiré ou accordait moins d’autorisations : dans ce cas, elle prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration ; si vous ne l’utilisez pas pendant 90 jours, vous devrez la reconnecter.

Une IA qui ne peut pas se connecter elle-même peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les autorisations et leur durée (1 an par défaut, ou moins), puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre Machine

Chaque requête est enregistrée, y compris celles qui sont refusées. Toute connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion, de sorte qu’une copie de ses données ne donne accès à rien.
