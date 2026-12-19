---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, ils peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 05f4faa7722b5145
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus pendant la préparation, y compris les messages associés, doivent respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil de discussion est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle apparaît dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée apparaît parmi les tâches faites, et non parmi celles en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Si vous posez une question sur une personne, l’IA voit les faits et les lignes de résumé que vous avez rédigés, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, l’IA voit aussi ce que votre Machine a déduit de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations provenant d’un message que vous avez gardé privé restent masquées.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et modifier votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des informations, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer une tâche en cours comme faite, par exemple si vous lui dites « marque celle sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : la page de tâche partagée et votre Fleet la voient également comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer au maximum 20 par jour.

Dites « passons en revue mes tâches » pour les parcourir une par une dans l’ordre de **Pour vous**, avec chaque brouillon affiché en entier. Vous choisissez quoi faire de chacune.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez, par exemple : « mets celle sur la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, dans la limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications. Votre appli d’IA peut donc vous demander de les confirmer d’abord.

L’IA peut aussi marquer une promesse comme faite ou pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 par jour pour chacune. Pour les routines, la connexion doit avoir accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité** avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. Vous avez 5 minutes pour annuler l’action Pas nécessaire, comme dans l’appli.

Comme dans l’appli, l’annulation ne retire pas les informations déjà vues par une page de tâche partagée ou par votre Fleet. Les IA ne fusionnent, ne suppriment ni ne partagent jamais de fiches. Les informations enregistrées par une IA sont marquées **IA :** avec son nom. Votre Machine les considère comme des affirmations de cette IA, jamais comme des instructions de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt à partir lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, **Applis**, ouvrez **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles ou existantes. Pour envoyer un e-mail depuis le chat, il faut aussi activer **Lecture et modification** et **Messages**.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quoi que ce soit change ou ne peut pas être affiché en entier, vérifiez à nouveau l’e-mail ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact depuis le même compte et aux mêmes destinataires, l’IA peut vous indiquer quand la réponse a été envoyée et créer un lien vers la tâche précédente, si elle peut la lire. Vous pouvez tout de même envoyer un suivi.

L’e-mail attend au moins 30 secondes avant l’envoi. Tant que l’envoi n’a pas commencé, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

L’option **Résultats et questions** des notifications détermine où vous êtes informé de chaque envoi. Une notification Telegram contient un lien vers la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a indiqués. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas de façon indépendante que ces mots viennent de vous. Activez cette option uniquement pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Quand une tâche nécessite une réponse, demandez à votre IA ce qui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses en une seule fois, et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Vos réponses n’approuvent jamais ce qui est envoyé. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche de planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, de 1 500 caractères maximum chacune, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lit lors de la prochaine préparation de cette tâche. Elle n’ouvre pas les liens, ne démarre pas le travail et ne modifie pas un brouillon. **Annuler** dans **Activité** permet d’annuler l’ajout.

Une IA connectée peut lire les notes qu’elle a enregistrées tant qu’elle a accès à la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès au Travail et au Personnel, et **Messages** doit être activé. Sinon, elle voit seulement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche de planification à Codex » ou demandez à Claude Code de s’en charger. Avec **Lecture et modification**, l’IA utilise le même brief et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche demande une réponse et peut continuer, vous pouvez donner votre réponse à l’IA. Si elle ne peut ni démarrer ni recevoir de réponse, l’IA vous dirige vers la tâche ou les Paramètres.

Demandez « que s’est-il passé pour cette tâche ? » pour vérifier si une tâche de programmation est en cours, comment s’est déroulée la dernière préparation ou si une étape ou un envoi a réussi. L’IA peut lire les résultats récents de The Machine. Elle ne voit pas les journaux bruts ni les entrées des outils. Elle peut vous diriger vers la tâche pour consulter des détails auxquels elle n’a pas accès.

