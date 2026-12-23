---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme le récap du lundi sur vos ventes en cours. Elle se contente de lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: aa968314cfad718c
---
## En créer une

Dans la barre latérale, ouvrez **Routines** et décrivez en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, résume mes ventes en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans horaire indiqué, elle s’exécute à 8 h, selon l’horloge de votre Machine. La première fois, elle lui donne un nom court.

**Ajouter** commence par un essai pour vous montrer le résultat avant que vous la gardiez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la programme à intervalles réguliers, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Quand quelque chose se passe

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et ce qu’il faut faire : « chaque fois qu’un client signale un bug, cherche les signalements existants sur GitHub et prépare une réponse ». Ajoutez une condition avec « uniquement si » : « chaque fois qu’une facture arrive, uniquement si elle dépasse 1 000, ajoute-la à ma feuille de calcul ».

L’essai est un **Tester sur l’historique** : il indique quels messages des 14 derniers jours l’auraient déclenchée. Rien ne s’exécute. Dans une boîte de réception très active, elle vérifie les quelques centaines de messages les plus récents et indique jusqu’à quelle date elle a pu remonter. Si vos messages commencent plus tard, par exemple parce qu’une boîte aux lettres vient d’être connectée, elle indique à partir de quand. Sélectionnez **Tester sur l’historique** sur sa fiche pour recommencer. Sa fiche indique **Quand** et ce qui se passe, au lieu d’un intervalle régulier.

**Essayez-la sur la plus récente** l’exécute ensuite réellement sur le message le plus récent trouvé et affiche le résultat, ainsi que ce qu’elle a lu et écarté. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** passe à un autre message.

Pour exécuter une compétence de cette manière, sélectionnez **Exécuter quand…** sur celle-ci dans Apprentissage > Compétences. La fiche porte le nom de la compétence.

La routine examine les e-mails et les chats, sauf si vous indiquez un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour surveiller uniquement ces expéditeurs. Indiquez une entreprise, Travail ou Personnel pour rester dans cet espace.

Elle examine uniquement les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, les messages reçus lors de la première synchronisation d’un compte récemment connecté, vos propres messages ni ceux créés par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et s’appuie uniquement sur ce que The Machine y a appris. Comme pour toute routine, ses brouillons vous attendent dans une tâche.

Les vérifications simples passent d’abord : le type de message, son expéditeur et son espace. Un petit modèle d’IA lit les nouveaux messages par lots, avec une limite quotidienne, uniquement si vos instructions demandent un jugement, par exemple « signale un bug ». Cela permet de limiter les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déclenché une autre ne peut pas en déclencher une nouvelle pendant 12 heures. Un message privé Slack compte comme une conversation, tandis qu’un canal est traité fil par fil. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, et le petit modèle lit cette réponse. Une exécution toujours en attente prend en compte les nouveaux messages.

Sa fiche indique le nombre d’exécutions quotidiennes, jusqu’à 50, sauf si vous choisissez un autre nombre. Le paramètre Changer le moment propose le nombre d’exécutions par jour : 20, 50, 100 ou aucune limite. Une fois le nombre d’exécutions de la journée atteint, la fiche indique En pause pour aujourd’hui et compte les messages écartés. Augmentez la limite pour la relancer immédiatement.

Même sans limite, le plafond quotidien de messages vérifiés par le petit modèle et votre budget d’utilisation restent en vigueur. Chaque routine a aussi son propre budget d’utilisation quotidien. Une fois ce budget épuisé, elle est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un intervalle régulier aux instructions « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine repart à partir des prochains messages reçus.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement, puis tous les matins à 7 h 30. Tri du spam s’exécute toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, et Abonnements et essais une fois par mois. Sa fiche affiche ses instructions, comme pour toute routine. **Modifier** permet de les changer ou de modifier son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé, une ligne s’affiche au-dessus de vos tâches. C’est le cas à partir de 25 newsletters par semaine provenant d’au moins 5 expéditeurs. Elle indique combien vous en avez reçues et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même manière si au moins 5 e-mails ont été déplacés manuellement dans le dossier spam en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la suggestion ne réapparaîtra pas. C’est aussi le cas d’un modèle que vous avez déjà utilisé.

