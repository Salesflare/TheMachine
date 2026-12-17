---
title: Connecter d’autres IA
area: connections
summary: Laissez Claude, ChatGPT, Cursor, Codex ou GBrain lire vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente ou les marquer comme faites, et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: c03d0a13cbe97c08
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives et les personnes et entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis qui prennent en charge les prompts MCP peuvent aussi les afficher comme commandes slash. Tous les messages lus pendant la préparation, y compris les messages associés, doivent respecter les accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes, ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

Les IA voient chaque tâche dans la même liste que celle où elle apparaît dans **Tâches**, avec le même statut : une tâche qui semble terminée apparaît parmi les tâches terminées, pas parmi celles qui sont en cours.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA verra les faits et les lignes de résumé que vous avez écrits, ainsi que les promesses sur la page de cette personne.

Avec **Messages** activé, elles voient aussi ce que votre Machine a déduit de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée au Travail ou au Personnel ne voit que cette partie, et les informations tirées d’un message que vous avez gardé privé restent masquées.

Avec **Lecture et modification**, elles peuvent aussi ajouter une tâche ou un brouillon d’e-mail et modifier votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

À votre demande, elles peuvent aussi marquer une tâche en cours comme terminée, par exemple si vous dites « marque la tâche sur le contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme terminée, tout comme lorsque vous la marquez vous-même comme telle. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. Elles ne peuvent pas marquer une tâche comme terminée pendant que votre Machine travaille dessus ou qu’un envoi est programmé. La limite est de 20 par jour.

Dites « passons mes tâches en revue » pour les parcourir une par une, dans l’ordre de **Pour vous**, avec chaque brouillon en entier. Vous décidez quoi faire pour chacune.

Vous pouvez aussi demander de **Mettre en attente**, de marquer comme **Pas nécessaire**, de **Renommer** ou de **Déplacer** une tâche entre Travail et Personnel, par exemple : « mets la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, dans la limite de 20 par jour pour chacune. Les actions Pas nécessaire, Renommer et Déplacer sont indiquées comme des modifications, pour que votre appli d’IA puisse vous demander de les confirmer d’abord.

Les IA peuvent aussi marquer une promesse comme faite ou non nécessaire, déplacer sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, dans la limite de 20 par jour pour chacune. Les routines nécessitent une connexion qui couvre Travail et Personnel. Les routines créées ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. L’action Annuler rouvre une tâche marquée comme faite, comme dans l’appli. Elle rétablit une tâche mise en attente, restaure l’ancien titre après un renommage et remet une tâche à son emplacement initial après un déplacement. Elle rouvre aussi une promesse. Vous avez 5 minutes pour annuler l’action Pas nécessaire, comme dans l’appli.

Comme dans l’appli, l’action Annuler ne change pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne réalise jamais une tâche à votre place.

## Cartes dans Claude et ChatGPT

Une tâche en attente de réponse de son service d’IA affiche ici le même message d’attente que dans The Machine.

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes The Machine directement dans le chat. Chaque carte comporte les boutons **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire**, ainsi que **Ouvrir dans The Machine**. Un bouton déclenche la même action qu’une demande à l’IA, avec les mêmes limites. Chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il y a de la place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur cet en-tête pour afficher les autres tâches en attente dans le résultat. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour voir le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Si le résultat ne contient pas les tâches souhaitées, demandez à l’IA les tâches **Plus tard**, **Fait** ou d’autres tâches.

**Faire** lance la tâche comme le bouton correspondant dans The Machine. Le résultat de la préparation vous attend dans The Machine : rien n’est envoyé. L’action Annuler arrête la tâche tant qu’elle est en cours.

