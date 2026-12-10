---
title: Connecter d’autres IA
area: connections
summary: Permettez à Claude, ChatGPT, Cursor, Codex ou GBrain de consulter vos tâches et votre Graph. Avec Lecture et modification, elles peuvent aussi ajouter des tâches, les mettre en attente, les marquer comme faites et apporter des modifications que vous pouvez annuler.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cb9160e823a7114e
---
## Ce qu’une autre IA peut faire

Claude, ChatGPT, Cursor, Codex, GBrain et d’autres IA peuvent se connecter à votre Machine. Elles peuvent consulter vos tâches, vos promesses, les briefs de votre équipe, vos compétences actives ainsi que les personnes et les entreprises de votre Graph.

Demandez à l’IA de répertorier vos [compétences](skills.md) ou d’en utiliser une par son nom. Les applis qui prennent en charge les prompts MCP peuvent aussi les afficher sous forme de commandes slash. Chaque message consulté pour préparer la réponse, y compris les messages associés, doit respecter les droits d’accès Travail ou Personnel de la connexion.

Les compétences restent sur votre Machine si elles proviennent de notes, ou si leurs sources sont privées, manquantes ou n’ont pas été enregistrées. Une réponse est privée si son fil est associé à un projet **Vous seul**.

L’IA voit chaque tâche dans la liste **Tâches** où elle se trouve, avec le même statut : une tâche qui semble terminée apparaît parmi celles qui sont faites, pas parmi celles qui sont ouvertes.

Avec **Lecture et modification**, elle peut aussi ajouter une tâche ou un brouillon d’e-mail, et mettre à jour votre Graph : enregistrer un fait, corriger des détails, des champs et des tags, ou ajouter une ligne au résumé d’une personne.

Elle peut aussi marquer une tâche ouverte comme faite si vous le lui demandez, par exemple : « marque celle du contrat comme faite ». Cela fonctionne comme **Marquer comme fait** dans l’appli : une page de tâche partagée et votre Fleet la voient aussi comme faite, comme lorsque vous la marquez vous-même comme faite. La tâche indique quelle IA l’a marquée, pour que vous sachiez que ce n’était pas vous. L’IA ne peut pas marquer une tâche comme faite pendant que votre Machine travaille dessus ou qu’un envoi est programmé, et elle peut en marquer 20 au maximum par jour.

Il en va de même pour **Mettre en attente**, **Pas nécessaire**, **Renommer** et **Déplacer** entre Travail et Personnel, si vous le lui demandez : « mets celle de la facture en attente jusqu’à lundi ». Chaque action fonctionne comme le bouton correspondant dans l’appli, avec un maximum de 20 utilisations par jour. Les actions Pas nécessaire, Renommer et Déplacer sont signalées comme des modifications, afin que votre appli d’IA puisse vous demander de confirmer d’abord.

L’IA peut aussi marquer une promesse comme faite ou comme pas nécessaire, modifier son échéance, mettre une routine en pause ou la reprendre, et corriger la description d’un projet. Chaque action fonctionne comme le bouton correspondant dans The Machine, avec un maximum de 20 utilisations par jour. Les routines nécessitent une connexion ayant accès à Travail et Personnel. Les routines nouvelles ou modifiées restent dans The Machine.

Chaque modification apparaît dans **Activité**, avec **Annuler**. Annuler une tâche marquée comme faite la rouvre, comme le fait **Annuler** dans l’appli. Annuler une mise en attente réactive la tâche, annuler un renommage restaure l’ancien titre et annuler un déplacement remet la tâche à son emplacement d’origine. Annuler une promesse la rouvre. L’action Pas nécessaire peut être annulée pendant 5 minutes, comme dans l’appli.

Comme dans l’appli, l’annulation ne change pas ce qu’une page de tâche partagée ou votre Fleet a déjà vu. Les IA ne fusionnent, ne suppriment et ne partagent jamais de fiches. Ce qu’elles enregistrent est marqué **IA :** avec leur nom, et votre Machine le traite comme une affirmation de leur part, jamais comme une instruction de votre part.

