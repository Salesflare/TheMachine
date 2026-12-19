---
title: Connecter d’autres IA
area: connections
summary: Autorisez Claude, ChatGPT, Cursor, Codex ou GBrain à lire vos tâches et votre Graph, et, avec Lecture et modification, à ajouter des tâches, les mettre en attente ou les marquer comme faites, et à apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: fc8a33eeca5f578d
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus pendant la préparation, y compris les messages associés, doivent respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes, ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche à l’endroit où elle figure dans votre liste **Tâches**, avec le même statut : une tâche qui semble terminée se trouve avec celles qui sont faites, et non avec celles qui sont ouvertes.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, l’IA voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au Travail ou au Personnel ne voit que cette partie. Les informations tirées d’un message que vous avez gardé privé restent masquées.

Avec **Lecture et modification**, l’IA peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elle peut aussi marquer une tâche ouverte comme faite, par exemple : « marque celle sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elle ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé. La limite est de 20 par jour.

Dites « passons mes tâches en revue » pour les parcourir une par une, dans l’ordre **Pour vous**, avec le contenu complet de chaque brouillon. Vous choisissez quoi faire de chacune.

Vous pouvez aussi lui demander de **Mettre en attente**, de choisir **Pas nécessaire**, de **Renommer** ou de **Déplacer** une tâche entre Travail et Personnel, par exemple : « mets en attente celle sur la facture jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, dans la limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications : votre appli d’IA peut donc vous demander de les confirmer d’abord.

L’IA peut aussi marquer une promesse comme faite ou comme n’étant pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 par jour pour chacune. Les routines nécessitent une connexion qui voit à la fois Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à son emplacement initial. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler n’efface pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, ouvrez **Applis**, puis **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les nouvelles connexions et celles déjà établies. Pour envoyer depuis un chat, **Lecture et modification** et **Messages** doivent aussi être activés.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quelque chose change ou si l’e-mail ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

Si votre Machine a déjà répondu à cet e-mail exact depuis le même compte et aux mêmes destinataires, l’IA peut indiquer quand cela a eu lieu et ajouter un lien vers la tâche précédente, si elle peut la lire. Vous pouvez toujours envoyer un suivi.

L’e-mail attend au moins 30 secondes. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, il redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en attente jusqu’à cinq envois par heure.

Dans les notifications, **Résultats et questions** détermine où vous recevez une notification pour chaque envoi. Une notification Telegram renvoie vers la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a rapportés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas indépendamment que ces mots viennent de vous. N’activez cette option que pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Répondre à ses questions

Quand une tâche nécessite une réponse, demandez à votre IA ce qui manque et répondez dans le même chat. Avec **Lecture et modification**, elle peut transmettre vos réponses ensemble et The Machine reprend la même tâche. Si une question a changé, votre IA vérifie à nouveau. Les réponses n’approuvent jamais quoi que ce soit qui sera envoyé. Une note privée ne relance pas le travail.

## Ajouter du contexte ou transférer du travail

Dites : « ajoute ce lien et mes notes à la tâche sur la planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche ouverte, chacune pouvant contenir jusqu’à 1 500 caractères, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lit la prochaine fois qu’elle prépare cette tâche. Elle n’ouvre pas les liens, ne démarre pas le travail et ne modifie pas de brouillon. **Annuler**, dans **Activité**, permet de l’annuler.

Demandez à enregistrer une capture d’écran ou un fichier avec la note. Si l’IA ne peut pas le transmettre, suivez son lien et choisissez **Plus d’actions** → **Ajouter un fichier privé** dans le chat de la tâche. Choisissez une image de 5 Mo maximum, ou un fichier PDF, texte ou Office de 10 Mo maximum. Chaque fichier importé utilise une note.

Touchez l’image pour l’afficher ou le nom du fichier pour le télécharger. **Supprimer le fichier** conserve le texte de la note. The Machine peut lire le fichier s’il est utile pour cette tâche. Les fichiers privés ne sont jamais inclus dans les e-mails envoyés.

Une IA connectée peut lire les notes qu’elle a enregistrées tant qu’elle peut encore voir la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès à Travail et Personnel et **Messages** doit être activé. Sinon, elle voit seulement le nombre d’autres notes et un lien vers la tâche.

