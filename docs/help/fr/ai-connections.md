---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de lire vos tâches et votre Graph, et, avec Lecture et modification, d’ajouter des tâches, de les mettre en attente ou de les marquer comme faites, et d’effectuer des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0167c1e2be5d1b71
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent lire vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives et les personnes et entreprises de votre Graph.

Demandez à l’IA de lister vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Tous les messages lus pour la préparation, y compris les messages associés, doivent respecter le périmètre Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

Elles voient chaque tâche à l’endroit où elle figure dans votre liste **Tâches**, avec le même statut : celles qui semblent terminées apparaissent parmi les tâches terminées, pas parmi les tâches ouvertes.

Demandez qui vous doit encore quelque chose, ce que vous avez promis ou ce qui a été réglé récemment. Posez une question sur une personne : l’IA voit les faits et les lignes de résumé que vous avez rédigés, ainsi que les promesses sur la page de cette personne.

Si **Messages** est activé, elle voit aussi ce que votre Machine a écrit à partir de vos messages, par exemple comment une promesse a été tenue. Une connexion limitée à Travail ou Personnel ne voit que cette partie. Les informations provenant d’un message que vous avez gardé privé restent exclues.

Avec **Lecture et modification**, elle peut aussi ajouter une tâche ou un brouillon d’e-mail et mettre à jour votre Graph : enregistrer un fait, ajouter une personne ou une entreprise, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Si vous le demandez, elle peut aussi marquer une tâche ouverte comme terminée, par exemple « marque celle du contrat comme terminée ». Cela fonctionne comme **Marquer comme fait** dans l’appli : la page de tâche partagée et votre Fleet la voient aussi comme terminée, comme lorsque vous la marquez vous-même. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme terminée pendant que votre Machine travaille dessus ou qu’un envoi est programmé. Elle peut en marquer au maximum 20 par jour.

Dites « parcourons mes tâches » pour les examiner une par une, dans l’ordre de **Pour vous**, avec chaque brouillon affiché en entier. Vous choisissez quoi faire de chacune.

C’est pareil pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** une tâche entre Travail et Personnel, si vous le demandez : « mets celle de la facture en attente jusqu’à lundi ». Chaque action fonctionne comme son bouton dans l’appli, avec un maximum de 20 par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, afin que votre appli d’IA puisse vous demander confirmation au préalable.

L’IA peut aussi marquer une promesse comme terminée ou pas nécessaire, modifier sa date, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme son bouton dans The Machine, avec un maximum de 20 par jour. Les routines nécessitent une connexion qui voit Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme terminée la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un renommage rétablit l’ancien titre et annuler un déplacement remet la tâche à sa place. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, Annuler ne retire pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** suivi de leur nom, et votre Machine le traite comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et ne fait jamais le travail d’une tâche à votre place.

## Cartes dans Claude et ChatGPT

Claude et ChatGPT peuvent afficher vos tâches sous forme de cartes The Machine dans le chat, avec **Faire**, **Marquer comme fait**, **Mettre en attente** et **Pas nécessaire** sur chacune, ainsi que **Ouvrir dans The Machine**. Un bouton fait la même chose que si vous le demandiez à l’IA : les mêmes limites s’appliquent, et chaque modification apparaît dans **Activité**, avec **Annuler**.

La liste courte affiche d’abord **Pour vous**. S’il y a de la place, elle affiche aussi des tâches de **En attente des autres**. Appuyez sur cet intitulé pour afficher les tâches en attente restantes dans le résultat. Les nombres indiquent combien il y en a, même si l’IA en a demandé moins.

Appuyez sur **Tout** pour voir le résultat complet, puis utilisez l’option Afficher ici de votre appli de chat pour revenir à la liste courte. Demandez à l’IA d’afficher **Plus tard**, **Fait** ou d’autres tâches si elles n’apparaissent pas dans le résultat.

**Faire** lance la tâche comme le bouton dans The Machine. Ce qui est préparé vous attend dans The Machine, rien n’est envoyé. Annuler arrête la tâche tant qu’elle est encore en cours.

