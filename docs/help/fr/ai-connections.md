---
title: Connecter d’autres IA
area: connections
summary: Autorisez Claude, ChatGPT, Cursor, Codex ou GBrain à lire vos tâches et votre Graph. Avec Lecture et modification, ces IA peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 1c232e5ba3faf1c8
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus par la préparation, y compris les messages associés, doivent respecter les autorisations Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec le même statut : une tâche qui semble faite apparaît avec les tâches faites, et non avec celles qui sont ouvertes.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, l’IA voit aussi ce que votre Machine a rédigé à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations provenant d’un message que vous avez gardé privé restent invisibles.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer une tâche ouverte comme faite, par exemple si vous dites : « Marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet l’affichent aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine s’en occupe ou qu’un envoi est programmé. Elle peut en marquer 20 par jour au maximum.

Dites « Passons en revue mes tâches » pour les traiter une par une, en commençant par la plus urgente, avec son brouillon complet. Vous décidez quoi faire de chacune.

Vous pouvez aussi lui demander de **Mettre en attente**, de marquer une tâche **Pas nécessaire**, de la **Renommer** ou de la **Déplacer** entre Travail et Personnel, par exemple : « Mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, dans la limite de 20 actions de chaque type par jour. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications. Votre appli d’IA peut donc vous demander de confirmer d’abord.

L’IA peut aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 actions de chaque type par jour. Les routines nécessitent une connexion qui voit à la fois le Travail et le Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage restaure l’ancien titre, et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne change pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime ni ne partage jamais de fiches. Les informations qu’elle enregistre sont marquées **IA :** avec son nom, et votre Machine les considère comme des affirmations de sa part, jamais comme des instructions de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne fait jamais le travail d’une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes propres à The Machine, avec les boutons **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire**, ainsi que **Ouvrir dans The Machine**. Un bouton a le même effet qu’une demande à l’IA : mêmes limites, et chaque modification apparaît dans **Activité**, avec **Annuler**.

**Faire** démarre la tâche comme le ferait le bouton dans The Machine. Le résultat de la préparation vous attend dans The Machine. Rien n’est envoyé. Annuler arrête la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (dans Plus) propose de petites modifications. Vous pouvez aussi indiquer dans le chat ce qu’il faut changer. The Machine ne réécrit que le texte du brouillon et affiche la nouvelle version. Les destinataires et les pièces jointes restent les mêmes, et vous devez toujours appuyer vous-même sur Envoyer. Annuler rétablit l’ancien brouillon.

Après une action, la carte affiche le résultat et le bouton **Annuler** juste à côté. Vos propres actions sur la carte ne comptent pas dans la limite quotidienne de l’IA.

Dans ChatGPT, un brouillon d’e-mail prêt apparaît sur la carte avec **Envoyer**. Il n’est envoyé que lorsque vous appuyez dessus, avec quelques secondes pour **Annuler**. L’IA ne peut pas l’envoyer elle-même. Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

Cette fonctionnalité est en test : `ai_apps` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et les changements survenus depuis sa dernière visite. Une fois qu’elle connaît votre demande, elle peut obtenir un résumé limité à ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et consulter votre façon d’écrire dans chaque canal. Lorsque **Messages** est activé, elle peut aussi consulter vos derniers messages à une personne pour rédiger un brouillon qui vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou à l’aide de termes exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré tout de suite, et peut être annulé dans **Activité**. Une règle guide le travail de votre Machine. Elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne change jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été ajoutée, comment elle a évolué et ce qui en est ressorti. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Le contenu que vous avez gardé privé reste invisible.

Un brouillon auquel il manque quelque chose à remplir, un fichier mentionné mais absent, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige d’abord. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Vous pouvez copier chacune avec **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page s’ouvre dans votre compte : vérifiez qu’elle affiche le même code, confirmez, puis choisissez un nom. Votre Machine se jumelle automatiquement, sans redémarrage. Les deux méthodes nécessitent cette étape. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole de jumelage, il envoie à votre Machine ses identifiants de jumelage à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). Le jumelage fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle s’en sort. Elle vous indique ce qui est connecté, combien de messages le premier examen a lus jusqu’ici et quand vos premières tâches devraient apparaître. Si la liste est vide, cela ne veut pas dire qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Dès que les deux sont connectés, ou que vous ignorez cette étape sur le tableau de bord, elle cesse de le signaler.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis ouvrez Personnaliser dans Claude, sélectionnez Compétences et importez le fichier.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Installer.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur une fois qu’elle a une adresse.

