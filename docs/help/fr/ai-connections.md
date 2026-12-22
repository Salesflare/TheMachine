---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et effectuer des changements que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a347fee16fbe064a
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, vos briefs d’équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis qui prennent en charge les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu lors de la préparation, y compris les messages associés, doit respecter les accès professionnel ou personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle apparaît dans votre liste **Tâches**, avec le même état : une tâche qui semble terminée apparaît parmi les tâches faites, et non parmi celles en cours.

Demandez-lui qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez rédigés, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, elle voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au professionnel ou au personnel ne voit que cette partie. Les informations tirées d’un message que vous avez gardé privé restent cachées.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elle peut aussi marquer une tâche en cours comme faite à votre demande, par exemple « marque celle sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : la page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elle ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et elle peut en marquer 20 au maximum par jour.

Dites « passons en revue mes tâches » pour les parcourir une par une, dans l’ordre de **Pour vous**, avec chaque brouillon affiché en entier. Vous choisissez quoi faire pour chacune.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre le professionnel et le personnel, si vous le demandez : « mets en attente celle sur la facture jusqu’à lundi ». Chacune de ces actions fonctionne comme le bouton correspondant dans l’appli, avec un maximum de 20 actions de chaque type par jour. Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications. Votre appli d’IA peut donc vous demander de confirmer d’abord.

L’IA peut aussi marquer une promesse comme faite ou inutile, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec un maximum de 20 actions de chaque type par jour. Pour les routines, la connexion doit avoir accès au professionnel et au personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente la rétablit, annuler un changement de nom restaure l’ancien titre et annuler un déplacement remet la tâche à son emplacement d’origine. Annuler une promesse la rouvre. Pas nécessaire peut être annulé pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne peut pas effacer ce que la page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment ni ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom. Votre Machine le traite comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt à partir quand vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, **Applis**, ouvrez **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles comme existantes. L’envoi depuis le chat nécessite aussi **Lecture et modification** et **Messages**.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quelque chose change ou ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact, depuis le même compte et aux mêmes destinataires, l’IA peut vous indiquer quand et vous donner un lien vers la tâche précédente si elle peut la lire. Vous pouvez quand même envoyer une relance.

L’e-mail attend au moins 30 secondes avant l’envoi. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications détermine où vous recevez les informations sur chaque envoi. Une notification Telegram renvoie à la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a rapportés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas de façon indépendante que ces mots viennent de vous. N’activez cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Quand une tâche nécessite une réponse, demandez à votre IA ce qui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre toutes vos réponses en une fois et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais un envoi. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche sur la planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, de 1 500 caractères chacune maximum, liens compris. Votre note apparaît dans le chat de la tâche, avec le nom de l’IA. The Machine la lit la prochaine fois qu’elle prépare cette tâche. Elle n’ouvre pas les liens, ne commence pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** annule l’ajout.

Demandez à enregistrer une capture d’écran ou un fichier avec la note. Si l’IA ne peut pas le transmettre, suivez son lien et choisissez **Plus d’actions** → **Ajouter un fichier privé** dans le chat de la tâche. Choisissez une image de 5 Mo maximum ou un fichier PDF, texte ou Office de 10 Mo maximum. Chaque importation utilise une note.

Touchez l’image pour l’afficher en aperçu ou le nom du fichier pour le télécharger. **Supprimer le fichier** conserve le texte de la note. The Machine peut lire le fichier s’il est utile à cette tâche. Les fichiers privés ne sont jamais inclus dans les e-mails envoyés.

Une IA connectée peut lire les notes qu’elle a enregistrées tant qu’elle a toujours accès à la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès au professionnel et au personnel, et **Messages** doit être activé. Sinon, elle voit seulement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche sur la planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si un travail pose une question et peut continuer, vous pouvez transmettre votre réponse à l’IA. Si un travail ne peut pas démarrer ou recevoir de réponse, l’IA vous renvoie vers la tâche ou les Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour savoir si un travail de programmation est en cours, comment s’est déroulée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous diriger vers la tâche pour obtenir des détails qu’elle ne peut pas lire.

Une IA reçoit un lien direct vers l’exécution de programmation uniquement si elle peut lire toutes les sources de la tâche. Elle peut toujours renvoyer vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche en attente de son service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes natives de The Machine, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il y a assez de place, elle affiche aussi les tâches de **En attente des autres**. Appuyez sur cet en-tête pour voir les tâches en attente restantes dans le résultat. Les nombres indiquent combien il y en a, même si l’IA en a affiché moins.

Appuyez sur **Tout** pour voir le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les incluait pas.