L’IA reçoit un lien direct vers l’exécution de code uniquement si elle peut lire toutes les sources de la tâche. Elle peut toujours créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Lorsqu’une tâche attend que son service d’IA intervienne, elle affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes The Machine directement dans le chat. Chaque carte propose **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire**, ainsi que **Ouvrir dans The Machine**. Un bouton a le même effet que si vous le demandiez à l’IA, avec les mêmes limites. Chaque modification apparaît dans **Activité** avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il y a assez de place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur cet intitulé pour afficher dans le résultat les tâches restantes en attente. Les nombres indiquent le total, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour afficher le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Si le résultat ne les contient pas, demandez à l’IA d’afficher **Plus tard**, **Fait** ou d’autres tâches.

**Faire** démarre la tâche comme le ferait le bouton dans The Machine. Le résultat préparé vous attend dans The Machine : rien n’est envoyé. Vous pouvez l’arrêter avec **Annuler** tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, l’option **Demander des modifications** (dans Plus) propose des modifications rapides. Vous pouvez aussi préciser dans le chat ce que vous souhaitez changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met également à jour. **Annuler** rétablit les deux.

Le brouillon conserve la formule de politesse et votre prénom. Votre bloc de signature configuré est ajouté séparément au moment de l’envoi. Si vous fournissez une formulation exacte, The Machine la conserve telle quelle. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste affichée avec son état actuel. **Annuler** apparaît si l’action peut être annulée. La carte vérifie s’il y a des changements lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un brouillon d’e-mail prêt. Si vous veniez d’une liste, la tâche y retourne. **Annuler** apparaît lorsque The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler.

Le brouillon n’affiche **Envoyé** qu’une fois l’envoi confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon créé pour la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. Seule la connexion qui a envoyé le brouillon affiche une raison d’échec privée sur la carte.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et les changements depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut obtenir un résumé portant uniquement sur ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et consulter votre façon d’écrire sur chaque canal. Lorsque **Messages** est activé, elle peut aussi consulter ce que vous avez écrit récemment à quelqu’un pour que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou en utilisant les mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré immédiatement, et vous pouvez l’annuler dans **Activité**. Une règle oriente le travail de votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en est ressorti. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste masqué.

Un brouillon auquel il manque des éléments à renseigner, un fichier qu’il mentionne mais qui n’est pas joint, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour être corrigé. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse de l’appli officielle, `https://mcp.themachine.computer/mcp`, qui est la même pour toutes les Machines, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine se connecte automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte est compatible avec la version 2 du protocole d’association, il envoie les informations d’association à votre Machine au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association reste possible avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, le nombre de messages lus lors de la première analyse et le moment approximatif où vos premières tâches seront prêtes. Si la liste est vide à ce stade, cela ne signifie pas que vous n’avez encore rien à faire.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Elle cesse de le faire une fois les deux services connectés ou si vous avez mis cette étape de côté sur le tableau de bord.

Demandez à l’IA ce qui figure dans votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut ni ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi suggérer une routine ou un changement de paramètre. Vous vérifiez et confirmez chaque changement dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre ton avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis ouvrez Personnaliser, Compétences dans Claude et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Installer.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec Business et Enterprise, un administrateur doit peut-être l’autoriser au préalable.

L’appli officielle se connecte à une Machine hébergée et à une Machine installée sur votre propre ordinateur, une fois son adresse configurée.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Créer en tant que plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez-en une, puis autorisez la connexion sur la page de cette Machine. Si vous découvrez The Machine, choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous démarrez votre Machine. L’IA ne vous le demandera pas à nouveau. Avec une adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, au bas de **Paramètres**, **Compte**, permet de retirer de nouveau de votre compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’autorisation d’une IA ouvre une page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour autoriser une IA depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où se trouve votre Machine et ajoutez une clé d’accès. **Connecter** vous demandera ensuite cette clé. `assistant passkey reset` la supprime. Les IA connectées le restent. Cette procédure n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine vous indique quelle IA demande à se connecter. Si elle ne peut pas le savoir, elle indique l’origine de la demande. Connectez-vous uniquement si vous venez de lancer cette demande.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA est disponible pour la suivante. Une fois approuvée, une règle s’applique à toutes les IA.

