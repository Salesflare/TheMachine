---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue automatiquement à intervalles réguliers, comme un récap de vos affaires en cours chaque lundi. Elle se contente de lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3c49c6f11a61f16a
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis indiquez en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, résume mes affaires en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans horaire indiqué, elle s’exécute à 8 h. L’heure est celle de votre Machine. Lors de sa première exécution, elle reçoit un nom court.

**Ajouter** lance d’abord un essai pour vous montrer le résultat avant que vous gardiez la routine. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** l’active selon le rythme choisi, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## En demander une dans un chat

Dans le chat d’une tâche, votre chat avec The Machine ou [Talk](talk-live.md), demandez simplement : « on peut répéter ça chaque semaine ? », « garde un œil là-dessus », « fais ça chaque premier lundi jusqu’au 15 juin ». La routine est activée immédiatement, sans essai. Le chat affiche son nom, son rythme et la prochaine exécution, avec **Ouvrir** et **Modifier**.

Une routine demandée dans une tâche s’appuie sur celle-ci : à chaque exécution, elle lit ce qui en est ressorti et les personnes à qui vous avez déjà écrit, pour que personne ne reçoive deux fois le même message. La tâche affiche « Se répète chaque mercredi », même une fois terminée. Touchez-la pour ouvrir la routine.

Quand une exécution doit produire des messages, jusqu’à trois messages sont réunis dans une tâche, prêts à être lus et **Envoyer**. Rien n’est envoyé automatiquement. Un résultat sans message vous est transmis sous forme de notification. Si rien de nouveau n’est trouvé, la routine ne vous en informe pas.

Posez vos questions de la même façon : « qu’est-ce que tu fais pour moi chaque semaine ? », « mets ça à 9 h », « mets-la en pause », « lance-la maintenant », « arrête de répéter ». Quand une réponse indique qu’une action est programmée, elle l’est bien : The Machine vérifie la réponse par rapport à vos routines avant que vous la voyiez.

## Quand un événement se produit

Une routine peut aussi se lancer à l’arrivée d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et quoi faire : « chaque fois qu’un client signale un bug, vérifie les signalements existants sur GitHub et prépare un suivi ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à ma feuille ».

L’essai s’intitule **Tester sur l’historique** : il liste les messages des 14 derniers jours qui auraient déclenché la routine, sans rien exécuter. Dans une boîte de réception très active, il vérifie les quelques centaines de messages les plus récents et indique jusqu’où il a pu remonter. Si vos messages commencent plus tard, par exemple parce que la boîte vient d’être connectée, il indique à partir de quand. **Tester sur l’historique** sur sa carte relance le test. Sa carte affiche **Quand** et ce qui se passe, à la place d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a laissé de côté. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** passe à un autre message.

Pour lancer une compétence de cette façon, sélectionnez **Exécuter quand…** sur celle-ci dans Apprentissage > Compétences. Sa carte indique le nom de la compétence.

La routine consulte les e-mails et les chats, sauf si vos instructions nomment un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour surveiller uniquement ces messages. Précisez une entreprise, Travail ou Personnel pour rester dans ce périmètre.

Elle ne consulte que les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, sur les premiers éléments importés à la connexion d’un compte, sur vos propres messages ni sur ce que The Machine a créé, comme le brouillon d’une routine.

Chaque exécution reste dans le périmètre des messages qui l’ont déclenchée : elle ne lit que les messages de ce périmètre et n’utilise que ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme ceux de n’importe quelle routine.

Les vérifications simples passent d’abord : le type de message, son expéditeur et son périmètre. Un petit modèle d’IA ne lit les nouveaux messages que si vos instructions nécessitent une interprétation, comme « signale un bug ». Il les traite par lots, avec une limite quotidienne, pour limiter les coûts.

Les messages d’une même conversation déclenchent une seule exécution, et une conversation qui en a déjà déclenché une ne peut pas en déclencher une autre pendant 12 heures. Un message privé sur Slack compte comme une conversation ; sur un canal, les fils sont traités séparément. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle lit. Si une exécution est encore en attente, elle prend en compte les nouveaux messages.

