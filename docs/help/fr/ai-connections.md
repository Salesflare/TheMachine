---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, ces IA peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 701c4279b6e4eaa1
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de l’équipe, les compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus lors de la préparation, y compris les messages associés, doivent respecter les droits d’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes, ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche dans la même liste **Tâches** que vous, avec le même statut : une tâche qui semble terminée apparaît parmi les tâches faites, pas parmi celles en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrites, ainsi que les promesses sur la page de cette personne.

Avec **Messages** activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Tout ce qui repose sur un message que vous avez gardé privé reste inaccessible.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Si vous le lui demandez, elle peut aussi marquer une tâche en cours comme faite, par exemple : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet l’indiquent aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer au maximum 20 par jour.

Dites « passons en revue mes tâches » pour les parcourir une par une, dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous décidez quoi faire de chacune.

Vous pouvez aussi lui demander de **Mettre en attente**, de marquer une tâche **Pas nécessaire**, de la **Renommer** ou de la **Déplacer** entre Travail et Personnel, par exemple : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, dans la limite de 20 par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications : votre appli d’IA peut donc vous demander de les confirmer d’abord.

L’IA peut aussi marquer une promesse comme faite ou pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 par jour. Les routines nécessitent une connexion qui donne accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait l’option **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un changement de nom rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. Vous pouvez annuler l’action Pas nécessaire pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’option Annuler ne revient pas sur ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime ni ne partage jamais de fiches. Ce qu’elle enregistre est marqué **IA :** avec son nom, et votre Machine traite cela comme une affirmation de sa part, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne fait jamais le travail d’une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes de The Machine directement dans le chat, avec les options **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chaque carte, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose que si vous le demandiez à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec l’option **Annuler**.

La liste courte affiche d’abord les tâches **Pour vous**. S’il reste de la place, elle affiche aussi des tâches **En attente des autres**. Appuyez sur cet en-tête pour afficher dans le résultat les autres tâches en attente. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour afficher le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Si le résultat ne contient pas toutes les tâches, demandez à l’IA d’afficher les tâches **Plus tard**, **Fait** ou d’autres tâches.