**Tri des newsletters** crée une tâche par espace, Travail et Personnel, qui rassemble les newsletters de la veille. Chaque e-mail propose **Garder** ou **Se désabonner**. Le désabonnement utilise le lien de désabonnement en un clic de la liste ou, si l’envoi est activé, un e-mail envoyé depuis votre adresse. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Si cette page demande une connexion, un captcha ou un choix, c’est à vous de vous en occuper. La ligne en indique la raison et propose **Ouvrir la page de désabonnement**.

Vous ne voulez pas de tâches pour une liste, mais souhaitez continuer à recevoir ses e-mails ? Dans le chat de l’un de ses e-mails, dites : « Cette liste ne doit jamais créer de tâche ».

Les reçus, commandes et avis de paiement sont écartés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont répertoriés sous le nom de leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, sa ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Chaque e-mail propose **Spam** ou **Pas du spam**. Outlook déplace les spams dans les courriers indésirables et Gmail les signale comme spam. La vérification a lieu toutes les heures, ce qui permet généralement de repérer les spams avant vous. Tant que la tâche est ouverte, les nouveaux spams s’y ajoutent.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails dans le dossier spam. Dans ce cas, **Spam** ouvre un lien pour les signaler dans Gmail, et The Machine mémorise l’expéditeur comme étant un spammeur. Si aucun compte de messagerie n’est connecté, le modèle propose **Connecter vos e-mails** au lieu de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

Vous ne serez plus interrogé dans cette boîte aux lettres pour un expéditeur que vous avez marqué **Pas du spam**. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte aux lettres, parvient de nouveau dans cette boîte, son e-mail apparaît dans la prochaine tâche avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Une seule pression suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails envoyés via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez vous-même déplacés dans le dossier spam aident aussi la routine à repérer des messages similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Parler](talk-live.md). Touchez un expéditeur pour lire d’abord son e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant que ses images se chargent. Dans Tri du spam, les images provenant du Web ne se chargent pas. L’expéditeur ne peut donc pas savoir que vous avez ouvert son e-mail.

Les expéditeurs pour lesquels vous avez fait un choix ne sont plus signalés. Si vous ne recevez ni newsletter ni spam pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez pris une décision pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour les quelques articles de newsletter qui valent le détour et les rassemble dans une tâche. Chaque article indique en une ligne pourquoi il vous concerne. Touchez-le pour lire l’e-mail ou sélectionnez **Ouvrir dans votre messagerie**. La routine ne traite que les newsletters, jamais les e-mails de personnes, les reçus, les expéditeurs dont vous vous êtes désabonné ni les contenus que vous avez déjà lus. Si aucun article ne se démarque, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse d’après les articles que vous ouvrez, marquez d’une étoile ou archivez sans les lire, ainsi que les options **Plus comme ça** et **Moins comme ça** sur chaque sélection. Les sujets qu’elle choisit sont indiqués sur la fiche de la routine, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez-en un. Les sujets en pointillé ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert et aucune notification n’est envoyée.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, avec une limite quotidienne, pour limiter les coûts. **Changer le moment** permet de définir l’heure. Une fois ses instructions modifiées, elle s’exécute comme toute routine, selon vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche contient un court message rédigé dans la langue de la personne, dans le canal que vous utilisez habituellement avec elle, comme son chat WhatsApp ou votre fil d’e-mails. Le message n’est envoyé que lorsque vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas, notamment des événements d’anniversaire et de l’agenda Anniversaires de Google, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que de l’agenda Anniversaires d’Outlook. Ils peuvent aussi venir de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucune de ces sources ne contient encore d’anniversaire, le résultat indique **Aucune info sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, la fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et la date d’anniversaire de chaque ami. Elle indique combien d’anniversaires ont été trouvés et quelles personnes correspondent à celles de votre Graph, d’après leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seule l’option **Enregistrer** les conserve, sur la page de chaque personne : la date d’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Toute date d’anniversaire ou photo que vous ajoutez reste en place, et une photo déjà présente n’est jamais remplacée. Aucune information n’est écrite sur Facebook.