Sa carte indique le nombre d’exécutions quotidiennes, jusqu’à 50 sauf si vous choisissez une autre limite. **Changer le moment** permet de définir le nombre d’exécutions quotidiennes : 20, 50, 100 ou Aucune limite. Une fois la limite quotidienne atteinte, la carte affiche En pause pour aujourd’hui et indique le nombre de messages ignorés. Augmenter la limite relance la routine immédiatement.

Même avec Aucune limite, la limite quotidienne de messages vérifiés par le petit modèle et votre budget d’utilisation s’appliquent. Le budget d’utilisation quotidien de chaque routine s’applique aussi : une fois épuisé, elle est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à des instructions du type « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine recommence avec les prochains messages reçus.

## Modèles

Dans **Modèles**, tout en bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement une fois, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche ses instructions comme pour toute routine. **Modifier** permet de les changer ou de modifier son nom.

Quand beaucoup de newsletters arrivent et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien sont arrivées et ce que la routine ferait, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même manière si au moins 5 e-mails ont été déplacés manuellement dans les spams en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. **Non merci** signifie que la proposition ne s’affichera plus. C’est aussi le cas des modèles que vous avez déjà utilisés.

**Tri des newsletters** crée une tâche par périmètre (travail et personnel) avec les newsletters reçues la veille. Pour chacune, choisissez **Garder** ou **Se désabonner**. La désinscription utilise le lien de désabonnement en un clic de la liste ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Vous devez gérer vous-même une connexion, un captcha ou des options sur cette page : la ligne explique pourquoi et affiche **Ouvrir la page de désabonnement**.

Vous voulez simplement éviter que cette liste crée des tâches, tout en continuant à recevoir ses e-mails ? Dans le chat de l’un de ces e-mails, dites : « Rien de cette liste ne nécessite une tâche ».

Les reçus, les commandes et les avis de paiement sont ignorés. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont attribués à leur expéditeur et ne vous désabonnent jamais du groupe. Si l’expéditeur n’a pas de lien de désabonnement, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par périmètre avec les e-mails d’expéditeurs inconnus qui semblent être des spams. Pour chacun, choisissez **Spam** ou **Pas du spam**. Outlook déplace les spams dans Courrier indésirable et Gmail les signale comme spams. La routine vérifie les e-mails toutes les heures, donc les spams sont généralement traités avant que vous les voyiez. Les nouveaux spams s’ajoutent à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails dans les spams. Dans ce cas, **Spam** affiche un lien pour le signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. La mention « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont attribués à leur expéditeur, jamais au groupe.

Vous ne serez plus interrogé dans cette boîte de réception sur un expéditeur que vous avez marqué **Pas du spam**. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, vous écrit à nouveau, son message figure dans la prochaine tâche sous la mention **Déjà signalé comme spam**, avec **Spam** déjà sélectionné. Une seule pression suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails reçus par l’intermédiaire d’un groupe ou d’une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez vous-même déplacés dans les spams aident aussi la routine à repérer les e-mails similaires.

Rien ne change avant que vous confirmiez dans la tâche ou répondiez oui dans [Talk](talk-live.md). Touchez un expéditeur pour lire l’e-mail d’abord : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant que ses images se chargent. Depuis Tri du spam, les images provenant du Web ne se chargent pas. L’expéditeur ne peut donc pas savoir que vous avez ouvert le message.

Les expéditeurs pour lesquels vous avez fait un choix ne sont plus proposés. S’il n’y a pas eu de newsletter ou de spam pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez fait un choix pour chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne une fois par jour, dans une seule tâche, les quelques articles de newsletter qui valent votre temps. Chacun indique en une ligne pourquoi il vous intéresse. Touchez-le pour lire l’e-mail ou utilisez **Ouvrir dans votre messagerie**. La routine ne traite que les newsletters, jamais les e-mails de personnes, les reçus ou les messages d’expéditeurs dont vous vous êtes désabonné. Elle exclut aussi les messages que vous avez déjà lus. Si rien ne se démarque, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse à partir des éléments que vous ouvrez, que vous marquez d’une étoile ou que vous archivez sans les lire, ainsi que des options **Plus comme ça** et **Moins comme ça** de chaque sélection. Les sujets pris en compte figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez les vôtres. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert, sans jamais envoyer de notification.

