---
title: Connecter d’autres IA
area: connections
summary: Laissez Claude, ChatGPT, Cursor, Codex ou GBrain lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9fb51eeff573057b
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de répertorier vos [compétences](skills.md) ou d’en utiliser une par son nom. Les apps qui prennent en charge les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu pendant la préparation, y compris les messages associés, doit respecter l’accès Travail ou Perso de la connexion.

Les compétences restent sur votre Machine si elles viennent de notes, ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

Les IA voient chaque tâche dans la même liste que celle où elle apparaît pour vous dans **Tâches**, avec le même statut. Une tâche qui semble faite apparaît parmi celles qui sont faites, pas parmi celles qui sont en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez rédigés, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, les IA voient aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée à Travail ou Perso ne voit que cette partie. Les informations tirées d’un message que vous avez gardé privé restent invisibles.

Avec **Lecture et modification**, les IA peuvent aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elles peuvent aussi marquer une tâche en cours comme faite à votre demande, par exemple « marque celle sur le contrat comme faite ». Le fonctionnement est le même qu’avec **Marquer comme fait** dans l’app : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elles ne peuvent pas marquer une tâche comme faite si votre Machine est en train de travailler dessus ou si un envoi est programmé. Elles peuvent en marquer 20 par jour au maximum.

Dites « passons en revue mes tâches » pour les parcourir une par une dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous indiquez quoi faire pour chacune.

C’est aussi possible pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Perso, quand vous le demandez, par exemple : « mets en attente celle sur la facture jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’app, dans la limite de 20 par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, pour que votre app d’IA puisse vous demander confirmation.

Les IA peuvent aussi marquer une promesse comme faite ou comme pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 par jour. Les routines nécessitent une connexion qui donne accès à Travail et Perso. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité** avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’app. Annuler une mise en attente rétablit la tâche, annuler un changement de nom rétablit l’ancien titre et annuler un déplacement la remet à sa place. Annuler une promesse la rouvre. Vous pouvez annuler l’action Pas nécessaire pendant 5 minutes, comme dans l’app.

Comme dans l’app, l’action Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de données. Ce qu’elles enregistrent porte la mention **IA :** suivie de leur nom, et votre Machine traite ces éléments comme leurs déclarations, jamais comme vos instructions.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt à partir lorsque vous le lui demandez.

## Parler dans l’app Claude

Une fois The Machine connectée, lancez une conversation vocale dans l’app Claude et posez des questions comme « Qu’est-ce qui m’attend aujourd’hui ? » ou « De quoi parle ce projet ? ». Claude cherche la réponse dans votre Machine et vous la donne à voix haute, avec votre propre forfait Claude.

Si Claude attend que vous appuyiez sur un bouton avant de chercher une information, autorisez toujours les outils de The Machine dans les paramètres du connecteur de Claude.

## Envoyer à ma demande

Dans **Paramètres**, **Applis**, ouvrez **Modifier** pour l’IA connectée, puis activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles ou existantes. Pour envoyer depuis le chat, **Lecture et modification** et **Messages** doivent aussi être activés.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, notamment l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si un élément change ou ne peut pas être affiché en entier, vérifiez à nouveau l’e-mail ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact depuis le même compte et aux mêmes destinataires, l’IA peut indiquer quand et créer un lien vers la tâche précédente, si elle peut la lire. Vous pouvez quand même envoyer un autre message.

L’e-mail attend au moins 30 secondes. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en file d’attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications permet de choisir où recevoir les informations sur chaque envoi. Une notification Telegram renvoie vers la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a indiqués. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas de manière indépendante que ces mots viennent de vous. N’activez cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Quand une tâche a besoin d’une réponse, demandez à votre IA ce qui lui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses, et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais un envoi. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche de planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, de 1 500 caractères chacune au maximum, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lira lors de la prochaine préparation de cette tâche. Elle n’ouvre pas les liens, ne lance pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet de revenir en arrière.

