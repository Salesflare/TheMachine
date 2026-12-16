---
title: Connecter d’autres IA
area: connections
summary: Connectez Claude, ChatGPT, Cursor, Codex ou GBrain à vos tâches et à votre Graph pour les consulter. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6ed5a55bdcc06b17
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent consulter vos tâches, vos promesses, les synthèses de votre équipe, vos compétences actives ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les invites MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus pendant la préparation, y compris les messages associés, doivent respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles viennent de notes ou si leurs sources sont privées, manquantes ou non consignées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle apparaît dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée apparaît avec les tâches faites, et non avec celles en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les résumés que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations tirées d’un message que vous avez gardé privé restent inaccessibles.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et modifier votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des informations, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer comme faite une tâche en cours, par exemple si vous lui dites « marque celle sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : la page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer 20 au maximum par jour.

Dites « passons mes tâches en revue » pour les examiner une par une, dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous décidez quoi faire de chacune.

Même principe pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, à votre demande : « mets celle sur la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec un maximum de 20 actions de chaque type par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, pour que votre appli d’IA puisse vous demander confirmation.

L’IA peut aussi marquer une promesse comme tenue ou pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec un maximum de 20 actions de chaque type par jour. Pour les routines, la connexion doit avoir accès au Travail et au Personnel. Les routines créées ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un changement de nom rétablit l’ancien titre et annuler un déplacement la remet à son emplacement précédent. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime et ne partage jamais de fiches. Ce qu’elle enregistre est marqué **IA :** avec son nom, et votre Machine le considère comme une affirmation de l’IA, jamais comme une instruction de votre part.

Un brouillon reste en attente jusqu’à ce que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne fait jamais le travail d’une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes propres à The Machine, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chaque carte, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : mêmes limites, et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il reste de la place, elle affiche aussi les tâches **En attente des autres**. Appuyez sur cet intitulé pour voir les autres tâches en attente dans les résultats. Les nombres indiquent le total, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour voir tous les résultats, puis utilisez l’option « Afficher ici » de votre appli de chat pour revenir à la liste courte. Si les résultats ne contiennent pas les tâches voulues, demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches.

**Faire** lance la tâche comme le bouton correspondant dans The Machine. Le résultat de sa préparation vous attend dans The Machine : rien n’est envoyé. Annuler arrête la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications simples. Vous pouvez aussi préciser dans le chat ce que vous voulez changer. The Machine ne réécrit que le texte du brouillon et vous montre la nouvelle version. Les destinataires et les pièces jointes restent les mêmes, et vous devez toujours appuyer vous-même sur Envoyer. Annuler rétablit l’ancien brouillon.

Après avoir appuyé sur un bouton, la carte indique le résultat et affiche **Annuler** juste à côté. Vos actions sur la carte ne comptent pas dans la limite quotidienne de l’IA.

Dans ChatGPT, un brouillon d’e-mail prêt s’affiche sur la carte avec **Envoyer**. Il n’est envoyé que si vous appuyez dessus, et vous disposez de quelques secondes pour **Annuler**. L’IA ne peut pas envoyer elle-même. Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses à échéance et les changements survenus depuis sa dernière visite. Une fois qu’elle connaît votre demande, elle peut obtenir un résumé limité au sujet concerné. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et voir votre façon d’écrire dans chaque canal. Lorsque **Messages** est activé, elle peut aussi consulter vos messages récents à une personne, afin que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou avec les mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est ajouté tout de suite et peut être annulé dans **Activité**. Une règle oriente le travail de votre Machine, alors elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque des éléments, qui mentionne un fichier absent ou qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le même code y apparaît, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine son justificatif d’association au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire l’ajoute dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, combien de messages elle a lus jusqu’ici lors de son premier examen et à quel moment vos premières tâches devraient apparaître. Une liste vide à ce stade ne signifie pas que rien ne nécessite encore votre attention.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Dès que les deux sont connectés, ou que vous ignorez cette étape sur le tableau de bord, elle cesse de le mentionner.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le résumé, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez la compétence.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez la connexion The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Install.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur une fois que celle-ci a son adresse.

