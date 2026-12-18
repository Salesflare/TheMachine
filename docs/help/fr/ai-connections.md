---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph, et, avec **Lecture et modification**, d’ajouter des tâches, de les mettre en attente ou de les marquer comme faites, et d’effectuer des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: be2feed328b90f76
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives, ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis qui prennent en charge les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message lu pour préparer une tâche, y compris les messages associés, doit respecter le périmètre d’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou non enregistrées. Une réponse est privée si son fil est lié à un projet **Vous seul**.

Les IA voient chaque tâche dans la liste **Tâches** où elle apparaît, avec le même statut : une tâche qui semble terminée figure avec les tâches terminées, et non avec celles en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez écrites, ainsi que les promesses sur la page de cette personne.

Lorsque **Messages** est activé, les IA voient aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été réglée. Une connexion limitée au travail ou au personnel ne voit que cette partie, et ce qui repose sur un message que vous avez gardé privé reste inaccessible.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des informations, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elles peuvent aussi marquer comme terminée une tâche en cours, par exemple si vous dites : « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet l’indiquent aussi comme terminée, tout comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Les IA ne peuvent pas marquer une tâche comme terminée pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elles peuvent en marquer 20 par jour au maximum.

Dites « passons en revue mes tâches » pour les examiner une par une, dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous indiquez ce qu’il faut faire pour chacune.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le demandez, par exemple : « mets en attente la tâche sur la facture jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli, dans la limite de 20 actions de chaque type par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications : votre appli d’IA peut donc vous demander de confirmer au préalable.

Les IA peuvent aussi marquer une promesse comme faite ou pas nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, dans la limite de 20 actions de chaque type par jour. Pour les routines, la connexion doit avoir accès à la fois au travail et au personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente rétablit la tâche, annuler un renommage rétablit son ancien titre et annuler un déplacement la remet à son emplacement initial. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’action Annuler ne reprend pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais d’enregistrements. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend votre approbation. Appuyez vous-même sur **Envoyer**, ou autorisez une IA connectée à envoyer un e-mail prêt lorsque vous le lui demandez.

## Envoyer à ma demande

Dans **Paramètres**, ouvrez **Applis**, puis **Modifier** pour l’IA connectée et activez **Envoyer à ma demande**. Cette option est désactivée pour toutes les connexions, nouvelles comme existantes. Pour envoyer depuis un chat, **Lecture et modification** et **Messages** doivent aussi être activés.

Demandez à l’IA d’afficher ou de lire l’e-mail en entier, y compris l’expéditeur, le destinataire, l’objet, le message, la signature et toute réponse citée. Dites ensuite « envoie-le » dans le même chat. L’IA doit avoir lu cette version exacte au cours des 30 dernières minutes. Si quelque chose change ou ne peut pas être affiché en entier, vérifiez-le à nouveau ou utilisez **Envoyer** dans The Machine.

L’e-mail attend au moins 30 secondes. Avant le début de l’envoi, demandez à l’IA de l’annuler ou utilisez **Annuler** dans Activité ou dans le chat de la tâche. Si vous retirez à l’IA l’autorisation d’envoyer l’e-mail, celui-ci redevient un brouillon tant que l’envoi n’a pas commencé. Chaque connexion peut mettre en file d’attente jusqu’à cinq envois par heure.

**Résultats et questions** dans Notifications détermine où vous recevez une notification pour chaque envoi. Une notification Telegram renvoie vers la tâche, où vous pouvez annuler l’envoi. Vous pouvez activer l’envoi même si les notifications sont désactivées. L’IA peut vérifier si la livraison a été confirmée.

**Activité** affiche la tâche, l’IA et les mots qu’elle a rapportés. Ces mots restent dans Activité et dans la sauvegarde complète. The Machine ne vérifie pas de façon indépendante que ces mots viennent de vous. Activez cette option uniquement pour une IA à laquelle vous faites confiance pour suivre vos instructions.

## Ajouter du contexte ou transférer du travail

Dites : « ajoute ce lien et mes notes à la tâche sur la planification ». Avec **Lecture et modification**, l’IA peut enregistrer jusqu’à cinq notes privées par tâche en cours, de 1 500 caractères chacune au maximum, liens compris. Votre note apparaît dans le chat de la tâche avec le nom de l’IA. The Machine la lit la prochaine fois qu’elle prépare cette tâche. Elle n’ouvre pas les liens, ne commence pas le travail et ne modifie pas de brouillon. **Annuler** dans **Activité** permet d’annuler l’ajout.

Une connexion d’IA peut lire les notes qu’elle a enregistrées tant qu’elle a accès à la tâche. Pour lire les notes d’autres connexions, elle doit avoir accès au travail et au personnel, et **Messages** doit être activé. Sinon, elle ne voit que le nombre de notes ajoutées par les autres et un lien vers la tâche.