**Faire** démarre la tâche comme le bouton correspondant dans The Machine. Le résultat de la préparation vous attend dans The Machine. Rien n’est envoyé. Annuler arrête le travail tant qu’il est en cours.

Pour un brouillon d’e-mail prêt à partir, **Demander des modifications** (dans Plus) propose des modifications rapides. Vous pouvez aussi préciser dans le chat ce qu’il faut changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met aussi à jour. Annuler restaure les deux.

Le brouillon d’e-mail conserve la formule de politesse et votre prénom. Votre bloc de signature configuré est ajouté séparément au moment de l’envoi. Si vous fournissez le texte exact, The Machine le conserve tel quel. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste ouverte et affiche son état actuel. **Annuler** apparaît si l’action peut être annulée. La carte vérifie les modifications quand vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un e-mail prêt à partir. Si vous veniez d’une liste, la tâche y retourne. **Annuler** apparaît dès que The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore temps d’annuler.

Le brouillon affiche **Envoyé** uniquement lorsque l’envoi est confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon sur la même tâche a son propre état. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte affiche une raison d’échec privée uniquement sur la connexion qui a envoyé l’e-mail.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un brief succinct : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Dès qu’elle sait ce que vous avez demandé, elle peut obtenir un brief sur ce seul sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et lire votre façon d’écrire dans chaque canal. Si **Messages** est activé, elle peut aussi consulter vos derniers échanges avec une personne pour rédiger un message qui vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou en utilisant les mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée, comment elle a évolué et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste caché.

Un brouillon auquel il manque quelque chose, un fichier mentionné mais absent, ou un brouillon qui n’indique que votre propre adresse est renvoyé à l’IA pour être corrigé. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, **Applis**. Sous **Les applis The Machine**, puis **Utilisez The Machine dans votre IA.**, vous trouverez **Ajouter dans ChatGPT**, **Ajouter dans Claude** et **Ajouter dans Le Chat**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’app officielle pour toutes les Machines, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec **Copier**.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le même code s’y affiche, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrer. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine ses identifiants d’association au moyen d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association reste compatible avec les comptes utilisant la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), appuyez sur Add, puis connectez The Machine sous Connectors. Pour les offres Team et Enterprise, un propriétaire doit l’ajouter dans Organization settings.

Pour Le Chat, appuyez sur **Ajouter dans Le Chat**. L’adresse de l’app officielle est copiée et les Connectors du Chat s’ouvrent. Appuyez sur New connector, puis sur Add custom connector. Collez l’adresse sous Server, nommez-la The Machine et appuyez sur Add connector. Le Chat vous demande ensuite de vous connecter.

L’ajout dans Claude inclut les compétences de The Machine. Elles indiquent à Claude quand utiliser votre Machine : commencer par le brief, puis consulter vos règles et votre style avant de rédiger quoi que ce soit.

Vous venez de lancer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors de la première analyse et à peu près quand vos premières tâches seront disponibles. Une liste vide à ce stade ne signifie donc pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le faire dans **Connexions**. Elle ne le mentionne qu’une fois au maximum par conversation. Une fois les deux connectés, ou si vous reportez cette étape depuis le tableau de bord, elle arrête de le signaler.

Demandez à l’IA ce qui figure à votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou de vous donner un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification des paramètres. Vous vérifiez et confirmez chaque modification dans The Machine.

Pour utiliser une adresse dans Claude, ouvrez plutôt Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add. Un connecteur personnalisé n’inclut pas les compétences : appuyez sur **Télécharger la compétence** sous **Ou ajoutez-la avec une adresse**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Install.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Pour les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’app officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur dès qu’elle a son adresse.

Pour votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre abonnement ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’app officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur la page de votre Machine. Si c’est la première fois, vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous lancez votre Machine. L’IA ne vous le redemande pas. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire de nouveau de votre compte une Machine installée sur votre ordinateur.

Sur une Machine installée sur votre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine est installée, puis ajoutez une clé d’accès. **Connecter** vous demande ensuite cette clé d’accès. `assistant passkey reset` la supprime. Les IA connectées restent associées. Pas encore testé sur Mac ni sur Windows.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas le déterminer, elle indique la provenance de la demande : ne connectez l’IA que si vous venez de lancer la procédure vous-même.

