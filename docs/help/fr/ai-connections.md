---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9145d745fbc67c97
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus pendant la préparation, y compris les messages associés, doivent respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes, ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée figure avec les tâches faites, pas avec celles en cours.

Demandez à qui vous devez encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez rédigés, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, elle voit aussi ce que votre Machine a rédigé à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Tout ce qui repose sur un message que vous avez gardé privé reste inaccessible.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer comme faite une tâche en cours, par exemple si vous lui dites : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient également comme faite, tout comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer 20 au maximum par jour.

Dites « passons en revue mes tâches » pour les parcourir une par une, dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous indiquez quoi faire pour chaque tâche.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, lorsque vous le demandez, par exemple : « mets en attente la tâche sur la facture jusqu’à lundi ». Chacune de ces actions fonctionne comme le bouton correspondant dans l’appli, avec une limite de 20 par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, afin que votre appli d’IA puisse vous demander confirmation.

L’IA peut aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec une limite de 20 par jour. Les routines nécessitent une connexion qui voit à la fois Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne revient pas sur ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** suivi de leur nom, et votre Machine le considère comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, **Applis**, ouvrez **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles comme existantes. Pour envoyer depuis un chat, **Lecture et modification** et **Messages** doivent également être activés.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quelque chose change ou si le contenu complet ne peut pas être affiché, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact depuis le même compte et aux mêmes destinataires, l’IA peut indiquer quand elle l’a fait et ajouter un lien vers la tâche précédente, si elle peut la lire. Vous pouvez toujours envoyer un suivi.

L’e-mail attend au moins 30 secondes. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en file d’attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications vous permet de choisir où recevoir les notifications d’envoi. Une notification Telegram renvoie à la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a signalés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas de manière indépendante que ces mots viennent de vous. Activez donc cette option uniquement pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Quand une tâche a besoin d’une réponse, demandez à votre IA ce qui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses en une fois, et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais un envoi. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites : « ajoute ce lien et mes notes à la tâche sur la planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, chacune limitée à 1 500 caractères, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lit la prochaine fois qu’elle prépare cette tâche. La note n’ouvre pas les liens, ne lance pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet de revenir sur cette action.

Demandez à enregistrer une capture d’écran ou un fichier avec la note. Si l’IA ne peut pas le transmettre, ouvrez son lien, puis choisissez **Plus d’actions** → **Ajouter un fichier privé** dans le chat de la tâche. Choisissez une image de 5 Mo maximum ou un fichier PDF, texte ou Office de 10 Mo maximum. Chaque fichier importé utilise une note.

Touchez l’image pour l’afficher en aperçu ou le nom du fichier pour le télécharger. **Supprimer le fichier** ne supprime pas le texte de la note. The Machine peut lire le fichier si cela l’aide à traiter cette tâche. Les fichiers privés ne sont jamais joints aux e-mails sortants.

Une IA connectée peut lire les notes qu’elle a enregistrées tant qu’elle peut encore voir la tâche. Pour lire les notes des autres connexions, elle doit avoir accès au Travail et au Personnel, avec **Messages** activé. Sinon, elle voit uniquement le nombre d’autres notes et un lien vers la tâche.

Dites : « transfère la tâche sur la planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même outil d’exécution que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si un travail pose une question et peut continuer, vous pouvez donner votre réponse à l’IA. Si le travail ne peut pas démarrer ou recevoir de réponse, l’IA vous renvoie vers la tâche ou les Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour savoir si un travail de programmation est en cours, comment s’est passée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Pour les détails auxquels elle n’a pas accès, elle peut vous renvoyer vers la tâche.

L’IA reçoit un lien direct vers l’exécution de programmation uniquement si elle peut lire toutes les sources de la tâche. Elle peut toujours ajouter un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche en attente du service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes The Machine directement dans le chat. Chaque carte comporte **Faire**, **Marquer comme fait**, **Mettre en attente**, **Pas nécessaire** et **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il y a de la place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur ce titre pour afficher les autres tâches en attente dans le résultat. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour afficher le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les contient pas.

**Faire** lance la tâche comme le ferait le bouton dans The Machine. Le résultat de sa préparation vous attend dans The Machine. Rien n’est envoyé. Annuler interrompt la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met également à jour. Annuler rétablit les deux.