La routine lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, dans la limite d’un quota quotidien pour réduire les coûts. **Changer le moment** permet de définir l’heure. Une fois ses instructions modifiées, elle fonctionne comme n’importe quelle routine basée sur vos propres instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche contient un court message de vœux préparé dans le canal où vous échangez habituellement avec cette personne, par exemple son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Le message n’est envoyé que si vous l’envoyez. Aucun anniversaire dans la journée signifie aucune tâche.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, consultés chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine autohébergée et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucun anniversaire n’est encore enregistré, le résultat affiche **Aucune information sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois la routine Anniversaires activée, une tâche propose de lire la page des anniversaires de Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, fait défiler le contenu jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. Elle indique combien d’anniversaires ont été trouvés et lesquels correspondent à des personnes de votre Graph, en comparant leurs prénoms et leurs noms. Les noms attribués à plusieurs personnes sont ignorés et répertoriés.

Seule l’action **Enregistrer** les conserve, sur la page de chaque personne : son anniversaire et sa photo de profil Facebook si elle n’a pas encore de photo. Les anniversaires et les photos que vous avez définis restent inchangés, et une photo déjà présente n’est jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne relit pas la page automatiquement : utilisez **Importer à nouveau** dans la tâche pour le faire. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, touchez **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptabilisés, avec quelques noms à titre d’exemple. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après l’enregistrement : chacun avec son nom et son anniversaire, sans jamais les partager avec une Fleet Travail. Une personne déjà présente dans votre Graph ou que vous aviez supprimée définitivement est ignorée. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime exactement ces personnes, même après avoir utilisé **Importer à nouveau**.

**Abonnements et essais** consulte vos reçus, factures et avis de renouvellement une fois par mois, puis rassemble vos abonnements dans une seule tâche : le coût de chacun, la date du prochain prélèvement et un indicateur lorsqu’un essai se termine ou que le prix augmente. Seuls les abonnements identifiés avec certitude sont répertoriés. Si rien n’est trouvé, aucune tâche n’est créée.

Pour chaque abonnement, choisissez **Garder** ou **Résilier**. Un abonnement conservé ne sera plus proposé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon demandant la résiliation. Le message ne part que si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour si un essai se termine ou si un renouvellement est prévu dans les 7 jours. Dans ce cas, elle crée une tâche.

Pour que la résiliation soit faite sur le site, par exemple pour passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine effectue l’action dans son navigateur, mais toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps à autre de reprendre contact avec un proche, uniquement s’il y a une vraie raison. Sur sa carte, choisissez les personnes dans une courte liste de contacts avec lesquels vous échangez vous-même dans les deux sens depuis plusieurs mois, ou touchez **Quelqu’un d’autre** pour rechercher une autre personne de votre Graph par nom ou adresse. Entrée ajoute le premier résultat et Échap ferme la liste. Les contacts professionnels et les collègues n’y figurent pas. Supprimez une personne avec ×.

Un rappel est envoyé uniquement si vous n’avez pas parlé à la personne depuis bien plus longtemps que d’habitude et s’il y a quelque chose de précis à dire : une nouvelle qu’elle a partagée, y compris dans le résumé de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, la routine la réexamine juste après cette date, avec les derniers messages échangés. Elle crée une tâche contenant la raison et un court message rédigé dans le canal où vous échangez habituellement avec cette personne, dans sa langue. Le message ne part que si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne et par mois, et aucun à une personne avec qui vous avez parlé récemment. L’option **Pas nécessaire** sur un rappel attend plus longtemps avant de vous relancer pour cette personne, et chaque fois un peu plus longtemps.

Elle n’envoie jamais de notification et reste dans le périmètre Personnel : rien n’est partagé avec une Fleet Travail, elle ne s’appuie jamais sur le travail (ce qui a été envoyé à vos comptes professionnels, ou une promesse ou un fait lié au travail) et le message est rédigé dans une conversation personnelle, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Faites une recherche avec les filtres voulus, copiez l’adresse des résultats et collez-la après **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, sans “pour pièces” ». Chaque recherche correspond à sa propre routine. Ajoutez-en une autre pour lancer une nouvelle recherche.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots à exclure sont d’abord vérifiés par du code simple.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche avec, pour chacune, sa photo, son titre, son prix et un avis en une ligne. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Une fois la tâche marquée comme faite, la prochaine trouvaille en crée une nouvelle. Une exécution sans annonce intéressante ne change rien.

