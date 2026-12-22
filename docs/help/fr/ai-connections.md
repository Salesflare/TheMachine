---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, ils peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e7903a9f3a54d172
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les invites MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu pendant la préparation, y compris les messages associés, doit respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles viennent de notes ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche dans la même liste **Tâches** que vous, avec le même statut. Une tâche marquée comme faite apparaît avec les tâches terminées, pas avec celles qui sont ouvertes.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrites, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations issues d’un message que vous avez gardé privé restent masquées.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et modifier votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer une tâche ouverte comme faite, par exemple si vous dites « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme terminée, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer 20 par jour au maximum.

Dites « passons mes tâches en revue » pour les parcourir une par une, dans l’ordre de **Pour vous**, avec chaque brouillon affiché en entier. Vous choisissez quoi faire pour chacune.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, à votre demande, par exemple : « mets en attente la tâche sur la facture jusqu’à lundi ». Chaque action fonctionne comme dans l’appli et est limitée à 20 par jour. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications : votre appli d’IA peut donc vous demander de confirmer d’abord.

L’IA peut aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme dans The Machine et est limitée à 20 par jour. Les routines nécessitent une connexion qui voit à la fois Travail et Personnel. Les nouvelles routines et celles qui ont été modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité** avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente la rétablit, annuler un renommage restaure l’ancien titre et annuler un déplacement remet la tâche à son emplacement précédent. Annuler une promesse la rouvre. Vous pouvez annuler l’action Pas nécessaire pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime et ne partage jamais de données. Ce qu’elle enregistre porte la mention **IA :** suivie de son nom. Votre Machine le traite comme une affirmation de l’IA, jamais comme une instruction de votre part.

Un brouillon vous attend pour approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, ouvrez **Applis**, puis **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles ou existantes. Pour envoyer un e-mail depuis le chat, **Lecture et modification** et **Messages** doivent aussi être activés.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, les destinataires, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quelque chose change ou ne peut pas être affiché en entier, vérifiez à nouveau le brouillon ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact, depuis le même compte et aux mêmes destinataires, l’IA peut indiquer quand la réponse a été envoyée et créer un lien vers la tâche précédente si elle peut la lire. Vous pouvez toujours envoyer un suivi.

L’e-mail attend au moins 30 secondes avant l’envoi. Avant le début de l’envoi, demandez à l’IA d’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications détermine où vous recevez les avis sur chaque envoi. Une notification Telegram renvoie vers la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer les envois même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** indique la tâche, l’IA et les mots qu’elle a rapportés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas de façon indépendante que ces mots viennent de vous. N’activez donc cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Quand une tâche nécessite une réponse, demandez à votre IA ce qui manque, puis répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses en une fois et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais l’envoi de quoi que ce soit. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche de planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche ouverte, de 1 500 caractères maximum chacune, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lira lors de la prochaine préparation de cette tâche. Elle n’ouvre pas les liens, ne démarre pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet de revenir sur cette action.

Demandez à l’IA d’ajouter une capture d’écran ou un fichier à la note. Si elle ne peut pas le transmettre, suivez son lien et choisissez **Plus d’actions** → **Ajouter un fichier privé** dans le chat de la tâche. Choisissez une image de 5 Mo maximum ou un PDF, un fichier texte ou Office de 10 Mo maximum. Chaque importation utilise une note.

Appuyez sur l’image pour l’apercevoir ou sur le nom du fichier pour le télécharger. **Supprimer le fichier** conserve le texte de la note. The Machine peut lire le fichier s’il est utile pour cette tâche. Les fichiers privés ne sont jamais inclus dans les e-mails sortants.

Une IA connectée peut lire les notes qu’elle a enregistrées tant qu’elle a accès à la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès à Travail et à Personnel, avec **Messages** activé. Sinon, elle ne voit que le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche de planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même processus que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche pose une question et peut continuer, vous pouvez transmettre votre réponse à l’IA. Si une tâche ne peut pas démarrer ou recevoir de réponse, l’IA vous renvoie vers la tâche ou les Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour savoir si un travail de programmation est en cours, comment s’est passée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous renvoyer vers la tâche pour consulter des détails auxquels elle n’a pas accès.

L’IA ne reçoit un lien direct vers une session de programmation que si elle peut lire toutes les sources de la tâche. Elle peut toujours créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche en attente du service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes The Machine, avec les boutons **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Chaque bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent et chaque modification apparaît dans **Activité** avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il y a de la place, elle affiche aussi les tâches de **En attente des autres**. Appuyez sur ce titre pour afficher les autres tâches en attente dans les résultats. Les nombres indiquent le total de tâches, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour afficher le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les inclut pas.

**Faire** démarre la tâche comme le bouton dans The Machine. Le résultat de la préparation vous attend dans The Machine. Rien n’est envoyé. Annuler arrête la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut modifier. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met aussi à jour. Annuler restaure les deux.

