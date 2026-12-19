---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph, et, avec Lecture et modification, d’ajouter des tâches, de les mettre en attente ou de les marquer comme faites, et d’effectuer des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 70190d8851e51543
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu lors de la préparation, y compris les messages associés, doit respecter l’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non consignées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

Elles voient chaque tâche à l’endroit où elle se trouve dans votre liste **Tâches**, avec le même statut : une tâche qui semble faite se trouve avec les tâches terminées, pas avec celles qui sont en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrites, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, elle voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations tirées d’un message que vous avez gardé privé restent invisibles.

Avec **Lecture et modification**, elle peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Si vous le demandez, elle peut aussi marquer une tâche en cours comme terminée, par exemple « marque celle du contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme terminée, comme lorsque vous la marquez vous-même comme faite. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elle ne peut pas terminer une tâche pendant que votre Machine travaille dessus ou qu’un envoi est programmé. La limite est de 20 par jour.

Dites « passons en revue mes tâches » pour les parcourir une par une dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous indiquez quoi faire pour chacune.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez, par exemple : « mets en attente celle de la facture jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec une limite de 20 par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, pour que votre appli d’IA puisse vous demander de les confirmer d’abord.

Elle peut aussi marquer une promesse comme faite ou non nécessaire, modifier sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec une limite de 20 par jour. Les routines nécessitent une connexion qui voit à la fois Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un renommage rétablit l’ancien titre, et annuler un déplacement la remet à son emplacement initial. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt à partir lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, **Applis**, ouvrez **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles ou existantes. Pour envoyer depuis un chat, **Lecture et modification** et **Messages** doivent aussi être activés.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, notamment l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quelque chose change ou ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact, depuis le même compte et aux mêmes destinataires, l’IA peut indiquer quand et fournir un lien vers la tâche précédente, si elle peut la lire. Vous pouvez quand même envoyer un suivi.

L’e-mail attend au moins 30 secondes. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail avant le début de l’envoi, il redevient un brouillon. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications détermine où vous recevez les notifications pour chaque envoi. Une notification Telegram renvoie à la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a signalés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas indépendamment que ces mots viennent de vous. N’activez donc cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Ajouter du contexte ou transférer du travail

Dites « ajoute ce lien et mes notes à la tâche de planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, chacune de 1 500 caractères maximum, liens compris. Votre note apparaît dans le chat de la tâche, avec le nom de l’IA. The Machine la lira lors de la prochaine préparation de la tâche. Elle n’ouvre pas les liens, ne démarre pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet d’annuler l’ajout.

Une connexion d’IA peut lire les notes qu’elle a enregistrées tant qu’elle voit encore la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès à Travail et Personnel, avec **Messages** activé. Sinon, elle voit seulement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche de planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si un travail demande une réponse et peut continuer, vous pouvez donner votre réponse à l’IA. Si le travail ne peut pas démarrer ou recevoir de réponse, l’IA vous renvoie vers la tâche ou les Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour vérifier si un travail de programmation est en cours, comment s’est déroulée la dernière préparation ou si une étape ou un envoi a réussi. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous renvoyer vers la tâche pour les détails qu’elle ne peut pas lire.

Une IA ne reçoit un lien direct vers une exécution de code que si elle peut lire tout le contenu source de la tâche. Elle peut toujours fournir un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche en attente de son service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes propres à The Machine dans le chat, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA, avec les mêmes limites. Chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il reste de la place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur cet en-tête pour afficher dans le résultat les tâches en attente restantes. Les nombres indiquent le total, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour voir le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les incluait pas.

**Faire** lance la tâche comme le fait le bouton dans The Machine. Le résultat de la préparation vous attend dans The Machine, rien n’est envoyé. Annuler arrête la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut modifier. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met aussi à jour. Annuler rétablit les deux.

Le brouillon d’e-mail conserve la formule de clôture et votre prénom. Votre bloc de signature configuré est ajouté séparément lors de l’envoi. Si vous fournissez le texte exact, The Machine le conserve tel quel. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous y avez ouvert la tâche. Si vous avez ouvert une seule tâche, elle reste affichée et indique son état actuel. **Annuler** est disponible lorsqu’il est possible d’annuler l’action. La carte vérifie les modifications lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour un e-mail prêt à partir. La tâche revient à la liste si vous veniez de celle-ci. **Annuler** apparaît après confirmation de la période d’attente de 10 secondes par The Machine. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler l’envoi.

Le brouillon indique **Envoyé** uniquement lorsque l’envoi est confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon sur la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte n’affiche la raison d’un échec qu’à la connexion qui a effectué l’envoi.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses qui arrivent à échéance et les changements depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un brief sur ce sujet précis. Elle peut aussi consulter les règles et les faits pertinents dans **Apprentissage**, et voir comment vous écrivez dans chaque canal. Si **Messages** est activé, elle peut aussi consulter ce que vous avez écrit récemment à quelqu’un, pour que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou par des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous avez décidé dans le chat. Un fait est enregistré immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en est ressorti. Si **Messages** est activé, elle peut demander pourquoi un message n’a donné lieu à aucune tâche. Ce que vous avez gardé privé reste invisible.