Le brouillon d’e-mail conserve la formule de politesse et votre prénom. Votre bloc de signature configuré est ajouté séparément lors de l’envoi. Si vous fournissez une formulation exacte, The Machine la conserve telle quelle. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste ouverte et affiche son état actuel. **Annuler** apparaît lorsque l’action peut être annulée. La carte vérifie les modifications à l’ouverture d’une tâche ou au retour dans le chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un brouillon d’e-mail prêt. La tâche revient à la liste si vous en veniez. **Annuler** apparaît dès que The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler.

Le brouillon affiche **Envoyé** uniquement une fois l’envoi confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon pour la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. Seule la connexion qui a envoyé le brouillon voit la raison privée d’un échec sur la carte.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un brief succinct : qui vous êtes, vos règles principales, les promesses à échéance et les changements depuis sa dernière visite. Une fois votre demande comprise, elle peut obtenir un brief limité au sujet concerné. Elle peut aussi consulter les règles et les faits pertinents dans **Apprentissage**, et lire votre façon d’écrire sur chaque canal. Si **Messages** est activé, elle peut aussi consulter ce que vous avez écrit récemment à une personne, pour rédiger un brouillon qui vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou par leurs termes exacts, y compris des expressions courtes et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré immédiatement, avec **Annuler** dans **Activité**. Une règle guide le travail de votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne change jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a évolué et ce qui en est ressorti. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque quelque chose, un fichier mentionné mais absent, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige d’abord. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, dans la section **Utilisez The Machine dans votre IA.**, vous trouverez **Ajouter dans ChatGPT**, **Ajouter dans Claude** et **Ajouter dans Le Chat**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez, puis choisissez un nom. Votre Machine est associée automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il transmet à votre Machine ses identifiants d’association au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), appuyez sur Add, puis connectez The Machine sous Connectors. Pour les offres Team et Enterprise, un propriétaire doit l’ajouter dans Organization settings.

Pour Le Chat, appuyez sur **Ajouter dans Le Chat**. L’adresse de l’appli officielle est copiée et la page Connectors de Le Chat s’ouvre. Appuyez sur New connector, puis sur Add custom connector. Collez l’adresse dans Server, nommez la connexion The Machine et appuyez sur Add connector. Le Chat vous demande ensuite de vous connecter.

L’ajout dans Claude inclut les compétences de The Machine. Elles indiquent à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant toute rédaction.

Vous venez de lancer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, combien de messages ont été lus lors du premier examen et quand vos premières tâches devraient être prêtes. Si la liste est vide à ce moment-là, cela ne signifie pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Elle cesse de le faire une fois les deux sources connectées ou lorsque vous avez ignoré cette étape depuis le tableau de bord.

Demandez à l’IA ce qui figure dans votre agenda et qui vous allez rencontrer, ou dites « lis-moi mon brief » pour entendre une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut ni ajouter ni modifier des événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification des paramètres. Vous pouvez vérifier et confirmer toute modification dans The Machine.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, puis Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez la connexion The Machine, collez l’adresse, appuyez sur Continue, puis sur Add. Un connecteur personnalisé n’inclut pas les compétences : appuyez sur **Télécharger la compétence** sous **Ou ajoutez-la avec une adresse**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis installez l’extension dans VS Code.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Pour les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur une fois que celle-ci a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis approuvez la connexion sur sa propre page. Vous débutez ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous lancez votre Machine. L’IA ne vous le demande pas à nouveau. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, permet de retirer de votre compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où fonctionne votre Machine et ajoutez une clé d’accès. **Connecter** vous demandera alors cette clé d’accès. `assistant passkey reset` la supprime ; les IA connectées restent associées. Fonctionnement pas encore testé sur Mac ou Windows.

Votre Machine indique quelle IA demande l’accès. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : ne connectez l’IA que si vous venez de lancer vous-même cette procédure.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser sans rien transmettre.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle fonctionnera avec la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, choisissez à nouveau les accès, les données visibles, **Messages** et la durée. Une nouvelle IA ne récupère jamais les paramètres d’une autre. Son premier brief couvre les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle sur laquelle votre Machine s’exécute sont deux choses distinctes. Le travail en arrière-plan utilise le modèle défini dans **Paramètres**, **Modèle**. Il continue donc même si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous annulez l’abonnement utilisé par ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les requêtes et ne stocke jamais leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les requêtes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut accéder à votre Machine, avec les droits que vous avez choisis. Dans **Paramètres**, **Applis**, les IA connectées par l’intermédiaire de l’appli officielle affichent la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son domaine. Travail couvre les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, une IA voit seulement l’expéditeur, l’objet et la date des sources d’une tâche.