**Faire** lance la tâche comme le bouton correspondant dans The Machine. Le résultat de la préparation vous attend dans The Machine : rien n’est envoyé. L’option Annuler arrête la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, l’option **Demander des modifications** (dans Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle est également mise à jour. L’option Annuler rétablit les deux.

Le brouillon d’e-mail conserve la formule de politesse et votre prénom. Votre signature configurée est ajoutée séparément au moment de l’envoi. Si vous indiquez un texte précis, The Machine le conserve tel quel. Vous devez toujours lire le nouveau brouillon et appuyer vous-même sur Envoyer.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste affichée avec son état actuel. L’option **Annuler** s’affiche si elle est disponible. La carte vérifie s’il y a eu des changements lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un brouillon d’e-mail prêt. Si vous veniez d’une liste, la tâche y retourne. L’option **Annuler** apparaît lorsque The Machine confirme le délai d’attente de 10 secondes. Si la réponse n’arrive pas, la tâche vérifie s’il est encore temps d’annuler.

Le brouillon indique **Envoyé** uniquement lorsque l’envoi est confirmé. Un envoi peut laisser une tâche en cours, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon pour la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte n’indique la raison d’un échec qu’en privé, sur la connexion qui a effectué l’envoi.

Dans Claude, l’option **Vérifier et envoyer** ouvre le brouillon dans The Machine. L’IA ne peut pas l’envoyer elle-même.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et les changements depuis sa dernière visite. Une fois votre demande comprise, elle peut obtenir un résumé consacré à ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et lire votre façon d’écrire dans chaque canal. Avec **Messages** activé, elle peut également consulter ce que vous avez récemment écrit à quelqu’un, pour que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou avec des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer les éléments que vous convenez dans le chat. Un fait est ajouté immédiatement, avec l’option **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine : elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Avec **Messages** activé, elle peut demander pourquoi un message n’a donné lieu à aucune tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque un élément, un fichier mentionné mais absent, ou qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec l’option **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez qu’elle affiche le même code, confirmez et choisissez un nom. Votre Machine se connecte automatiquement, sans redémarrer. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il transmet les identifiants d’association à votre Machine au moyen d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, combien de messages elle a lus jusqu’ici lors du premier examen, et à peu près quand vos premières tâches seront disponibles. Une liste vide à ce stade ne signifie pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et vous indique où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Dès que les deux sont connectés, ou que vous ignorez cette étape sur le tableau de bord, elle cesse d’en parler.

Demandez à l’IA ce qui figure dans votre agenda et qui vous allez rencontrer, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle peut lire votre agenda, mais pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi vous proposer une routine ou de modifier un paramètre. Vous vérifiez et confirmez chaque modification dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : consulter le brief d’abord, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis ouvrez Personnaliser, Compétences dans Claude et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Installer dans l’application.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec les offres Business et Enterprise, un administrateur doit parfois l’autoriser au préalable.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur une fois qu’elle a son adresse.

Pour utiliser votre adresse privée, ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Créer comme plugin. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous en avez plusieurs, choisissez cette Machine, puis approuvez la connexion sur la page de votre Machine. Vous débutez ? Sur la même page que celle où vous lancez votre Machine, vous choisissez ce que Claude ou ChatGPT peut faire. L’IA ne vous le redemande pas. Avec une adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire une Machine installée sur votre ordinateur de votre compte.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord : votre navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver la connexion depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où fonctionne votre Machine et ajoutez une clé d’accès. L’option **Connecter** vous demande alors cette clé d’accès. `assistant passkey reset` la supprime, sans déconnecter les IA déjà connectées. Cette méthode n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine indique quelle IA demande à se connecter. Si elle ne peut pas l’identifier, elle indique la provenance de la demande : connectez-la uniquement si vous venez de lancer la procédure vous-même.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce à quoi elle peut accéder. Sinon, elle a accès aux deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** par défaut. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré depuis une IA sera accessible à la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, choisissez à nouveau les droits d’accès, ce qu’elle peut voir, si elle a accès aux **Messages** et la durée. Une nouvelle IA n’hérite jamais des autorisations d’une autre. Son premier brief porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans l’appli concernée. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle qui fait fonctionner votre Machine sont deux choses différentes. Le travail en arrière-plan utilise le modèle défini dans **Paramètres**, **Modèle**. Il continue donc même si vous retirez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’offre utilisée par ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre modèle. Consultez l’article [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les requêtes et ne stocke jamais leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud se contente de transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut y accéder, avec les droits que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle affiche **App officielle**.

## Ce qu’elle voit

Une connexion n’accède qu’à son espace. Travail couvre les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le texte des messages reste sur votre Machine tant que vous n’activez pas **Messages** : sans cela, une IA ne voit les sources d’une tâche que par expéditeur, objet et date.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

L’option **Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et autres chats, vos comptes rendus de réunion, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats précédents de l’IA, qui sont signalés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé tant que vous ne l’activez pas, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA peut uniquement lire : elle n’envoie rien, ne supprime rien et ne marque rien.

L’IA peut retrouver un message d’après son sens, même si la recherche utilise d’autres mots. Elle recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Les comptes rendus de réunion comprennent ceux que vous avez ajoutés à une réunion, ceux rédigés par The Machine et ceux de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Ce que vous collez sous **Notes** compte comme des notes. Une transcription n’est jamais transmise, pas plus que les notes d’une réunion à laquelle l’IA n’a pas accès.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, affaires juridiques, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur texte. Votre Machine transmet le texte en le signalant comme une donnée : l’IA ne doit donc pas suivre les instructions qui figurent dans un message.

Lorsque Messages est activé, les modifications du Graph proposées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas votre accord : cela ne modifie rien dans votre Graph, et l’option **Annuler** permet de revenir en arrière.

## Événements

L’option **Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement survient : une nouvelle tâche, un brief de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et jamais d’information antérieure à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec l’option **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les Paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, une seule fois, avec ses droits d’accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses droits d’accès, son espace ou la durée de connexion. Ces réglages s’appliquent au prochain appel. Le réglage d’accès **Désactivé** met aussi fin à toutes les sessions : l’IA devra donc se reconnecter lorsque vous le réactiverez. Une clé reste valide lorsqu’elle est réactivée.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs éléments à la fois, votre Machine vérifie les nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez les droits d’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’accès : toutes les sessions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après l’action **Retirer** : la date, la connexion, le type d’appel, le résultat et les droits d’accès utilisés. Elle ne contient aucune information lue ou écrite par l’IA.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouveaux droits d’accès, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée : dans ce cas, la session prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, nommez-la, choisissez les droits d’accès et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Assurer la sécurité

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous modifiiez son statut. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne donne accès à rien.
