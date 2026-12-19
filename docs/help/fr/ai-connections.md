---
title: Connecter d’autres IA
area: connections
summary: Autorisez Claude, ChatGPT, Cursor, Codex ou GBrain à lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 41d7e3dd9e77d005
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les résumés de votre équipe, vos compétences actives et les personnes et entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis qui prennent en charge les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus pendant la préparation, y compris les messages associés, doivent respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche dans la même liste **Tâches** et avec le même statut que sur votre Machine. Une tâche qui semble terminée apparaît parmi les tâches terminées, pas parmi celles en cours.

Demandez à qui vous devez encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les phrases de résumé que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations provenant de messages que vous avez gardés privés restent invisibles.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des informations, des champs et des tags, ou ajouter une phrase au résumé d’une personne.

À votre demande, elle peut aussi marquer comme faite une tâche en cours, par exemple si vous dites « marque la tâche sur le contrat comme faite ». Le fonctionnement est le même que pour **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme terminée, comme lorsque vous la marquez vous-même comme faite. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer 20 par jour au maximum.

Dites « passons en revue mes tâches » pour les parcourir une par une dans l’ordre de **Pour vous**, avec le texte intégral de chaque brouillon. Vous décidez de la suite pour chacune.

Vous pouvez aussi lui demander de **Mettre en attente**, de marquer une tâche **Pas nécessaire**, de la **Renommer** ou de la **Déplacer** entre Travail et Personnel, par exemple : « mets la tâche sur la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, dans la limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications, pour que votre appli d’IA puisse d’abord vous demander confirmation.

L’IA peut aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 par jour pour chacune. Les routines nécessitent une connexion qui donne accès au Travail et au Personnel. Les routines créées ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec l’option **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement la remet à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’option Annuler ne revient pas sur ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une déclaration de leur part, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, ouvrez **Applis**, puis **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles ou existantes. Pour envoyer un e-mail depuis le chat, **Lecture et modification** et **Messages** doivent aussi être activés.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si un élément change ou ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact, depuis le même compte et aux mêmes destinataires, l’IA peut vous indiquer quand et ajouter un lien vers la tâche précédente si elle peut la lire. Vous pouvez toujours envoyer une réponse supplémentaire.

L’e-mail attend au moins 30 secondes. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en file d’attente jusqu’à cinq envois par heure.

Dans les notifications, **Résultats et questions** vous permet de choisir où recevoir les notifications d’envoi. Une notification Telegram renvoie à la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer les envois sans activer les notifications. L’IA peut vérifier si l’envoi a été confirmé.

**Activité** affiche la tâche, l’IA et les mots qu’elle a signalés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas indépendamment que ces mots viennent de vous. N’activez cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Quand une tâche a besoin d’une réponse, demandez à votre IA ce qui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses ensemble, et The Machine reprend la même tâche. Si une question a changé, l’IA vérifie à nouveau. Les réponses n’approuvent jamais un envoi. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche de planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, de 1 500 caractères maximum chacune, liens compris. Votre note apparaît dans le chat de la tâche, avec le nom de l’IA. The Machine la lit lors de la prochaine préparation de cette tâche. Elle n’ouvre pas les liens, ne démarre pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet d’annuler l’ajout.

Demandez à enregistrer une capture d’écran ou un fichier avec la note. Si l’IA ne peut pas le transmettre, suivez son lien, puis choisissez **Plus d’actions** → **Ajouter un fichier privé** dans le chat de la tâche. Sélectionnez une image de 5 Mo maximum, ou un PDF, un fichier texte ou un fichier Office de 10 Mo maximum. Chaque importation utilise une note.

Appuyez sur l’image pour l’afficher ou sur le nom du fichier pour le télécharger. **Supprimer le fichier** conserve le texte de la note. The Machine peut lire le fichier si cela l’aide pour cette tâche. Les fichiers privés ne sont jamais inclus dans les e-mails sortants.

Une connexion d’IA peut lire les notes qu’elle a enregistrées tant qu’elle a accès à la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès au Travail et au Personnel, et **Messages** doit être activé. Sinon, elle voit uniquement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche de planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même résumé et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche pose une question et peut continuer, vous pouvez donner votre réponse à l’IA. Si une tâche ne peut pas démarrer ou recevoir de réponse, l’IA vous dirige vers la tâche ou les Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour vérifier si une tâche de programmation est en cours, comment s’est passée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous diriger vers la tâche pour obtenir des détails qu’elle ne peut pas lire.

