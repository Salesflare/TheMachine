---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 78c43f912b9dd130
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les comptes rendus de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu pendant la préparation, y compris les messages associés, doit respecter les accès Work ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes, ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

Les IA voient chaque tâche là où elle apparaît dans votre liste **Tâches**, avec son statut correspondant. Une tâche qui semble terminée apparaît avec celles qui sont faites, pas avec celles qui sont encore ouvertes.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne et l’IA verra les faits et les phrases récapitulatives que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, les IA voient aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée à Work ou Personnel ne voit que cette partie. Les informations tirées d’un message que vous avez gardé privé restent inaccessibles.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une phrase au résumé d’une personne.

Vous pouvez aussi leur demander de marquer une tâche ouverte comme faite, par exemple : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient également comme faite, tout comme lorsque vous la marquez vous-même comme telle. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Les IA ne peuvent pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elles peuvent en marquer 20 par jour au maximum.

Dites « passons mes tâches en revue » pour les parcourir une par une, dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous indiquez ce qu’il faut faire pour chacune.

C’est aussi possible pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Work et Personnel, si vous le demandez, par exemple : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli, avec un maximum de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, afin que votre appli d’IA puisse vous demander de les confirmer.

Les IA peuvent aussi marquer une promesse comme faite ou non nécessaire, modifier sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, avec un maximum de 20 par jour pour chacune. Les routines nécessitent une connexion qui a accès à Work et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente la rétablit, annuler un renommage restaure l’ancien titre et annuler un déplacement remet la tâche à son emplacement précédent. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’annulation ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment ni ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une information qu’elles avancent, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, **Applis**, ouvrez **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les nouvelles connexions et les connexions existantes. Pour envoyer un e-mail depuis le chat, il faut aussi activer **Lecture et modification** et **Messages**.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quoi que ce soit change ou ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact depuis le même compte aux mêmes destinataires, l’IA peut vous indiquer quand elle l’a fait et créer un lien vers la tâche précédente si elle peut la lire. Vous pouvez quand même envoyer un message de suivi.

L’e-mail attend au moins 30 secondes. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’accès à l’envoi de l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications détermine où vous recevez les informations sur chaque envoi. Une notification Telegram comporte un lien vers la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a rapportés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas de façon indépendante que ces mots viennent de vous. N’activez donc cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Quand une tâche nécessite une réponse, demandez à votre IA ce qui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses en une fois et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais rien qui sera envoyé. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche de planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche ouverte, de 1 500 caractères chacune au maximum, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lit lors de la prochaine préparation de cette tâche. Elle n’ouvre pas les liens, ne lance pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet de revenir sur cette action.

Demandez à l’IA d’enregistrer une capture d’écran ou un fichier avec la note. Si elle ne peut pas le transmettre, suivez son lien, puis choisissez **Plus d’actions** → **Ajouter un fichier privé** dans le chat de la tâche. Choisissez une image de 5 Mo maximum, ou un fichier PDF, texte ou Office de 10 Mo maximum. Chaque importation utilise une note.

Touchez l’image pour l’afficher en aperçu ou le nom du fichier pour le télécharger. **Supprimer le fichier** conserve le texte de la note. The Machine peut lire le fichier lorsqu’il est utile pour cette tâche. Les fichiers privés ne sont jamais joints aux e-mails envoyés.

Une IA connectée peut lire les notes qu’elle a enregistrées tant qu’elle a encore accès à la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès à Work et Personnel et **Messages** doit être activé. Sinon, elle voit seulement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche de planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même briefing et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche pose une question et peut continuer, vous pouvez donner votre réponse à l’IA. Si elle ne peut pas démarrer ou recevoir de réponse, l’IA vous renvoie à la tâche ou aux Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour savoir si une tâche de programmation est en cours, comment s’est passée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous renvoyer à la tâche pour obtenir des détails auxquels elle n’a pas accès.

L’IA reçoit un lien direct vers l’exécution de la tâche de programmation uniquement si elle peut lire toutes les sources de la tâche. Elle peut toujours créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche en attente du service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes natives de The Machine dans le chat, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste abrégée affiche d’abord **Pour vous**. Si la place le permet, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur ce titre pour afficher dans le résultat les autres tâches en attente. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour voir le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste abrégée. Demandez à l’IA d’afficher **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les contenait pas.

**Faire** démarre la tâche comme le fait le bouton dans The Machine. Le résultat de la préparation vous attend dans The Machine. Rien n’est envoyé. L’annulation arrête la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle est également mise à jour. L’annulation restaure les deux.

