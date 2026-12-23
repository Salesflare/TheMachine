---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: df1707766022fd68
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de répertorier vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus lors de la préparation, y compris les messages associés, doivent respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche dans la même liste **Tâches** et avec le même statut que vous. Celles qui semblent terminées figurent parmi les tâches faites, pas parmi celles en cours.

Demandez à qui vous devez encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne et l’IA voit les faits et les lignes de résumé que vous avez écrites, ainsi que les promesses sur la page de cette personne.

Avec **Messages** activé, elle voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Tout ce qui repose sur un message que vous avez gardé privé reste caché.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs ou des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer comme faite une tâche en cours, par exemple si vous dites « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient également comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou si un envoi est programmé. Elle peut en marquer au maximum 20 par jour.

Dites « passons en revue mes tâches » pour les examiner une par une, dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous choisissez quoi faire de chacune.

C’est aussi possible pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, à votre demande : « mets en attente la tâche sur la facture jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec un maximum de 20 par jour. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications. Votre appli d’IA peut donc vous demander de confirmer d’abord.

L’IA peut aussi marquer une promesse comme faite ou comme non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec un maximum de 20 par jour. Les routines nécessitent une connexion qui donne accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit son ancien titre, et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’action Annuler ne peut pas effacer ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime et ne partage jamais de fiches. Ce qu’elle enregistre est marqué **IA :** avec son nom, et votre Machine le traite comme une affirmation de sa part, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt à partir lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, **Applis**, ouvrez **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles ou existantes. Pour envoyer un e-mail depuis le chat, il faut aussi activer **Lecture et modification** et **Messages**.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version précise au cours des 30 dernières minutes. Si quelque chose change ou ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail précis depuis le même compte et aux mêmes destinataires, l’IA peut indiquer quand elle l’a envoyé et créer un lien vers la tâche précédente, si elle peut la lire. Vous pouvez toujours envoyer un message de suivi.

L’e-mail attend au moins 30 secondes avant d’être envoyé. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

L’option **Résultats et questions** dans Notifications détermine où vous recevez une notification pour chaque envoi. Une notification Telegram contient un lien vers la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer les envois même si les notifications sont désactivées. L’IA peut vérifier si l’envoi a été confirmé.

**Activité** affiche la tâche, l’IA et les mots qu’elle a rapportés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas indépendamment que ces mots viennent de vous. N’activez cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Quand une tâche a besoin d’une réponse, demandez à votre IA ce qui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses en une fois, et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais ce qui doit être envoyé. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche sur la planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, chacune pouvant contenir jusqu’à 1 500 caractères, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lit lors de la prochaine préparation de cette tâche. Elle n’ouvre pas les liens, ne lance pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** annule l’ajout.

Demandez à enregistrer une capture d’écran ou un fichier avec la note. Si l’IA ne peut pas le transmettre, suivez son lien et choisissez **Plus d’actions** → **Ajouter un fichier privé** dans le chat de la tâche. Choisissez une image de 5 Mo maximum ou un fichier PDF, texte ou Office de 10 Mo maximum. Chaque fichier importé utilise une note.

Appuyez sur l’image pour l’afficher ou sur le nom du fichier pour le télécharger. **Supprimer le fichier** conserve le texte de la note. The Machine peut lire le fichier si cela l’aide pour cette tâche. Les fichiers privés ne sont jamais joints aux e-mails sortants.

Une IA connectée peut lire les notes qu’elle a enregistrées tant qu’elle a accès à la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès au Travail et au Personnel et **Messages** doit être activé. Sinon, elle voit seulement le nombre de notes ajoutées par les autres et un lien vers la tâche.

Dites « transfère la tâche sur la planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même runner que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche pose une question et peut continuer, vous pouvez transmettre votre réponse à l’IA. Si une tâche ne peut pas démarrer ou recevoir de réponse, l’IA vous dirige vers la tâche ou vers Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour savoir si une tâche de programmation est en cours, comment s’est déroulée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous diriger vers la tâche pour les détails qu’elle ne peut pas lire.

Une IA n’obtient un lien direct vers une exécution de programmation que si elle peut lire toutes les sources de la tâche. Elle peut toujours créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche en attente de son service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes propres à The Machine dans le chat, avec les options **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** pour chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose que si vous le demandez à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité** avec l’option **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il reste de la place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur ce titre pour voir dans le résultat les autres tâches en attente. Le nombre indique combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour afficher le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches si elles n’apparaissent pas dans le résultat.

**Faire** démarre la tâche comme le ferait le bouton dans The Machine. Ce que The Machine prépare vous attend dans l’appli. Rien n’est envoyé. L’option Annuler arrête le travail tant qu’il est en cours.