Dites « transfère la tâche sur la planification à Codex » ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si un travail pose une question et peut continuer, vous pouvez donner votre réponse à l’IA. Si le travail ne peut pas commencer ou recevoir de réponse, l’IA vous renvoie vers la tâche ou les Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour savoir si un travail de programmation est en cours, comment s’est passée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit ni les journaux bruts ni les entrées des outils. Elle peut vous renvoyer vers la tâche pour obtenir des détails qu’elle ne peut pas lire.

L’IA reçoit un lien direct vers l’exécution de programmation uniquement si elle peut lire toutes les sources de la tâche. Elle peut toujours créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Une tâche qui attend son service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes propres à The Machine dans le chat, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chaque carte, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose qu’une demande à l’IA : les mêmes limites s’appliquent et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il y a de la place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur ce titre pour voir les autres tâches en attente dans le résultat. Les compteurs indiquent leur nombre, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour afficher le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les incluait pas.

**Faire** démarre la tâche comme le ferait le bouton dans The Machine. Le résultat de la préparation vous attend dans The Machine ; rien n’est envoyé. Annuler interrompt le travail tant qu’il est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (dans Plus) propose des changements rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut modifier. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met aussi à jour. Annuler rétablit les deux.

Le brouillon d’e-mail conserve la formule de politesse de fin et votre prénom. Votre signature configurée est ajoutée séparément lors de l’envoi. Si vous indiquez une formulation exacte, The Machine la conserve telle quelle. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste ouverte et affiche son état actuel. **Annuler** apparaît lorsque cette action est disponible. La carte vérifie les modifications lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un brouillon d’e-mail prêt. Si vous veniez d’une liste, la tâche y retourne. **Annuler** apparaît lorsque The Machine confirme la période d’attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore possible d’annuler.

Le brouillon indique **Envoyé** uniquement lorsque l’envoi est confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon sur la même tâche a son propre statut. Si la confirmation prend plus de temps, utilisez **Vérifier à nouveau**. La carte n’affiche la raison privée d’un échec que sur la connexion qui a envoyé le message.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et les changements depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé sur ce sujet uniquement. Elle peut aussi rechercher les règles et les faits pertinents dans **Apprentissage** et lire votre style d’écriture dans chaque canal. Lorsque **Messages** est activé, elle peut aussi consulter ce que vous avez écrit récemment à une personne, pour que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par sens ou par mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre style d’écriture.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en est ressorti. Lorsque **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste masqué.

Un brouillon auquel il manque une information, un fichier mentionné mais absent, ou qui ne contient que votre propre adresse est renvoyé à l’IA pour correction. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de l’appli, la même pour toutes les Machines, `https://mcp.themachine.computer/mcp`, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Vous pouvez copier chacune avec **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrer. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie les informations d’association à votre Machine au moyen d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne toujours avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA où elle en est. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors du premier examen et à peu près quand vos premières tâches seront disponibles. Si la liste est vide à ce moment-là, cela ne veut pas dire qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et vous indique où le connecter dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Elle arrête de le faire dès que les deux sont connectés ou que vous passez cette étape depuis le tableau de bord.

Demandez à l’IA ce qui figure dans votre agenda et qui vous allez rencontrer, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle peut lire votre agenda, mais pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification des paramètres. Vous vérifiez et confirmez chaque modification dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis, dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude, ouvrez plutôt Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez la connexion The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Install.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée et à une Machine installée sur votre ordinateur dès que celle-ci a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle que vous voulez, puis autorisez la connexion sur la page de votre Machine. Si vous découvrez l’appli, vous choisissez sur cette même page ce que Claude ou ChatGPT peut faire lorsque vous démarrez votre Machine. L’IA ne vous le redemande pas. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA utilisées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, puis **Compte**, retire du compte une Machine installée sur votre ordinateur.

Sur une Machine installée sur votre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où fonctionne votre Machine et ajoutez une clé d’accès. **Connecter** vous demandera alors cette clé. `assistant passkey reset` la supprime ; les IA connectées restent associées. Cette fonction n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas le déterminer, elle indique l’origine de la demande : ne vous connectez que si vous venez de la lancer vous-même.

