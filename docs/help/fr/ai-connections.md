---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de consulter vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et effectuer des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 630f9099602c1512
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent consulter vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher comme commandes slash. Tous les messages consultés pendant la préparation, y compris les messages associés, doivent respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

Les IA voient chaque tâche à l’endroit où elle figure dans votre liste **Tâches**, avec le même statut : une tâche qui semble faite apparaît parmi celles terminées, et non parmi celles en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, elles voient aussi ce que votre Machine a rédigé à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations fondées sur un message que vous avez gardé privé restent exclues.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elles peuvent aussi marquer une tâche ouverte comme faite, par exemple si vous leur dites « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi marquée comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elles ne peuvent pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et cette action est limitée à 20 fois par jour.

Dites « passons en revue mes tâches » pour les examiner une par une, en commençant par la plus urgente, avec son brouillon complet. Vous indiquez ce qui doit être fait pour chacune.

C’est aussi possible avec **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, sur demande, par exemple : « mets la tâche sur la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli et est limitée à 20 fois par jour. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications, pour que votre appli d’IA puisse vous demander de confirmer d’abord.

Elles peuvent aussi marquer une promesse comme tenue ou pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine et est limitée à 20 fois par jour. Les routines nécessitent une connexion qui donne accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre, et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler n’efface pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de données. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le considère comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais le travail d’une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes propres à The Machine dans le chat. Chaque carte comporte les boutons **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire**, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA, avec les mêmes limites. Chaque modification apparaît dans **Activité**, avec **Annuler**.

**Faire** lance la tâche comme le bouton correspondant dans The Machine. Ce que l’IA prépare vous attend dans The Machine : rien n’est envoyé. Annuler interrompt le travail si l’IA est encore en train de travailler.

Après avoir appuyé sur un bouton, la carte indique ce qui s’est passé et affiche **Annuler**. Vos propres actions sur les cartes ne comptent pas dans la limite quotidienne de l’IA.

Dans ChatGPT, un e-mail prêt à envoyer apparaît dans la carte avec le bouton **Envoyer**. L’e-mail n’est envoyé que lorsque vous appuyez sur ce bouton, et vous disposez de quelques secondes pour **Annuler**. L’IA ne peut pas l’envoyer elle-même. Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

Cette fonctionnalité est en phase de test : `ai_apps` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) permet de l’activer.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut obtenir un résumé portant uniquement sur ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et consulter votre façon d’écrire dans chaque canal.

L’IA peut rechercher des règles et des faits par sens ou à partir de termes exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous avez décidé dans le chat. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle influence le travail de votre Machine : elle attend dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste exclu.

Un brouillon auquel il manque des informations, un fichier mentionné mais absent, ou un brouillon qui ne comporte que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige d’abord. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse de l’appli officielle, `https://mcp.themachine.computer/mcp`, qui fonctionne pour chaque Machine, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est identique, confirmez, puis choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Les deux méthodes nécessitent cette étape. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte est compatible avec la version 2 du protocole d’association, il envoie à votre Machine ses identifiants d’association à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite elle-même son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, combien de messages elle a consultés jusqu’à présent lors de son premier examen, et à peu près quand vos premières tâches seront disponibles. Si la liste est vide à ce moment-là, cela ne signifie pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une seule fois par conversation. Elle cesse de le faire dès que les deux sont connectés ou que vous avez ignoré cette étape sur le tableau de bord.

La compétence de The Machine indique à Claude quand utiliser votre Machine : consulter le résumé d’abord, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Personnaliser, Compétences et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Installer dans VS Code.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plug-in. Avec les offres Business et Enterprise, un administrateur doit parfois l’autoriser au préalable.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois que celle-ci a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Créer en tant que plug-in. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur la page de votre Machine. Vous découvrez le service ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous démarrez votre Machine. L’IA ne vous le demande pas une deuxième fois. Avec une adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, tout en bas de **Paramètres**, **Compte**, retire du compte une Machine installée sur votre ordinateur.

Votre Machine vous indique quelle IA fait la demande. Si elle ne peut pas le déterminer, elle vous indique l’origine de la demande : ne connectez l’IA que si vous venez de lancer cette action vous-même.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut consulter. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser sans rien envoyer.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA, votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus. Elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA est disponible pour la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, vous choisissez à nouveau les accès, les éléments qu’elle peut consulter, l’option **Messages** et la durée. Une nouvelle IA n’hérite jamais des choix faits pour une autre. Son premier résumé couvre les 7 derniers jours.

Vos conversations dans Claude ou ChatGPT restent dans ces applis. Elles ne sont pas transférées.

L’IA avec laquelle vous discutez et celle qui fonctionne sur votre Machine sont deux choses différentes. Les tâches exécutées en arrière-plan utilisent le modèle indiqué sous **Paramètres**, **Modèle**. Elles continuent donc même si vous supprimez une IA sous **Paramètres**, **Applis**. Si vous résiliez le forfait associé à ce modèle, les tâches en arrière-plan sont mises en pause jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut se connecter, avec les accès que vous avez choisis. Sous **Paramètres**, **Applis**, une IA connectée par l’appli officielle affiche **App officielle**.

## Ce qu’elle peut consulter

Une connexion ne voit que son domaine. Travail donne accès aux tâches et aux promesses de vos comptes professionnels, aux personnes, aux entreprises et aux projets professionnels, ainsi qu’au brief d’équipe de votre Fleet Travail. Personnel donne accès au reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, l’IA ne voit les sources d’une tâche que par expéditeur, objet et date.

Les données du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et d’autres chats, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, ainsi que la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats précédents d’une IA, qui sont identifiés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard sous **Paramètres**, **Applis**. L’IA ne fait que lire : elle n’envoie rien, ne supprime rien et ne marque rien.

L’IA peut trouver un message à partir de son sens, même si la recherche utilise d’autres termes. Elle effectue une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son domaine. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils liés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en tant que données, pour que l’IA ne suive pas les instructions présentes dans un message.

Lorsque Messages est activé, les modifications apportées au Graph par une IA en **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** les annule.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le briefing d’une réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, mais rien qu’elle ne puisse déjà consulter, et jamais d’informations antérieures.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA connectée, une seule fois, avec ses accès, son domaine, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses accès, son domaine ou sa durée. La prochaine demande utilisera les nouveaux réglages. Le statut **Désactivé** met aussi fin à toutes les sessions de connexion. L’IA devra donc se reconnecter si vous réactivez l’accès. Une clé reste utilisable une fois l’accès réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs informations à la fois, votre Machine vérifie vos nouveaux réglages avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de transmettre vos données. Si vous réduisez les accès, les réponses qui ne peuvent pas être vérifiées avec les nouveaux réglages restent sur votre Machine.

**Activité** répertorie toutes les demandes, y compris celles qui ont été refusées. **Désactiver maintenant** met l’IA en pause : toutes ses sessions de connexion prennent fin, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve le détail de chaque demande pendant 90 jours. Une simple ligne par demande est conservée indéfiniment, même après **Retirer** : la date, la connexion concernée, le type de demande, le résultat et les accès utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée : dans ce cas, la session prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter automatiquement peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger vos données

Chaque demande est enregistrée, y compris celles qui sont refusées. Toute connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