La routine ne relit pas la page automatiquement. Sélectionnez **Importer à nouveau** sur la tâche pour recommencer. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, touchez **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans aucun Graph sont comptabilisés et quelques noms sont affichés. **Ajouter … comme contacts personnels** permet de les ajouter tous d’un coup, même après avoir enregistré les autres. Chacun est ajouté avec son nom et sa date d’anniversaire, sans jamais être partagé avec un Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph ou qui ont été supprimées définitivement sont ignorées. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

L’option **Annuler** de la tâche supprime précisément ces personnes, même après **Importer à nouveau**.

**Abonnements et essais** lit chaque mois vos reçus, factures et avis de renouvellement, puis rassemble vos abonnements dans une seule tâche. Pour chacun, la tâche indique son coût, sa prochaine date de prélèvement et signale si un essai se termine ou si le prix augmente. Seuls les abonnements identifiés avec certitude sont répertoriés. Si aucun n’est détecté, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. La routine ne vous interrogera plus sur un abonnement conservé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon demandant la résiliation. Le message ne part que lorsque vous l’envoyez. Entre deux exécutions mensuelles, la routine vérifie chaque jour si un essai ou un renouvellement sera facturé dans les 7 jours et crée une tâche le cas échéant.

Pour effectuer la résiliation sur le site, par exemple en passant à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut autorisation : The Machine s’en charge dans son navigateur, mais toute action qui dépasse votre demande attend votre confirmation. Consultez [Agir](do-it.md).

**Garder le contact** vous rappelle de temps en temps de contacter un proche, uniquement lorsqu’il y a une vraie raison. Sur sa fiche, choisissez des personnes dans une courte liste de contacts avec qui vous échangez vous-même, dans les deux sens et depuis plusieurs mois. Vous pouvez aussi sélectionner **Quelqu’un d’autre** pour chercher une autre personne dans votre Graph par nom ou adresse. La touche Entrée ajoute le premier résultat, et Échap ferme la liste. Les contacts professionnels et les collègues n’y figurent pas. Supprimez une personne avec ×.

Un rappel apparaît uniquement si vous n’avez pas parlé à cette personne depuis bien plus longtemps que d’habitude et s’il y a une raison précise de la contacter : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Les nouvelles associées à une date future, comme un déménagement prévu le mois prochain, sont réévaluées juste après cette date, en tenant compte des messages les plus récents. La tâche indique la raison et contient un court message rédigé dans la langue de la personne, dans le canal que vous utilisez habituellement. Il n’est envoyé que lorsque vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine et un seul par personne chaque mois. Elle n’en envoie aucun aux personnes à qui vous avez parlé récemment. L’option **Pas nécessaire** sur un rappel allonge le délai avant un prochain rappel pour cette personne, et l’allonge davantage à chaque fois.

Aucune notification n’est envoyée et la routine reste dans Personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des informations professionnelles, comme celles reçues dans vos comptes Travail ou une promesse ou un fait lié au travail, et rédige le message dans une conversation non professionnelle si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche avec les filtres voulus sur le site, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Vous pouvez ajouter vos propres filtres, par exemple « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche constitue une routine distincte. Ajoutez-en une autre pour surveiller une nouvelle recherche.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les termes que vous avez exclus sont d’abord vérifiés à l’aide d’un code simple.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue son état à partir de la photo et de la description, ainsi que le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont rassemblées dans une tâche avec leur photo, leur titre, leur prix et une brève évaluation. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que cette tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Une fois la tâche marquée comme faite, la prochaine trouvaille en crée une nouvelle. Une exécution sans résultat intéressant ne change rien.

La routine reste légère et peu coûteuse : une seule lecture de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre elles, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification correspond à une courte question envoyée à votre IA avec une seule photo. Lors de la première exécution, la routine vérifie les annonces les plus récentes et marque les autres comme déjà vues. Les exécutions suivantes ne tiennent compte que des nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous l’indique et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou effectuez vous-même la vérification. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne résout jamais de vérification à votre place. Elle ne contacte pas les vendeurs, ne fait pas d’offres et n’achète rien.

