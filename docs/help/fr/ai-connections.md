---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph, et, avec Lecture et modification, d’ajouter des tâches, de les mettre en attente ou de les marquer comme faites, ainsi que d’apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 90cd5ab836dc1ad5
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefings de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les invites MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus pour préparer une réponse, y compris les messages associés, doivent respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles viennent de notes, ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

Les IA voient chaque tâche dans la liste **Tâches** où elle se trouve, avec le même statut : une tâche qui semble terminée apparaît avec celles qui sont faites, pas avec celles qui sont en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrites, ainsi que les promesses sur la page de cette personne.

Quand **Messages** est activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au Travail ou au Personnel ne voit que cette partie, et les informations tirées d’un message que vous avez gardé privé restent masquées.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des informations, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Si vous le lui demandez, l’IA peut aussi marquer une tâche ouverte comme faite, par exemple : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : la page de tâche partagée et votre Fleet l’affichent aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et elle peut en marquer 20 par jour au maximum.

Dites « passons en revue mes tâches » pour les examiner une par une, en commençant par la plus urgente, avec son brouillon en entier. Vous décidez quoi faire de chacune.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli, avec un maximum de 20 actions de chaque type par jour. Les actions Pas nécessaire, Renommer et Déplacer sont marquées comme des modifications, afin que votre appli d’IA puisse vous demander de les confirmer.

L’IA peut aussi marquer une promesse comme faite ou pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, avec un maximum de 20 actions de chaque type par jour. Les routines nécessitent une connexion qui a accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre, et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne revient pas sur ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais d’enregistrements. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une déclaration de leur part, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne fait jamais le travail d’une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes propres à The Machine, avec les boutons **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose que si vous le demandiez à l’IA : mêmes limites, et chaque modification apparaît dans **Activité**, avec **Annuler**.

**Faire** démarre la tâche comme le ferait le bouton dans The Machine. Le contenu préparé vous attend dans The Machine, rien n’est envoyé. Annuler arrête le travail tant qu’il est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (dans Plus) propose de courtes modifications, ou vous pouvez préciser dans le chat ce qu’il faut changer. The Machine réécrit uniquement le texte du brouillon et vous affiche la nouvelle version. Elle conserve les destinataires et les pièces jointes, et vous devez toujours appuyer vous-même sur Envoyer. Annuler rétablit l’ancien brouillon.

Après avoir appuyé sur un bouton, la carte affiche le résultat et **Annuler** juste à côté. Vos propres actions sur la carte ne comptent pas dans la limite quotidienne de l’IA.

Dans ChatGPT, un brouillon d’e-mail prêt apparaît dans la carte avec **Envoyer**. Il n’est envoyé que lorsque vous appuyez sur ce bouton, et vous disposez de quelques secondes pour **Annuler**. L’IA ne peut pas l’envoyer elle-même. Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

Cette fonctionnalité est en cours de test : `ai_apps` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) l’active.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref aperçu : qui vous êtes, vos principales règles, les promesses à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut obtenir un aperçu limité à ce sujet. Elle peut aussi rechercher les règles et les faits pertinents dans **Apprentissage** et consulter votre façon d’écrire sur chaque canal.

L’IA peut rechercher des règles et des faits par sens ou par mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous avez décidé dans le chat. Un fait est enregistré immédiatement, avec **Annuler** dans **Activité**. Une règle influence le travail de votre Machine, donc elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a donné lieu à aucune tâche. Les informations que vous avez gardées privées restent masquées.

Un brouillon auquel il manque des éléments à remplir, un fichier mentionné mais absent, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez, puis choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Si le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine son identifiant d’association à l’aide d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite son adresse sécurisée automatiquement. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle s’en sort. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors du premier examen et vers quand vos premières tâches seront disponibles. Si la liste est vide à ce moment-là, cela ne veut pas dire que rien ne nécessite encore votre attention.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Dès que les deux sont connectés, ou que vous ignorez cette étape sur le tableau de bord, elle cesse de le mentionner.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le briefing, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger**, à côté de **Compétence Claude**, puis dans Claude, ouvrez Personnaliser, Compétences et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal, puis connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Installer.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec Business et Enterprise, un administrateur doit parfois d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine sur votre propre ordinateur une fois qu’elle a une adresse.

Pour votre adresse privée, ou pour une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Créer comme plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur sa propre page. Vous débutez ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous démarrez votre Machine, et l’IA ne vous le redemande pas. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire de nouveau de votre compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine fonctionne et ajoutez une clé d’accès. **Connecter** vous demandera ensuite cette clé. `assistant passkey reset` la supprime ; les IA connectées restent connectées. Cette fonctionnalité n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine vous indique quelle IA fait la demande. Si elle ne peut pas l’identifier, elle affiche l’origine de la demande : connectez-vous uniquement si vous venez de lancer cette action vous-même.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir ; sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** par défaut. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser sans rien envoyer.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré avec une IA est aussi disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, choisissez de nouveau les accès, les informations qu’elle peut voir, **Messages** et la durée. Une nouvelle IA n’hérite jamais de ces paramètres d’une autre. Son premier briefing couvre les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans l’appli correspondante. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle qui fonctionne sur votre Machine sont deux choses différentes. Le travail en arrière-plan utilise le modèle indiqué dans **Paramètres**, **Modèle**. Il continue donc lorsque vous supprimez une IA dans **Paramètres**, **Applis**. Si vous annulez le forfait utilisé par ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais en stocker le contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA approuvée sur sa page peut y accéder, avec les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle affiche **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Travail couvre les tâches et les promesses de vos comptes professionnels, vos contacts professionnels, vos entreprises, vos projets et le briefing d’équipe de votre Fleet Travail. Personnel couvre le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, l’IA ne voit les sources d’une tâche qu’à travers l’expéditeur, l’objet et la date.

Les enregistrements du Graph d’équipe de vos collègues ne sont jamais transmis à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et autres chats, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats précédents de l’IA, indiqués comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. L’IA ne fait que lire : elle n’envoie rien, ne supprime rien et ne marque rien.

L’IA peut trouver un message en fonction de son sens, même si la recherche utilise d’autres mots. Elle effectue une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils liés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (affaires, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé, ou qui n’est plus partagé avec vous, disparaît aussi.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur texte. Votre Machine transmet le texte en l’identifiant comme des données, afin que l’IA ne suive pas les instructions écrites dans un message.

Lorsque Messages est activé, les modifications apportées au Graph par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** dans la modification affichée dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas votre accord : cela ne modifie rien dans votre Graph et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA, comme ChatGPT, de se lancer automatiquement lorsqu’un événement survient : une nouvelle tâche, un briefing de réunion pour demain ou une promesse à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, une seule fois, avec ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses autorisations, son espace ou la durée d’accès. Le prochain appel utilisera les nouveaux paramètres. L’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter une fois l’accès réactivé. Une clé reste fonctionnelle une fois l’accès réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes les connexions prennent fin, mais son historique est conservé. **Retirer** supprime l’IA ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumée par appel est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les autorisations utilisées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace l’ancienne. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si les anciennes étaient désactivées, expirées ou plus limitées : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration ; si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les autorisations et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie comme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
