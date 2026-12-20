---
title: Connecter d’autres IA
area: connections
summary: Autorisez Claude, ChatGPT, Cursor, Codex ou GBrain à lire vos tâches et votre Graph, et, avec Lecture et modification, à ajouter des tâches, les mettre en attente ou les marquer comme faites, et à apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0927f27de21d7e5f
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les invites MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu lors de la préparation, y compris les messages associés, doit respecter le périmètre Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec le même statut. Une tâche qui semble terminée apparaît parmi celles qui sont terminées, et non parmi celles qui sont en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Avec **Messages** activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations provenant d’un message que vous avez gardé privé restent masquées.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des étiquettes, ou ajouter une ligne au résumé d’une personne.

Si vous le lui demandez, elle peut aussi marquer une tâche en cours comme faite, par exemple « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer au maximum 20 par jour.

Dites « passons en revue mes tâches » pour les parcourir une par une, dans l’ordre de **Pour vous**, avec le brouillon complet de chacune. Vous choisissez quoi faire pour chaque tâche.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, si vous le demandez : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec un maximum de 20 actions de chaque type par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications : votre appli d’IA peut donc vous demander de confirmer d’abord.

L’IA peut aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec un maximum de 20 actions de chaque type par jour. Les routines nécessitent une connexion qui voit à la fois Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’action Annuler ne peut pas retirer ce qu’une page de tâche partagée ou votre Fleet a déjà vu. L’IA ne fusionne, ne supprime ni ne partage jamais d’enregistrements. Ce qu’elle enregistre est marqué **IA :** avec son nom, et votre Machine considère ces informations comme venant de l’IA, jamais comme des instructions de votre part.

Un brouillon attend que vous l’approuviez. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, **Applis**, ouvrez **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les nouvelles connexions et les connexions existantes. Pour envoyer depuis le chat, il faut aussi activer **Lecture et modification** et **Messages**.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version précise au cours des 30 dernières minutes. Si quoi que ce soit change ou ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail précis, depuis le même compte et aux mêmes destinataires, l’IA peut indiquer quand la réponse a été envoyée et créer un lien vers la tâche précédente si elle peut la lire. Vous pouvez tout de même envoyer un suivi.

L’e-mail attend au moins 30 secondes. Tant que l’envoi n’a pas commencé, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications détermine où vous êtes informé de chaque envoi. Une notification Telegram contient un lien vers la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si l’envoi a été confirmé.

**Activité** affiche la tâche, l’IA et les mots qu’elle a rapportés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas de façon indépendante que ces mots viennent de vous. N’activez donc cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Lorsqu’une tâche nécessite une réponse, demandez à votre IA ce qui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses en une seule fois et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais l’envoi de quoi que ce soit. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche de planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, de 1 500 caractères maximum chacune, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lit la prochaine fois qu’elle prépare cette tâche. Elle n’ouvre pas les liens, ne lance pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet de revenir en arrière.

Demandez à enregistrer une capture d’écran ou un fichier avec la note. Si l’IA ne peut pas le transmettre, suivez son lien, puis choisissez **Plus d’actions** → **Ajouter un fichier privé** dans le chat de la tâche. Choisissez une image de 5 Mo maximum, ou un fichier PDF, texte ou Office de 10 Mo maximum. Chaque importation utilise une note.

Appuyez sur l’image pour en afficher un aperçu ou sur le nom du fichier pour le télécharger. **Supprimer le fichier** conserve le texte de la note. The Machine peut lire le fichier s’il est utile pour cette tâche. Les fichiers privés ne sont jamais inclus dans les e-mails envoyés.

Une IA connectée peut lire les notes qu’elle a enregistrées tant qu’elle a encore accès à la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès à Travail et Personnel, avec **Messages** activé. Sinon, elle voit seulement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche de planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche pose une question et peut continuer, vous pouvez donner votre réponse à l’IA. Si une tâche ne peut pas démarrer ou recevoir de réponse, l’IA vous renvoie vers la tâche ou les Paramètres.

Demandez « que s’est-il passé pour cette tâche ? » pour savoir si une tâche de programmation est en cours, comment s’est passée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous renvoyer vers la tâche pour obtenir des détails qu’elle ne peut pas lire.

Une IA reçoit un lien direct vers l’exécution de programmation uniquement si elle peut lire toutes les sources de la tâche. Elle peut tout de même créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche qui attend son service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches dans le chat sous forme de cartes natives de The Machine, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton produit le même résultat qu’une demande à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il reste de la place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur ce titre pour afficher dans le résultat les tâches en attente restantes. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour voir le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA les tâches **Plus tard**, **Fait** ou d’autres tâches si elles ne figurent pas dans le résultat.