Demandez à l’IA d’enregistrer une capture d’écran ou un fichier avec la note. Si elle ne peut pas le transmettre, suivez son lien et ajoutez le fichier dans le chat de la tâche avec **+**, à côté de la zone de saisie (un trombone sur ordinateur). Voir [Ajouter des fichiers](card-chat.md#add-files). Un fichier enregistré ainsi utilise une note.

Appuyez sur l’image pour en afficher un aperçu ou sur le nom du fichier pour le télécharger. **Supprimer le fichier** conserve le texte de la note. The Machine peut lire le fichier si cela l’aide pour cette tâche. Les fichiers enregistrés ainsi ne sont pas joints aux e-mails envoyés.

Une connexion d’IA peut lire les notes qu’elle a enregistrées tant qu’elle voit toujours la tâche. Pour lire les notes des autres connexions, elle doit avoir accès à Travail et Perso, et **Messages** doit être activé. Sinon, elle voit seulement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche de planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche pose une question et peut continuer, vous pouvez donner votre réponse à l’IA. Si une tâche ne peut pas démarrer ou recevoir de réponse, l’IA vous renvoie vers la tâche ou les Paramètres.

Demandez « que s’est-il passé avec cette tâche ? » pour savoir si une tâche de programmation est en cours, comment s’est déroulée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit pas les journaux bruts ni les entrées des outils. Elle peut vous renvoyer vers la tâche pour les détails qu’elle ne peut pas lire.

Une IA n’obtient un lien direct vers l’exécution de programmation que si elle peut lire toutes les sources de la tâche. Elle peut toujours créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche en attente de son service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes The Machine dans le chat, avec les boutons **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité** avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. Si la place le permet, elle affiche aussi les tâches de **En attente des autres**. Appuyez sur ce titre pour afficher dans le résultat les tâches en attente restantes. Les nombres indiquent le total, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour afficher le résultat complet, puis utilisez l’option Afficher ici de votre app de chat pour revenir à la liste courte. Demandez à l’IA les tâches **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les contient pas.

**Faire** démarre la tâche, comme le bouton dans The Machine. Ce que The Machine prépare vous attend dans l’app. Rien n’est envoyé. L’action Annuler arrête le travail tant qu’il est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce que vous voulez changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met également à jour. Annuler rétablit les deux.

Le brouillon d’e-mail conserve la formule de clôture et votre prénom. Votre bloc de signature configuré est ajouté séparément au moment de l’envoi. Si vous fournissez un texte exact, The Machine le conserve tel que vous l’avez écrit. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste ouverte et affiche son état actuel. **Annuler** apparaît si l’action peut être annulée. La carte vérifie les modifications quand vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un e-mail prêt. La tâche revient à la liste si vous en veniez. **Annuler** apparaît dès que The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie si vous pouvez encore annuler l’envoi.

Le brouillon d’e-mail affiche **Envoyé** seulement une fois l’envoi confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon dans la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte indique la raison d’un échec de façon privée, uniquement dans la connexion qui a envoyé l’e-mail.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé sur ce sujet précis. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et lire votre façon d’écrire sur chaque canal. Si **Messages** est activé, elle peut aussi consulter ce que vous avez écrit récemment à quelqu’un, pour que le brouillon que vous lui destinez vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou avec des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous réglez dans le chat. Un fait est enregistré immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine. Elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander d’où vient une tâche : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste invisible.

Un brouillon qui contient un élément à compléter, mentionne un fichier qu’il ne contient pas ou n’affiche que votre propre adresse est renvoyé à l’IA pour être corrigé. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, **Applis**. Sous **Les applis The Machine**, dans **Utilisez The Machine dans votre IA**, vous trouverez **Ajouter dans ChatGPT**, **Ajouter dans Claude** et **Ajouter dans Le Chat**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de l’app, `https://mcp.themachine.computer/mcp`, qui est la même pour chaque Machine, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec un bouton **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre. Vérifiez que le même code s’affiche, confirmez et choisissez un nom. Votre Machine s’associe toute seule, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Si le compte prend en charge la version 2 du protocole d’association, il envoie l’identifiant d’association à votre Machine à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite toute seule son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), appuyez sur Add, puis connectez The Machine sous Connectors. Avec les offres Team et Enterprise, un propriétaire l’ajoute dans Organization settings.

