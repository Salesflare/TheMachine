---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue automatiquement, à intervalles réguliers, comme le récap de vos affaires en cours chaque lundi. Elle se contente de lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3aedb98c1f81442c
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis dites en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, récapitule mes affaires en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans horaire précisé, elle s’exécute à 8 h. L’heure est celle de votre Machine. Lors de sa première exécution, elle prend un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant de l’enregistrer. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** active la routine, **Modifier** vous permet d’essayer d’autres formulations ou un nouveau nom, et **Annuler** la supprime.

## En demander une dans un chat

Dans le chat d’une tâche, dans votre chat avec The Machine ou dans [Parler](talk-live.md), demandez simplement : « on peut répéter ça toutes les semaines ? », « garde un œil là-dessus », « fais ça tous les premiers lundis jusqu’au 15 juin ». La routine s’active tout de suite, sans test. Le chat affiche son nom, son rythme et la prochaine exécution, avec **Ouvrir** et **Modifier**.

Une routine demandée pour une tâche s’appuie sur celle-ci : à chaque exécution, elle lit le résultat de la tâche et les personnes à qui vous avez déjà écrit, pour éviter d’envoyer deux fois le même message. La tâche indique « Répétition hebdomadaire le mercredi », même une fois terminée. Touchez-la pour ouvrir la routine.

Quand une exécution doit préparer des messages, jusqu’à trois brouillons sont regroupés dans une tâche, prêts à être lus et **Envoyer**. Rien n’est envoyé automatiquement. Si le résultat ne contient pas de message, vous recevez une notification. Si la routine ne trouve rien de nouveau, elle ne vous dérange pas.

Posez vos questions de la même manière : « que fais-tu pour moi chaque semaine ? », « mets ça à 9 h », « mets-la en pause », « lance-la maintenant », « arrête de répéter ça ». Quand une réponse indique qu’une tâche est programmée, c’est bien le cas : The Machine vérifie la réponse par rapport à vos routines avant de l’afficher.

## Lorsqu’un événement se produit

Une routine peut aussi s’exécuter à la réception d’un message. Commencez par « chaque fois que », puis décrivez l’événement, ajoutez une virgule et indiquez quoi faire : « chaque fois qu’un client signale un bug, vérifie s’il existe déjà des signalements dans GitHub et prépare une réponse ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à ma feuille de calcul ».

Son test s’appelle **Tester sur l’historique** : il liste les messages des 14 derniers jours qui auraient déclenché la routine, sans rien exécuter. Dans une boîte de réception très active, la routine vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a pu remonter. Si vos messages commencent plus tard, par exemple parce que vous venez de connecter une boîte de réception, elle indique à partir de quand. Sélectionnez **Tester sur l’historique** sur sa fiche pour recommencer. La fiche indique **Quand** et décrit l’événement, au lieu d’afficher un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent qu’elle a trouvé, puis affiche le résultat, ce qu’elle a lu et ce qu’elle a ignoré. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** lance la routine sur un autre message.

Pour exécuter une compétence de cette façon, choisissez **Exécuter quand…** sur sa fiche dans Apprentissage > Compétences. La fiche indique le nom de la compétence.

La routine examine les e-mails et les chats, sauf si votre formulation précise un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« n’importe qui chez acme.com ») pour ne surveiller que ces expéditeurs. Indiquez une entreprise, Work ou Personal pour rester dans ce contexte.

Elle ne surveille que les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, sur les messages reçus lors de la première synchronisation d’un compte que vous venez de connecter, sur vos propres messages ni sur les contenus créés par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans le contexte des messages qui l’ont déclenchée : elle ne lit que les messages de ce contexte et n’utilise que ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme pour n’importe quelle routine.

Les vérifications simples passent en premier : le type de message, son expéditeur et son contexte. Ce n’est que si votre formulation demande une évaluation, par exemple « signale un bug », qu’un petit modèle d’IA lit les nouveaux messages, par lots et dans la limite d’un quota quotidien, pour réduire les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déjà déclenché une autre ne peut pas en déclencher une nouvelle pendant 12 heures. Un message direct Slack compte comme une conversation ; pour un canal, ce sont les fils de discussion qui comptent. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, et le petit modèle lit cette réponse. Si une exécution est encore en attente, elle inclut les nouveaux messages.