**Faire** lance la tâche comme le bouton correspondant dans The Machine. Ce qu’elle prépare vous attend dans The Machine ; rien n’est envoyé. Vous pouvez l’annuler pour l’arrêter tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut modifier. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met aussi à jour. L’action Annuler rétablit les deux.

Le brouillon d’e-mail conserve la formule de politesse finale et votre prénom. Votre bloc de signature configuré est ajouté séparément lors de l’envoi. Si vous indiquez le texte exact, The Machine le conserve tel quel. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste affichée avec son état actuel. **Annuler** apparaît si cette option est disponible. La carte vérifie les modifications lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un brouillon d’e-mail prêt. Si vous veniez d’une liste, la tâche y retourne. **Annuler** apparaît une fois que The Machine confirme le délai d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler l’envoi.

Le brouillon indique **Envoyé** uniquement lorsque l’envoi est confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon pour la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte n’indique la raison d’un échec qu’à la connexion qui a effectué l’envoi.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses à échéance et les changements depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé consacré à ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et lire votre façon d’écrire sur chaque canal. Avec **Messages** activé, elle peut aussi consulter ce que vous avez écrit récemment à quelqu’un, pour que le brouillon que vous lui adressez vous ressemble.

L’IA peut rechercher des règles et des faits par sens ou par mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est enregistré immédiatement, avec **Annuler** dans **Activité**. Une règle guide le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne change jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a changé et ce qui en a résulté. Avec **Messages** activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste masqué.

Un brouillon auquel il manque un élément, un fichier mentionné mais absent ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, dans la section **Utilisez The Machine dans votre IA.**, vous trouverez **Ajouter dans ChatGPT**, **Ajouter dans Claude** et **Ajouter dans Le Chat**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse unique de l’appli officielle pour chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez qu’elle affiche le même code, confirmez et choisissez un nom. Votre Machine se connecte automatiquement, sans redémarrage. Les deux méthodes nécessitent cette étape. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association à votre Machine à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite elle-même son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), appuyez sur Add, puis connectez The Machine sous Connectors. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans Organization settings.

Pour Le Chat, appuyez sur **Ajouter dans Le Chat**. L’adresse de l’appli officielle est copiée et les Connectors de Le Chat s’ouvrent. Appuyez sur New connector, puis sur Add custom connector, collez l’adresse sous Server, nommez-le The Machine et appuyez sur Add connector. Le Chat vous demande ensuite de vous connecter.

L’ajout dans Claude inclut les compétences de The Machine. Elles indiquent à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment elle progresse. Elle indique ce qui est connecté, combien de messages la première analyse a lus jusqu’à présent et vers quand vos premières tâches seront disponibles. Une liste vide ne signifie donc pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Dès que les deux sont connectés, ou que vous avez ignoré cette étape sur le tableau de bord, elle cesse de le signaler.

Demandez à l’IA ce qui figure dans votre agenda et qui vous allez rencontrer, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut ni ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification des paramètres. Vous vérifiez et confirmez toute modification dans The Machine.

Pour utiliser une adresse dans Claude, ouvrez plutôt Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-le The Machine, collez l’adresse, appuyez sur Continue, puis sur Add. Un connecteur personnalisé n’inclut pas les compétences : appuyez sur **Télécharger la compétence** sous **Ou ajoutez-la avec une adresse**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Install dans VS Code.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur dès qu’elle dispose de son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous en avez plusieurs, choisissez cette Machine, puis approuvez-la sur sa propre page. C’est votre première connexion ? Sur la page où vous démarrez votre Machine, choisissez ce que Claude ou ChatGPT peut faire. L’IA ne vous le redemandera pas. Avec une adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire de nouveau de votre compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver l’IA depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine est installée et ajoutez une clé d’accès. **Connecter** vous demandera alors cette clé. `assistant passkey reset` la supprime ; les IA connectées restent associées. Fonctionnalité pas encore testée sur Mac ni sur Windows.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas le déterminer, elle indique l’origine de la demande : ne connectez l’IA que si vous venez de lancer vous-même la connexion.

