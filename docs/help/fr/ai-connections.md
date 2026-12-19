---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 4827f09f4344dd23
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus lors de la préparation, y compris les messages associés, doivent respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non répertoriées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

Les IA voient chaque tâche dans la liste **Tâches** où elle apparaît, avec son statut actuel : une tâche qui semble terminée apparaît parmi celles qui sont terminées, pas parmi celles qui sont en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, elles voient aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Ce qui repose sur un message que vous avez gardé privé reste masqué.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail, et modifier votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Si vous le demandez, elles peuvent aussi marquer une tâche en cours comme faite, par exemple « marque celle du contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient également comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elles ne peuvent pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou si un envoi est programmé. La limite est de 20 par jour.

Dites « passons en revue mes tâches » pour les parcourir une par une, dans l’ordre **Pour vous**, avec chaque brouillon affiché en entier. Vous choisissez quoi faire pour chacune.

C’est également le cas pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez, par exemple : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli, dans la limite de 20 par type et par jour. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications : votre appli d’IA peut donc vous demander de les confirmer avant.

Elles peuvent aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, dans la limite de 20 par type et par jour. Les routines nécessitent une connexion qui a accès au Travail et au Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage restaure l’ancien titre et annuler un déplacement la remet à son emplacement d’origine. Annuler une promesse la rouvre. Vous pouvez annuler l’action Pas nécessaire pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine considère cela comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, **Applis**, ouvrez **Modifier** pour l’IA connectée, puis activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles ou existantes. Pour envoyer depuis un chat, **Lecture et modification** et **Messages** doivent aussi être activés.

Demandez à l’IA d’afficher ou de lire l’e-mail complet, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quelque chose change ou si l’e-mail ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact depuis le même compte et aux mêmes destinataires, l’IA peut indiquer quand et créer un lien vers la tâche précédente si elle peut la lire. Vous pouvez quand même envoyer une réponse de suivi.

L’e-mail attend au moins 30 secondes. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications détermine où vous recevez une notification pour chaque envoi. Une notification Telegram renvoie à la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a rapportés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas indépendamment que ces mots viennent de vous. N’activez cette option que pour une IA de confiance qui respecte vos instructions.

## Répondre à ses questions

Lorsqu’une tâche nécessite une réponse, demandez à votre IA ce qui manque, puis répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses ensemble et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais un envoi. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche de planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, chacune de 1 500 caractères maximum, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lit la prochaine fois qu’elle prépare cette tâche. Elle n’ouvre pas les liens, ne lance pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet de revenir sur cette action.

Demandez à enregistrer une capture d’écran ou un fichier avec la note. Si l’IA ne peut pas le transmettre, suivez son lien et choisissez **Plus d’actions** → **Ajouter un fichier privé** dans le chat de la tâche. Choisissez une image de 5 Mo maximum, ou un fichier PDF, texte ou Office de 10 Mo maximum. Chaque fichier importé utilise une note.

Touchez l’image pour l’afficher en aperçu ou le nom du fichier pour le télécharger. **Supprimer le fichier** conserve le texte de la note. The Machine peut lire le fichier lorsqu’il est utile pour cette tâche. Les fichiers privés ne sont jamais inclus dans les e-mails sortants.

Une connexion d’IA peut lire les notes qu’elle a enregistrées tant qu’elle a toujours accès à la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès au Travail et au Personnel, avec **Messages** activé. Sinon, elle voit uniquement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche de planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche pose une question et peut continuer, vous pouvez donner votre réponse à l’IA. Si une tâche ne peut pas démarrer ou recevoir de réponse, l’IA vous renvoie vers la tâche ou les Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour savoir si une tâche de programmation est en cours, comment s’est déroulée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous diriger vers la tâche pour obtenir des détails qu’elle ne peut pas lire.

Une IA reçoit un lien direct vers l’exécution du code uniquement si elle peut lire toutes les sources de la tâche. Elle peut toujours créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche en attente de son service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes propres à The Machine dans le chat, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : mêmes limites, et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il reste de la place, elle affiche aussi les tâches de **En attente des autres**. Appuyez sur cet en-tête pour afficher dans le résultat les autres tâches en attente. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour voir le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les incluait pas.

**Faire** lance la tâche comme le bouton correspondant dans The Machine. Le résultat de la préparation vous attend dans The Machine : rien n’est envoyé. Annuler arrête la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut modifier. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met également à jour. Annuler rétablit les deux.

Le brouillon d’e-mail conserve la formule de clôture et votre prénom. Votre bloc de signature configuré est ajouté séparément au moment de l’envoi. Si vous fournissez un texte exact, The Machine le conserve tel quel. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste ouverte et affiche son état actuel. **Annuler** apparaît lorsque cette action est disponible. La carte vérifie les modifications lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un e-mail prêt. Si vous venez d’une liste, la tâche y retourne. **Annuler** apparaît dès que The Machine confirme la période d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler.

Le brouillon indique **Envoyé** uniquement une fois l’envoi confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon sur la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte n’affiche une raison d’échec privée que dans la connexion qui a envoyé l’e-mail.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut obtenir un brief sur ce seul sujet. Elle peut aussi rechercher les règles et les faits pertinents dans **Apprentissage**, et lire votre façon d’écrire sur chaque canal. Avec **Messages** activé, elle peut aussi consulter ce que vous avez écrit récemment à une personne, pour que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou par des termes exacts, y compris des expressions courtes et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Avec **Messages** activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste masqué.