Pour utiliser votre adresse privée, ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Créer en tant que plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur la page de votre Machine. Vous débutez ? Sur la même page que celle où vous démarrez votre Machine, vous choisissez ce que Claude ou ChatGPT peut faire. L’IA ne vous le demande pas à nouveau. Avec une adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, puis **Compte**, déconnecte de votre compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver la connexion depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine est installée et ajoutez une clé d’accès. **Connecter** vous demandera ensuite cette clé d’accès. `assistant passkey reset` la supprime, sans déconnecter les IA déjà connectées. Pas encore testé sur Mac ni sur Windows.

Votre Machine indique quelle IA demande l’accès. Si elle ne peut pas l’identifier, elle indique d’où vient la demande. Ne connectez l’IA que si vous venez vous-même de lancer la procédure.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez les données qu’elle peut voir. Sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus. Elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré depuis une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, choisissez à nouveau les autorisations, les données auxquelles elle peut accéder, l’accès à **Messages** et sa durée. Une nouvelle IA ne reprend jamais les réglages d’une autre. Son premier brief couvre les 7 derniers jours.

Vos conversations dans Claude ou ChatGPT restent dans ces applis. Elles ne sont pas transférées.

L’IA avec laquelle vous discutez et celle qui fonctionne sur votre Machine sont deux choses distinctes. Les tâches en arrière-plan utilisent le modèle indiqué sous **Paramètres**, puis **Modèle**. Elles continuent donc même si vous supprimez une IA sous **Paramètres**, puis **Applis**. Si vous annulez le forfait associé à ce modèle, les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes, mais n’enregistre jamais leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut accéder à votre Machine, avec les autorisations que vous avez choisies. Sous **Paramètres**, puis **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son périmètre. Le Travail comprend les tâches et les promesses de vos comptes professionnels, vos contacts professionnels, vos entreprises, vos projets et le brief d’équipe de votre Fleet Travail. Le Personnel comprend le reste. Le contenu des messages reste sur votre Machine tant que vous n’activez pas **Messages**. Sans cette option, l’IA voit uniquement l’expéditeur, l’objet et la date des messages associés à une tâche.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres chats, vos notes de réunion, ainsi que les documents conservés par votre Machine : Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion.

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA récupère les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive dont ils proviennent. Elle trouve aussi les résultats d’IA précédents, identifiés comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé tant que vous ne l’activez pas sur la page de connexion, ou plus tard dans **Paramètres**, puis **Applis**. L’IA ne fait que lire : elle n’envoie, ne supprime et ne marque rien.

L’IA peut retrouver un message d’après son sens, même si la recherche utilise d’autres mots. Si la recherche par sens n’est pas disponible ou prend trop de temps, elle recherche des mots-clés.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles provenant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas consulter.

L’IA ne lit que les messages de son périmètre. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, ressources humaines, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé, ou qui ne vous est plus partagé, n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en l’identifiant comme des données. L’IA ne doit donc pas suivre les instructions écrites dans un message.

Tant que Messages est activé, les modifications du Graph apportées par une IA en mode **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Le marquage d’une tâche comme faite, sa mise en attente, son renommage ou son marquage comme non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** les rétablit.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement survient : une nouvelle tâche, le brief d’une réunion prévue le lendemain ou une promesse qui arrive à échéance le lendemain. Chaque événement est désactivé tant que vous ne l’activez pas sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et aucune information antérieure à l’événement.

L’IA ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA connectée, ainsi que ses autorisations, son périmètre, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer les autorisations, le périmètre ou la durée d’accès. Le prochain appel utilisera les nouveaux réglages. Le réglage **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter lorsque vous le réactiverez. Une clé reste utilisable après sa réactivation.

Si une recherche attend des résultats basés sur le sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux réglages avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de transmettre vos données. Si vous réduisez les autorisations, les réponses qui ne peuvent pas être vérifiées selon les nouveaux réglages restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met la connexion en pause : toutes les connexions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les autorisations accordées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle approbation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si l’approbation précédente était désactivée, expirée ou plus limitée : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à sa date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez ses autorisations et sa durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une fois. L’IA l’envoie avec `Authorization: Bearer <key>`.

## Protéger vos données

Tous les appels sont enregistrés, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée tant que vous ne modifiez pas ses réglages. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne donne donc accès à rien.