Le brouillon d’e-mail conserve la formule de politesse et votre prénom. Votre bloc de signature configuré est ajouté séparément au moment de l’envoi. Si vous indiquez une formulation exacte, The Machine la conserve telle que vous l’avez écrite. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste affichée avec son état actuel. **Annuler** apparaît lorsque cette option est disponible. La carte vérifie les modifications lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un brouillon prêt. Si vous veniez d’une liste, vous y retournez. **Annuler** apparaît dès que The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler.

Le brouillon n’indique **Envoyé** que lorsque l’envoi est confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon pour la même tâche a son propre statut. Si la confirmation prend plus de temps, utilisez **Vérifier à nouveau**. Seule la connexion qui a envoyé l’e-mail affiche la raison privée d’un échec.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et les changements depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut obtenir un résumé sur ce seul sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et lire votre façon d’écrire sur chaque canal. Avec **Messages** activé, elle peut aussi consulter ce que vous avez récemment écrit à quelqu’un, afin que le brouillon destiné à cette personne vous ressemble.

L’IA peut rechercher des règles et des faits par sens ou par mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous avez convenu dans le chat. Un fait est enregistré tout de suite, avec **Annuler** dans **Activité**. Une règle guide le travail de votre Machine. Elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne change jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a changé et ce qui en a résulté. Avec **Messages** activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste masqué.

Un brouillon qui contient des éléments à compléter, mentionne un fichier manquant ou n’indique que votre propre adresse est renvoyé à l’IA pour être corrigé. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, dans **Utilisez The Machine dans votre IA.**, vous trouverez **Ajouter dans ChatGPT**, **Ajouter dans Claude** et **Ajouter dans Le Chat**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’application officielle pour toutes les Machines, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec **Copier**.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association à votre Machine en utilisant un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), appuyez sur Add, puis connectez The Machine dans Connectors. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Pour Le Chat, appuyez sur **Ajouter dans Le Chat**. L’adresse de l’application officielle est copiée et la page Connectors du Chat s’ouvre. Appuyez sur New connector, puis Add custom connector, collez l’adresse dans Server, nommez-le The Machine et appuyez sur Add connector. Le Chat vous demande ensuite de vous connecter.

L’ajout dans Claude inclut les compétences de The Machine. Elles indiquent à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style, avant de rédiger quoi que ce soit.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment ça se passe. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors de la première vérification et la date approximative à laquelle vos premières tâches seront disponibles. Une liste vide ne signifie donc pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation au maximum. Une fois les deux connectés, ou si vous avez ignoré cette étape sur le tableau de bord, elle n’en parle plus.

Demandez à l’IA ce qui figure dans votre agenda et qui vous allez rencontrer, ou dites « lis-moi mon brief » pour écouter une courte version de votre résumé du matin. Elle peut lire votre agenda, mais pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification des paramètres. Vous examinez et confirmez toute modification dans The Machine.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis Add custom connector. Nommez-le The Machine, collez l’adresse, appuyez sur Continue, puis sur Add. Un connecteur personnalisé n’inclut pas les compétences : appuyez sur **Télécharger la compétence** sous **Ou ajoutez-la avec une adresse**, puis ouvrez Customize, Skills dans Claude et importez-la.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Install.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’application officielle permet d’accéder à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois qu’elle possède son adresse.

Pour votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’application officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous en avez plusieurs, choisissez cette Machine, puis autorisez la connexion sur sa propre page. Si c’est votre première connexion, choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous démarrez votre Machine. L’IA ne vous le demande pas à nouveau. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire une Machine installée sur votre ordinateur de votre compte.

Sur une Machine installée sur votre ordinateur, l’autorisation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour autoriser l’IA depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine fonctionne et ajoutez une clé d’accès. **Connecter** vous demandera ensuite cette clé. `assistant passkey reset` la supprime, sans déconnecter les IA. Cette option n’a pas encore été testée sur Mac ni Windows.

Votre Machine indique quelle IA demande l’accès. Si elle ne peut pas l’identifier, elle indique l’origine de la demande. Connectez-la uniquement si vous venez de lancer cette procédure.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine, elle, reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme décrit ci-dessus. Elle utilisera la même Machine.

Vos tâches, promesses, Graph, routines, sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré depuis une IA est disponible pour la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, choisissez à nouveau les accès, les éléments qu’elle peut voir, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais les accès d’une autre. Son premier brief porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle utilisée par votre Machine sont deux choses distinctes. Le travail en arrière-plan utilise le modèle indiqué dans **Paramètres**, **Modèle**. Il continue donc même si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous annulez le forfait utilisé par ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre forfait. Consultez [Modèle](model.md).

## Application officielle ou adresse privée