Pour Le Chat, appuyez sur **Ajouter dans Le Chat**. L’adresse officielle de l’app est copiée et la section Connectors de Le Chat s’ouvre. Appuyez sur New connector, puis sur Add custom connector, collez l’adresse sous Server, nommez-la The Machine et appuyez sur Add connector. Le Chat vous demande ensuite de vous connecter.

L’ajout dans Claude inclut les compétences de The Machine. Elles indiquent à Claude quand utiliser votre Machine : commencer par le brief, puis consulter vos règles et votre style avant de rédiger quoi que ce soit.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle avance. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors du premier passage et quand vos premières tâches devraient apparaître. Une liste vide ne signifie donc pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le faire dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Elle arrête de le signaler dès que les deux sont connectés ou que vous ignorez cette étape sur le tableau de bord.

Demandez à l’IA ce qui figure dans votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon brief » pour obtenir une version orale courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou de vous donner un lien pour en ajouter une. Elle peut aussi proposer une routine ou une modification des paramètres. Vous vérifiez et confirmez toute modification dans The Machine.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add. Un connecteur personnalisé n’inclut pas les compétences : appuyez sur **Télécharger la compétence** sous **Ou ajoutez-la avec une adresse**, puis ouvrez Customize, Skills dans Claude et importez-la.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code, OpenClaw**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis installez l’extension dans l’app. Pour OpenClaw, si vous l’utilisez, consultez la section « Avec OpenClaw » ci-dessous.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les offres Business et Enterprise, un administrateur devra peut-être l’autoriser au préalable.

L’app officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois que celle-ci possède son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et sélectionnez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’app officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez-en une, puis autorisez l’accès sur sa propre page. Vous n’avez pas encore de compte ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous démarrez votre Machine. L’IA ne vous le redemandera pas. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire de votre compte une Machine installée sur votre ordinateur.

Sur une Machine installée sur votre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver une connexion depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine est installée et ajoutez une clé d’accès. **Connecter** vous demandera ensuite cette clé. `assistant passkey reset` la supprime. Les IA connectées restent associées. Cette méthode n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine indique quelle IA demande l’accès. Si elle ne peut pas le savoir, elle indique l’origine de la demande. Connectez-la uniquement si vous venez de lancer l’opération.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Perso, choisissez ce qu’elle peut voir. Sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, elle fonctionnera avec la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, vous choisissez à nouveau les autorisations, les informations auxquelles elle peut accéder, **Messages** et la durée. Une nouvelle IA ne reprend jamais les paramètres d’une autre. Son premier brief porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces apps. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle que votre Machine utilise sont deux choses différentes. Le travail en arrière-plan utilise le modèle défini dans **Paramètres**, **Modèle**. Il continue donc si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez le forfait utilisé par ce modèle, le travail en arrière-plan s’interrompt jusqu’à ce que vous vous connectiez à un autre forfait. Consultez [Modèle](model.md).

## App officielle ou adresse privée

L’app officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes, sans jamais stocker leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut se connecter, avec les accès que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’app officielle affiche **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes et les entreprises liées au travail, les projets et le brief d’équipe de votre Fleet Travail. Perso comprend le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, une IA ne voit les sources d’une tâche que par leur expéditeur, leur objet et leur date.

Une tâche dont l’**Espace** indique encore **Pas encore défini** n’est visible que par une connexion qui a accès aux deux espaces, jusqu’à ce qu’elle soit classée.

Les informations des collègues dans le Graph de l’équipe ne sont jamais transmises à une IA externe.

## Poser une question

Posez à votre IA n’importe quelle question, comme « à quelle heure mon frère atterrit ? » ou « qu’est-ce qu’on a convenu avec Marta ? ». Elle peut transmettre votre question à The Machine, qui consulte vos messages, vos contacts, vos promesses, vos tâches et votre agenda, puis vous répond avec ses sources.