Pour un brouillon d’e-mail prêt, **Demander des modifications** (sous Plus) propose des modifications rapides. Vous pouvez aussi indiquer dans le chat ce qu’il faut changer. The Machine réécrit uniquement le texte du brouillon et affiche la nouvelle version. Les destinataires et les pièces jointes restent les mêmes, et vous devez toujours appuyer vous-même sur Envoyer. Annuler rétablit l’ancien brouillon.

Après avoir appuyé sur un bouton, la carte indique ce qui s’est passé et affiche **Annuler** juste là. Vos propres actions sur la carte ne comptent pas dans la limite quotidienne de l’IA.

Dans ChatGPT, un brouillon d’e-mail prêt s’affiche dans la carte avec **Envoyer**. Il est envoyé uniquement si vous appuyez sur le bouton, et vous avez quelques secondes pour **Annuler**. L’IA ne peut pas l’envoyer elle-même. Dans Claude, **Vérifier et envoyer** ouvre le brouillon dans The Machine.

## Ce qu’elle apprend de vous

Au début d’un chat, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et les changements depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut obtenir un résumé portant uniquement sur ce sujet. Elle peut aussi rechercher des règles et des faits pertinents dans **Apprentissage**, et voir votre façon d’écrire dans chaque canal. Si **Messages** est activé, elle peut aussi consulter ce que vous avez écrit récemment à une personne, afin que le brouillon qui lui est destiné vous ressemble.

L’IA peut rechercher des règles et des faits par leur sens ou avec des mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous décidez dans le chat. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle oriente le travail de votre Machine : elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle a été créée, comment elle a changé et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste exclu.

Un brouillon auquel il manque un élément, un fichier mentionné mais absent, ou un brouillon qui ne contient que votre propre adresse est renvoyé à l’IA pour être corrigé. Si une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un seul.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine**, vous trouverez **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse**, vous trouverez l’adresse officielle, `https://mcp.themachine.computer/mcp`, commune à toutes les Machines, ainsi que **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, chacune avec **Copier**.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le code affiché est le même, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Les deux méthodes nécessitent cette étape. Dans un terminal, `assistant pair` fait la même chose.

Lorsque le compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association à votre Machine à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association reste compatible avec les comptes utilisant la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans le répertoire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les offres Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

Vous venez de lancer votre Machine ? Demandez à l’IA comment ça se passe. Elle vous indique ce qui est connecté, combien de messages elle a lus lors de son premier examen et vers quand vos premières tâches seront disponibles. Si la liste est vide à ce moment-là, cela ne signifie pas qu’aucune tâche ne vous attend.

Si votre messagerie ou votre agenda n’est pas encore connecté, l’IA le sait et vous indique où le faire dans **Connexions**. Elle ne le mentionne qu’une fois par conversation. Dès que les deux sont connectés ou que vous avez ignoré cette étape sur le tableau de bord, elle cesse de le mentionner.

Demandez à l’IA ce qui figure dans votre agenda et avec qui vous avez rendez-vous, ou dites « lis-moi mon brief » pour écouter une version courte de votre résumé du matin. Elle lit votre agenda, mais ne peut pas ajouter ni modifier d’événements.

Demandez à l’IA quelles sources sont connectées ou demandez-lui un lien pour en ajouter une. Elle peut aussi suggérer une routine ou une modification des paramètres. Vous devez examiner et confirmer chaque modification dans The Machine.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le brief, puis vos règles et votre style avant la rédaction. Appuyez sur **Télécharger** à côté de **Compétence Claude**, puis ouvrez Personnaliser, Compétences dans Claude et importez-la.

Pour utiliser une adresse dans Claude à la place, ouvrez Personnaliser, Connecteurs, appuyez sur + Ajouter, puis sur Ajouter un connecteur personnalisé. Nommez-le The Machine, collez l’adresse, appuyez sur Continuer, puis sur Ajouter.