Pour un brouillon d’e-mail prêt à envoyer, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut modifier. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met aussi à jour. L’option Annuler rétablit les deux.

Le brouillon d’e-mail conserve sa formule de politesse et votre prénom. Votre bloc de signature configuré est ajouté séparément lors de l’envoi. Si vous indiquez le texte exact, The Machine le conserve tel que vous l’avez écrit. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste affichée avec son état actuel. **Annuler** apparaît quand cette option est disponible. La carte vérifie si des modifications ont été apportées lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un brouillon d’e-mail prêt à partir. Si vous êtes venu depuis une liste, la tâche y retourne. **Annuler** apparaît lorsque The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie si vous avez encore le temps d’annuler.

Le brouillon affiche **Envoyé** uniquement lorsque l’envoi est confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon dans la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte n’affiche une raison d’échec privée que dans la connexion qui a envoyé l’e-mail.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé sur ce sujet uniquement. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et lire votre façon d’écrire dans chaque canal. Avec **Messages** activé, elle peut aussi consulter ce que vous avez écrit récemment à quelqu’un, pour que le brouillon que vous lui adressez vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou par des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré immédiatement, avec l’option **Annuler** dans **Activité**. Une règle guide le travail de votre Machine. Elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander l’origine d’une tâche : pourquoi elle a été créée, comment elle a changé et ce qui en est ressorti. Avec **Messages** activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste caché.

Un brouillon qui contient des éléments à remplir, un fichier mentionné mais manquant, ou uniquement votre propre adresse comme destinataire est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous ne recevez qu’un seul exemplaire.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, dans **Utilisez The Machine dans votre IA.**, vous trouverez **Ajouter dans ChatGPT**, **Ajouter dans Claude** et **Ajouter dans Le Chat**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec l’option **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre. Vérifiez que le code affiché est le même, confirmez, puis choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine ses identifiants d’association à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite elle-même son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), appuyez sur Add, puis connectez The Machine sous Connectors. Dans les offres Team et Enterprise, un propriétaire l’ajoute dans Organization settings.

Pour Le Chat, appuyez sur **Ajouter dans Le Chat**. L’adresse de l’appli officielle est copiée et la page Connectors de Le Chat s’ouvre. Appuyez sur New connector, puis Add custom connector. Collez l’adresse sous Server, nommez le connecteur The Machine, puis appuyez sur Add connector. Le Chat vous demande ensuite de vous connecter.

L’ajout de The Machine dans Claude inclut ses compétences. Elles indiquent à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, combien de messages ont été lus lors du premier examen et quand vos premières tâches devraient apparaître. Si la liste est vide, cela ne signifie pas encore que vous n’avez rien à faire.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Une fois les deux services connectés, ou si vous avez ignoré cette étape sur le tableau de bord, elle n’en parle plus.

Demandez à l’IA ce qui figure dans votre agenda et qui vous allez rencontrer, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier des événements.

Demandez à l’IA quelles sources sont connectées ou de vous donner un lien pour en ajouter une. Elle peut aussi proposer une routine ou une modification des paramètres. Vous examinez et confirmez chaque modification dans The Machine.

Pour utiliser une adresse dans Claude, ouvrez plutôt Customize, puis Connectors, appuyez sur + Add, puis Add custom connector. Nommez le connecteur The Machine, collez l’adresse, appuyez sur Continue, puis sur Add. Un connecteur personnalisé n’inclut pas les compétences : appuyez sur **Télécharger la compétence** sous **Ou ajoutez-la avec une adresse**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis installez l’extension.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Dans les offres Business et Enterprise, un administrateur devra peut-être l’autoriser d’abord.

L’appli officielle accède à une Machine hébergée et à une Machine installée sur votre propre ordinateur, une fois que celle-ci a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez-en une, puis autorisez la connexion sur la page de votre Machine. Si vous n’avez encore jamais utilisé l’appli, choisissez sur la même page ce que Claude ou ChatGPT peut faire au démarrage de votre Machine. L’IA ne vous le demandera plus. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, au bas de **Paramètres**, **Compte**, retire du compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’autorisation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour autoriser la connexion depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où tourne votre Machine et ajoutez une clé d’accès. **Connecter** vous demande alors cette clé. `assistant passkey reset` la supprime. Les IA connectées restent associées. Cette fonctionnalité n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine indique quelle IA demande l’accès. Si elle ne peut pas l’identifier, elle indique d’où vient la demande. N’autorisez la connexion que si vous venez de la lancer vous-même.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine, elle, reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué plus haut, et elle fonctionnera avec la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré depuis une IA sera disponible pour la suivante. Une règle s’applique à toutes vos IA dès que vous l’approuvez.