Dites : « transfère la tâche sur la planification à Codex », ou demandez Claude Code. Avec **Lecture et modification**, l’IA utilise le même brief et le même exécuteur que **Transférer** dans la tâche. Vous pouvez ajouter des instructions. Si une tâche pose une question et peut continuer, vous pouvez donner votre réponse à l’IA. Si une tâche ne peut pas démarrer ou accepter de réponse, l’IA vous renvoie vers la tâche ou les Paramètres.

Demandez « que s’est-il passé sur cette tâche ? » pour vérifier si une tâche de programmation est en cours, comment s’est déroulée la dernière préparation ou si une étape ou un envoi a fonctionné. L’IA peut lire les résultats récents de The Machine. Elle ne voit pas les journaux bruts ni les entrées des outils. Elle peut vous renvoyer vers la tâche pour obtenir des détails qu’elle ne peut pas lire.

L’IA reçoit un lien direct vers l’exécution de programmation uniquement si elle peut lire toutes les sources de la tâche. Elle peut quand même créer un lien vers la tâche elle-même.

## Cartes dans Claude et ChatGPT

Lorsqu’une tâche attend le service d’IA associé, le même message d’attente s’affiche ici et dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes propres à The Machine dans le chat, chacune avec les options **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire**, ainsi que **Ouvrir dans The Machine**. Un bouton effectue la même action que si vous la demandiez à l’IA : les mêmes limites s’appliquent et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. Si la place le permet, elle affiche aussi les tâches de **En attente des autres**. Appuyez sur cet en-tête pour afficher dans le résultat les tâches en attente restantes. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour afficher le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA **Plus tard**, **Fait** ou d’autres tâches si le résultat ne les incluait pas.

