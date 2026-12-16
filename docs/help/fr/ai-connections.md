---
title: Connecter d’autres IA
area: connections
summary: Claude, ChatGPT, Cursor, Codex ou GBrain peuvent consulter vos tâches et votre Graph. Avec Lecture et modification, ils peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 67d23bf627f3ad08
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent consulter vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les invites MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus lors de la préparation, y compris les messages associés, doivent respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche dans la liste **Tâches** où elle apparaît, avec le même statut : une tâche qui semble terminée se trouve avec celles qui sont faites, et non avec celles qui sont ouvertes.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au Travail ou au Personnel ne voit que cette partie, et les informations tirées d’un message que vous avez gardé privé restent invisibles.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et modifier votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des informations, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer comme faite une tâche ouverte, par exemple si vous dites « marque celle sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet indiquent aussi que la tâche est faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer 20 par jour au maximum.

Dites « passons en revue mes tâches » pour les parcourir une par une, en commençant par la plus urgente et en affichant son brouillon complet. Vous choisissez quoi faire pour chacune.

Vous pouvez aussi lui demander de **Mettre en attente**, **Pas nécessaire**, **Renommer** ou **Déplacer** une tâche entre Travail et Personnel, par exemple : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec un maximum de 20 actions de chaque type par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, pour que votre appli d’IA puisse vous demander de confirmer.

L’IA peut aussi marquer une promesse comme faite ou pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec un maximum de 20 actions de chaque type par jour. Les routines nécessitent une connexion qui a accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage restaure l’ancien titre et annuler un déplacement remet la tâche à son emplacement précédent. Annuler une promesse la rouvre. Vous pouvez annuler l’action Pas nécessaire pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’option Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime et ne partage jamais de fiches. Ce qu’elle enregistre porte la mention **IA :** suivie de son nom. Votre Machine considère ces informations comme ses affirmations, jamais comme vos instructions.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes propres à The Machine. Chaque carte comprend les options **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire**, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec l’option **Annuler**.

Dans la liste ouverte du chat, les tâches que The Machine a marquées comme urgentes apparaissent en premier. La liste courte affiche toutes les tâches urgentes des résultats. Appuyez sur **Tout** pour voir le reste, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte.

**Faire** lance la tâche comme le ferait le bouton dans The Machine. Le résultat de la préparation vous attend dans The Machine. Rien n’est envoyé. L’option Annuler arrête le traitement tant qu’il est en cours.

Pour un brouillon d’e-mail prêt, l’option **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut changer. The Machine ne réécrit que le texte du brouillon et affiche la nouvelle version. Les destinataires et les pièces jointes restent inchangés, et vous devez toujours appuyer vous-même sur Envoyer. L’option Annuler restaure l’ancien brouillon.

Après avoir appuyé sur un bouton, la carte indique le résultat et affiche l’option **Annuler**. Vos actions sur la carte ne sont pas comptabilisées dans la limite quotidienne de l’IA.

Dans ChatGPT, un brouillon d’e-mail prêt apparaît sur la carte avec l’option **Envoyer**. Il est envoyé uniquement si vous appuyez dessus, et vous avez quelques secondes pour **Annuler**. L’IA ne peut pas envoyer elle-même. Dans Claude, l’option **Vérifier et envoyer** ouvre le brouillon dans The Machine.

Cette fonctionnalité est en cours d’expérimentation : `ai_apps` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé sur ce sujet uniquement. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et consulter votre façon d’écrire dans chaque canal. Si **Messages** est activé, elle peut aussi consulter ce que vous avez écrit récemment à une personne, pour rédiger un message qui vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou avec les mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré immédiatement et apparaît dans **Activité**, avec l’option **Annuler**. Une règle oriente le travail de votre Machine : elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a changé et ce qui en est ressorti. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste invisible.