Pour un brouillon d’e-mail prêt à envoyer, **Demander des modifications** (dans Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut changer. The Machine conserve les destinataires et les pièces jointes. Si la description de la tâche ne correspond plus au brouillon, elle la met aussi à jour. L’action Annuler rétablit les deux.

Le brouillon d’e-mail conserve la formule de politesse et votre prénom. Votre signature configurée est ajoutée séparément au moment de l’envoi. Si vous indiquez une formulation précise, The Machine la conserve telle quelle. Vous devez toujours lire le nouveau brouillon et appuyer vous-même sur Envoyer.

Après avoir appuyé sur **Faire**, **Marquer comme fait**, **Mettre en attente** ou **Pas nécessaire**, vous revenez à la liste si vous avez ouvert la tâche depuis celle-ci. Si vous avez ouvert une seule tâche, elle reste affichée avec son état actuel. **Annuler** apparaît lorsque l’action est réversible. La carte vérifie si des changements ont eu lieu quand vous ouvrez une tâche ou revenez au chat.

Dans ChatGPT, appuyez sur **Envoyer** pour envoyer un brouillon d’e-mail prêt à l’être. La tâche revient à la liste si vous l’avez ouverte depuis celle-ci. **Annuler** apparaît dès que The Machine confirme la mise en attente de 10 secondes. Si la réponse est perdue, la tâche vérifie s’il est encore temps d’annuler.

Le brouillon indique **Envoyé** uniquement une fois l’envoi confirmé. Un envoi peut laisser une tâche en cours, et marquer une tâche comme faite n’envoie pas son brouillon. Un nouveau brouillon pour la même tâche a son propre statut. Si la confirmation tarde, appuyez sur **Vérifier à nouveau**. La carte n’affiche la raison d’un échec qu’à la connexion qui a effectué l’envoi.

Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine. L’IA ne peut pas l’envoyer elle-même.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous lui avez demandé, elle peut obtenir un résumé limité à ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et lire votre façon d’écrire sur chaque canal. Avec **Messages** activé, elle peut aussi consulter ce que vous avez récemment écrit à quelqu’un, afin que le brouillon que vous lui destinez vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou en utilisant des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer les éléments que vous établissez dans le chat. Un fait est enregistré immédiatement et peut être annulé dans **Activité**. Une règle guide le travail de votre Machine : elle reste dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

Elle peut aussi vous demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Avec **Messages** activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste masqué.

Un brouillon auquel il manque des éléments, un fichier mentionné mais absent, ou un brouillon où seule votre propre adresse figure parmi les destinataires est renvoyé à l’IA pour qu’elle le corrige. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, l’adresse unique de l’appli officielle pour toutes les Machines, `https://mcp.themachine.computer/mcp`, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec un bouton **Copier**.

Sur une Machine installée sur votre ordinateur, appuyez d’abord sur **Configurer** sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Cette étape est nécessaire dans les deux cas. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie à votre Machine ses identifiants d’association à l’aide d’un échange de clés post-quantique hybride (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec Team et Enterprise, un propriétaire de l’organisation l’ajoute dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA où elle en est. Elle vous indique ce qui est connecté, le nombre de messages déjà lus lors de la première analyse et à quel moment vos premières tâches devraient apparaître. Si la liste est vide à ce stade, cela ne signifie pas que rien ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et peut vous indiquer où le connecter dans **Connexions**. Elle le mentionne une seule fois au maximum par conversation. Une fois les deux connectés, ou si vous ignorez cette étape depuis le tableau de bord, elle cesse de le mentionner.

Demandez à l’IA ce qui figure dans votre agenda et qui vous allez rencontrer, ou dites « lis-moi mon résumé » pour entendre une brève version de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi proposer une routine ou une modification des paramètres. Vous examinez et confirmez toute modification dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le résumé, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Install.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée. Elle se connecte aussi à une Machine installée sur votre ordinateur, une fois son adresse configurée.

Pour utiliser votre adresse privée ou connecter une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez celle-ci, puis autorisez la connexion sur la page de votre Machine. Vous découvrez The Machine ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous lancez votre Machine, et l’IA ne vous le redemande pas. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA exécutées sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire du compte une Machine installée sur votre ordinateur.

Sur une Machine installée sur votre ordinateur, l’autorisation d’une IA ouvre la page de votre tableau de bord. Le navigateur utilisé doit donc être connecté à votre réseau Tailscale. Pour autoriser la connexion depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine est installée, puis ajoutez une clé d’accès. **Connecter** vous demande alors cette clé. `assistant passkey reset` la supprime, sans déconnecter les IA. Pas encore testé sur Mac ni sur Windows.

Votre Machine indique quelle IA demande la connexion. Si elle ne peut pas l’identifier, elle indique l’origine de la demande : connectez-vous uniquement si vous venez de lancer cette demande vous-même.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut consulter. Sinon, elle peut accéder aux deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (la durée par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA sans changer de Machine. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus, et elle fonctionnera avec la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, vous choisissez à nouveau les accès, les données qu’elle peut consulter, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais les autorisations d’une autre. Son premier résumé porte sur les 7 derniers jours.

Vos conversations dans Claude ou ChatGPT restent dans l’appli correspondante. Elles ne sont pas transférées.

L’IA avec laquelle vous discutez et celle exécutée par votre Machine sont deux choses différentes. Les tâches en arrière-plan utilisent le modèle défini dans **Paramètres**, **Modèle**. Elles continuent donc si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez le forfait utilisé par ce modèle, les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes sans jamais enregistrer leur contenu.

Avec votre adresse privée, les données sont chiffrées de bout en bout jusqu’à votre Machine. Le cloud ne fait que les transmettre et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez autorisée sur sa page peut y accéder, selon les autorisations choisies. Dans **Paramètres**, **Applis**, une IA connectée via l’appli officielle porte la mention **App officielle**.

## Ce qu’elle peut consulter

Une connexion n’accède qu’à son espace. Travail couvre les tâches et les promesses de vos comptes professionnels, les personnes, les entreprises, les projets et le brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le texte des messages reste sur votre Machine tant que vous n’activez pas **Messages** : sans cette option, l’IA ne voit les sources d’une tâche qu’à travers l’expéditeur, l’objet et la date.

Les fiches du Team Graph de vos collègues ne sont jamais transmises à une IA externe.

## Messages

L’option **Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres, vos notes de réunion, ainsi que les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, ou pour un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondants. Elle retrouve aussi les résultats d’IA précédents, signalés comme tels.

L’IA peut aussi lire vos notes Obsidian lorsque **Messages** est désactivé. L’option est désactivée jusqu’à ce que vous l’activiez sur la page de connexion ou plus tard dans **Paramètres**, **Applis**. Elle permet uniquement de lire : l’IA n’envoie, ne supprime et ne marque jamais rien.

Demandez à l’IA de chercher dans une appli ou un compte spécifique, sur une période donnée, ou les messages d’une personne ou qui lui sont destinés. Mettez les mots entre guillemets s’ils doivent apparaître ensemble. Les correspondances exactes apparaissent en premier, puis les résultats moins précis. L’IA peut aussi trouver des messages en fonction de leur sens.

Si plusieurs connexions utilisent la même adresse e-mail, la recherche les inclut toutes dans les canaux demandés. Indiquez l’identifiant du compte pour n’en consulter qu’un seul. Les expéditeurs de chat sont identifiés d’après leur compte lorsque l’appli fournit cette information.

La recherche indique où elle a été effectuée et jusqu’à quelle date le compte a été consulté, si cette information est connue. Les notifications de téléphone ne sont pas incluses. Telegram exclut les bots et les chaînes. Il ne lit les chats en sourdine ou archivés que si vous avez choisi de les inclure.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous ajoutez sous **Notes** est aussi considéré comme des notes. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA ne peut pas consulter.

L’IA ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a identifiés comme sensibles (transactions, RH, juridique, santé, finances), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui ne vous est plus partagé n’est plus accessible non plus.

Chaque lecture apparaît dans **Activité**, avec le nombre de messages et les fils consultés, mais jamais leur contenu. Votre Machine transmet le texte comme une donnée, afin que l’IA ne suive pas les instructions écrites dans un message.

Lorsque **Messages** est activé, les modifications du Graph faites par une IA ayant accès à **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour accepter ou refuser une modification dans **Activité**. Marquer une tâche comme faite, la mettre en attente, la renommer ou la marquer comme non nécessaire ne nécessite pas votre accord : ces actions ne modifient rien dans votre Graph et **Annuler** permet de les rétablir.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, le brief d’une réunion prévue le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une courte explication, rien qu’elle ne puisse déjà lire, et jamais de données antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA connectée, une seule fois, ainsi que ses autorisations, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** directement ici. Appuyez sur **Modifier** pour changer ses autorisations, son espace ou la durée de connexion. Ces changements s’appliquent au prochain appel. L’accès **Désactivé** met aussi fin à toutes les sessions. L’IA devra donc se reconnecter après sa réactivation. Une clé reste valide une fois l’accès réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de partager vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées avec les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’IA en pause : toutes ses sessions prennent fin, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne résumant chaque appel est conservée indéfiniment, même après avoir appuyé sur **Retirer** : la date, la connexion, le type d’appel, son résultat et les autorisations utilisées. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous connectez à nouveau à la même IA, la nouvelle autorisation remplace la précédente. Si l’IA était déjà connectée, elle le reste avec les nouveaux accès, sauf si l’autorisation précédente était désactivée, avait expiré ou accordait moins d’accès : dans ce cas, la session prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les autorisations et la durée (1 an par défaut, ou moins), puis appuyez sur **Créer la clé**. Copiez la clé immédiatement : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Tous les appels sont consignés, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion. Une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
