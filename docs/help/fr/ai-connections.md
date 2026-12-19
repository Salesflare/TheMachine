---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph, et, avec Lecture et modification, d’ajouter des tâches, de les mettre en attente, de les marquer comme faites et d’apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e35bd15ffb42c163
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus lors de la préparation, y compris les messages associés, doivent respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles viennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle apparaît dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée figure avec les tâches terminées, pas avec les tâches en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrites, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations basées sur un message que vous avez gardé privé restent cachées.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer une tâche en cours comme terminée, par exemple « marque celle sur le contrat comme terminée ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme terminée, tout comme lorsque vous la marquez comme telle vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas terminer une tâche pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer au maximum 20 par jour.

Dites « parcourons mes tâches » pour les examiner une par une dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous décidez quoi faire de chacune.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, lorsque vous le demandez, par exemple : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli, avec un maximum de 20 par jour et par action. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, pour que votre appli d’IA puisse vous demander confirmation au préalable.

L’IA peut aussi marquer une promesse comme faite ou pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, avec un maximum de 20 par jour et par action. Les routines nécessitent une connexion qui voit à la fois Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité** avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement la remet à sa place. Annuler une promesse la rouvre. Vous avez 5 minutes pour annuler une action Pas nécessaire, comme dans l’appli.

Comme dans l’appli, l’annulation ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment ni ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer** ou autorisez une IA connectée à envoyer un e-mail prêt lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, ouvrez **Applis**, puis **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles ou existantes. Pour envoyer depuis le chat, **Lecture et modification** et **Messages** doivent aussi être activés.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quelque chose change ou ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact, depuis le même compte et aux mêmes destinataires, l’IA peut vous indiquer quand elle l’a fait et créer un lien vers la tâche précédente si elle peut la lire. Vous pouvez tout de même envoyer un suivi.

L’e-mail attend au moins 30 secondes. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications permet de choisir où vous recevez les notifications d’envoi. Une notification Telegram renvoie vers la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a rapportés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas de manière indépendante que ces mots viennent de vous. N’activez cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Lorsqu’une tâche nécessite une réponse, demandez à votre IA ce qui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses ensemble et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais l’envoi d’un élément. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche de planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, de 1 500 caractères chacune au maximum, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lit la prochaine fois qu’elle prépare cette tâche. Elle n’ouvre pas les liens, ne lance pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet de retirer la note.

Une connexion d’IA peut lire les notes qu’elle a enregistrées tant qu’elle peut voir la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès à Travail et à Personnel, avec **Messages** activé. Sinon, elle voit uniquement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche de planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même lanceur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche pose une question et peut continuer, vous pouvez donner votre réponse à l’IA. Si une tâche ne peut pas démarrer ou recevoir de réponse, l’IA vous dirige vers la tâche ou vers Paramètres.

Demandez « que s’est-il passé avec cette tâche ? » pour savoir si une tâche de programmation est en cours, comment s’est passée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous diriger vers la tâche pour les détails qu’elle ne peut pas lire.

L’IA ne reçoit un lien direct vers l’exécution de code que si elle peut lire toutes les sources de la tâche. Elle peut toujours créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche en attente du service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes The Machine directement dans le chat, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent et chaque modification apparaît dans **Activité** avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il y a de la place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur cet en-tête pour afficher les tâches restantes dans le résultat. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour voir le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Si le résultat ne les inclut pas, demandez à l’IA les tâches **Plus tard**, **Fait** ou d’autres tâches.

**Faire** lance la tâche comme le ferait le bouton dans The Machine. Ce qu’elle prépare vous attend dans The Machine : rien n’est envoyé. L’annulation l’arrête tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose de courtes modifications. Vous pouvez aussi indiquer dans le chat quoi changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met aussi à jour. L’annulation rétablit les deux.

Le brouillon d’e-mail conserve la formule de clôture et votre prénom. Votre bloc de signature configuré est ajouté séparément lors de l’envoi. Si vous donnez un texte exact, The Machine le conserve tel que vous l’avez écrit. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste ouverte et affiche son état actuel. **Annuler** apparaît si cette action est possible. La carte vérifie les modifications lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un e-mail prêt. Si vous veniez d’une liste, la tâche y retourne. **Annuler** apparaît lorsque The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler.

Le brouillon n’indique **Envoyé** qu’une fois l’envoi confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon sur la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. Seule la connexion qui a envoyé l’e-mail affiche la raison privée d’un échec.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et les changements depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un brief limité à ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage** et lire votre façon d’écrire dans chaque canal. Lorsque **Messages** est activé, elle peut aussi consulter ce que vous avez écrit récemment à quelqu’un, pour que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou par les mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré immédiatement, avec **Annuler** dans **Activité**. Une règle guide le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a changé et ce qui en est ressorti. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a donné lieu à aucune tâche. Ce que vous avez gardé privé reste caché.

Un brouillon auquel il manque un élément à remplir, un fichier mentionné mais absent, ou qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous ne recevez qu’un seul exemplaire.

## En connecter une

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine** se trouvent **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse** figurent l’adresse officielle de l’appli, unique pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez qu’elle affiche le même code, confirmez et choisissez un nom. Votre Machine se jumelle automatiquement, sans redémarrage. Les deux méthodes nécessitent cette étape. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole de jumelage, il envoie à votre Machine ses identifiants de jumelage au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). Le jumelage fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec Team et Enterprise, un propriétaire l’ajoute dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment cela se passe. Elle vous indique ce qui est connecté, combien de messages ont été lus jusqu’ici lors du premier examen et vers quand vos premières tâches seront disponibles. Une liste vide à ce stade ne signifie pas encore que rien ne nécessite votre attention.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le faire dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Lorsque les deux sont connectés, ou que vous avez ignoré cette étape depuis le tableau de bord, elle cesse de le signaler.