**Modifier la recherche** sur la fiche de la routine permet de changer l’adresse ou les filtres. **Changer le moment** permet de choisir un autre intervalle, par exemple « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les achats récurrents, comme le café, les croquettes ou les vitamines. Lorsqu’un nouvel achat est probablement nécessaire, la routine crée une tâche indiquant l’article, la boutique, son dernier prix et la date de votre dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité si The Machine peut confirmer qu’il s’agit du bon produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine a besoin d’au moins trois commandes du même article à intervalles réguliers. Un achat unique ou une interruption inhabituelle ne crée donc aucune tâche. Pour l’instant, elle lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, au moyen d’une courte question par exécution. Ces tâches n’envoient jamais de notification. Une nouvelle commande de l’article clôt la tâche ouverte.

**Relier les points** examine côte à côte vos fils de discussion récents, une fois par semaine, pour repérer des éléments qui ne prennent sens qu’une fois plusieurs fils rapprochés. Par exemple, trois clients signalent le même bug alors qu’un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages mis en relation et propose un brouillon ou un plan. Les espaces Travail et Personnel ne sont jamais mélangés. Si le lien est trop faible, si la date est passée ou si une tâche existante couvre déjà le sujet, aucune tâche n’est créée. Les fils déjà rapprochés ne le sont pas une seconde fois. Si rien ne ressort clairement pendant la semaine, la routine indique **Rien de nouveau**.

Chaque fil n’est lu qu’une fois, puis uniquement à l’arrivée d’un nouveau message. Une semaine d’utilisation ne nécessite donc que quelques courtes questions à votre IA. **Lancer maintenant** lance une vérification immédiate. **Essayer** dans **Modifier** montre les tâches qui seraient créées, sans en créer.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens, dans vos e-mails et chats, notamment Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres services. Elle les compare également entre eux : un message WhatsApp peut changer le sens d’un e-mail envoyé plusieurs mois auparavant. Travail et Personnel ne sont jamais comparés. La fonctionnalité n’est pas encore disponible pour tout le monde. Elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut répondre à l’objection d’un acheteur, une recommandation peut correspondre à un nouveau besoin, ou une décision que vous avez expliquée peut reposer sur une supposition désormais fausse.

Une tâche explique clairement ce qui a changé et par rapport à quoi, par exemple « Acme indique maintenant que l’exportation est disponible. Dans son e-mail de mars, elle était signalée comme indisponible » ou « votre message WhatsApp de mars ». Elle contient les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les anniversaires, les newsletters et les bilans réguliers ne créent pas de tâche. **Pas nécessaire** écarte l’ancien fil, même si une autre mise à jour arrive. La routine examine un échantillon et crée au maximum quatre tâches par semaine. Elle peut donc passer à côté d’une correspondance. **Arrêter** met fin aux vérifications.

**Découvertes** cherche chaque semaine sur le Web des informations susceptibles de changer vos décisions : une subvention ou une date limite adaptée à votre travail, une règle qui concerne un projet, ou un meilleur outil pour une difficulté mentionnée dans vos tâches. La recherche s’appuie sur vos projets, les tâches restées ouvertes plusieurs jours, les informations apprises à votre sujet et les sujets qui vous intéressent dans vos récapitulatifs. Il est fréquent qu’elle ne trouve rien. Dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont examinés séparément. Chaque découverte crée une tâche discrète dans l’espace correspondant, avec une brève explication et des liens vers les sources. La routine ne recherche jamais deux fois le même sujet dans la même semaine et ne vous montre jamais deux fois la même page. L’option **Pas nécessaire**, accompagnée d’une raison, permet d’orienter la recherche. Deux tâches sur un même sujet suffisent à l’arrêter. **Faire** sur une découverte permet uniquement de lire et de rédiger. Toute inscription ou tout envoi attend votre accord.

Les termes envoyés pour une recherche sont uniquement des mots en anglais simple, des mots associés aux sujets de vos récapitulatifs et l’année en cours ou suivante, par exemple « small software firm innovation grant ». Tous les autres termes sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, chiffres et adresses. Les mots modifiés orientent les recherches, mais la routine continue d’utiliser son propre code. Ils ne changent jamais les informations susceptibles d’être envoyées lors d’une recherche.