Le brouillon d’e-mail conserve la formule de politesse et votre prénom. La signature que vous avez configurée est ajoutée séparément lors de l’envoi. Si vous fournissez une formulation précise, The Machine la conserve telle quelle. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste ouverte et affiche son état actuel. **Annuler** apparaît lorsqu’il est possible d’annuler. La carte recherche les modifications lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un e-mail prêt. Si vous veniez d’une liste, la tâche y retourne. **Annuler** apparaît dès que The Machine confirme la période d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler.

Le brouillon indique **Envoyé** uniquement lorsque l’envoi est confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon pour la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte ne donne une raison privée d’échec que dans la connexion qui a envoyé l’e-mail.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref aperçu : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois votre demande comprise, elle peut recevoir un aperçu consacré à ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et voir comment vous écrivez sur chaque canal. Si **Messages** est activé, elle peut aussi consulter ce que vous avez écrit récemment à quelqu’un, afin que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou par des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer les décisions prises dans le chat. Un fait est enregistré tout de suite et peut être annulé avec **Annuler** dans **Activité**. Une règle guide le travail de votre Machine, donc elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne change jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a changé et ce qui en est ressorti. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque quelque chose, un fichier mentionné mais absent, ou un brouillon contenant uniquement votre propre adresse est renvoyé à l’IA pour qu’elle le corrige d’abord. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, **Applis**. Sous **Les applis The Machine**, puis **Utilisez The Machine dans votre IA.**, vous trouverez **Ajouter dans ChatGPT**, **Ajouter dans Claude** et **Ajouter dans Le Chat**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’app officielle pour toutes les Machines, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine est associée automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association à votre Machine à l’aide d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), appuyez sur Add, puis connectez The Machine sous Connectors. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Pour Le Chat, appuyez sur **Ajouter dans Le Chat**. L’adresse de l’app officielle est copiée et la section Connectors de Le Chat s’ouvre. Appuyez sur New connector, puis Add custom connector, collez l’adresse sous Server, nommez-le The Machine et appuyez sur Add connector. Le Chat vous demande ensuite de vous connecter.

L’ajout dans Claude ajoute les compétences de The Machine. Elles indiquent à Claude quand utiliser votre Machine : d’abord le briefing, puis vos règles et votre ton avant de rédiger quoi que ce soit.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle s’en sort. Elle vous indique ce qui est connecté, combien de messages ont été lus lors du premier examen et quand vos premières tâches devraient apparaître. Une liste vide ne signifie donc pas forcément que rien ne nécessite encore votre attention.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Elle cesse de le faire dès que les deux sont connectés ou que vous avez ignoré cette étape depuis le tableau de bord.

Demandez à l’IA ce qui figure dans votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon briefing » pour obtenir une version orale courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification des paramètres. Vous vérifiez et confirmez chaque modification dans The Machine.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis Add custom connector. Nommez-le The Machine, collez l’adresse, appuyez sur Continue, puis sur Add. Un connecteur personnalisé n’inclut pas les compétences : appuyez sur **Télécharger la compétence** sous **Ou ajoutez-la avec une adresse**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis installez-le dans VS Code.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les offres Business et Enterprise, un administrateur doit parfois d’abord l’autoriser.

L’app officielle se connecte à une Machine hébergée et à une Machine installée sur votre ordinateur une fois que celle-ci a son adresse.

Pour votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’app officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez-en une, puis autorisez la connexion sur la page propre à votre Machine. Si vous découvrez le service, vous choisissez ce que Claude ou ChatGPT peut faire sur la page où vous démarrez votre Machine. L’IA ne vous le redemandera pas. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire à nouveau de votre compte une Machine installée sur votre ordinateur.

Sur une Machine installée sur votre ordinateur, l’autorisation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour autoriser une IA depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où fonctionne votre Machine, puis ajoutez une clé d’accès. **Connecter** vous demande alors cette clé. `assistant passkey reset` la supprime, sans déconnecter les IA. Cette option n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine indique quelle IA envoie la demande. Si elle ne peut pas le déterminer, elle indique l’origine de la demande : ne connectez l’IA que si vous venez de lancer l’opération vous-même.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Work et Personnel, choisissez ce qu’elle peut voir. Sinon, elle a accès aux deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** par défaut. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus. Elle fonctionnera avec la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré depuis une IA est disponible pour la suivante. Une règle s’applique à toutes une fois que vous l’avez approuvée.

Pour chaque IA, choisissez à nouveau les accès, ce qu’elle peut voir, **Messages** et la durée. Une nouvelle IA ne reprend jamais les réglages d’une autre. Son premier briefing porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans l’appli concernée. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle que votre Machine utilise sont deux choses distinctes. Le travail en arrière-plan s’exécute avec le modèle indiqué dans **Paramètres**, **Modèle**. Il continue donc même si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’abonnement utilisé par ce modèle, le travail en arrière-plan est mis en pause jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## App officielle ou adresse privée