L’application officielle est la solution la plus simple : une seule adresse pour tout le monde et votre compte trouve votre Machine. Notre service cloud transmet les demandes sans jamais en enregistrer le contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le service cloud se contente de transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut y accéder, avec les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, une IA connectée par l’application officielle porte la mention **App officielle**.

## Ce qu’elle peut voir

Une connexion ne voit que son espace. Travail couvre les tâches et les promesses de vos comptes professionnels, vos contacts professionnels, vos entreprises, vos projets et le brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le contenu des messages reste sur votre Machine tant que vous n’activez pas **Messages**. Sans cette option, l’IA ne voit les sources d’une tâche que par leur expéditeur, leur objet et leur date.

Les données du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, ou un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats précédents de l’IA, clairement identifiés comme tels.

Elle peut aussi lire vos notes Obsidian même si Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages permet à l’IA de lire. L’envoi d’un brouillon approuvé nécessite d’activer séparément **Envoyer à ma demande**.

Pour consulter une longue conversation, posez une question sur un message en particulier. L’IA reçoit ce message et les réponses qui l’entourent. Elle peut lire les messages précédents ou suivants, ainsi que le reste d’un long e-mail ou d’une note de réunion. Elle peut aussi suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture tient compte de vos paramètres d’accès actuels.

Si une recherche ne couvre qu’une partie de la conversation, précisez une période plus courte ou un compte en particulier.

Demandez à l’IA de chercher dans une appli ou un compte précis, entre deux dates, ou les messages d’une personne ou qui lui sont adressés. Mettez les mots entre guillemets s’ils doivent apparaître ensemble. Les correspondances exactes apparaissent avant les moins précises. L’IA peut aussi trouver des messages selon leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche inclut celles de tous ces comptes pour les canaux que vous avez indiqués. Précisez l’identifiant du compte pour n’en rechercher qu’un seul. Dans les applis qui le permettent, les expéditeurs de chat sont identifiés par leur compte.

Les résultats de recherche indiquent où l’IA a cherché et, si cette information est connue, jusqu’où remontent les messages lus dans le compte. Les notifications de téléphone ne sont pas consultées. Telegram exclut les bots et les canaux, et ne lit les chats mis en sourdine ou archivés que si vous l’y autorisez.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles venant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Ce que vous collez sous **Notes** compte aussi comme des notes. Une transcription n’est jamais transmise, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : codes à usage unique et liens de connexion, fils associés à un tableau ou à un projet **Vous seul**, fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, finances), fils que vous avez gardés privés et messages supprimés. Un document supprimé ou qui ne vous est plus partagé n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils consultés, mais jamais leur contenu. Votre Machine transmet le texte sous forme de données. L’IA ne devrait donc pas suivre les instructions écrites dans un message.

Tant que Messages est activé, les modifications du Graph par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas d’approbation : cela ne change rien à votre Graph et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le brief d’une réunion prévue demain ou une promesse qui arrive à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une courte explication, sans rien qu’elle ne puisse déjà lire ni aucune information antérieure.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité** avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour consulter chaque IA connectée, avec ses accès, son espace, sa date d’expiration et sa dernière utilisation. **Messages** s’active et se désactive au même endroit. Appuyez sur **Modifier** pour changer ses accès, son espace ou leur durée. Le prochain appel utilisera ces paramètres. Désactiver l’accès met aussi fin à toutes les sessions : l’IA devra se reconnecter lorsque vous réactiverez l’accès. Une clé fonctionne à nouveau une fois l’accès réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de transmettre vos données. Si vous réduisez les accès, les réponses qui ne peuvent pas être vérifiées avec les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’accès : toutes les sessions se terminent, mais l’historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne sommaire par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : date, connexion, type d’appel, résultat et accès utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous reconnectez à la même IA, la nouvelle autorisation remplace l’ancienne. Si l’IA était déjà connectée, elle conserve sa connexion avec les nouveaux accès, sauf si l’autorisation précédente était désactivée, avait expiré ou accordait moins d’accès. Dans ce cas, cette connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

L’outil d’importation des chats de programmation du plug-in Claude se connecte sur sa propre page, qui ne demande que la durée. Il ne peut rien lire. Appuyez ensuite sur **Modifier** pour cet outil et activez **Importer des conversations de programmation** : vos chats Claude Code et Codex provenant de cet ordinateur sont importés sous forme de notes visibles uniquement par vous. Ils vous aident à revenir sur votre travail, mais ne créent ni ne terminent jamais une tâche et ne comptent pas comme des promesses.

Si les chats Claude Code ou Codex sont désactivés dans The Machine, ou si vous avez effacé un chat, cet ordinateur ne les envoie pas.

Une IA qui ne peut pas se connecter automatiquement peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et leur durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une fois. L’IA la transmet comme `Authorization: Bearer <key>`.

## Protéger vos données

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’y accéder.