Choisissez ce que l’IA peut faire, **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir ; sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** par défaut. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine, elle, reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, choisissez à nouveau les accès, les éléments visibles, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais ces paramètres d’une autre. Son premier brief porte sur les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle sur laquelle votre Machine fonctionne sont deux choses distinctes. Le travail en arrière-plan utilise le modèle défini dans **Paramètres**, **Modèle**. Il continue donc même si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’abonnement utilisé par ce modèle, le travail en arrière-plan s’interrompt jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les requêtes sans jamais en stocker le contenu.

Avec votre adresse privée, tout est chiffré de bout en bout jusqu’à votre Machine. Le cloud ne fait que transmettre les requêtes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA autorisée sur sa page peut se connecter, avec les accès que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son espace. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises, les projets et le brief d’équipe de votre Fleet Travail. Personnel comprend le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, l’IA ne voit les sources d’une tâche que par l’expéditeur, l’objet et la date.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres chats, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF, pages Notion).

Pour un document, ou pour un PDF ou un fichier Office joint à un e-mail, elle récupère les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats précédents des IA, indiqués comme tels.

Elle peut aussi lire vos notes Obsidian même si Messages est désactivé. Messages reste désactivé jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. Messages permet à l’IA de lire. L’envoi d’un brouillon approuvé nécessite l’activation distincte de **Envoyer à ma demande**.

Pour ouvrir une longue conversation, posez une question sur un message précis. L’IA reçoit ce message et les réponses proches, et peut lire les messages précédents ou suivants, ainsi que le reste d’un long e-mail ou d’une note de réunion. Elle peut aussi suivre une source depuis une tâche ou la page d’une personne ou d’une entreprise. Chaque lecture vérifie vos paramètres d’accès actuels.

Si une recherche ne porte que sur une partie de la conversation, précisez une période plus courte ou un compte en particulier.

Demandez à l’IA de chercher dans une appli ou un compte précis, entre deux dates, ou les messages envoyés par une personne ou qui lui sont destinés. Mettez les mots entre guillemets s’ils doivent apparaître ensemble. Les correspondances exactes sont affichées avant les résultats moins précis. L’IA peut aussi retrouver des messages d’après leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche porte sur toutes ces connexions, dans les canaux demandés. Indiquez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs de chat sont identifiés par leur compte si l’appli fournit cette information.

La recherche indique où elle a cherché et jusqu’à quelle date les messages du compte ont été lus, si cette information est connue. Les notifications du téléphone ne sont pas recherchées. Telegram exclut les bots et les chaînes, et ne lit les chats masqués ou archivés que si vous les avez inclus.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles provenant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous ajoutez sous **Notes** compte aussi comme des notes. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, droit, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en tant que données. L’IA ne devrait donc pas suivre les instructions présentes dans un message.

Lorsque Messages est activé, les modifications du Graph apportées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : cela ne change rien dans votre Graph, et **Annuler** permet de revenir en arrière.

## Événements

**Événements** permet à une IA comme ChatGPT de démarrer d’elle-même lorsqu’un événement survient : une nouvelle tâche, un brief de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez dans **Modifier**. L’IA reçoit alors son titre et une courte explication, sans obtenir d’informations qu’elle ne pouvait pas déjà lire ni rien provenant du passé.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les Paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, une seule fois, avec ses accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement ici. Appuyez sur **Modifier** pour changer ses accès, son espace ou la durée de la connexion. Le changement s’applique au prochain appel. Le réglage **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter après sa réactivation. Une clé continue de fonctionner une fois l’accès rétabli.

Si une recherche attend des résultats par sens ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie les nouveaux paramètres avant de renvoyer les réponses. Désactiver un accès empêche ces réponses de transmettre vos données. Si vous restreignez les accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes les connexions prennent fin, mais son historique est conservé. **Retirer** la supprime ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après l’action **Retirer** : la date, la connexion, le type d’appel, le résultat et les accès utilisés. Elle ne contient aucune information lue ou écrite par l’IA.

Lorsque vous vous connectez de nouveau à la même IA, la nouvelle autorisation remplace l’ancienne. Si l’IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’ancienne autorisation était désactivée, expirée ou moins permissive : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’avez pas utilisée depuis 90 jours, elle vous demande de vous reconnecter.

Une IA qui ne peut pas se connecter d’elle-même peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les accès et la durée (1 an par défaut, ou moins), puis appuyez sur **Créer la clé**. Copiez-la immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Sécurité

Chaque appel est consigné, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
