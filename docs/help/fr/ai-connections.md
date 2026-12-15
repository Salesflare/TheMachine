---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9c92f2cdab739aad
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus pendant la préparation, y compris les messages associés, doivent respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche dans la liste **Tâches** où elle se trouve, avec le même statut : une tâche qui semble terminée apparaît parmi les tâches faites, et non parmi celles en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les informations et les résumés que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations provenant d’un message que vous avez gardé privé restent cachées.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et modifier votre Graph : enregistrer une information, corriger des détails, des champs et des étiquettes, ou ajouter une ligne au résumé d’une personne.

Si vous le lui demandez, elle peut aussi marquer une tâche en cours comme faite, par exemple : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : la tâche apparaît aussi comme faite sur une page de tâche partagée et dans votre Fleet, comme lorsque vous la marquez vous-même comme faite. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer 20 par jour au maximum.

Dites « passons en revue mes tâches » pour les examiner une par une, en commençant par la plus urgente, avec son brouillon en entier. Vous indiquez quoi faire pour chacune.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez, par exemple : « mets la tâche sur la facture en attente jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli, avec un maximum de 20 actions de chaque type par jour. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications, pour que votre appli d’IA puisse vous demander confirmation au préalable.

L’IA peut aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, avec un maximum de 20 actions de chaque type par jour. Pour les routines, la connexion doit avoir accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un changement de nom restaure l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. Vous pouvez annuler l’action Pas nécessaire pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’action Annuler ne peut pas effacer ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime et ne partage jamais de fiches. Les informations qu’elle enregistre portent la mention **IA :**, suivie de son nom. Votre Machine les considère comme des affirmations de l’IA, et non comme des instructions de votre part.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes propres à The Machine, avec les options **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire**, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec **Annuler**.

**Faire** lance la tâche comme le ferait le bouton dans The Machine. Le résultat de la préparation vous attend dans The Machine. Rien n’est envoyé. L’action Annuler arrête la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi préciser dans le chat ce qu’il faut changer. The Machine réécrit uniquement le texte du brouillon et affiche la nouvelle version. Les destinataires et les pièces jointes restent les mêmes, et vous devez toujours appuyer vous-même sur Envoyer. L’action Annuler restaure l’ancien brouillon.

Après avoir appuyé sur un bouton, la carte indique le résultat et affiche **Annuler**. Vos propres actions sur la carte ne sont pas décomptées de la limite quotidienne de l’IA.

Dans ChatGPT, un brouillon d’e-mail prêt apparaît sur la carte avec le bouton **Envoyer**. Il n’est envoyé que si vous appuyez dessus. Vous avez quelques secondes pour **Annuler**. L’IA ne peut pas l’envoyer elle-même. Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

Cette fonctionnalité est en phase de test : `ai_apps` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut obtenir un résumé consacré à ce sujet. Elle peut aussi consulter les règles et les informations pertinentes dans **Apprentissage**, et voir comment vous écrivez dans chaque canal.

L’IA peut rechercher des règles et des informations par leur sens ou avec des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Une information est enregistrée immédiatement, avec **Annuler** dans **Activité**. Une règle guide le travail de votre Machine. Elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander l’historique d’une tâche : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste caché.

Un brouillon auquel il manque des informations, un fichier mentionné mais indisponible, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige d’abord. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour toutes les Machines, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune accompagnée de **Copier**.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe toute seule, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine les identifiants d’association au moyen d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite elle-même son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment ça se passe. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors de la première analyse et à peu près quand vos premières tâches seront disponibles. Une liste encore vide ne signifie pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et vous indique où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Elle arrête de le signaler dès que les deux sont connectés ou que vous avez ignoré cette étape depuis le tableau de bord.

La compétence de The Machine indique à Claude quand utiliser votre Machine : commencer par le résumé, puis consulter vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Personnaliser, Compétences et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Installer.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée et à une Machine installée sur votre ordinateur dès que celle-ci a une adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Créer en tant que plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur sa propre page. Vous débutez ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous lancez votre Machine. L’IA ne vous le redemandera pas. Avec une adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, puis **Compte**, déconnecte de nouveau de votre compte une Machine installée sur votre ordinateur.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas le déterminer, elle indique l’origine de la demande. Ne connectez l’IA que si vous venez de lancer la connexion vous-même.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour revenir en arrière sans rien envoyer.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA, mais votre Machine reste la même. Utilisez plusieurs IA en même temps ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle fonctionnera avec la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Une information enregistrée avec une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, vous choisissez à nouveau le niveau d’accès, ce qu’elle peut voir, si **Messages** est activé et la durée de l’accès. Une nouvelle IA ne reprend jamais ces réglages d’une autre. Son premier résumé couvre les 7 derniers jours.

Vos conversations dans Claude ou ChatGPT restent dans ces applis. Elles ne sont pas transférées.

L’IA avec laquelle vous discutez et celle qui fonctionne sur votre Machine sont deux choses distinctes. Les tâches en arrière-plan utilisent le modèle choisi dans **Paramètres**, puis **Modèle**. Elles continuent donc si vous supprimez une IA dans **Paramètres**, puis **Applis**. Si vous résiliez l’abonnement au modèle utilisé, les tâches en arrière-plan sont interrompues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes, sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut y accéder, avec le niveau d’accès que vous avez choisi. Dans **Paramètres**, puis **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut voir

Une connexion ne voit que son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises, les projets et le brief d’équipe de votre Fleet Travail. Personnel comprend le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, l’IA ne voit les sources d’une tâche que par expéditeur, objet et date.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document ou un fichier PDF ou Office joint à un e-mail, l’IA reçoit les parties qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’où elles proviennent. Elle peut aussi retrouver les résultats précédents de l’IA, indiqués comme tels.

L’IA peut lire vos notes Obsidian même si Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, puis **Applis**. L’IA ne fait que lire : elle n’envoie rien, ne supprime rien et ne marque rien.

L’IA peut trouver un message d’après son sens, même si la recherche utilise d’autres mots. Elle effectue une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son espace. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, finances), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur texte. Votre Machine transmet le texte en l’indiquant comme des données, afin que l’IA ne suive pas les instructions écrites dans un message.

Lorsque Messages est activé, les modifications apportées à votre Graph par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** dans la modification affichée sous **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph, et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer seule lorsqu’un événement se produit : une nouvelle tâche, un brief de réunion pour demain ou une promesse arrivant à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et aucune information antérieure à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, une seule fois, avec son niveau d’accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement ici. Appuyez sur **Modifier** pour changer le niveau d’accès, l’espace ou la durée. Le prochain appel utilisera les nouveaux réglages. Le niveau d’accès **Désactivé** met aussi fin à toutes les connexions, et l’IA devra se reconnecter après sa réactivation. Une clé continue de fonctionner une fois l’accès réactivé.

Si une recherche attend des résultats basés sur le sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux réglages avant de renvoyer les réponses. Désactiver l’accès empêche le partage de vos données dans ces réponses. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées avec les nouveaux réglages restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne récapitulative par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, le résultat et le niveau d’accès utilisé. Elle ne contient aucune information lue ou écrite par l’IA.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace l’ancienne. Si l’IA était déjà connectée, elle reste connectée avec le nouveau niveau d’accès, sauf si l’ancienne autorisation était désactivée, expirée ou accordait moins d’accès : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Une IA inutilisée pendant 90 jours vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez le niveau d’accès et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affichera qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger vos données

Chaque appel est enregistré, y compris ceux qui ont été refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion, de sorte qu’une copie de ses données ne permet pas d’y accéder.