La fiche indique le nombre d’exécutions par jour, jusqu’à 50 sauf si vous choisissez un autre nombre. L’option **Changer le moment** propose « Exécutions par jour » : 20, 50, 100 ou « Aucune limite ». Quand le quota quotidien est atteint, la fiche indique **En pause** pour aujourd’hui et compte les messages ignorés. Augmenter la limite relance la routine immédiatement.

Avec « Aucune limite », le quota quotidien de messages vérifiés par le petit modèle et votre budget d’utilisation restent applicables. Le budget d’utilisation quotidien propre à chaque routine s’applique aussi : une fois épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à une formulation du type « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine reprend à partir des prochains messages reçus.

## Modèles

Dans la section **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement, puis tous les matins à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa fiche affiche sa formulation comme pour n’importe quelle routine. **Modifier** permet de changer sa formulation ou son nom.

Quand vous recevez beaucoup de newsletters et que le tri des newsletters est désactivé (25 ou plus par semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçues et ce que la routine ferait, avec **Activer** et **Non merci**.

Le tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement vers les spams en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. **Non merci** signifie que la proposition ne réapparaîtra pas. Les modèles que vous avez déjà eus ne sont jamais proposés de nouveau.

**Tri des newsletters** crée une tâche par contexte (travail et personnel) contenant les newsletters reçues la veille, chacune avec les choix **Garder** ou **Se désabonner**. La désinscription utilise le lien de désabonnement en un clic de la liste, ou l’e-mail de désabonnement envoyé depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Si une connexion, un captcha ou des choix sont nécessaires, vous devez vous en occuper : la ligne indique pourquoi, avec **Ouvrir la page de désabonnement**.

Vous voulez simplement éviter que cette liste crée des tâches, tout en gardant ses e-mails ? Dans le chat de l’une de ces tâches, dites : « Cette liste ne nécessite aucune tâche ».

Les reçus, les commandes et les avis de paiement sont ignorés. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont répertoriés sous le nom de leur auteur. Vous ne serez jamais désabonné du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par contexte contenant les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Chaque e-mail propose les choix **Spam** ou **Pas du spam**. Outlook déplace les spams dans les courriers indésirables et Gmail les signale comme spam. La routine vérifie les messages toutes les heures, le spam est donc généralement traité avant que vous ne le voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Si Gmail est connecté en lecture seule, comme sur une Machine hébergée, il est impossible d’y déplacer des e-mails vers les spams. Dans ce cas, **Spam** affiche un lien permettant de signaler le message dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

Un expéditeur que vous avez marqué **Pas du spam** ne vous sera plus proposé dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, vous écrit de nouveau et que son message arrive dans cette boîte de réception, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Il suffit de toucher une fois pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails provenant d’un groupe ou d’une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez vous-même déplacés dans les spams aident aussi la routine à repérer les messages similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Parler](talk-live.md). Touchez le nom d’un expéditeur pour lire l’e-mail avant de décider : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant que ses images se chargent. Depuis le tri du spam, les images provenant du Web ne se chargent pas, pour empêcher l’expéditeur de savoir que vous avez ouvert son message.

Les expéditeurs pour lesquels vous avez pris une décision ne vous sont plus proposés. Si vous ne recevez pas de newsletter ou de spam pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez décidé pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une tâche, quelques articles de newsletter qui méritent votre attention. Chaque article indique en une ligne pourquoi il vous intéresse. Touchez-le pour lire l’e-mail ou utilisez **Ouvrir dans votre messagerie**. Seules les newsletters sont incluses, jamais les e-mails de personnes, les reçus ou les e-mails d’expéditeurs dont vous vous êtes désabonné. Les messages que vous avez déjà lus sont également exclus. Si aucun article ne se démarque, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse en fonction des éléments que vous ouvrez, mettez en favori ou archivez sans les lire, ainsi que de vos choix **Plus comme ça** et **Moins comme ça** pour chaque sélection. Les sujets recherchés apparaissent sur la fiche de la routine, sous **Plus de** et **Moins de**. Supprimez-en un avec ×, ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert et n’envoie jamais de notification.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter. Elle pose à votre IA une courte question à leur sujet, dans la limite d’un quota quotidien, pour réduire les coûts. **Changer le moment** permet de régler l’heure. Si vous modifiez sa formulation, elle s’exécute comme n’importe quelle routine en fonction de vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Pour chacune, un court message de vœux est rédigé dans le canal que vous utilisez habituellement avec cette personne, comme son chat WhatsApp ou votre fil d’e-mails, et dans sa langue. Le message n’est envoyé que si vous l’envoyez. Aucun anniversaire dans la journée ? Aucune tâche.