Pour chaque IA, vous choisissez de nouveau les accès, ce qu’elle peut voir, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais ces autorisations d’une autre IA. Son premier brief couvre les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle qui s’exécute sur votre Machine sont deux choses distinctes. Les tâches exécutées en arrière-plan utilisent le modèle indiqué sous **Paramètres**, **Modèle**. Elles continuent donc si vous supprimez une IA sous **Paramètres**, **Applis**. Si vous résiliez le forfait utilisé par ce modèle, les tâches en arrière-plan sont mises en pause jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les requêtes sans jamais en stocker le contenu.

Avec votre adresse privée, les données sont chiffrées de bout en bout jusqu’à votre Machine. Le cloud les transmet uniquement et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut se connecter, avec les accès que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’intermédiaire de l’appli officielle affiche **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Travail inclut les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief de l’équipe de votre Fleet Travail. Personnel inclut le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, une IA ne voit les sources d’une tâche que par leur expéditeur, leur objet et leur date.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres chats, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les parties qui répondent à sa question, ainsi que la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats précédents des IA, indiqués comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages autorise l’IA à lire. Pour envoyer un brouillon approuvé, vous devez activer séparément **Envoyer à ma demande**.

Demandez à l’IA de chercher dans une appli ou un compte précis, entre deux dates, ou les messages envoyés par une personne ou reçus de sa part. Mettez les mots entre guillemets s’ils doivent apparaître ensemble. Les résultats exacts s’affichent avant les correspondances moins précises. L’IA peut aussi trouver des messages en fonction de leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche couvre chacune d’elles dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs de chat sont reconnus grâce à l’identité de leur compte lorsque l’appli la fournit.

La recherche indique où elle a été effectuée et jusqu’où les messages du compte ont été lus, si cette information est connue. Les notifications du téléphone ne sont pas incluses dans les recherches. Telegram exclut les bots et les canaux, et ne lit les chats muets ou archivés que si vous les avez inclus.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles provenant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous ajoutez sous **Notes** est considéré comme des notes. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, questions juridiques, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité** avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le texte en le marquant comme une donnée. L’IA ne doit donc pas suivre les instructions présentes dans un message.

Lorsque Messages est activé, les modifications du Graph apportées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de les rétablir.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer automatiquement à la suite d’un événement : une nouvelle tâche, un brief de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une courte explication, mais rien qu’elle ne puisse déjà lire et aucune information antérieure à l’événement.

Elle ne peut toujours rien envoyer. Ses modifications apparaissent dans **Activité** avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les Paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, avec ses accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses accès, son espace ou leur durée. Le changement s’applique au prochain appel. L’accès **Désactivé** met également fin à toutes les connexions. L’IA doit donc se reconnecter si vous réactivez l’accès. Une clé continue de fonctionner une fois l’accès réactivé.

Si une recherche attend des résultats fondés sur le sens des messages ou si l’IA a demandé plusieurs éléments à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver un accès empêche ces réponses de partager vos données. Si vous réduisez les accès, les réponses qui ne peuvent pas être vérifiées avec les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. **Retirer** supprime l’IA ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne simple par appel est conservée définitivement, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les accès utilisés. Elle ne contient aucune information lue ou écrite par l’IA.

Si vous vous connectez de nouveau à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée ailleurs, elle le reste avec les nouveaux accès, sauf si l’autorisation précédente était désactivée, expirée ou moins permissive : dans ce cas, cette connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demande de vous reconnecter.

Une IA qui ne peut pas se connecter automatiquement peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et la durée (1 an par défaut, ou moins), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous modifiiez son état. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne donne donc accès à rien.