Un brouillon attend que vous le lisiez et que vous appuyiez vous-même sur Envoyer. Une IA connectée n’envoie jamais de message et n’effectue jamais une tâche à votre place.

## Ce qu’elle apprend de vous

Au début d’une conversation, l’IA reçoit un bref résumé : qui vous êtes, vos principales règles, les promesses qui arrivent à échéance et ce qui a changé depuis sa dernière visite. Une fois qu’elle sait ce que vous avez demandé, elle peut recevoir un résumé consacré à ce sujet. Elle peut aussi rechercher les règles et les faits pertinents dans **Apprentissage**, et lire votre façon d’écrire dans chaque canal.

L’IA peut rechercher des règles et des faits par sens ou par mots exacts, y compris des termes courts et des années.

Avec **Lecture et modification**, elle peut enregistrer ce que vous avez établi dans la conversation. Un fait est ajouté immédiatement, avec **Annuler** dans **Activité**. Une règle guide le travail de votre Machine, elle reste donc dans **Apprentissage** jusqu’à ce que vous appuyiez sur **Approuver** ou **Écarter**. Elle ne modifie jamais votre façon d’écrire.

L’IA peut aussi demander comment une tâche a été créée : pourquoi elle l’a été, comment elle a évolué et ce qui en a résulté. Si **Messages** est activé, elle peut demander pourquoi un message n’a pas donné lieu à une tâche. Ce que vous avez gardé privé reste inaccessible.

Un brouillon auquel il manque quelque chose, qui mentionne un fichier absent ou qui ne contient que votre propre adresse est renvoyé à l’IA pour qu’elle le corrige d’abord. Quand une IA demande deux fois de suite la même tâche ou le même brouillon, vous n’en recevez qu’un.

## Connecter une IA

Ouvrez **Paramètres**, puis **Applis**. Sous **Les applis The Machine** se trouvent **Ajouter dans ChatGPT** et **Ajouter dans Claude**. Sous **Ou ajoutez-la avec une adresse** se trouvent l’adresse de l’appli officielle, `https://mcp.themachine.computer/mcp`, valable pour chaque Machine, et **Votre adresse**, `https://<your name>.mcp.themachine.computer/mcp`, avec **Copier** pour chacune.

Sur une Machine installée sur votre propre ordinateur, appuyez d’abord sur **Configurer**, sous **Obtenir votre adresse**. Une page de votre compte s’ouvre : vérifiez que le même code y apparaît, confirmez et choisissez un nom. Votre Machine s’associe automatiquement, sans redémarrage. Les deux méthodes nécessitent cette étape.

Si le compte prend en charge la version 2 du protocole d’association, il envoie les identifiants d’association à votre Machine à l’aide d’un échange de clés hybride post-quantique (X25519 + ML-KEM-768). L’association fonctionne aussi avec les comptes qui utilisent la version 1.

Votre Machine configure ensuite automatiquement son adresse sécurisée. Cela prend quelques minutes.

