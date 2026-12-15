---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph, et, avec Lecture et modification, d’ajouter des tâches, de les mettre en attente ou de les marquer comme faites, ainsi que d’apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a1e8c5eb4103f9f8
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs d’équipe, les compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher comme commandes slash. Tous les messages lus lors de la préparation, y compris les messages associés, doivent respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

Les IA voient chaque tâche dans la liste **Tâches** où elle se trouve, avec le même statut : une tâche qui semble terminée figure avec les tâches terminées, et non avec celles qui sont en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrites, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, les IA voient aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations qui reposent sur un message que vous avez gardé privé restent cachées.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elles peuvent aussi marquer une tâche en cours comme faite si vous le demandez, par exemple « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Les IA ne peuvent pas marquer une tâche comme faite pendant que votre Machine s’en occupe ou qu’un envoi est programmé. Elles peuvent en marquer jusqu’à 20 par jour.

Dites « passons en revue mes tâches » pour les examiner une par une, en commençant par la plus urgente, avec son brouillon complet. Vous décidez quoi faire pour chacune.

C’est aussi possible pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, si vous le demandez, par exemple : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec une limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications, afin que votre appli d’IA puisse vous demander de confirmer.

Les IA peuvent aussi marquer une promesse comme faite ou comme non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec une limite de 20 par jour pour chacune. Pour les routines, la connexion doit avoir accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à son emplacement d’origine. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’annulation ne change pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment ni ne partagent jamais d’enregistrements. Ce qu’elles enregistrent porte la mention **IA :** suivie de leur nom. Votre Machine considère cela comme leur affirmation, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne réalise jamais une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes propres à The Machine, avec les options **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec **Annuler**.

**Faire** lance la tâche comme le ferait le bouton dans The Machine. Le résultat préparé vous attend dans The Machine. Rien n’est envoyé. Vous pouvez annuler pour interrompre le travail tant qu’il est en cours.

Cette fonctionnalité est en test : `ai_apps` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses bientôt échues et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé sur ce sujet uniquement. Elle peut aussi rechercher les règles et les faits pertinents dans **Apprentissage**, et consulter votre façon d’écrire sur chaque canal.

L’IA peut rechercher des règles et des faits par leur sens ou par leurs mots exacts, y compris les termes courts et les années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous avez décidé dans le chat. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne change jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste caché.

Un brouillon auquel il manque une information, un fichier mentionné mais indisponible ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige d’abord. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse de l’appli officielle, `https://mcp.themachine.computer/mcp`, qui est la même pour toutes les Machines, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec l’option **Copier** pour chacune.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez, puis choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Les deux méthodes nécessitent cette étape. Dans un terminal, `assistant pair` fait la même chose.

Si le compte prend en charge la version 2 du protocole d’association, il envoie les informations d’association à votre Machine au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association reste compatible avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Pour les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors du premier examen et à quel moment vos premières tâches devraient apparaître. Une liste vide ne signifie pas encore qu’aucune tâche ne vous attend.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le résumé, puis vos règles et votre ton, avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser plutôt une adresse dans Claude, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur doit parfois l’autoriser au préalable.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur dès lors qu’elle dispose de son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez-en une, puis approuvez la connexion sur la page de votre Machine. Vous débutez ? Sur la page où vous lancez votre Machine, vous choisissez ce que Claude ou ChatGPT peut faire. L’IA ne vous le demandera pas à nouveau. Avec une adresse privée, l’IA se connecte directement à votre Machine.

Les IA utilisées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, puis **Compte**, permet de retirer de nouveau de votre compte une Machine installée sur votre ordinateur.

Votre Machine indique quelle IA envoie la demande. Si elle ne peut pas l’identifier, elle indique d’où vient la demande : connectez-la uniquement si vous venez de démarrer cette connexion vous-même.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA, votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus. Elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, choisissez à nouveau l’accès, ce qu’elle peut voir, l’option **Messages** et la durée. Une nouvelle IA n’hérite jamais des choix faits pour une autre. Son premier résumé couvre les 7 jours précédents.

Vos chats dans Claude ou ChatGPT restent dans l’appli correspondante. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle que votre Machine utilise sont deux choses distinctes. Les tâches en arrière-plan fonctionnent avec le modèle indiqué sous **Paramètres**, puis **Modèle**. Elles continuent donc si vous supprimez une IA sous **Paramètres**, puis **Applis**. Si vous résiliez le forfait utilisé par ce modèle, les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez l’article [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais en conserver le contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut se connecter, avec l’accès que vous avez choisi. Dans **Paramètres**, puis **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut voir

Une connexion ne voit que son domaine. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises, les projets professionnels et le brief d’équipe de votre Fleet Travail. Personnel comprend le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, une IA ne voit les sources d’une tâche que par l’expéditeur, l’objet et la date.

Les enregistrements du Graph d’équipe de vos collègues ne sont jamais transmis à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres chats, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’où ils proviennent. Elle trouve aussi les résultats précédents de l’IA, qui sont identifiés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque **Messages** est désactivé. **Messages** est désactivé tant que vous ne l’activez pas, sur la page de connexion ou plus tard dans **Paramètres**, puis **Applis**. Cette option permet uniquement la lecture : elle n’envoie, ne supprime et ne marque rien.

L’IA peut trouver un message selon son sens, même si la recherche utilise d’autres mots. Elle effectue une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son domaine. Certains messages ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils liés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, ressources humaines, questions juridiques, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est pas transmis non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le contenu en l’identifiant comme des données, afin que l’IA ne suive pas les instructions figurant dans un message.

Tant que **Messages** est activé, les modifications du Graph apportées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** sur la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas d’approbation : ces actions ne modifient rien dans votre Graph et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le brief d’une réunion prévue le lendemain ou une promesse qui arrive à échéance le lendemain. Chaque événement est désactivé tant que vous ne l’activez pas sous **Modifier**. L’IA reçoit alors son titre et une brève explication, et rien qu’elle ne pouvait pas déjà lire. Elle ne reçoit jamais d’informations antérieures à l’événement.

L’IA ne peut toujours rien envoyer et ses modifications apparaissent dans **Activité**, avec **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir une fois chaque IA connectée, son accès, son domaine, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer son accès, son domaine ou la durée de connexion. La modification s’applique au prochain appel. L’accès **Désactivé** met aussi fin à toutes les connexions, l’IA devra donc se reconnecter après sa réactivation. Une clé reste valide une fois l’accès réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs éléments à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. La désactivation de l’accès empêche ces réponses de transmettre vos données. Si vous restreignez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses connexions sont interrompues, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une simple ligne par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion utilisée, le type d’appel, le résultat et l’accès accordé. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec le nouvel accès, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à sa date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter toute seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez l’accès et sa durée (1 an, sauf si vous choisissez une durée plus courte), puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une fois. L’IA l’envoie comme `Authorization: Bearer <key>`.

## Sécurité

Tous les appels sont enregistrés, y compris ceux qui sont refusés. Une connexion désactivée ou expirée est refusée tant que vous ne la modifiez pas. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à votre compte.