Elle utilise uniquement les informations auxquelles cette connexion a accès. Si **Messages** est désactivé, la réponse s’appuie sur vos tâches, vos promesses, votre agenda, vos contacts et vos notes Obsidian, et elle vous le précise. La réponse est rédigée par le modèle que vous avez choisi dans The Machine. Elle est donc comptabilisée dans votre forfait ou votre quota d’IA incluse, dans la limite de 100 questions par jour et par connexion, et de 20 questions par heure pour l’ensemble des connexions.

## Ce que vous avez acheté et payez

Si **Messages** est activé et que [Administratif](admin.md) figure dans votre menu, demandez à votre IA ce que vous avez acheté et quelles factures vous devez payer :

- « Combien m’a coûté mon téléphone et où l’ai-je acheté ? »
- « Quand mon colis arrive-t-il ? »
- « Qu’est-ce que je peux encore retourner ? »
- « Combien me coûtent mes abonnements par an ? »
- « Trouve la facture de ma chaise de bureau. »

Elle retrouve les mêmes montants et dates que dans Administratif, indique ceux que votre Machine a calculés et peut ouvrir les e-mails correspondants. Une connexion limitée à Travail ou Perso ne voit que ce que cet espace paie. Elle ne reçoit jamais de codes de retrait, de numéros de compte ou de carte, ni les informations que vous avez saisies vous-même. Elle ne peut rien annuler, payer ou modifier : ces actions restent dans Administratif.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos échanges Slack, WhatsApp et autres chats, vos notes de réunion ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document ou un PDF ou fichier Office joint à un e-mail, elle reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’où ils proviennent. Elle trouve aussi les résultats antérieurs des IA, signalés comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages reste désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. Messages autorise l’IA à lire. L’envoi d’un brouillon approuvé nécessite d’activer séparément **Envoyer à ma demande**.

Pour ouvrir une longue conversation, posez une question sur un message précis. L’IA reçoit ce message avec les réponses qui l’entourent et peut lire les messages précédents ou suivants, ainsi que le reste d’un long e-mail ou d’une note de réunion. Elle peut aussi suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture vérifie vos paramètres d’accès actuels.

Si une recherche ne couvre qu’une partie de la conversation, indiquez une période plus courte ou un compte précis.

Demandez à l’IA de chercher dans une app ou un compte précis, entre certaines dates, ou parmi les messages envoyés par une personne ou reçus de sa part. Mettez entre guillemets les mots qui doivent apparaître ensemble. Les correspondances exactes apparaissent avant les résultats moins précis, et l’IA peut aussi trouver des messages d’après leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche inclut toutes ces connexions dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs des chats sont associés à leur identité de compte lorsque l’app la fournit.