Sur un ordinateur, ouvrez **Claude Code, Codex, VS Code**. Pour Claude Code ou Codex, copiez la commande, exécutez-la dans un terminal et connectez-vous dans votre navigateur. Pour VS Code, appuyez sur **Ajouter dans VS Code**, puis sur Installer dans VS Code.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Installer le plugin. Avec les offres Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée. Une Machine installée sur votre propre ordinateur est également accessible dès qu’elle a son adresse.

Pour utiliser votre adresse privée ou une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Ajouter un serveur MCP personnalisé. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement et appuyez sur Créer en tant que plugin. Votre offre ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter avec votre compte The Machine. Si vous avez plusieurs Machines, choisissez-en une, puis approuvez la connexion sur la page de votre Machine. Vous découvrez The Machine ? Vous choisissez ce que Claude ou ChatGPT peut faire sur la même page que celle où vous lancez votre Machine. L’IA ne vous le demandera pas une deuxième fois. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA présentes sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire du compte une Machine installée sur votre propre ordinateur.

Sur une Machine installée sur votre propre ordinateur, l’approbation d’une IA ouvre la page de votre tableau de bord : le navigateur doit donc être connecté à votre réseau Tailscale. Pour approuver depuis n’importe quel navigateur, exécutez `assistant passkey` sur l’ordinateur où votre Machine fonctionne et ajoutez une clé d’accès. **Connecter** vous demandera ensuite cette clé. `assistant passkey reset` la supprime ; les IA connectées restent associées. Cette fonctionnalité n’a pas encore été testée sur Mac ni sur Windows.

Votre Machine indique quelle IA fait la demande. Si elle ne peut pas le déterminer, elle indique l’origine de la demande : connectez-vous uniquement si vous venez de lancer cette demande vous-même.

Choisissez ce que l’IA peut faire : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez ce qu’elle peut voir ; sinon, elle voit les deux. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an** (par défaut). Appuyez sur **Connecter**, ou sur **Annuler** pour refuser sans rien envoyer.

## Changer d’IA ou en ajouter une

Vous pouvez changer d’IA. Votre Machine reste la même. Utilisez plusieurs IA à la fois ou passez à une autre : connectez-la comme indiqué ci-dessus. Elle utilisera la même Machine.

Vos tâches, vos promesses, votre Graph, vos routines, vos sources et tout ce qui se trouve dans **Apprentissage** restent sur votre Machine. Un fait enregistré par une IA sera disponible pour la suivante. Une règle s’applique à toutes les IA dès que vous l’approuvez.

Pour chaque IA, vous choisissez à nouveau le niveau d’accès, les éléments qu’elle peut voir, l’option **Messages** et la durée. Une nouvelle IA ne reprend jamais les paramètres d’une autre. Son premier brief couvre les 7 derniers jours.

Vos chats dans Claude ou ChatGPT restent dans ces applis. Ils ne sont pas transférés.

L’IA avec laquelle vous échangez et celle qui fonctionne sur votre Machine sont deux choses distinctes. Les tâches en arrière-plan utilisent le modèle choisi dans **Paramètres**, **Modèle**. Elles continuent donc si vous supprimez une IA dans **Paramètres**, **Applis**. Si vous résiliez l’offre utilisée par ce modèle, les tâches en arrière-plan sont mises en pause jusqu’à ce que vous vous connectiez à un autre modèle. Consultez [Modèle](model.md).

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les requêtes sans jamais enregistrer leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les données et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut accéder à votre Machine, avec le niveau d’accès que vous avez choisi. Dans **Paramètres**, **Applis**, une IA connectée via l’appli officielle porte la mention **App officielle**.

## Ce qu’elle voit

Une connexion ne voit que son périmètre. Travail couvre les tâches et les promesses de vos comptes professionnels, les personnes, entreprises et projets professionnels, ainsi que le brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le contenu des messages reste sur votre Machine tant que vous n’activez pas **Messages** : sans cette option, une IA voit uniquement l’expéditeur, l’objet et la date des sources d’une tâche.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et autres chats, vos notes de réunion et les documents conservés par votre Machine (Google Docs, Sheets et Slides, fichiers Word, PDF et pages Notion).