Les recherches utilisent le moteur Web déjà configuré sur votre Machine. Chaque exécution est limitée en nombre de recherches et en utilisation de l’IA, et s’arrête lorsqu’elle atteint cette limite.

Tant que la routine d’un modèle conserve les instructions du modèle, elle utilise son propre code, sans faire appel à votre forfait d’IA. Tri du spam répertorie d’abord en code les nouveaux e-mails d’expéditeurs inconnus et ne pose une courte question à votre IA qu’en cas de besoin. Garder le contact ne lui pose des questions que sur les une ou deux personnes sélectionnées. Si vous modifiez les instructions, la routine s’exécute comme n’importe quelle autre, selon vos mots.

Tri des newsletters et Tri du spam continuent à créer la même tâche avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au maximum un brouillon, et non une tâche par personne. **Revenir au modèle** dans **Modifier** restaure les instructions du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** avec une explication, ou **N’a pas marché** avec une explication. Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient pas et ne modifient rien. Elles ouvrent les pages trouvées dans les contenus lus ou les résultats de recherche, les adresses de pages simples et les sites connus. Elles n’ouvrent jamais une adresse inventée pour y transmettre ce qu’elles ont lu. Seul un modèle modifie vos e-mails, et uniquement après confirmation dans sa tâche.

Si le travail d’une routine consiste à publier ou à envoyer un message, elle effectue toutes les étapes jusqu’à celle-ci et affiche un brouillon, par exemple **Publication à venir sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche à valider. Un essai l’affiche uniquement à l’écran.

Son nom indique le sujet et le canal visé. L’option **De votre routine** en dessous ouvre la routine. Son bouton indique l’étape concernée, par exemple **Préparer une publication**. Cette option prépare la publication sans rien publier. Vous pouvez la publier depuis le résultat. Si The Machine ne peut pas la publier à votre place, le bouton correspondant ouvre la page où vous pourrez le faire.

La tâche est créée dans l’espace associé au compte depuis lequel le message sera envoyé, comme Travail pour le compte X de votre entreprise. Vous n’aurez donc jamais à la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, selon ce que fait la routine. Seules les compétences pertinentes sont lues en entier. Elles sont indiquées sous **Utilisé :** dans le résultat. Une compétence ne peut jamais demander à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines se trouvent sous **Vos routines**, après les suggestions éventuelles. Les longs résultats sont repliés dans un aperçu. Sélectionnez **Afficher plus** ou touchez l’aperçu pour l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc vous indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer automatiquement une recette pour les vérifications répétitives, par exemple les e-mails ou les changements GitHub à consulter. Les prochaines exécutions commencent par les lire en code simple. L’IA sélectionne ensuite les éléments importants et les rédige, avec moins de jetons. Une recette se contente de lire. Si elle ne fonctionne plus, l’exécution reprend automatiquement et la corrige. Elle apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas. Seule la plus récente est lancée, une fois. Chaque date ne donne lieu qu’à une exécution, même après un redémarrage.

Les routines s’exécutent une par une et attendent lorsque le quota d’utilisation de votre forfait d’IA est bas, comme tous les traitements en arrière-plan. **Lancer maintenant** exécute la routine sans attendre, avant celles prévues. Le résultat apparaît sur sa fiche une fois prêt. Si une exécution se bloque ou ne peut pas démarrer dans la journée, elle est indiquée comme ayant échoué et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son fonctionnement. Son horaire et ses résultats précédents sont conservés. **Changer le moment** permet de choisir un nouvel intervalle en langage courant, par exemple « tous les jours de la semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur ordinateur, Échap ou un clic à l’extérieur annule également les changements.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles instructions et affiche le résultat. La routine ne change pas tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur sa fiche. Les routines en pause apparaissent sous **En pause**, après vos routines. Les exécutions qui auraient eu lieu pendant la pause ne sont pas rattrapées. **Arrêter** supprime définitivement une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Lorsque vous sélectionnez **Demander des modifications** sur la tâche d’une routine ou que vous écrivez dans son chat, et que votre demande s’applique à toutes les exécutions, par exemple « n’utilise jamais d’émoji », la tâche vous propose **Modifier aussi la routine**, sur la tâche et dans son chat, sous la réponse. Elle indique les changements apportés aux instructions de la routine. Celle-ci ne change que lorsque vous touchez **Modifier**. **Laisser ainsi** conserve les instructions actuelles. Une correction destinée uniquement au brouillon n’entraîne aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez ce que la routine doit faire avec vos propres mots, et votre Machine s’occupe du reste.