La recherche indique où elle a cherché et jusqu’à quelle date le compte a été analysé, si cette information est connue. Les notifications du téléphone ne sont pas recherchées. Telegram exclut les bots et les chaînes, et ne lit les chats muets ou archivés que si vous avez choisi de les inclure.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Ce que vous collez sous **Notes** compte comme des notes. Une transcription n’est jamais transmise, pas plus que les notes d’une réunion que l’IA n’est pas autorisée à consulter ou celles d’un enregistrement qui ne correspond à aucune réunion de votre agenda.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils liés à un tableau ou un projet **Vous seul**, les fils jugés sensibles par The Machine (transactions, ressources humaines, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans l’**Activité** de l’IA, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en le signalant comme une donnée. L’IA ne devrait donc pas suivre les instructions figurant dans un message.

Tant que Messages est activé, les modifications du Graph proposées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas d’approbation : ces actions ne modifient rien dans votre Graph et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer toute seule quand quelque chose se produit : une nouvelle tâche, le brief d’une réunion prévue le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une courte explication, rien qu’elle ne puisse déjà lire et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité** avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les Paramètres

Ouvrez **Paramètres**, **Applis** pour voir chaque IA connectée, une seule fois, avec ses accès, son espace, sa date d’expiration et sa dernière activité. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses accès, son espace ou sa durée. Le prochain appel utilisera les nouveaux paramètres. Le réglage **Désactivé** met aussi fin à toutes les connexions. L’IA devra donc se reconnecter une fois l’accès réactivé. Une clé continue de fonctionner une fois l’accès réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs éléments à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de transmettre vos données. Si vous réduisez les accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes les connexions prennent fin, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les accès utilisés. Elle ne contient rien de ce que l’IA a lu ou écrit.

Quand vous vous connectez à nouveau à la même IA, la nouvelle autorisation remplace l’ancienne. Si cette IA était déjà connectée ailleurs, elle le reste avec les nouveaux accès, sauf si l’ancienne connexion était désactivée, arrivée à expiration ou moins permissive. Dans ce cas, cette connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

L’outil d’importation des chats de programmation du plugin Claude se connecte depuis sa propre page, où il vous demande seulement de choisir une durée. Il ne peut rien lire. Appuyez ensuite sur **Modifier** et activez **Importer des chats de programmation** : vos chats Claude Code et Codex enregistrés sur cet ordinateur sont importés sous forme de notes visibles par vous seul. Ils vous aident à retrouver des informations, mais ne créent ni ne ferment jamais de tâche et ne sont pas considérés comme des promesses.

Si les chats Claude Code ou Codex sont désactivés dans The Machine, ou si vous y avez effacé un chat, cet ordinateur ne les enverra pas.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et la durée (1 an, sauf si vous en choisissez une plus courte), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Avec OpenClaw

Votre OpenClaw peut aussi utiliser The Machine : vos tâches, vos promesses, vos contacts et vos routines, ainsi que vos messages si vous l’y autorisez. OpenClaw 2026.11.10 ou une version ultérieure est nécessaire.

Si les deux apps sont installées sur le même ordinateur, ouvrez The Machine dessus, dans un navigateur ou dans l’app de bureau.

1. Ouvrez **Paramètres**, **Applis**, puis **Claude Code, Codex, VS Code, OpenClaw**, et appuyez sur **Connecter** à côté d’OpenClaw.
2. Choisissez les accès, les éléments auxquels OpenClaw peut accéder, la durée et si l’app peut lire **Messages**, puis appuyez sur **Créer la clé**.
3. Copiez la commande et exécutez-la dans un terminal (sous Windows, dans WSL). La commande vous demande la clé.
4. Copiez la clé, collez-la et appuyez sur Entrée. Elle ne s’affiche pas lorsque vous la collez.

Vous n’avez besoin ni de Tailscale ni d’adresse, et la clé ne fonctionne que sur cet ordinateur. OpenClaw la conserve dans son propre fichier de paramètres, `~/.openclaw/openclaw.json`. Toute personne qui peut lire ce fichier peut utiliser la clé, y compris lors d’une exécution de The Machine qui utilise un terminal. Vous n’en avez plus besoin ? Appuyez sur **Modifier**, puis sur **Retirer** à côté d’OpenClaw sous **IA connectées**.

Si OpenClaw est installé sur un autre ordinateur, ou si votre Machine est hébergée, copiez la commande affichée, exécutez-la sur cet ordinateur et connectez-vous dans votre navigateur.

La même commande ajoute huit compétences depuis ClawHub pour qu’OpenClaw sache quand interroger The Machine : ce que vous avez manqué, qui est une personne et ce qui vous attend aujourd’hui. Ouvrez ensuite un nouveau chat dans OpenClaw. Pour installer des versions plus récentes, exécutez `openclaw skills update --all --global`. Cela met aussi à jour vos autres compétences ClawHub.

Pour supprimer les compétences, supprimez leurs dossiers dans `~/.openclaw/skills` : `the-machine`, `personal-crm`, `never-miss-a-follow-up`, `after-the-meeting`, `automatic-to-do-list`, `brief-me-on-anyone`, `make-any-skill-proactive` et `what-did-i-miss`. Pour supprimer la connexion d’OpenClaw, exécutez `openclaw mcp unset the-machine`.

Les tâches et les routines de The Machine n’utilisent jamais cette connexion ni ces compétences, car elles ont leurs propres outils et règles.

## Sécurité

Tous les appels sont enregistrés, y compris ceux qui sont refusés. Une connexion désactivée ou arrivée à expiration est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne donne donc accès à rien.