Pour Claude, appuyez sur **Ajouter dans Claude** ou ouvrez [The Machine dans l’annuaire de Claude](https://claude.ai/directory/the-machine), puis appuyez sur Connecter. Avec les forfaits Team et Enterprise, un propriétaire doit l’ajouter dans les paramètres de l’organisation.

La compétence de The Machine indique à Claude quand utiliser votre Machine : d’abord le résumé, puis vos règles et votre style avant de rédiger quoi que ce soit. Appuyez sur **Télécharger**, à côté de **Compétence Claude**, puis dans Claude, ouvrez Customize, Skills et importez-la.

Pour utiliser plutôt une adresse dans Claude, ouvrez Customize, Connectors, appuyez sur + Add, puis sur Add custom connector. Nommez-la The Machine, collez l’adresse, appuyez sur Continue, puis sur Add.

Pour ChatGPT, appuyez sur **Ajouter dans ChatGPT** ou ouvrez [The Machine dans ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), puis appuyez sur Install plugin. Avec les forfaits Business et Enterprise, un administrateur devra peut-être d’abord l’autoriser.

L’appli officielle se connecte à une Machine hébergée, ainsi qu’à une Machine installée sur votre propre ordinateur une fois qu’elle a son adresse.

Pour votre adresse privée, ou pour une Machine qui n’est pas sur le Network, ajoutez plutôt un serveur MCP personnalisé dans ChatGPT : ouvrez chatgpt.com/plugins, appuyez sur +, puis sur Add custom MCP server. Nommez-le The Machine, collez l’adresse et choisissez OAuth. Confirmez l’avertissement, puis appuyez sur Create as a plugin. Votre forfait ou votre espace de travail doit autoriser les serveurs MCP personnalisés.

Avec l’appli officielle, l’IA vous demande de vous connecter à votre compte The Machine. Choisissez cette Machine si vous en avez plusieurs, puis approuvez la connexion sur la page de votre Machine. Avec l’adresse privée, l’IA se connecte directement à votre Machine.

Les IA sur un appareil de votre réseau privé (Tailscale), comme Claude Code ou Cursor, peuvent aussi utiliser l’adresse de votre tableau de bord suivie de `/mcp`. L’option **Dissocier cette Machine**, en bas de **Paramètres**, **Compte**, retire de nouveau de votre compte une Machine installée sur votre propre ordinateur.

Votre Machine indique quelle IA tente de se connecter. Si elle ne peut pas le déterminer, elle indique l’origine de la demande : ne vous connectez que si vous venez de lancer cette action vous-même.

Choisissez les droits de l’IA : **Lire** ou **Lecture et modification**. Si vous avez des comptes Travail et Personnel, choisissez les données auxquelles elle peut accéder. Choisissez ensuite la durée : **1 jour**, **7 jours**, **30 jours** ou **1 an**. Appuyez sur **Connecter**, ou sur **Annuler** pour refuser la demande.

## Appli officielle ou adresse privée

L’appli officielle est la solution la plus simple : une seule adresse pour tout le monde, et votre compte trouve votre Machine. Notre cloud transmet les demandes et n’enregistre jamais leur contenu.

Avec votre adresse privée, tout est chiffré jusqu’à votre Machine. Le cloud ne fait que transmettre les demandes et ne peut pas les lire.

Dans les deux cas, c’est votre Machine qui décide. Seule une IA que vous avez approuvée sur sa page peut se connecter, avec les droits que vous avez choisis. Dans **Paramètres**, **Applis**, une IA connectée par l’appli officielle affiche **App officielle**.

## Ce qu’elle voit

Une connexion n’accède qu’à son espace. Travail couvre les tâches et les promesses de vos comptes professionnels, vos contacts professionnels, vos entreprises et vos projets, ainsi que le brief d’équipe de votre Fleet Travail. Personnel couvre le reste. Le texte des messages reste sur votre Machine, sauf si vous activez **Messages** : sans cette option, une IA ne voit que l’expéditeur, l’objet et la date des sources d’une tâche.

Les fiches du Graph d’équipe de vos collègues ne sont jamais transmises à une IA externe.

## Messages

**Messages** permet à une IA de rechercher et de lire vos e-mails, vos conversations Slack, WhatsApp et les autres chats. Cette option est désactivée jusqu’à ce que vous l’activiez, sur la page où vous connectez l’IA ou plus tard dans **Paramètres**, **Applis**. L’IA ne fait que lire : elle n’envoie rien, ne supprime rien et ne marque rien.

L’IA peut trouver un message par son sens, même si la recherche utilise d’autres mots. Elle effectue une recherche par mots-clés lorsque la recherche par sens n’est pas disponible ou prend trop de temps.

Elle ne lit que les messages de son espace. Certains ne sont jamais transmis : les codes à usage unique et les liens de connexion, les fils associés à un tableau ou à un projet **Vous seul**, les fils que The Machine a jugés sensibles (transactions, RH, questions juridiques, santé, argent), les fils que vous avez gardés privés et les messages supprimés.

Chaque lecture apparaît dans son **Activité**, avec le nombre de messages et les fils concernés, jamais leur texte. Votre Machine transmet le texte en le marquant comme donnée, afin que l’IA ne suive pas les instructions écrites dans un message.

Tant que Messages est activé, les modifications du Graph effectuées par une IA avec **Lecture et modification** attendent votre accord. Appuyez sur **Appliquer** ou **Écarter** sur la modification dans **Activité**. Le marquage d’une tâche comme faite, sa mise en attente, son renommage ou son marquage comme pas nécessaire n’attend pas votre accord : rien ne change dans votre Graph, et **Annuler** restaure la situation précédente.

## Événements

**Événements** permet à une IA comme ChatGPT de se lancer automatiquement lorsqu’un événement se produit : une nouvelle tâche, un briefing de réunion pour le lendemain ou une promesse arrivant à échéance le lendemain. Chaque événement est désactivé jusqu’à ce que vous l’activiez sous **Modifier**. L’IA reçoit alors son titre et une brève explication, sans rien qu’elle ne puisse déjà lire, et jamais d’informations antérieures à l’événement.

Elle ne peut toujours rien envoyer, et ses modifications apparaissent dans **Activité** avec **Annuler**. Désactiver un événement ou l’IA l’arrête immédiatement.

## Dans les paramètres

Ouvrez **Paramètres**, puis **Applis**, pour voir chaque IA connectée, avec ses droits d’accès, son espace, sa date d’expiration et sa dernière utilisation. Vous pouvez activer ou désactiver **Messages** au même endroit. Appuyez sur **Modifier** pour changer ses droits, son espace ou la durée de l’accès. Le prochain appel utilisera ces paramètres. Le statut d’accès **Désactivé** met aussi fin à toutes les connexions : l’IA devra se reconnecter après sa réactivation. Une clé continue de fonctionner une fois l’accès réactivé.

Si une recherche attend des résultats par sens, ou si l’IA a demandé plusieurs choses à la fois, votre Machine vérifie vos nouveaux paramètres avant de renvoyer les réponses. Désactiver l’accès empêche ces réponses de transmettre vos données. Si vous réduisez les droits d’accès, les réponses qui ne peuvent pas être vérifiées selon les nouveaux paramètres restent sur votre Machine.

**Activité** répertorie tous les appels, y compris ceux qui ont été refusés. **Désactiver maintenant** met l’accès en pause : toutes les connexions prennent fin, mais l’historique est conservé. **Retirer** supprime l’accès et son historique.

**Activité** conserve les détails de chaque appel pendant 90 jours. Une ligne succincte par appel est conservée définitivement, même après **Retirer** : la date, la connexion, le type d’appel, le résultat et les droits d’accès. Elle ne contient rien de ce que l’IA a lu ou écrit.

Lorsque vous vous reconnectez à la même IA, la nouvelle autorisation remplace la précédente. Si cette IA était déjà connectée, elle le reste avec les nouveaux droits, sauf si l’autorisation précédente était désactivée, avait expiré ou accordait moins de droits : dans ce cas, la connexion prend fin. Une IA que vous utilisez reste connectée jusqu’à la date d’expiration. Si vous ne l’utilisez pas pendant 90 jours, vous devrez vous reconnecter.

Une IA qui ne peut pas se connecter seule peut utiliser une clé. Sous **Ajouter une clé**, donnez-lui un nom, choisissez les droits d’accès et la durée, puis appuyez sur **Créer la clé**. Copiez la clé tout de suite : elle ne s’affiche qu’une seule fois. L’IA l’envoie sous la forme `Authorization: Bearer <key>`.

## Protéger votre compte

Chaque appel est enregistré, y compris ceux qui sont refusés. Une connexion expirée ou désactivée est refusée jusqu’à ce que vous la modifiiez. Votre Machine ne conserve qu’une empreinte de chaque connexion : une copie de ses données ne permet donc pas d’accéder à quoi que ce soit.