Choisissez ce que l’IA peut faire, **Lire** ou **Lecture et modification**. Si vous avez des comptes professionnel et personnel, choisissez ce qu’elle peut voir. Sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (valeur par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré depuis une IA est disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, vous choisissez à nouveau les accès, les éléments qu’elle peut voir, **Messages** et la durée. Une nouvelle IA ne reprend jamais les autorisations d’une autre. Son premier brief porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle que votre Machine utilise sont deux choses distinctes. Le travail en arrière-plan utilise le modèle défini sous **Paramètres**, **Modèle**. Il continue donc même si vous supprimez une IA sous **Paramètres**, **Applis**. Si vous résiliez l’abonnement utilisé par ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## App officielle ou adresse privée

L’app officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré de bout en bout jusqu’à votre Machine. Le cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut y accéder, avec les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, une IA connectée par l’app officielle porte le label **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son domaine. Le professionnel couvre les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Le personnel couvre le reste. Le texte des messages reste sur votre Machine tant que vous n’activez pas **Messages**. Sans cette option, une IA ne voit les sources d’une tâche qu’à travers l’expéditeur, l’objet et la date.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et autres chats, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondante. Elle trouve aussi les résultats précédents de l’IA, identifiés comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé tant que vous ne l’activez pas, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages permet à l’IA de lire. L’envoi d’un brouillon approuvé nécessite l’activation distincte de **Envoyer à ma demande**.

Pour ouvrir une longue conversation, posez une question sur un message précis. L’IA reçoit ce message avec les réponses qui l’entourent et peut lire les messages antérieurs ou ultérieurs, ainsi que le reste d’un long e-mail ou d’une note de réunion. Elle peut aussi suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture vérifie les paramètres d’accès en vigueur.

Si une recherche ne couvre qu’une partie de la conversation, demandez une période plus courte ou précisez un compte.

Demandez à l’IA de chercher dans une appli ou un compte précis, sur une période donnée, ou dans les messages envoyés ou reçus d’une personne. Mettez entre guillemets les mots qui doivent apparaître ensemble. Les correspondances exactes sont affichées avant les résultats moins précis. L’IA peut aussi trouver des messages en fonction de leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche inclut toutes ces connexions dans les canaux que vous avez demandés. Précisez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs de chat sont identifiés par leur compte lorsque l’appli fournit cette information.

Les résultats de recherche indiquent où l’IA a cherché et jusqu’à quelle date les données du compte ont été lues, si l’information est connue. Les notifications du téléphone ne sont pas consultées. Telegram exclut les bots et les chaînes, et ne lit les chats en sourdine ou archivés que si vous les avez inclus.

Les notes de réunion sont celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous collez sous **Notes** compte comme des notes. Une transcription n’est jamais envoyée, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son domaine. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, droit, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui ne vous est plus partagé n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils consultés, jamais leur contenu. Votre Machine transmet le texte sous forme de données. L’IA ne devrait donc pas suivre les instructions présentes dans un message.

Tant que Messages est activé, les modifications du Graph effectuées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme inutile ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de les rétablir.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un brief de réunion pour le lendemain ou une promesse qui arrive à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire et jamais d’informations antérieures.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, **Applis** pour voir chaque IA connectée, une seule fois, avec ses accès, son domaine, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement ici. Appuyez sur **Modifier** pour changer ses accès, son domaine ou la durée de validité. Le prochain appel utilisera les nouveaux paramètres. L’accès **Désactivé** met aussi fin à toutes les sessions : l’IA devra se reconnecter si vous réactivez l’accès. Une clé reste valide lorsqu’elle est réactivée.

Si une recherche attend des résultats fondés sur le sens des messages, ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver un accès empêche l’envoi de ces réponses et protège vos données. Si vous restreignez un accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes les sessions prennent fin, mais son historique est conservé. **Retirer** la supprime, ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne succincte par appel est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les accès utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA est déjà connectée ailleurs, elle reste connectée avec les nouveaux accès, sauf si les accès précédents étaient désactivés, expirés ou plus limités : dans ce cas, la session prend fin. Une IA que vous utilisez reste connectée jusqu’à sa date d’expiration. Après 90 jours sans utilisation, elle vous demande de vous reconnecter.

L’outil d’importation des chats de programmation du plug-in Claude se connecte sur sa propre page, qui demande uniquement la durée de validité. Il ne peut rien lire. Appuyez ensuite sur **Modifier** et activez **Importer des conversations de programmation** : vos chats Claude Code et Codex enregistrés sur cet ordinateur sont importés sous forme de notes que vous seul pouvez voir. Elles vous aident à revenir sur vos échanges, mais ne créent ni ne ferment jamais de tâche et ne comptent pas comme des promesses.

Si les chats Claude Code ou Codex sont désactivés dans The Machine, ou si vous y avez effacé un chat, cet ordinateur ne les envoie pas.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et la durée de validité (1 an par défaut, ou une durée plus courte), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est enregistré, y compris ceux qui ont été refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque session. Une copie de ses données ne donne donc aucun accès.