La routine reste raisonnable et peu coûteuse : une seule lecture de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour toutes vos recherches. Chaque vérification correspond à une courte question posée à votre IA avec une photo. Lors de la première exécution, la routine vérifie les quelques annonces les plus récentes et marque les autres comme déjà vues. Les exécutions suivantes ne montrent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous l’indique et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou effectuez vous-même la vérification sur la page. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne résout jamais de vérification à votre place. Elle ne contacte pas les vendeurs, ne fait pas d’offres et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet de saisir une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les achats que vous répétez, comme le café, la nourriture pour animaux ou les vitamines. Quand un réachat semble bientôt nécessaire, la routine crée une tâche indiquant l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, lorsque The Machine peut confirmer qu’il s’agit bien du bon produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même article à intervalles réguliers. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour le moment, la routine lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, avec une courte question par exécution. Ces tâches n’envoient jamais de notification. Une nouvelle commande du même article clôt la tâche en cours.

**Relier les points** compare vos fils récents une fois par semaine pour repérer des éléments qui ne deviennent visibles qu’en rapprochant des conversations distinctes. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages mis en relation et contient un brouillon ou un plan prêt à l’emploi. Les périmètres Travail et Personnel ne sont jamais mélangés. Aucun résultat n’est créé si le lien est trop faible, si la date est passée ou si une tâche traite déjà le sujet. Les fils mis en relation ne le sont pas une deuxième fois. Si rien de clair n’est trouvé pendant une semaine, la routine affiche **Rien de nouveau**.

La routine lit chaque fil une fois, puis ne le relit qu’à l’arrivée d’un nouveau message. Une semaine d’utilisation ne représente donc que quelques courtes questions à votre IA. **Lancer maintenant** lance une recherche tout de suite. **Essayer** dans **Modifier** montre ce qui serait créé sans créer de tâches.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens dans vos e-mails et chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres services), y compris entre eux : un message WhatsApp peut modifier le sens d’un e-mail datant de plusieurs mois. Les périmètres Travail et Personnel ne sont jamais comparés. Cette routine n’est pas encore disponible pour tout le monde : elle apparaît sous Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut lever une objection d’un acheteur, une recommandation peut répondre à un nouveau besoin, ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

Une tâche indique clairement ce qui a changé et par rapport à quoi, par exemple « Acme indique maintenant que l’exportation est disponible ; son e-mail de mars disait qu’elle manquait » ou « votre message WhatsApp de mars ». Elle contient les deux messages ainsi qu’un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les anniversaires, les newsletters et les messages de suivi ne créent aucune tâche. **Pas nécessaire** exclut le fil concerné, même si une autre mise à jour arrive. La routine vérifie un échantillon et crée au maximum quatre tâches par semaine. Elle peut donc manquer une correspondance. **Arrêter** met fin aux vérifications.

**Découvertes** effectue chaque semaine des recherches sur le Web pour trouver ce qui pourrait changer votre façon de travailler : une subvention ou une échéance liée à votre travail, une règle qui concerne un projet ou un meilleur outil pour résoudre un problème mentionné dans vos tâches. Elle s’appuie sur vos projets, les tâches laissées ouvertes pendant plusieurs jours, ce qu’elle a appris sur vous et les sujets de votre récap. Il est fréquent de ne rien trouver ; dans ce cas, aucune tâche n’est créée.

Les périmètres Travail et Personnel sont examinés séparément. Chaque découverte est une tâche discrète dans le périmètre correspondant, avec une brève explication et des liens vers les sources. La routine ne recherche pas deux fois la même chose dans la même semaine et ne vous montre pas deux fois la même page. L’option **Pas nécessaire** accompagnée d’une raison oriente ses recherches. Deux découvertes sur un même sujet les interrompent. **Faire** sur une découverte ne fait que lire et rédiger un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots anglais simples, des mots provenant des sujets de votre récap, ainsi que l’année en cours ou la suivante. Par exemple : « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, chiffres et adresses. La modification des instructions oriente les recherches, mais la routine continue d’utiliser son propre code. Ces modifications ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà utilisé par votre Machine. Chaque exécution est limitée en nombre de recherches et en utilisation de l’IA, et s’arrête lorsqu’elle atteint sa limite.