Un brouillon auquel il manque encore des éléments, qui mentionne un fichier absent ou qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse** se trouvent l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrer. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il transmet à votre Machine les identifiants d’association au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors de la première analyse et quand vos premières tâches devraient apparaître. Si la liste est vide, cela ne signifie pas encore que vous n’avez rien à faire.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et vous indique où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Dès que les deux sont connectés ou que vous ignorez cette étape sur le tableau de bord, elle cesse de le signaler.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le résumé, puis vos règles et votre ton avant de rédiger quoi que ce soit. Appuyez sur **Télécharger**, à côté de **Compétence Claude**, puis dans Claude, ouvrez Personnaliser, Compétences et importez le fichier.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis installez-le dans VS Code.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée. Elle peut aussi se connecter à une Machine installée sur votre propre ordinateur une fois que celle-ci a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Créer en tant que plugin. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur sa propre page. Vous découvrez l’appli ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la page où vous démarrez votre Machine. L’IA ne vous le demande pas une deuxième fois. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, tout en bas de **Paramètres**, **Compte**, permet de retirer de nouveau de votre compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où fonctionne votre Machine et ajoutez une clé d’accès. **Connecter** vous demandera ensuite cette clé d’accès. `assistant passkey reset` la supprime. Les IA connectées restent associées. Cette fonctionnalité n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine vous indique quelle IA fait la demande. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : connectez-vous uniquement si vous venez de lancer la connexion vous-même.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut consulter. Sinon, elle a accès aux deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine, elle, reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré à partir d’une IA est disponible pour la suivante. Une règle s’applique à toutes une fois que vous l’avez approuvée.

Pour chaque IA, choisissez de nouveau les accès, les éléments qu’elle peut consulter, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais les paramètres d’une autre. Son premier résumé porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle que votre Machine utilise sont deux choses différentes. Les tâches en arrière-plan utilisent le modèle défini dans **Paramètres**, **Modèle**. Elles continuent donc même si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’offre utilisée par ce modèle, les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre service cloud transmet les requêtes et n’enregistre jamais leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le service cloud se contente de transmettre les requêtes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut accéder à votre Machine, avec les accès que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut consulter

Une connexion n’accède qu’à son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel comprend le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, l’IA ne voit les sources d’une tâche que par expéditeur, objet et date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

L’option **Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et d’autres chats, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, ou pour un PDF ou un fichier Office joint à un e-mail, elle reçoit les parties qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats précédents de l’IA, identifiés comme tels.

Elle peut aussi lire vos notes Obsidian si Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA peut uniquement lire : elle n’envoie, ne supprime et ne marque rien.

L’IA peut retrouver un message en fonction de son sens, même si la recherche utilise d’autres mots. Elle recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles que The Machine a rédigées et celles de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous collez sous **Notes** est considéré comme des notes. Une transcription n’est jamais transmise. Les notes d’une réunion à laquelle l’IA n’a pas accès ne le sont pas non plus.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le contenu en l’identifiant comme des données, afin que l’IA ne suive pas les instructions écrites dans un message.

Tant que Messages est activé, les modifications du Graph proposées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour accepter ou refuser la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et l’option **Annuler** permet de revenir en arrière.

## Événements

L’option **Événements** permet à une IA comme ChatGPT de démarrer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un brief de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une courte explication, rien qu’elle ne puisse déjà consulter, et jamais d’informations antérieures.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec l’option **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, une seule fois, avec ses accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement depuis cette page. Appuyez sur **Modifier** pour changer les accès, l’espace ou la durée. Le prochain appel utilisera les nouveaux paramètres. L’accès **Désactivé** met aussi fin à toutes les connexions. L’IA devra donc se reconnecter après sa réactivation. Une clé reste valide une fois l’accès réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs éléments à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. La désactivation des accès empêche ces réponses de transmettre vos données. Si vous réduisez les accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. L’option **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. L’option **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion concernée, le type d’appel, le résultat et les accès utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous connectez de nouveau à la même IA, la nouvelle autorisation remplace l’ancienne. Si cette IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Après 90 jours sans utilisation, elle vous demande de vous reconnecter.

Une IA qui ne peut pas se connecter elle-même peut utiliser une clé. Sous **Ajouter une clé**, nommez-la, choisissez les accès et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie en tant que `Authorization: Bearer <key>`.

## Sécurité

Chaque appel est consigné, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne permet donc pas d’accéder à votre compte.