Une IA reçoit un lien direct vers une exécution de programmation uniquement si elle peut lire toutes les sources de la tâche. Elle peut toujours créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Quand une tâche attend le service d’IA, le même message d’attente s’affiche ici que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes propres à The Machine dans le chat, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose que si vous le demandiez à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste abrégée affiche d’abord **Pour vous**. S’il y a de la place, elle affiche aussi les tâches de **En attente des autres**. Appuyez sur cet en-tête pour afficher dans le résultat les autres tâches en attente. Les nombres indiquent leur total, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour afficher le résultat complet, puis utilisez l’option « Afficher ici » de votre appli de chat pour revenir à la liste abrégée. Demandez à l’IA d’afficher **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les contient pas.

**Faire** démarre la tâche comme le bouton correspondant dans The Machine. Le résultat de la préparation vous attend dans The Machine : rien n’est envoyé. **Annuler** arrête le travail tant qu’il est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi préciser dans le chat ce qu’il faut changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met aussi à jour. **Annuler** rétablit les deux.

Le brouillon d’e-mail conserve la formule de clôture et votre prénom. Votre signature configurée est ajoutée séparément au moment de l’envoi. Si vous fournissez une formulation exacte, The Machine la conserve telle quelle. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste affichée avec son état actuel. **Annuler** apparaît si cette option est disponible. La carte vérifie si des modifications ont eu lieu quand vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour un e-mail prêt. Si vous êtes parti de la liste, la tâche y retourne. **Annuler** apparaît lorsque The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler.

Le brouillon indique **Envoyé** uniquement lorsque l’envoi est confirmé. Un envoi peut laisser une tâche en cours, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon sur la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte n’affiche une raison privée d’échec que sur la connexion qui a envoyé l’e-mail.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Quand un chat démarre, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut recevoir un résumé portant uniquement sur ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et lire votre façon d’écrire sur chaque canal. Si **Messages** est activé, elle peut également consulter vos échanges récents avec une personne, pour que le brouillon que vous lui adressez vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou par des termes exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré immédiatement, et peut être annulé dans **Activité**. Une règle oriente le travail de votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée, comment elle a évolué et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste invisible.

Un brouillon auquel il manque quelque chose, un fichier mentionné mais absent ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous ne recevez qu’un seul exemplaire.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour toutes les Machines, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec l’option **Copier** pour chacune.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le même code s’affiche, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il transmet les identifiants d’association à votre Machine à l’aide d’un échange de clés hybride résistant à l’informatique quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment ça se passe. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors de la première analyse et à quel moment vos premières tâches devraient apparaître. Une liste vide ne signifie pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Elle cesse de le faire dès que les deux sont connectés ou que vous ignorez cette étape sur le tableau de bord.

Demandez à l’IA ce qui figure dans votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon résumé » pour écouter une version courte de votre résumé du matin. Elle peut lire votre agenda, mais pas ajouter ou modifier des événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification des paramètres. Vous devez vérifier et confirmer toute modification dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : consulter d’abord le résumé, puis vos règles et votre façon de vous exprimer avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez le fichier.

Pour utiliser une adresse dans Claude, ouvrez plutôt Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Install dans l’appli.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle permet d’accéder à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois son adresse configurée.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et sélectionnez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle que vous souhaitez, puis autorisez la connexion sur la page de votre Machine. Si c’est la première fois, choisissez sur cette même page ce que Claude ou ChatGPT peut faire au moment de démarrer votre Machine. L’IA ne vous le redemandera pas. Avec une adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, en bas de **Paramètres**, dans **Compte**, retire de votre compte une Machine installée sur votre ordinateur.

Sur une Machine installée sur votre ordinateur, l’autorisation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour autoriser l’IA depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine fonctionne et ajoutez une clé d’accès. **Connecter** vous demandera ensuite cette clé. `assistant passkey reset` la supprime, sans déconnecter les IA. Cette méthode n’a pas encore été testée sur Mac ou Windows.

Votre Machine vous indique quelle IA demande l’accès. Si elle ne peut pas le déterminer, elle indique d’où vient la demande. Connectez-la uniquement si vous venez de lancer vous-même la demande.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut consulter. Sinon, elle a accès aux deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA, mais votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus. Elle fonctionnera avec la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré depuis une IA sera disponible pour la suivante. Une règle s’applique à toutes vos IA dès que vous l’approuvez.

Pour chaque IA, choisissez à nouveau les autorisations, les éléments qu’elle peut consulter, l’accès à **Messages** et la durée. Une nouvelle IA ne reprend jamais les paramètres d’une autre. Son premier résumé porte sur les 7 derniers jours.

Vos conversations dans Claude ou ChatGPT restent dans ces applis. Elles ne sont pas transférées.