Un brouillon auquel il manque une information, un fichier mentionné mais absent, ou un brouillon où seule votre propre adresse apparaît est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez qu’elle affiche le même code, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine ses identifiants d’association à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite elle-même son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA où elle en est. Elle indique ce qui est connecté, le nombre de messages déjà lus lors de la première analyse et le moment approximatif où vos premières tâches seront disponibles. Une liste vide à ce stade ne signifie pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle le mentionne au plus une fois par conversation. Une fois les deux connectés, ou si vous avez écarté cette étape du tableau de bord, elle cesse de le faire.

Demandez à l’IA ce qui figure dans votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification des paramètres. Vous vérifiez et confirmez toute modification dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre façon d’écrire avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Personnaliser, Compétences et importez-la.

Pour utiliser plutôt une adresse dans Claude, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Installer dans VS Code.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec les offres Business et Enterprise, un administrateur doit parfois d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, et à une Machine installée sur votre propre ordinateur une fois que celle-ci a son adresse.

Pour votre adresse privée, ou pour une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Créer comme plugin. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Choisissez cette Machine si vous en avez plusieurs, puis approuvez la connexion sur la page de votre Machine. Vous découvrez The Machine ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la page où vous démarrez votre Machine, et la demande ne s’affiche pas à nouveau. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire à nouveau de votre compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver la connexion depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où fonctionne votre Machine et ajoutez une clé d’accès. **Connecter** vous demandera alors cette clé d’accès. `assistant passkey reset` la supprime ; les IA connectées restent associées. Cette fonctionnalité n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : ne connectez l’IA que si vous venez de lancer vous-même la procédure.

Choisissez ce qu’elle peut faire, **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir ; sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA en même temps ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré à partir d’une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, choisissez à nouveau l’accès, ce qu’elle peut voir, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais les autorisations d’une autre. Son premier brief couvre les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans l’appli correspondante. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle sur laquelle votre Machine fonctionne sont deux choses distinctes. Le travail en arrière-plan utilise le modèle indiqué dans **Paramètres**, **Modèle**. Il continue donc même si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’offre de ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA approuvée sur sa page peut y accéder, avec les autorisations que vous avez choisies. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle affiche **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Travail couvre les tâches et les promesses de vos comptes professionnels, les contacts professionnels, les entreprises, les projets et le brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages**. Sans cette option, une IA ne voit les sources d’une tâche qu’à travers l’expéditeur, l’objet et la date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos chats Slack, WhatsApp et autres, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, ou un PDF ou un fichier Office joint à un e-mail, elle reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive d’origine. Elle trouve aussi les résultats précédents des IA, signalés comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé jusqu’à ce que vous l’activiez sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Messages autorise l’IA à lire. L’envoi d’un brouillon approuvé nécessite d’activer séparément **Envoyer à ma demande**.

Demandez à l’IA de rechercher dans une appli ou un compte précis, entre certaines dates, ou les messages envoyés par une personne ou reçus de celle-ci. Mettez les mots entre guillemets s’ils doivent apparaître ensemble. Les correspondances exactes sont proposées avant les résultats moins précis, et l’IA peut aussi trouver des messages par leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche couvre l’ensemble de ces connexions dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Dans les chats, les expéditeurs sont identifiés à partir de leur compte lorsque l’appli le permet.

La recherche indique où elle a cherché et jusqu’à quelle date les données du compte ont été lues, si cette information est disponible. Les notifications du téléphone ne sont pas recherchées. Telegram exclut les bots et les chaînes, et ne lit les chats muets ou archivés que si vous l’y avez autorisée.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles écrites par The Machine et celles provenant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Ce que vous ajoutez sous **Notes** compte aussi comme des notes. Aucune transcription n’est transmise, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, finances), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, mais jamais leur contenu. Votre Machine transmet le texte en le signalant comme une donnée, afin que l’IA ne suive pas les instructions contenues dans un message.

Tant que Messages est activé, les modifications apportées au Graph par une IA disposant de **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la déclarer non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de les annuler.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un brief de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une courte explication, rien qu’elle ne puisse déjà lire et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. La désactivation d’un événement ou de l’IA l’arrête immédiatement.

## Dans les Paramètres

Ouvrez **Paramètres**, **Applis** pour voir chaque IA qui s’est connectée, avec ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement ici. Appuyez sur **Modifier** pour changer ses autorisations, son espace ou la durée de validité. Le prochain appel utilisera ces réglages. L’accès **Désactivé** met aussi fin à toutes les sessions : l’IA devra donc se reconnecter lorsque vous le réactiverez. Une clé reste valide une fois l’accès réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs éléments en même temps, votre Machine vérifie vos nouveaux réglages avant de renvoyer les réponses. La désactivation de l’accès empêche ces réponses de transmettre vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées avec les nouveaux réglages restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’accès : toutes les sessions prennent fin, mais l’historique est conservé. **Retirer** supprime la connexion et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les autorisations utilisées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée : dans ce cas, la session prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez la reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, nommez-la, choisissez les autorisations et la durée (1 an par défaut, mais vous pouvez choisir une durée plus courte), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Tous les appels sont consignés, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