Demandez à l’IA ce qui figure dans votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon brief » pour obtenir une version orale courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification de paramètre. Vous devez examiner et confirmer toute modification dans The Machine.

La compétence The Machine indique à Claude quand utiliser votre Machine : le brief d’abord, puis vos règles et votre façon de vous exprimer avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis installez-la dans l’appli.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre ordinateur une fois qu’elle a son adresse.

Pour votre adresse privée, ou pour une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Create as a plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, sélectionnez celle-ci, puis autorisez-la sur sa propre page. Vous débutez ? Choisissez ce que Claude ou ChatGPT peut faire sur la page où vous lancez votre Machine. L’IA ne vous le demandera pas à nouveau. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire du compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’autorisation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour autoriser une IA depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où tourne votre Machine et ajoutez une clé d’accès. **Connecter** vous demande alors cette clé d’accès. `assistant passkey reset` la supprime ; les IA connectées restent connectées. Pas encore testé sur Mac ni sur Windows.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas le savoir, elle indique l’origine de la demande : connectez-la uniquement si vous venez de lancer cette opération vous-même.

Choisissez ce que l’IA peut faire, **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir ; sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** par défaut. Appuyez sur **Connecter** ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré depuis une IA est disponible pour la suivante. Une règle s’applique à toutes une fois que vous l’avez approuvée.

Pour chaque IA, choisissez à nouveau les autorisations, ce qu’elle peut voir, **Messages** et la durée. Une nouvelle IA ne reprend jamais les autorisations d’une autre. Son premier brief couvre les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle sur laquelle votre Machine s’exécute sont deux choses distinctes. Le travail en arrière-plan utilise le modèle défini dans **Paramètres**, **Modèle**. Il continue donc si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez le forfait utilisé par ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais stocker leur contenu.

Avec votre adresse privée, tout est chiffré de bout en bout jusqu’à votre Machine. Le cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut y accéder, avec les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle affiche **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Travail couvre les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le texte des messages reste sur votre Machine sauf si vous activez **Messages** : sans cette option, une IA ne voit les sources d’une tâche que par expéditeur, objet et date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, Slack, WhatsApp et autres chats, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, ou un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, ainsi que leur page, leur titre, leurs cellules ou leur diapositive d’origine. Elle trouve aussi les résultats précédents d’une IA, signalés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages autorise la lecture par l’IA. L’envoi d’un brouillon approuvé nécessite l’option distincte **Envoyer à ma demande**.

Pour ouvrir une longue conversation, posez une question sur un message en particulier. L’IA reçoit ce message avec les réponses qui l’entourent et peut lire les messages précédents ou suivants ainsi que le reste d’un long e-mail ou d’une note de réunion. Elle peut aussi suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture vérifie vos paramètres d’accès actuels.

Si une recherche ne couvre qu’une partie de la conversation, demandez une période plus courte ou précisez un compte.

Demandez à l’IA de rechercher dans une appli ou un compte précis, entre deux dates, ou les messages envoyés par une personne ou qui lui sont destinés. Mettez entre guillemets les mots qui doivent apparaître ensemble. Les correspondances exactes sont affichées avant les moins précises, et l’IA peut aussi trouver des messages selon leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche les couvre toutes dans les canaux que vous avez indiqués. Précisez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs de chat sont identifiés par leur compte si l’appli fournit cette information.

La recherche indique où elle a cherché et jusqu’où les messages du compte ont été lus, si cette information est connue. Les notifications du téléphone ne sont pas prises en compte. Telegram exclut les bots et les chaînes. Les chats muets ou archivés ne sont lus que si vous avez autorisé leur inclusion.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Ce que vous collez sous **Notes** compte comme des notes. Les transcriptions ne sont jamais envoyées, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils liés à un tableau ou projet **Vous seul**, les fils jugés sensibles par The Machine (transactions, RH, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte comme des données, afin que l’IA ne suive pas les instructions écrites dans un message.

Tant que Messages est activé, les modifications du Graph faites par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas d’accord : ces actions ne modifient pas votre Graph et **Annuler** les rétablit.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un brief de réunion pour demain ou une promesse arrivant à échéance demain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une brève explication, sans rien qu’elle ne puisse déjà lire et sans aucune information antérieure à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité** avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans Paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, une seule fois, avec ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement ici. Appuyez sur **Modifier** pour changer ses autorisations, son espace ou sa durée. Le prochain appel utilisera les nouveaux paramètres. Désactiver l’accès met aussi fin à toutes les connexions : l’IA devra se reconnecter une fois l’accès réactivé. Une clé fonctionne de nouveau dès que l’accès est réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées avec les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes les connexions prennent fin, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une simple ligne par appel reste indéfiniment, même après **Retirer** : quand il a eu lieu, quelle connexion a été utilisée, le type d’appel, son résultat et les autorisations dont elle disposait. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace l’ancienne. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si l’ancienne était désactivée, avait expiré ou accordait moins d’autorisations : dans ce cas, cette connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration ; si vous ne l’utilisez pas pendant 90 jours, elle vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, nommez-la, choisissez les autorisations et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre Machine

Chaque appel est consigné, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne donne accès à rien.