Un brouillon auquel il manque encore quelque chose, un fichier mentionné mais absent, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour être corrigé. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe toute seule, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine ses identifiants d’association à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire l’ajoute dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment cela se passe. Elle vous indique ce qui est connecté, combien de messages le premier examen a lus et à quel moment vos premières tâches devraient apparaître. Une liste encore vide ne signifie pas qu’aucune action ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et vous indique où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Dès que les deux sont connectés, ou que vous avez ignoré cette étape sur le tableau de bord, elle n’en parle plus.

Demandez à l’IA ce qui figure dans votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi proposer une routine ou une modification des paramètres. Vous vérifiez et confirmez chaque modification dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : commencer par le brief, puis consulter vos règles et votre ton avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis ouvrez Personnaliser, Compétences dans Claude et importez-la.

Pour utiliser une adresse dans Claude, ouvrez plutôt Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis installez le connecteur dans VS Code.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plug-in. Avec les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, et à une Machine installée sur votre ordinateur une fois son adresse configurée.

Pour votre adresse privée, ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Créer en tant que plug-in. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur la page de votre Machine. Vous débutez ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous lancez votre Machine, et l’IA ne vous le redemande pas. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, déconnecte à nouveau de votre compte une Machine installée sur votre ordinateur.

Sur une Machine installée sur votre ordinateur, l’autorisation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour autoriser l’accès depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où fonctionne votre Machine et ajoutez une clé d’accès. **Connecter** vous demande alors cette clé d’accès. `assistant passkey reset` la supprime ; les IA connectées restent associées. Cette fonction n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas le déterminer, elle indique d’où vient la demande : ne connectez l’IA que si vous venez de lancer cette opération vous-même.

Choisissez ce qu’elle peut faire, **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir ; sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une autre

Vous pouvez changer d’IA. Votre Machine, elle, reste la même. Utilisez plusieurs IA en même temps ou passez à une autre : connectez-la comme indiqué ci-dessus. Elle fonctionnera avec la même Machine.

Vos tâches, promesses, Graph, routines, sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré depuis une IA est disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, vous choisissez à nouveau le niveau d’accès, ce qu’elle peut voir, si **Messages** est activé et la durée d’accès. Une nouvelle IA ne reprend jamais ces paramètres d’une autre. Son premier brief couvre les 7 jours précédents.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle qui fonctionne sur votre Machine sont deux choses distinctes. Les tâches en arrière-plan utilisent le modèle indiqué dans **Paramètres**, **Modèle**. Elles continuent donc si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous annulez l’abonnement à ce modèle, les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais stocker leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud se contente de transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut y accéder, avec le niveau d’accès choisi. Dans **Paramètres**, **Applis**, une IA connectée via l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut voir

Une connexion ne voit que son périmètre. Travail couvre les tâches et les promesses de vos comptes professionnels, les personnes, entreprises et projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel couvre tout le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages** : dans le cas contraire, une IA ne voit les sources d’une tâche que par leur expéditeur, leur objet et leur date.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et autres chats, vos comptes rendus de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’où ils proviennent. Elle trouve aussi les résultats d’IA antérieurs, clairement indiqués comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. Messages autorise l’IA à lire. L’envoi d’un brouillon approuvé nécessite l’activation distincte de **Envoyer à ma demande**.

Pour ouvrir une longue conversation, posez une question sur un message en particulier. L’IA reçoit ce message avec les réponses voisines, et peut lire les messages précédents ou suivants ainsi que le reste d’un long e-mail ou compte rendu de réunion. Elle peut aussi suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture tient compte de vos paramètres d’accès actuels.

Si une recherche ne couvre qu’une partie de la conversation, demandez une période plus courte ou indiquez un compte en particulier.

Demandez à l’IA de chercher dans une appli ou un compte précis, entre certaines dates, ou des messages envoyés par une personne ou qui lui sont destinés. Mettez entre guillemets les mots qui doivent apparaître ensemble. Les correspondances exactes sont affichées en premier, puis les résultats moins précis. L’IA peut aussi trouver des messages selon leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche inclut tous leurs contenus dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs de chat correspondent à l’identité de leur compte lorsque l’appli la fournit.

La recherche indique où elle a cherché et jusqu’à quand les messages du compte ont été lus, si cette information est connue. Les notifications du téléphone ne sont pas recherchées. Telegram exclut les bots et les canaux, et ne lit les chats muets ou archivés que si vous les avez inclus.

Les comptes rendus de réunion comprennent ceux que vous avez ajoutés à une réunion, ceux rédigés par The Machine et ceux de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous ajoutez sous **Notes** compte comme un compte rendu. Les transcriptions ne sont jamais envoyées, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son périmètre. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils jugés sensibles par The Machine (transactions, RH, questions juridiques, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le texte en l’indiquant comme une donnée, afin que l’IA ne suive pas les instructions rédigées dans un message.

Tant que Messages est activé, les modifications apportées au Graph par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire n’attend pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de revenir dessus.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : nouvelle tâche, brief de réunion pour le lendemain ou promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et un bref motif, rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les Paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA connectée, avec son niveau d’accès, son périmètre, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer son niveau d’accès, son périmètre ou sa durée. Le prochain appel prendra ces paramètres en compte. Désactiver l’accès met aussi fin à toutes les connexions : l’IA devra se reconnecter une fois l’accès réactivé. Une clé continue de fonctionner après sa réactivation.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend la connexion : toutes les sessions prennent fin, mais l’historique est conservé. **Retirer** supprime la connexion et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne récapitulative par appel est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et le niveau d’accès utilisé. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si l’IA était déjà connectée, elle le reste avec le nouveau niveau d’accès, sauf si l’autorisation précédente était désactivée, expirée ou plus restrictive : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez le niveau d’accès et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Tous les appels sont enregistrés, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’y accéder.