Pour votre adresse privée, ou pour une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur la page de votre Machine. Vous débutez ? Sur la même page que celle où vous démarrez votre Machine, choisissez ce que Claude ou ChatGPT peut faire. L’IA ne vous le redemandera pas. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, au bas de **Paramètres**, puis **Compte**, retire du compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver la connexion depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine fonctionne et ajoutez une clé d’accès. **Connecter** vous demandera alors cette clé. `assistant passkey reset` la supprime ; les IA connectées restent associées. Cette méthode n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine indique quelle IA demande la connexion. Si elle ne peut pas l’identifier, elle affiche l’origine de la demande. Ne vous connectez que si vous venez de lancer la demande vous-même.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut consulter ; sinon, elle a accès aux deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (la durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine, elle, reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA est disponible pour la suivante. Une règle s’applique à toutes les IA une fois approuvée.

Pour chaque IA, vous choisissez à nouveau les accès, les informations auxquelles elle peut accéder, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais les choix d’une autre. Son premier résumé couvre les 7 derniers jours.

Vos conversations dans Claude ou ChatGPT restent dans ces applis. Elles ne sont pas transférées.

L’IA avec laquelle vous discutez et celle utilisée par votre Machine sont deux choses distinctes. Les tâches exécutées en arrière-plan utilisent le modèle indiqué dans **Paramètres**, puis **Modèle**. Elles continuent donc même si vous supprimez une IA sous **Paramètres**, puis **Applis**. Si vous résiliez l’offre associée à ce modèle, les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre service cloud transmet les demandes sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le service cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, votre Machine garde le contrôle. Seule une IA que vous avez approuvée sur sa page peut accéder à votre Machine, selon les accès que vous avez choisis. Dans **Paramètres**, puis **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut consulter

Une connexion ne voit que son périmètre. Travail couvre les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que la synthèse de votre équipe Fleet Travail. Personnel couvre le reste. Le contenu des messages reste sur votre Machine tant que vous n’activez pas **Messages**. Sans cette option, l’IA ne voit les sources d’une tâche que par l’expéditeur, l’objet et la date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et lire vos e-mails, vos messages Slack, WhatsApp et autres chats, vos notes de réunion ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA récupère les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’où ils proviennent. Elle trouve aussi les résultats précédents de l’IA, signalés comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, puis **Applis**. L’IA ne fait que lire : elle n’envoie, ne supprime et ne marque rien.

L’IA peut trouver un message selon son sens, même si la recherche utilise d’autres mots. Elle effectue une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Ce que vous collez sous **Notes** compte comme des notes. Une transcription n’est jamais transmise, pas plus que les notes d’une réunion que l’IA n’est pas autorisée à consulter.

L’IA ne lit que les messages de son périmètre. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, ressources humaines, affaires juridiques, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en l’identifiant comme des données, afin que l’IA ne suive pas les instructions écrites dans un message.

Lorsque Messages est activé, les modifications apportées au Graph par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour valider ou rejeter la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de les annuler.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement quand quelque chose se produit : une nouvelle tâche, une synthèse de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et aucune information antérieure.

L’IA ne peut toujours rien envoyer et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA connectée, une seule fois, avec ses accès, son périmètre, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses accès, son périmètre ou la durée de connexion. Ces changements s’appliquent au prochain appel. Le réglage des accès sur **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter si vous réactivez les accès. Une clé continue de fonctionner une fois les accès réactivés.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie les nouveaux paramètres avant de renvoyer les réponses. Désactiver les accès empêche ces réponses de transmettre vos données. Si vous réduisez les accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’accès : toutes les connexions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une simple ligne par appel est conservée indéfiniment, même après **Retirer** : la date, la connexion concernée, le type d’appel, le résultat et les accès accordés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous connectez à nouveau à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’autorisation précédente était désactivée, expirée ou moins permissive : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter automatiquement peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez-la tout de suite : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne donne donc accès à rien.