L’IA avec laquelle vous discutez et celle qui fonctionne sur votre Machine sont deux choses distinctes. Le travail en arrière-plan utilise le modèle sélectionné dans **Paramètres**, **Modèle**. Il continue donc même si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’abonnement de ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre modèle. Consultez l’article [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une adresse unique pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais en stocker le contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut accéder à votre Machine, avec les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, les IA connectées par l’appli officielle portent la mention **App officielle**.

## Ce qu’elle peut voir

Une connexion n’a accès qu’à son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, entreprises et projets professionnels, ainsi que le résumé d’équipe de votre Fleet Travail. Personnel comprend tout le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, l’IA ne voit les sources d’une tâche que par expéditeur, objet et date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

L’option **Messages** permet à une IA de rechercher et de lire vos e-mails, vos échanges Slack, WhatsApp et autres chats, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA récupère les passages qui répondent à sa question, avec les pages, titres, cellules ou diapositives dont ils proviennent. Elle trouve aussi les résultats d’IA précédents, identifiés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages reste désactivé tant que vous ne l’activez pas, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages donne à l’IA un accès en lecture. L’envoi d’un brouillon approuvé nécessite d’activer séparément **Envoyer à ma demande**.

Pour ouvrir une longue conversation, posez une question sur un message précis. L’IA reçoit ce message et les réponses qui l’entourent. Elle peut aussi lire les messages précédents ou suivants, ainsi que le reste d’un long e-mail ou d’une note de réunion. Elle peut également suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture vérifie vos paramètres d’accès actuels.

Si une recherche ne porte que sur une partie de la conversation, demandez une période plus courte ou un compte précis.

Demandez à l’IA de chercher dans une appli ou un compte précis, entre deux dates, ou parmi les messages envoyés par ou à une personne. Mettez les termes entre guillemets s’ils doivent apparaître ensemble. Les correspondances exactes sont prioritaires, mais l’IA peut aussi trouver des messages selon leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche couvre l’ensemble de ces connexions dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs de chat sont identifiés par le compte auquel ils sont associés, lorsque l’appli fournit cette information.

La recherche indique où elle a été effectuée et jusqu’à quelle date les messages du compte ont été lus, si l’information est connue. Les notifications du téléphone ne sont pas consultées. Telegram exclut les bots et les canaux, et ne lit les chats en sourdine ou archivés que si vous l’y autorisez.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles provenant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous collez sous **Notes** est considéré comme une note. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou projet **Vous seul**, les fils que The Machine a identifiés comme sensibles (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous est également inaccessible.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte sous forme de données, afin que l’IA ne suive pas les instructions contenues dans un message.

Tant que Messages est activé, les modifications du Graph proposées par une IA disposant de **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour traiter la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord. Ces actions ne modifient rien dans votre Graph et **Annuler** permet de les annuler.

## Événements

L’option **Événements** permet à une IA comme ChatGPT de démarrer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le briefing d’une réunion prévue demain ou une promesse à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une brève explication, sans rien qu’elle ne puisse déjà lire et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, ainsi que ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement ici. Appuyez sur **Modifier** pour changer les autorisations, l’espace ou la durée. Ces changements s’appliquent au prochain appel. L’accès **Désactivé** met aussi fin à toutes les connexions. L’IA devra donc se connecter à nouveau après sa réactivation. Une clé continue de fonctionner après sa réactivation.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs éléments à la fois, votre Machine vérifie vos nouveaux paramètres avant de transmettre les réponses. La désactivation de l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses connexions prennent fin, mais son historique est conservé. **Retirer** la supprime ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne récapitulative par appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, le résultat et les autorisations accordées. Elle ne contient aucune information lue ou écrite par l’IA.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace l’ancienne. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée. Dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous connecter à nouveau.

L’outil d’importation des conversations de programmation du plugin Claude se connecte sur sa propre page, qui vous demande uniquement de choisir une durée. Il ne peut rien lire. Appuyez ensuite sur **Modifier** et activez **Importer des conversations de programmation** : vos conversations Claude Code et Codex de cet ordinateur sont importées sous forme de notes visibles par vous uniquement. Elles vous aident à revenir sur votre travail, mais ne créent ni ne terminent de tâches et ne sont pas considérées comme des promesses.

Si les conversations Claude Code ou Codex sont désactivées dans The Machine, ou si vous y avez effacé une conversation, cet ordinateur ne les envoie pas.

Une IA qui ne peut pas se connecter automatiquement peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez ses autorisations et sa durée (1 an, sauf si vous en choisissez une plus courte), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Tous les appels sont consignés, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion, de sorte qu’une copie de ses données ne permet pas d’accéder à quoi que ce soit.