L’app officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre service cloud transmet les demandes sans jamais en stocker le contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le service cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut y accéder, avec les droits que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’app officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Work donne accès aux tâches et aux promesses de vos comptes professionnels, aux personnes, aux entreprises et aux projets professionnels, ainsi qu’au briefing d’équipe de votre Fleet Travail. Personnel couvre le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, une IA voit uniquement l’expéditeur, l’objet et la date des sources d’une tâche.

Les fiches des collègues dans le Team Graph ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos chats Slack, WhatsApp et autres, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, ou un PDF ou un fichier Office joint à un e-mail, elle reçoit les parties qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’où elles proviennent. Elle trouve également les résultats précédents de l’IA, identifiés comme tels.

Elle peut lire vos notes Obsidian même si Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages permet à l’IA de lire. L’envoi d’un brouillon approuvé nécessite l’option distincte **Envoyer à ma demande**.

Pour retrouver une longue conversation, posez une question sur un message précis. L’IA reçoit ce message et les réponses qui l’entourent. Elle peut aussi lire les messages précédents ou suivants et le reste d’un long e-mail ou d’une note de réunion. Elle peut également suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture vérifie vos paramètres d’accès actuels.

Si une recherche ne couvre qu’une partie de la conversation, demandez une période plus courte ou précisez un compte.

Demandez à l’IA de chercher dans une appli ou un compte précis, sur une période donnée, ou les messages envoyés par une personne ou qui lui sont destinés. Mettez les mots entre guillemets s’ils doivent apparaître ensemble. Les correspondances exactes sont affichées avant les moins pertinentes. L’IA peut aussi trouver des messages en fonction de leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche inclut toutes ces connexions dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Dans les chats, les expéditeurs sont identifiés par leur compte lorsque l’appli fournit cette information.

Les résultats de recherche indiquent où l’IA a cherché et jusqu’où les messages du compte ont été lus, si cette information est disponible. Les notifications du téléphone ne sont pas prises en compte. Telegram exclut les bots et les canaux. L’IA ne lit les chats mis en sourdine ou archivés que si vous l’y autorisez.

Les notes de réunion sont celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous collez sous **Notes** est considéré comme des notes. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils liés à un tableau ou un projet **Vous seul**, les fils que The Machine a identifiés comme sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le texte en l’identifiant comme une donnée, afin que l’IA ne suive pas les instructions écrites dans un message.

Lorsque Messages est activé, les modifications du Graph proposées par une IA qui a **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** sur la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le briefing d’une réunion prévue le lendemain ou une promesse qui arrive à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les Paramètres

Ouvrez **Paramètres**, **Applis** pour voir chaque IA connectée, une seule fois, avec ses accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses accès, son espace ou la durée. Le prochain appel prendra ces réglages en compte. Le réglage **Désactivé** met aussi fin à toutes les connexions, donc l’IA devra se reconnecter lorsque vous réactiverez l’accès. Une clé reste valide une fois l’accès réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux réglages avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez les accès, les réponses qui ne peuvent pas être vérifiées avec les nouveaux réglages restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses connexions sont interrompues, mais son historique est conservé. **Retirer** supprime l’IA ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne récapitulative de chaque appel est conservée indéfiniment, même après **Retirer** : la date, la connexion concernée, le type d’appel, son résultat et les accès dont elle disposait. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous reconnectez la même IA, la nouvelle autorisation remplace l’ancienne. Si cette IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’ancienne connexion était désactivée, avait expiré ou accordait moins de droits. Dans ce cas, elle est interrompue. Une IA que vous utilisez reste connectée jusqu’à sa date d’expiration. Une IA inutilisée pendant 90 jours vous demande de vous reconnecter.

L’importateur de chats de programmation du plugin Claude se connecte sur sa propre page, qui demande uniquement une durée. Il ne peut rien lire. Appuyez ensuite sur **Modifier** pour cette connexion et activez **Importer des conversations de programmation** : vos chats Claude Code et Codex de cet ordinateur sont importés sous forme de notes que vous seul pouvez voir. Ils vous aident à revenir sur ce qui s’est passé, mais ne créent ni ne ferment jamais de tâche et ne sont pas considérés comme des promesses.

Si les chats Claude Code ou Codex sont désactivés dans The Machine, ou si vous avez effacé un chat dans The Machine, cet ordinateur ne les envoie pas.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Sécurité

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion, donc une copie de ses données ne permet pas d’y accéder.