Les anniversaires proviennent de vos agendas (événements d’anniversaire Google et agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine autohébergée et du champ de date intitulé Birthday d’une personne dans le Graph. Si aucun anniversaire n’est encore enregistré dans ces sources, le résultat indique **Aucune info sur les anniversaires** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois les anniversaires activés, une tâche vous propose de lire la page des anniversaires de Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. Elle indique le nombre d’anniversaires trouvés et les personnes qui correspondent à des personnes de votre Graph d’après leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seul **Enregistrer** les conserve, sur la page de chaque personne : l’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Les anniversaires et les photos que vous avez définis restent inchangés, et une photo déjà présente n’est jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne relit pas la page automatiquement : utilisez **Importer à nouveau** dans la tâche pour le faire. Vous devez être connecté à Facebook dans le navigateur. Si ce n’est pas le cas, touchez **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois connecté, la routine lit la page automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptés, avec quelques noms. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après avoir enregistré : chacun avec son nom et son anniversaire, sans jamais les partager avec un Fleet Travail. Les personnes dont le nom est déjà associé à quelqu’un dans votre Graph, ou qui appartenait à une personne que vous avez supprimée définitivement, sont ignorées. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime exactement ces personnes, même après **Importer à nouveau**.

**Abonnements et essais** lit une fois par mois les reçus, factures et avis de renouvellement dans vos e-mails, puis rassemble vos abonnements dans une seule tâche. Pour chacun, la tâche indique son coût, la prochaine date de prélèvement et signale la fin d’un essai ou une hausse de prix. Seuls les abonnements identifiés avec certitude sont affichés. Si aucun abonnement n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. Un abonnement conservé ne vous sera plus proposé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon demandant la résiliation. Ce brouillon ne sera envoyé que si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour si un essai ou un renouvellement est prévu dans les 7 jours et crée une tâche si c’est le cas.

Pour effectuer une action sur le site de l’abonnement, par exemple passer à une formule gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine agit dans son navigateur et toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de reprendre contact avec un proche, uniquement lorsqu’il y a une vraie raison de le faire. Sur sa fiche, choisissez les personnes à inclure dans une courte liste de contacts avec qui vous échangez vous-même, dans les deux sens et depuis plusieurs mois. Vous pouvez aussi toucher **Quelqu’un d’autre** pour rechercher une autre personne de votre Graph par son nom ou son adresse. Entrée ajoute le premier résultat et Échap ferme la liste. Les contacts professionnels et les collègues n’y figurent pas. Supprimez une personne avec ×.

Vous recevez un rappel uniquement si cela fait bien plus longtemps que d’habitude que vous n’avez pas échangé avec cette personne et qu’il y a un sujet précis à aborder : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse encore en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement prévu le mois prochain, la routine la réexamine juste après cette date, en tenant compte des derniers messages. Elle crée une tâche avec la raison du rappel et un court message rédigé dans le canal que vous utilisez habituellement avec cette personne, dans sa langue. Le message n’est envoyé que si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne et par mois, et aucun à une personne avec qui vous avez échangé récemment. **Pas nécessaire** sur un rappel retarde le prochain pour cette personne, et le délai s’allonge à chaque fois.

Elle n’envoie jamais de notification et reste dans le contexte personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur du travail (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige le message dans une conversation personnelle s’il y en a une.

**Trouvailles d’occasion** surveille une recherche sur un site de petites annonces, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Effectuez une recherche sur le site avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche est une routine à part : ajoutez-en une autre pour lancer une nouvelle recherche.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les termes à exclure sont d’abord vérifiés dans du code simple.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur en fonction de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont rassemblées dans une tâche, chacune avec sa photo, son titre, son prix et un verdict d’une ligne. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles annonces s’ajoutent en haut, le nombre augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Marquez la tâche comme faite et la prochaine trouvaille en créera une nouvelle. Une recherche qui ne trouve rien d’intéressant ne change rien.

La routine reste mesurée et peu coûteuse : une seule lecture des résultats par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification correspond à une courte question posée à votre IA avec une photo. La première exécution vérifie les quelques annonces les plus récentes et considère le reste comme déjà vu. Les exécutions suivantes ne présentent donc que les nouvelles annonces.

Si le site vous demande de vous connecter, affiche un test antirobot ou empêche la lecture, une tâche vous l’indique avec **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le test vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais à votre place et ne résout jamais de test pour vous. Elle ne contacte jamais un vendeur, ne fait jamais d’offre et n’achète jamais rien.

**Modifier la recherche** sur la fiche de la routine permet de choisir une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande de boutiques en ligne reçues par e-mail et repère les articles que vous achetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Lorsqu’un réachat est probablement nécessaire, la routine crée une tâche indiquant l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit du bon produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine a besoin d’au moins trois commandes du même article, passées à un rythme régulier. Un achat ponctuel ou un intervalle inhabituel ne crée donc aucune tâche. Pour l’instant, elle lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, en posant une courte question par exécution. Ces tâches n’envoient jamais de notification. Une nouvelle commande de l’article clôt la tâche ouverte.

**Relier les points** examine côte à côte vos fils récents une fois par semaine pour trouver des éléments qui n’apparaissent qu’en rapprochant plusieurs conversations. Par exemple, trois clients signalent le même bug et le correctif apparaît dans un autre fil, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages qu’elle rapproche et contient un brouillon ou un plan prêt à l’emploi. Les contextes professionnel et personnel ne sont jamais mélangés. Un rapprochement incertain, une date déjà passée ou un sujet déjà couvert par une tâche ne crée aucune tâche. Les fils déjà rapprochés ne le sont pas une seconde fois. Si rien de clair n’est trouvé au cours de la semaine, la routine indique **Rien de nouveau**.

La routine lit chaque fil une fois, puis ne le relit qu’à l’arrivée d’un nouveau message. Votre IA ne reçoit donc que quelques courtes questions par semaine. **Lancer maintenant** lance la recherche immédiatement. **Essayer** dans **Modifier** affiche ce que la routine créerait, sans créer de tâche.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens, dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres), y compris entre ces services : un message WhatsApp peut modifier ce qu’indiquait un e-mail envoyé plusieurs mois auparavant. Les contextes professionnel et personnel ne sont jamais comparés. La routine n’est pas encore disponible pour tout le monde : elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut avoir levé une objection d’un acheteur, une recommandation peut répondre à un nouveau besoin, ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

Une tâche explique clairement ce qui a changé et par rapport à quoi, par exemple : « Acme indique maintenant que l’export est disponible ; dans son e-mail de mars, il manquait » ou « votre message WhatsApp de mars », avec les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les anniversaires, les newsletters et les simples nouvelles ne créent aucune tâche. **Pas nécessaire** permet d’écarter le fil précédent, même si une autre mise à jour arrive. La routine examine un échantillon et crée au maximum quatre tâches par semaine : elle peut donc ne pas repérer certaines correspondances. **Arrêter** met fin aux vérifications.

**Découvertes** cherche chaque semaine sur le Web des informations susceptibles de changer ce que vous faites : une subvention ou une échéance qui correspond à votre travail, une règle qui touche un projet ou un meilleur outil pour résoudre un problème dans vos tâches. La routine s’appuie sur vos projets, les tâches restées ouvertes pendant plusieurs jours, ce qu’elle a appris à votre sujet et vos centres d’intérêt pour les récapitulatifs. Il est fréquent qu’elle ne trouve rien. Dans ce cas, aucune tâche n’est créée.

Les contextes professionnel et personnel sont examinés séparément. Chaque trouvaille donne lieu à une tâche discrète dans le contexte correspondant, avec une brève explication et des liens vers les sources. La routine ne recherche jamais deux fois la même chose dans la même semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’aide à s’améliorer. Deux tâches sur le même sujet suffisent à arrêter les recherches. **Faire** sur une trouvaille permet uniquement de la lire et de préparer un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots simples en anglais, des termes issus de vos sujets de récap et l’année en cours ou suivante, par exemple « subvention pour l’innovation des petites entreprises de logiciels ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Vos modifications influencent les recherches, mais la routine continue de fonctionner avec son propre code. Elles ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà disponible sur votre Machine. Chaque exécution a une limite de recherches et d’utilisation de l’IA, et s’arrête lorsqu’elle l’atteint.

Tant qu’une routine de modèle conserve la formulation du modèle, elle fonctionne avec son propre code, sans utiliser votre forfait d’IA (le tri du spam répertorie d’abord dans le code les nouveaux e-mails d’expéditeurs inconnus et ne pose une courte question à votre IA que s’il y en a ; Garder le contact ne pose de question qu’à propos des une ou deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Si vous modifiez sa formulation, elle fonctionne comme n’importe quelle routine en fonction de vos instructions.

Le tri des newsletters et le tri du spam créent toujours la même tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et un seul brouillon au maximum, au lieu de créer une tâche par personne. Dans **Modifier**, **Revenir au modèle** rétablit la formulation d’origine.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit les données nécessaires, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** avec une explication, ou **N’a pas marché** avec une explication. Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient pas de messages, n’y répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les contenus lus ou lors d’une recherche, les adresses de pages simples et les sites connus, jamais une adresse inventée pour transmettre le contenu lu. Seul un modèle peut modifier des e-mails, et uniquement si vous confirmez l’action dans sa tâche.

Si l’action demandée par une routine se termine par une publication ou un message, elle effectue toutes les étapes précédentes et affiche le brouillon, par exemple **Publication à venir sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche à approuver. Un test ne fait que l’afficher.

Le nom de la routine indique le sujet et l’endroit où il sera publié. La mention **Depuis votre routine** en dessous permet d’ouvrir la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication** : le contenu est préparé, mais rien n’est publié. Vous pouvez le publier à partir du résultat. Si The Machine ne peut pas le publier à votre place, le bouton correspondant ouvre la page où vous pouvez le faire.

La tâche est créée dans le contexte du compte depuis lequel le contenu sera envoyé, par exemple Travail pour le compte X de votre entreprise, sans jamais vous demander de la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, sélectionnées en fonction de la tâche de la routine : seules celles qui sont pertinentes sont lues en entier. Le résultat les répertorie sous **Utilisées :**. Une compétence ne permet jamais à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines apparaissent sous **Vos routines**, après les suggestions éventuelles. Si un résultat est long, il est réduit à un aperçu. **Afficher plus**, ou un toucher sur le résultat, permet de le développer.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour les lectures identiques d’une exécution à l’autre, comme les e-mails ou les changements GitHub à vérifier. Lors des exécutions suivantes, la routine commence par les lire en code simple. L’IA n’a plus qu’à sélectionner les éléments pertinents et à rédiger le résultat, avec moins de jetons. Une recette ne fait que lire. Si elle cesse de fonctionner, la routine relit les données elle-même et corrige le problème. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une seule fois. Chaque date ne donne lieu qu’à une exécution, même après un redémarrage.

Les routines s’exécutent une à la fois et attendent lorsque le quota de votre forfait d’IA est faible, comme pour toutes les tâches en arrière-plan. **Lancer maintenant** exécute la routine tout de suite, avant les exécutions programmées. Son résultat apparaît sur la fiche une fois prêt. Si une exécution se bloque ou ne peut pas démarrer dans la journée, elle indique un échec. La prochaine exécution fera une nouvelle tentative.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** change son nom et sa tâche. Son horaire et ses résultats précédents restent inchangés. **Changer le moment** permet de choisir un nouveau rythme avec vos propres mots, par exemple « tous les jours de la semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur ordinateur, Échap ou un clic à l’extérieur annule également les changements.

Dans **Modifier**, **Essayer** exécute une fois la nouvelle formulation et affiche le résultat. La routine ne change pas tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur la fiche. Les routines en pause apparaissent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met fin définitivement à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous sélectionnez **Demander des modifications** dans la tâche d’une routine ou que vous écrivez dans son chat, et que votre remarque concerne toutes ses exécutions, par exemple « n’utilise jamais d’emoji », la tâche propose **Modifier aussi la routine**, sur la tâche et dans son chat sous la réponse. Elle indique les changements apportés à la formulation de la routine. Celle-ci ne change que si vous sélectionnez **Modifier**. **Laisser ainsi** la garde telle quelle. Si la correction concerne uniquement le brouillon, aucune option n’est proposée.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez la tâche de la routine avec vos propres mots et votre Machine s’occupe du reste.

Les utilisateurs expérimentés peuvent aussi exécuter leurs propres commandes sur leur Machine : dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en comporte. **Récupérer les données** exécute d’abord une commande dans son dossier, ou dans votre dossier personnel s’il n’est pas précisé, pendant la durée indiquée, dans la limite des secondes autorisées. Le résultat affiché est transmis à la routine. Sans autre instruction, il constitue le résultat de la routine.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous le signale une fois et attend. Ouvrez la routine pour résoudre le problème. Les exécutions automatiques reprennent quand la configuration fonctionne de nouveau. Une routine que vous avez mise en pause reste en pause.

Les pannes temporaires, les limites d’utilisation, les délais d’expiration du navigateur et **Rien de nouveau** ne mettent pas une routine en attente. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine avec une erreur, le résultat indique **N’a pas marché** et affiche le message de vérification. Une commande **Récupérer les données** qui échoue affiche le même résultat.

Une commande tient sur une ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script vous appartiennent et ne sont configurées que sur votre tableau de bord. Un test et **Essayer** exécutent également la commande **Récupérer les données** et l’indiquent. Ils n’envoient et n’enregistrent toujours rien. Une routine n’envoie jamais rien : une étape de script doit donc se limiter à la lecture.

## Depuis vos tâches OpenClaw

Si vous avez créé des tâches programmées dans OpenClaw, votre Machine les lit sans jamais les modifier et propose celles qui conviennent sous **Suggérée**, comme routines. Chacune a déjà été exécutée une fois, vous pouvez donc voir un résultat réel.

La routine conserve les corrections apportées à la tâche et exclut ce qu’elle a envoyé ou publié. Si une tâche exécutait un script ou lisait les données recueillies par une tâche scriptée, elle les ajoute en tant que commande **Récupérer les données**. **Ajouter** la transforme en routine. **Non merci** empêche toute nouvelle proposition pour cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt dans la page Tâches comme une proposition de tâche récurrente.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment** dans son menu ⋯ permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute avec sa formulation actuelle pour afficher les résultats les plus récents, par exemple après un week-end tranquille. La routine se contente de lire, s’exécute une fois par sélection et remplace l’ancien résultat par le nouveau.

Si le chat d’une tâche a créé une tâche OpenClaw de ce type, elle apparaît aussi sous **Suggérée**, avec un lien vers cette tâche. **Ajouter** désactive l’ancienne tâche en même temps, pour éviter une double exécution.

Jusqu’à trois autres suggestions peuvent être en attente. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne la désactive que si vous sélectionnez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches en cours.

## Selon vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et vous les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle recherche :

- une même demande formulée au moins trois fois de suite, comme « récapitule les tickets d’assistance ouverts » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualités reçus chaque semaine ;
- un canal Slack actif auquel d’autres personnes écrivent chaque semaine ;
- des e-mails transférés un par un à la même personne, comme les messages de l’école ou du club envoyés à votre partenaire : un récap hebdomadaire lui évite de les transférer ;
- une même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce que la routine a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a déjà été exécutée une fois, vous pouvez donc voir un résultat réel. Pensez à un récap d’équipe, à un briefing avant un appel hebdomadaire, à un résumé de l’assistance ou du développement, à un suivi de vos chiffres ou à un récap des newsletters reçues.

La routine ne propose que des tâches qui vous sont propres et clairement utiles : un récap d’actualités ne porte que sur vos propres newsletters, jamais sur des actualités générales. Si rien ne convient, aucune suggestion n’est affichée.

La routine effectue une vérification au maximum par jour et ajoute au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche la suggestion de réapparaître. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, pour ne pas mélanger Travail et Personal. Toutes les données restent sur votre Machine. Une tâche que vous terminez régulièrement est proposée comme tâche récurrente à la place.

## Routines et tâches récurrentes

Tout dépend de la personne qui effectue la tâche. Si c’est vous, une [tâche récurrente](recurring.md) la fait réapparaître. Si c’est votre Machine, il s’agit d’une routine, même si vous devez encore approuver son brouillon. Si vous en faites la demande dans un chat, la routine choisit l’option appropriée. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « tous les vendredis, indique-moi quelles affaires sont au point mort ».