Choisissez ce qu’elle peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA, sans changer de Machine. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus. Elle fonctionnera avec la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré auprès d’une IA est accessible à la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, vous choisissez à nouveau l’accès, les éléments qu’elle peut voir, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais les paramètres d’une autre. Son premier brief porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle qui exécute les tâches sur votre Machine sont deux choses différentes. Le travail en arrière-plan utilise le modèle défini dans **Paramètres**, **Modèle**. Il continue donc même si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’abonnement utilisé par ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes, sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud se contente de transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut y accéder, selon les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son périmètre. Travail couvre les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel couvre tout le reste. Le texte des messages reste sur votre Machine tant que vous n’activez pas **Messages** : sans cette option, l’IA ne voit les sources d’une tâche que par expéditeur, objet et date.

Les entrées du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et autres chats, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA récupère les parties qui répondent à sa question, avec les pages, titres, cellules ou diapositives correspondants. Elle trouve aussi les résultats précédents des IA, signalés comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé tant que vous ne l’activez pas, sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages autorise l’IA à lire. L’envoi d’un brouillon approuvé nécessite d’activer séparément **Envoyer à ma demande**.

Pour ouvrir une longue conversation, posez une question sur un message précis. L’IA reçoit ce message et les réponses proches, et peut lire les messages précédents ou suivants, ainsi que le reste d’un long e-mail ou d’une longue note de réunion. Elle peut aussi suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture vérifie vos paramètres d’accès actuels.

Si une recherche ne porte que sur une partie de la conversation, précisez une période plus courte ou un compte en particulier.

Demandez à l’IA de chercher dans une appli ou un compte précis, entre deux dates, ou les messages envoyés par quelqu’un ou qui lui sont destinés. Mettez les mots entre guillemets s’ils doivent apparaître ensemble. Les correspondances exactes apparaissent avant les résultats moins précis. L’IA peut aussi trouver des messages par leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche inclut chacune d’elles dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs de chat sont identifiés par leur compte lorsque l’appli fournit cette information.

La recherche indique où elle a cherché et jusqu’à quelle date les messages du compte ont été lus, si cette information est connue. Les notifications du téléphone ne sont pas recherchées. Telegram ignore les bots et les canaux, et ne lit les chats masqués ou archivés que si vous l’y autorisez.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles que The Machine a rédigées et celles provenant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous collez sous **Notes** est considéré comme une note. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son périmètre. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils liés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, ressources humaines, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous disparaît aussi.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, jamais leur texte. Votre Machine transmet le texte sous forme de données, afin que l’IA ne suive pas les instructions écrites dans un message.

Lorsque Messages est activé, les modifications du Graph effectuées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** sur la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : ces actions ne changent rien dans votre Graph et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement quand quelque chose se produit : une nouvelle tâche, un brief de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé tant que vous ne l’activez pas dans **Modifier**. L’IA reçoit alors son titre et une courte explication, rien qu’elle ne pouvait pas déjà lire, et jamais d’informations antérieures.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, avec ses autorisations, son périmètre, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses autorisations, son périmètre ou la durée de connexion. Le prochain appel utilisera les nouveaux paramètres. L’accès **Désactivé** met aussi fin à toutes les connexions. L’IA devra donc se reconnecter lorsque vous réactiverez l’accès. Une clé fonctionne à nouveau dès que l’accès est réactivé.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de transmettre vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’IA : toutes les connexions prennent fin, mais son historique est conservé. **Retirer** supprime l’IA ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les autorisations utilisées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si l’autorisation précédente était désactivée, expirée ou plus restreinte. Dans ce cas, cette connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si elle n’est pas utilisée pendant 90 jours, elle vous demandera de vous reconnecter.

L’outil d’importation des conversations de programmation du plug-in Claude se connecte sur sa propre page, qui vous demande uniquement la durée. Il ne peut rien lire. Appuyez ensuite sur **Modifier** pour cet outil et activez **Importer des conversations de programmation** : vos chats Claude Code et Codex de cet ordinateur sont importés sous forme de notes visibles par vous seul. Ils vous aident à retrouver l’historique, mais ne créent ni ne ferment jamais de tâche et ne comptent pas comme des promesses.

Si les chats Claude Code ou Codex sont désactivés dans The Machine, ou si vous avez effacé un chat, l’ordinateur ne les envoie pas.

Une IA qui ne peut pas se connecter automatiquement peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les autorisations et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. L’IA la transmet sous forme de `Authorization: Bearer <key>`.

## Protéger vos données

Tous les appels sont consignés, y compris ceux qui ont été refusés. Toute connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