Pour chaque IA, choisissez de nouveau les accès, les éléments visibles, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais les réglages d’une autre. Son premier brief porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous chattez et celle que votre Machine utilise sont deux choses distinctes. Les tâches exécutées en arrière-plan utilisent le modèle défini dans **Paramètres**, **Modèle**. Elles continuent donc même si vous retirez une IA sous **Paramètres**, **Applis**. Si vous résiliez l’offre associée à ce modèle, les tâches en arrière-plan sont mises en pause jusqu’à ce que vous vous connectiez à un autre modèle. Consultez l’article [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais en stocker le contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut accéder à votre Machine, et uniquement avec les droits que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, vos contacts professionnels, vos entreprises, vos projets et le brief d’équipe de votre Fleet Travail. Personnel comprend tout le reste. Le contenu des messages reste sur votre Machine tant que vous n’activez pas **Messages**. Sans cette option, une IA ne voit les sources d’une tâche que par l’expéditeur, l’objet et la date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais communiquées à une IA externe.

## Messages

L’option **Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et d’autres chats, vos notes de réunion, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, ou un fichier PDF ou Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, ainsi que la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats d’IA précédents, indiqués comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages autorise l’IA à lire. Pour envoyer un brouillon approuvé, il faut activer l’option distincte **Envoyer à ma demande**.

Pour consulter une longue conversation, posez une question sur un message précis. L’IA reçoit ce message et les réponses qui l’entourent. Elle peut aussi lire les messages précédents ou suivants et le reste d’un long e-mail ou d’une note de réunion. Elle peut également suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture tient compte de vos paramètres d’accès actuels.

Si la recherche ne porte que sur une partie de la conversation, demandez une période plus courte ou précisez le compte concerné.

Demandez à l’IA de chercher dans une appli ou un compte précis, entre certaines dates, ou parmi les messages envoyés par une personne ou qui lui sont destinés. Mettez entre guillemets les mots qui doivent apparaître ensemble. Les correspondances exactes apparaissent avant les résultats moins précis. L’IA peut aussi trouver des messages selon leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche inclut toutes ces connexions dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Dans les chats, les expéditeurs sont reconnus par l’identité de leur compte si l’appli la fournit.

Les résultats de recherche indiquent où l’IA a cherché et jusqu’à quelle date le compte a été lu, si cette information est connue. Les notifications de téléphone ne sont pas recherchées. Telegram exclut les bots et les canaux, et ne lit les chats mis en sourdine ou archivés que si vous l’avez autorisé.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles écrites par The Machine et celles de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Ce que vous saisissez sous **Notes** est aussi considéré comme une note. Une transcription n’est jamais envoyée, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte comme donnée. L’IA ne doit donc pas suivre les instructions écrites dans un message.

Lorsque Messages est activé, les modifications du Graph par une IA **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph, et l’option **Annuler** permet de les annuler.

## Événements

Les **Événements** permettent à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le brief d’une réunion prévue pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une courte explication, rien qu’elle ne puisse déjà lire et jamais d’informations antérieures à l’événement.

L’IA ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité** avec l’option **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans Paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, avec ses accès, son espace, sa date d’expiration et sa dernière utilisation. L’option **Messages** s’active et se désactive au même endroit. Appuyez sur **Modifier** pour changer ses accès, son espace ou la durée de connexion. Le prochain appel utilisera ces paramètres. L’accès **Désactivé** met aussi fin à toutes les sessions : l’IA devra donc se reconnecter lorsque vous réactiverez l’accès. Une clé reste fonctionnelle une fois l’accès réactivé.

Si une recherche attend des résultats basés sur le sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous restreignez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses sessions prennent fin, mais son historique est conservé. **Retirer** supprime l’IA et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne sommaire par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, le résultat et les accès utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous reconnectez la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée. Dans ce cas, la session prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si elle n’est pas utilisée pendant 90 jours, vous devrez vous reconnecter.

L’outil d’importation des chats de programmation du plugin Claude se connecte depuis sa propre page, qui vous demande uniquement de choisir une durée. Il ne peut rien lire. Appuyez ensuite sur **Modifier** pour cet outil et activez **Importer des conversations de programmation** : vos chats Claude Code et Codex de cet ordinateur sont importés sous forme de notes visibles par vous seul. Elles vous aident à revenir sur vos échanges, mais ne créent ni ne ferment jamais de tâche et ne comptent pas comme une promesse.

Si les chats Claude Code ou Codex sont désactivés dans The Machine, ou si vous y avez effacé un chat, cet ordinateur ne l’envoie pas.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, nommez-la, choisissez les accès et la durée (1 an, sauf si vous en choisissez une plus courte), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie comme `Authorization: Bearer <key>`.

## Protéger votre compte

Tous les appels sont consignés, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne permet donc pas d’accéder à votre compte.