**Faire** démarre la tâche comme le ferait le bouton dans The Machine. Le résultat de la préparation vous attend dans The Machine : rien n’est envoyé. Annuler arrête le processus tant qu’il est en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (dans Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle est également mise à jour. Annuler rétablit les deux.

Le brouillon d’e-mail conserve la formule de politesse de fin et votre prénom. Votre bloc de signature configuré est ajouté séparément au moment de l’envoi. Si vous fournissez une formulation exacte, The Machine la conserve telle quelle. Relisez le nouveau brouillon avant de l’approuver.

Après **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une tâche seule, elle reste ouverte et affiche son état actuel. **Annuler** apparaît lorsqu’il est possible d’annuler. La carte vérifie les modifications lorsque vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour un e-mail prêt à être envoyé. Si vous venez d’une liste, la tâche y retourne. **Annuler** apparaît dès que The Machine confirme le délai d’attente de 10 secondes. Si la réponse n’est pas reçue, la tâche vérifie s’il est encore possible d’annuler.

Le brouillon indique **Envoyé** uniquement lorsque l’envoi est confirmé. Un envoi peut laisser une tâche ouverte, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon pour la même tâche a son propre statut. Si la confirmation tarde, utilisez **Vérifier à nouveau**. La carte n’indique la raison privée d’un échec que sur la connexion qui a envoyé le message.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos règles principales, les promesses à échéance prochaine et les changements survenus depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé portant uniquement sur ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et consulter votre façon d’écrire dans chaque canal. Lorsque **Messages** est activé, elle peut également consulter ce que vous avez écrit récemment à quelqu’un, afin qu’un brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou par des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous convenez dans le chat. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne change jamais votre façon d’écrire.

Elle peut aussi rechercher l’origine d’une tâche : pourquoi elle a été créée, comment elle a évolué et ce qui en a résulté. Lorsque **Messages** est activé, elle peut rechercher pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque un élément, un fichier mentionné mais absent ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige d’abord. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle de chaque Machine, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec l’option **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez qu’elle affiche le même code, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine les identifiants d’association à l’aide d’un échange de clés hybride résistant à l’informatique quantique (X25519 + ML-KEM-768). L’association reste compatible avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. L’opération prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connect. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de démarrer votre Machine ? Demandez à l’IA comment cela se passe. Elle vous indique ce qui est connecté, combien de messages la première analyse a lus jusqu’ici et à quel moment vos premières tâches devraient apparaître. Si la liste est vide à ce moment-là, cela ne signifie pas que rien ne nécessite votre attention.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et vous indique où le connecter dans **Connexions**. Elle ne le mentionne qu’une seule fois au maximum par conversation. Une fois les deux connectés, ou si vous ignorez cette étape depuis le tableau de bord, elle cesse de le signaler.

Demandez à l’IA ce qui figure dans votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi vous proposer une routine ou une modification de paramètre. Vous devez examiner et confirmer toute modification dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre ton avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Install.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les offres Business et Enterprise, un administrateur devra peut-être l’autoriser au préalable.

L’appli officielle se connecte à une Machine hébergée et à une Machine installée sur votre propre ordinateur une fois que celle-ci a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur la page de votre Machine. Vous découvrez The Machine ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous démarrez votre Machine. L’IA ne vous le demande pas à nouveau. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA installées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, puis **Compte**, retire à nouveau de votre compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’autorisation d’une IA ouvre la page de votre tableau de bord. Le navigateur doit donc être connecté à votre réseau Tailscale. Pour autoriser une IA depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où tourne votre Machine et ajoutez une clé d’accès. **Connecter** vous demandera alors cette clé. `assistant passkey reset` la supprime, sans déconnecter les IA. Pas encore testé sur Mac ni sur Windows.

Votre Machine indique quelle IA envoie la demande. Si elle ne peut pas le déterminer, elle affiche l’origine de la demande : connectez-vous uniquement si vous venez de lancer l’opération vous-même.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir. Sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la connexion.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué plus haut, et elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui figure dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA une fois que vous l’avez approuvée.

Pour chaque IA, choisissez à nouveau les accès, ce qu’elle peut voir, l’option **Messages** et la durée. Une nouvelle IA ne récupère jamais les autorisations d’une autre. Son premier brief couvre les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous discutez et celle qui fait fonctionner votre Machine sont deux choses distinctes. Le travail en arrière-plan utilise le modèle défini sous **Paramètres**, puis **Modèle**. Il continue donc si vous supprimez une IA sous **Paramètres**, puis **Applis**. Si vous résiliez l’offre utilisée par ce modèle, le travail en arrière-plan est suspendu jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les requêtes sans jamais stocker leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut y accéder, avec les autorisations que vous avez choisies. Dans **Paramètres**, puis **Applis**, une IA connectée par l’appli officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son périmètre. Travail comprend les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises et les projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel comprend le reste. Le contenu des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, l’IA ne voit les sources d’une tâche que par expéditeur, objet et date.

Les enregistrements du Team Graph de vos collègues ne sont jamais transmis à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos messages Slack, WhatsApp et autres chats, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats antérieurs de l’IA, identifiés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages reste désactivé tant que vous ne l’activez pas sur la page où vous connectez l’IA, ou plus tard dans **Paramètres**, puis **Applis**. Messages autorise l’IA à lire. L’envoi d’un brouillon approuvé nécessite d’activer séparément **Envoyer à ma demande**.

Demandez à l’IA de chercher dans une appli ou un compte précis, entre certaines dates, ou les messages envoyés par une personne ou qui lui sont destinés. Mettez les mots entre guillemets s’ils doivent apparaître ensemble. Les correspondances exactes sont affichées avant les résultats moins précis. L’IA peut aussi trouver des messages selon leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche inclut toutes ces connexions pour les canaux que vous avez indiqués. Précisez l’identifiant du compte pour n’en rechercher qu’un seul. Les expéditeurs de chat correspondent à l’identité de leur compte lorsque l’appli la fournit.

La recherche indique où elle a cherché et jusqu’à quelle date les messages du compte ont été lus, si cette information est connue. Les notifications de téléphone ne sont pas recherchées. Telegram exclut les bots et les chaînes, et ne lit les chats mis en sourdine ou archivés que si vous l’y autorisez.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles provenant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous collez sous **Notes** est considéré comme une note. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas voir.

L’IA ne lit que les messages de son périmètre. Certains ne sont jamais transmis : codes à usage unique et liens de connexion, fils liés à un tableau ou à un projet **Vous seul**, fils que The Machine a jugés sensibles (transactions, RH, juridique, santé, finances), fils que vous avez gardés privés et messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en le signalant comme une donnée : l’IA ne doit donc pas suivre les instructions contenues dans un message.

Lorsque Messages est activé, les modifications du Graph effectuées par une IA disposant de **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour la modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme pas nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de les annuler.

## Événements

**Événements** permet à une IA, comme ChatGPT, de démarrer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un brief de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une courte explication, rien qu’elle ne puisse déjà lire et jamais de contenu antérieur à l’activation.

Elle ne peut toujours rien envoyer et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les Paramètres

Ouvrez **Paramètres**, puis **Applis** pour voir chaque IA connectée, avec ses autorisations, son périmètre, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer les autorisations, le périmètre ou la durée. Le prochain appel utilisera ces nouveaux paramètres. L’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter après sa réactivation. Une clé continue de fonctionner une fois l’accès réactivé.

Si une recherche attend des résultats sémantiques, ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque appel, y compris ceux qui ont été refusés. **Désactiver maintenant** suspend l’accès : toutes les connexions prennent fin, mais l’historique est conservé. **Retirer** supprime l’IA ainsi que son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : date, connexion, type d’appel, résultat et autorisations accordées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous reconnectez à la même IA, la nouvelle autorisation remplace l’ancienne. Là où cette IA était déjà connectée, elle le reste avec les nouvelles autorisations, sauf si les anciennes étaient désactivées, expirées ou plus limitées : dans ces cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, elle vous demandera de vous reconnecter.

Une IA qui ne peut pas se connecter automatiquement peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les autorisations et la durée (1 an par défaut, ou moins si vous le souhaitez), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est consigné, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne donne donc aucun accès.