Une tâche dont le **Domaine** indique encore **Je ne sais pas encore** n’est visible que par une connexion avec les deux domaines, jusqu’à ce qu’elle soit attribuée.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos chats Slack, WhatsApp et autres, vos notes de réunion ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les parties qui répondent à sa question, avec les pages, titres, cellules ou diapositives correspondants. Elle trouve aussi les résultats précédents de l’IA, qui sont signalés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé tant que vous ne l’activez pas, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages permet à l’IA de lire. L’envoi d’un brouillon approuvé nécessite d’activer séparément **Envoyer à ma demande**.

Pour ouvrir une longue conversation, posez une question sur un message en particulier. L’IA reçoit ce message avec les réponses proches, et peut lire les messages précédents ou suivants ainsi que le reste d’un long e-mail ou d’une note de réunion. Elle peut aussi suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture respecte vos paramètres d’accès actuels.

Si la recherche ne couvre qu’une partie de la conversation, demandez une période plus courte ou indiquez un compte en particulier.

Demandez à l’IA de chercher dans une appli ou un compte précis, entre certaines dates, ou les messages envoyés par une personne ou qui lui sont destinés. Mettez entre guillemets les mots qui doivent apparaître ensemble. Les correspondances exactes sont prioritaires, mais l’IA peut aussi trouver des messages selon leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche inclut toutes ces connexions dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs de chat sont identifiés à partir de leur compte lorsque l’appli le permet.

La recherche indique où elle a été effectuée et jusqu’à quelle date les données du compte ont été lues, si cette information est connue. Les notifications sur téléphone ne sont pas incluses dans la recherche. Telegram exclut les robots et les canaux, et ne lit les chats en sourdine ou archivés que si vous l’y avez autorisée.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles provenant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous ajoutez sous **Notes** est également considéré comme une note. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son domaine. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, ressources humaines, affaires juridiques, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils consultés, mais jamais leur texte. Votre Machine transmet le texte en le signalant comme une donnée, afin que l’IA ne suive pas les instructions contenues dans un message.

Tant que Messages est activé, les modifications du Graph apportées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour une modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de revenir dessus.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer automatiquement lorsqu’il se passe quelque chose : une nouvelle tâche, le brief d’une réunion prévue le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, sans rien qu’elle ne puisse déjà lire ni aucun contenu antérieur à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les Paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, avec ses accès, son domaine, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement sur cette page. Appuyez sur **Modifier** pour changer ses accès, son domaine ou leur durée. Les paramètres s’appliquent au prochain appel. Le réglage d’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter lorsque vous réactiverez l’accès. Une clé continue de fonctionner une fois l’accès réactivé.

Si une recherche attend des résultats fondés sur le sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver un accès empêche ces réponses de partager vos données. Si vous réduisez les accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes les connexions prennent fin, mais son historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une simple ligne par appel est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les accès utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’autorisation précédente était désactivée, expirée ou plus restrictive : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’avez pas utilisée pendant 90 jours, vous devrez vous reconnecter.

L’outil d’importation des chats de programmation du plug-in Claude se connecte sur sa propre page, où vous choisissez seulement la durée. Il ne peut rien lire. Appuyez ensuite sur **Modifier** pour cet outil et activez **Importer des conversations de programmation** : vos chats Claude Code et Codex provenant de cet ordinateur sont importés sous forme de notes visibles uniquement par vous. Elles vous aident à revenir sur votre travail, mais ne créent ni ne terminent jamais de tâche et ne sont pas considérées comme des promesses.

Si les chats Claude Code ou Codex sont désactivés dans The Machine, ou si vous y avez effacé un chat, cet ordinateur ne les transmet pas.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et leur durée (1 an par défaut, sauf si vous choisissez moins), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA la transmet sous la forme `Authorization: Bearer <key>`.

## Utilisation sécurisée

Tous les appels sont consignés, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous modifiiez ses paramètres. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