Tant qu’une routine de modèle conserve les instructions du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait d’IA (Tri du spam répertorie d’abord en code les nouveaux e-mails d’expéditeurs inconnus et ne pose une courte question à votre IA que s’il y en a ; Garder le contact ne pose des questions que sur les une ou deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Une fois ses instructions modifiées, la routine fonctionne comme n’importe quelle routine basée sur vos instructions.

Tri des newsletters et Tri du spam continuent de créer la même tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au maximum un brouillon, pas une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit ses instructions d’origine.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat compte comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les éléments qu’elles lisent ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse fabriquée pour transporter ce qu’elles ont lu. Seul un modèle peut modifier des e-mails, et uniquement ce que vous confirmez dans sa tâche.

Quand une routine doit publier un message ou en envoyer un, elle effectue toutes les étapes jusqu’à ce point et affiche le brouillon, par exemple **Publication prévue sur X :**. Après une véritable exécution, le brouillon vous est proposé dans une tâche pour approbation. Un essai ne fait que l’afficher.

Son nom indique le sujet et l’endroit où le résultat sera publié. L’option **Depuis votre routine**, juste en dessous, ouvre la routine. Le bouton décrit l’étape, par exemple **Préparer une publication** : il prépare le contenu sans rien publier. Vous le publiez depuis le résultat. Si The Machine ne peut pas le faire à votre place, le bouton du résultat ouvre la page où vous pouvez le faire.

La tâche est créée dans le périmètre du compte depuis lequel le message sera envoyé, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demandera donc jamais de la déplacer.

Une routine peut suivre les [compétences](skills.md) activées qui correspondent à son objectif : seules celles qui conviennent sont lues intégralement. Le résultat les indique sous **Utilisées :**. Une compétence ne peut jamais faire envoyer ou modifier quoi que ce soit par une routine.

Vos routines figurent sous **Vos routines**, après les éventuelles suggestions. Les longs résultats sont réduits à un aperçu. **Afficher plus** ou une pression dessus permet de les ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour les opérations de lecture identiques d’une fois à l’autre, comme les e-mails à consulter ou les modifications GitHub à vérifier. Les exécutions suivantes commencent par ces opérations en code simple. L’IA sélectionne ensuite les éléments pertinents et rédige le résultat, avec moins de jetons. Une recette se contente de lire. Si elle cesse de fonctionner, la routine reprend la lecture automatiquement et corrige le problème. La recette figure sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent lorsque votre forfait d’IA est presque épuisé, comme tout travail en arrière-plan. **Lancer maintenant** lance la routine immédiatement, avant les exécutions programmées. Le résultat apparaît sur sa carte dès qu’il est prêt. Si une exécution reste bloquée ou ne peut pas démarrer ce jour-là, elle est indiquée comme ayant échoué et la prochaine exécution réessaie.

Si une exécution est interrompue par un redémarrage, une perte de connexion ou un service d’IA trop occupé, votre Machine réessaie le jour même : après 1, 10, 30 et 120 minutes, puis dès que votre forfait d’IA le permet. La carte indique quand. Cela reste l’unique exécution de la journée, vous ne recevrez donc jamais deux résultats. Vous ne voulez pas attendre ? Appuyez sur **Lancer maintenant**.

Si l’exécution échoue encore ou que la journée est terminée, la carte en indique la raison. **Lancer maintenant** la relance une fois. Pour une routine déclenchée par un événement, le bouton s’intitule **Relancer**.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son fonctionnement. Son horaire et ses résultats précédents sont conservés. **Changer le moment** permet de définir un nouveau rythme avec vos propres mots, comme « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, Échap ou un clic à l’extérieur annule aussi la modification.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles instructions et affiche le résultat. La routine reste inchangée tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur sa carte. Les routines en pause figurent sous **En pause**, après vos routines. Rien de ce qui a été manqué pendant la pause ne sera exécuté ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous utilisez **Demander des modifications** sur la tâche d’une routine ou écrivez dans son chat, et que votre remarque concerne toutes les exécutions, comme « n’utilise jamais d’emoji », la tâche vous propose **Modifier aussi la routine**, sur la tâche et dans son chat sous la réponse. La routine indique les changements apportés à ses instructions. Elle n’est modifiée que si vous touchez **Modifier**. **Laisser ainsi** la conserve en l’état. Une correction qui concerne uniquement le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : indiquez avec vos propres mots ce que la routine doit faire, et votre Machine s’occupe du reste.

Les utilisateurs expérimentés peuvent aussi demander à une routine d’exécuter leurs propres commandes sur leur Machine : dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en comporte déjà. **Récupérer les données** exécute d’abord une commande dans le dossier indiqué (votre dossier personnel si le champ est vide), pendant un nombre de secondes limité. Le résultat affiché par la commande est transmis à l’exécution. Si aucune instruction n’est donnée, ce résultat devient le résultat de la routine.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche n’existe plus. Si c’est le cas, elle vous en informe une fois et attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent une fois la configuration réparée. Une routine que vous avez mise en pause le reste.

Les interruptions temporaires, les limites d’utilisation, les délais d’expiration du navigateur et **Rien de nouveau** ne mettent pas une routine en attente. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine avec une erreur, le résultat affiche **N’a pas marché** ainsi que le message de la vérification. Une commande Récupérer les données qui échoue s’affiche de la même façon.

Une commande tient sur une ligne et s’exécute sans interpréteur de commandes : pas de tubes ni de variables. Les étapes de script vous appartiennent et sont configurées uniquement sur votre tableau de bord. Un essai et **Essayer** exécutent aussi Récupérer les données et l’indiquent. Ils n’envoient et ne conservent rien. Une routine n’envoie jamais rien, donc une étape de script ne doit que lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches programmées dans OpenClaw, votre Machine les lit sans jamais les modifier et vous propose celles qui conviennent comme routines, sous **Suggérée**. Chacune a été exécutée une fois, vous pouvez donc consulter un vrai résultat.

La routine conserve vos corrections apportées à la tâche et exclut ce qu’elle a envoyé ou publié. Si une tâche exécutait un script ou lisait les données récupérées par une tâche de script, la routine reprend cette étape sous Récupérer les données. **Ajouter** la convertit en routine. **Non merci** empêche toute nouvelle proposition de cette tâche. Une tâche qui vous rappelait de faire quelque chose est plutôt proposée comme tâche récurrente dans Tâches.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment** dans son menu ⋯ permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute avec ses instructions actuelles pour obtenir de nouveaux résultats, par exemple après un week-end calme. Elle se contente de lire et s’exécute une fois par pression. Le nouveau résultat remplace l’ancien.

Si le chat d’une tâche a créé ce type de tâche pour vous, elle est également proposée sous **Suggérée**, avec un lien vers la tâche correspondante. **Ajouter** désactive alors l’ancienne tâche dans la même action, pour éviter qu’elle s’exécute deux fois.

Trois autres suggestions au maximum peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle est désactivée uniquement si vous touchez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches actives.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et vous les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle cherche notamment :

- une même demande formulée au moins trois fois de suite, comme « résume les tickets d’assistance en cours » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualité qui arrivent chaque semaine ;
- un canal Slack actif où d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un par un à la même personne, comme les e-mails de l’école ou d’un club à votre partenaire : un récap hebdomadaire lui évite de les transférer ;
- une même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour une même personne.

Chaque suggestion indique ce qu’elle a repéré, comme « Demande faite 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a été exécutée une fois, vous pouvez donc consulter un vrai résultat. Pensez à un récap d’équipe, à un briefing avant un appel hebdomadaire, à un résumé de l’assistance ou du développement, à un aperçu de vos chiffres ou à un récap de vos newsletters.

La routine ne propose que des suggestions qui vous concernent personnellement et sont clairement utiles : un récap d’actualités ne porte que sur vos propres newsletters, jamais sur des actualités générales. Si rien ne convient, aucune suggestion n’est affichée.

La routine vérifie les habitudes au maximum une fois par jour et propose au plus une nouvelle routine par semaine, sans notification. **Non merci** empêche la suggestion de revenir. Les transferts et les réponses restent associés au compte utilisé pour les envoyer : Travail et Personnel ne sont donc pas mélangés. Tout reste sur votre Machine. Une tâche que vous clôturez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Tout dépend de qui fait le travail à chaque fois. Si c’est vous, une [tâche récurrente](recurring.md) réapparaît. Si c’est votre Machine, créez une routine, même si vous devez encore approuver son brouillon. Si vous en faites la demande dans un chat, la routine choisit l’option qui convient. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles affaires sont au point mort ».