Les utilisateurs expérimentés peuvent aussi faire exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement lorsqu’une routine en contient. **Récupérer les données** exécute d’abord une commande dans son dossier, ou dans votre dossier personnel si celui-ci n’est pas indiqué, pendant une durée maximale définie en secondes. Le résultat affiché par la commande est transmis à l’exécution. Sans instructions supplémentaires, ce résultat constitue le résultat final.

Après deux échecs consécutifs d’une même manière, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous en informe une fois et se met en attente. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent une fois le problème réglé. Une routine que vous avez mise en pause reste en pause.

Les pannes temporaires, les limites d’utilisation, les délais d’expiration du navigateur et le résultat **Rien de nouveau** ne mettent pas une routine en attente. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat à la fin de l’exécution. Si elle se termine sur une erreur, l’exécution affiche **N’a pas marché** et le message de la vérification. Une commande **Récupérer les données** qui échoue affiche le même résultat.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de tube ni de variable. Les étapes de script sont configurées uniquement sur votre tableau de bord. Un essai et **Essayer** exécutent également **Récupérer les données** et le signalent. Ils n’envoient ni n’enregistrent toujours rien. Comme une routine n’envoie jamais rien, une étape de script doit se contenter de lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier et propose celles qui conviennent comme routines sous **Suggérée**. Chacune ayant déjà été exécutée une fois, vous pouvez voir un résultat réel.

Elle conserve vos corrections apportées à la tâche et exclut ce qu’elle a envoyé ou publié. Si une tâche exécutait un script ou lisait le résultat d’un script, celui-ci est ajouté à **Récupérer les données**. **Ajouter** en fait une routine. **Non merci** signifie que cette tâche ne vous sera plus proposée. Une tâche qui vous rappelait de faire quelque chose est plutôt proposée comme tâche récurrente dans Tâches.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine à l’aide de **Modifier** et **Changer le moment** dans son menu ⋯. **Relancer** l’exécute immédiatement avec ses instructions actuelles pour afficher des résultats plus récents, par exemple après un week-end calme. Elle se contente de lire, s’exécute une fois par sélection et son nouveau résultat remplace l’ancien.

Trois suggestions au maximum peuvent être en attente. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?** Elle n’est désactivée que si vous touchez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches actives.

## À partir de vos habitudes

Votre Machine repère également les tâches que vous effectuez à intervalles réguliers et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle recherche notamment :

- une même demande répétée au moins trois fois de suite, comme « résume les demandes d’assistance en cours » tous les lundis ;
- un e-mail que vous envoyez à intervalles réguliers, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualité reçus chaque semaine ;
- un canal Slack actif sur lequel d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un par un à la même personne, comme les messages de l’école ou du club à votre partenaire : un récap hebdomadaire lui évite les transferts ;
- une même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a été exécutée une fois pour vous montrer un vrai résultat. Pensez à un récap d’équipe, à un résumé avant un appel hebdomadaire, à un bilan de l’assistance ou du développement, à un suivi de vos chiffres ou à un récap des newsletters reçues.

La routine ne propose que des suggestions qui vous sont propres et clairement utiles : un récap d’actualités porte uniquement sur vos newsletters, jamais sur l’actualité en général. Si rien ne correspond, aucune suggestion n’est créée.

Elle effectue une recherche au maximum une fois par jour et propose au maximum une nouvelle suggestion par semaine, sans envoyer de notification. **Non merci** empêche cette suggestion de réapparaître. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, afin de ne pas mélanger Travail et Personnel. Tout reste sur votre Machine. Une tâche que vous terminez à intervalles réguliers est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles ventes sont au point mort ».