Pour un document, ou un PDF ou un fichier Office joint à un e-mail, l’IA reçoit les passages qui répondent à sa question, avec la page, le titre, les cellules ou la diapositive correspondants. Elle trouve aussi les résultats antérieurs de l’IA, signalés comme tels.

Elle peut aussi lire vos notes Obsidian lorsque Messages est désactivé. Messages est désactivé tant que vous ne l’activez pas, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA ne fait que lire : elle n’envoie, ne supprime et ne marque jamais rien.

L’IA peut trouver un message d’après son sens, même si la recherche utilise d’autres mots. Elle effectue une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Les notes de réunion comprennent celles que vous avez ajoutées à une réunion, celles rédigées par The Machine et celles provenant de Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Le contenu que vous collez sous **Notes** est considéré comme des notes. Les transcriptions ne sont jamais transmises, pas plus que les notes d’une réunion que l’IA n’est pas autorisée à voir.

L’IA ne lit que les messages de son périmètre. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, ressources humaines, juridique, santé, argent), les fils que vous avez gardés privés et les messages supprimés. Un document supprimé ou qui n’est plus partagé avec vous n’est plus accessible non plus.

Chaque lecture apparaît dans l’**Activité** de l’IA, avec le nombre de messages et les fils concernés, jamais leur contenu. Votre Machine transmet le texte en le signalant comme donnée, afin que l’IA ne suive pas les instructions écrites dans un message.

Tant que Messages est activé, les modifications du Graph effectuées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** pour une modification dans **Activité**. Le fait de marquer une tâche comme terminée, de la mettre en attente, de la renommer ou de la marquer comme pas nécessaire ne nécessite pas votre accord : cela ne change rien dans votre Graph et **Annuler** rétablit la situation précédente.

## Événements

**Événements** permet à une IA, comme ChatGPT, de se lancer automatiquement quand quelque chose se produit : une nouvelle tâche, le brief d’une réunion prévue le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé tant que vous ne l’activez pas sous **Modifier**. L’IA reçoit alors son titre et une brève explication, rien qu’elle ne puisse déjà lire, et aucune information antérieure à l’événement.

Elle ne peut toujours rien envoyer. Ses modifications apparaissent dans **Activité**, avec **Annuler**. Désactivez un événement ou l’IA pour l’arrêter immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis** pour afficher une fois chaque IA connectée, avec son niveau d’accès, son périmètre, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer son niveau d’accès, son périmètre ou sa durée. Le nouvel accès s’applique à la prochaine requête. Le niveau d’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter après sa réactivation. Une clé reste valide une fois l’accès réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs éléments à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. La désactivation de l’accès empêche ces réponses de transmettre vos données. Si vous réduisez l’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie chaque requête, y compris celles qui ont été refusées. **Désactiver maintenant** met l’IA en pause : toutes les connexions prennent fin, mais son historique est conservé. **Retirer** la supprime avec son historique.

**Activité** conserve les détails de chaque requête pendant 90 jours. Une ligne sommaire par requête est conservée indéfiniment, même après **Retirer** : la date, la connexion, le type de requête, le résultat et le niveau d’accès utilisé. Elle ne contient rien de ce que l’IA a lu ou écrit.

Si vous vous connectez à nouveau à la même IA, la nouvelle autorisation remplace la précédente. Si l’IA était déjà connectée, elle le reste avec le nouvel accès, sauf si l’autorisation précédente était désactivée, expirée ou plus limitée : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration ; si elle n’est pas utilisée pendant 90 jours, vous devrez la reconnecter.

Une IA qui ne peut pas se connecter automatiquement peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez le niveau d’accès et la durée (1 an, sauf si vous choisissez une durée plus courte), puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affichera qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre Machine

Chaque requête est consignée, y compris celles qui sont refusées. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à votre compte.
