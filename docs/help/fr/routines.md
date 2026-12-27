---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue automatiquement à intervalles réguliers, comme le récap de vos affaires en cours chaque lundi. Elle se contente de lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 43aa386c76410362
---
## En créer une

Dans la barre latérale, ouvrez **Routines** et dites en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, résume mes affaires en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Si vous ne précisez pas d’heure, elle s’exécute à 8:00. L’heure est celle de votre Machine. Lors de sa première exécution, elle reçoit un nom court.

**Ajouter** commence par un essai pour vous montrer le résultat avant de l’activer. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** l’active selon son rythme, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** l’abandonne.

## En demander une dans un chat

Dans le chat d’une tâche, votre chat avec The Machine ou [Talk](talk-live.md), demandez simplement : « est-ce qu’on peut répéter ça chaque semaine ? », « garde un œil là-dessus », « fais ça chaque premier lundi jusqu’au 15 juin ». Elle est activée tout de suite, sans essai, et le chat indique son nom, son rythme et la prochaine exécution, avec **Ouvrir** et **Modifier**.

Une routine demandée depuis une tâche s’appuie sur celle-ci : à chaque exécution, elle lit le résultat de cette tâche et les personnes à qui vous avez déjà écrit, pour que personne ne reçoive deux fois le même message. La tâche indique « Répétée chaque mercredi », même une fois terminée. Touchez-la pour ouvrir la routine.

Quand une exécution doit préparer des messages, jusqu’à trois sont regroupés dans une tâche, prêts à être lus et **Envoyer**. Rien ne part automatiquement. Si le résultat ne contient pas de message, vous recevez une notification. Si la routine ne trouve rien de nouveau, elle reste silencieuse.

Posez vos questions de la même façon : « qu’est-ce que tu fais pour moi chaque semaine ? », « mets ça à 9 heures », « mets-la en pause », « lance-la maintenant », « arrête de répéter ». Quand une réponse indique qu’une action est programmée, c’est bien le cas : The Machine vérifie la réponse par rapport à vos routines avant que vous la voyiez.

## Quand quelque chose se produit

Une routine peut aussi se déclencher à la réception d’un message. Commencez par « chaque fois que », indiquez ce qui se passe, ajoutez une virgule, puis ce qu’il faut faire : « chaque fois qu’un client signale un bug, vérifie dans GitHub s’il existe déjà des signalements et prépare une réponse ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1,000, ajoute-la à ma feuille ».

L’essai est un **Tester sur l’historique** : il liste les messages des 14 derniers jours qui auraient déclenché la routine. Rien ne s’exécute. Dans une boîte de réception très active, elle vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a pu remonter. Si vos messages commencent plus tard, par exemple parce qu’une boîte aux lettres vient d’être connectée, elle indique leur date de début. **Tester sur l’historique** sur sa carte permet de relancer le test. La carte indique **Quand** et ce qui déclenche la routine, à la place d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a ignoré. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** passe à un autre message.

Pour exécuter une compétence de cette façon, sélectionnez **Exécuter quand…** sur celle-ci dans Apprentissage > Compétences. La carte de la routine indique le nom de la compétence.

La routine consulte les e-mails et les chats, sauf si vous indiquez un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour surveiller uniquement ces messages. Indiquez une entreprise, Travail ou Personnel pour limiter la routine à cette zone.

Elle ne consulte que les messages reçus après que vous l’avez ajoutée ou reprise. Elle ne s’exécute jamais sur l’historique importé, les premiers messages récupérés lors de la connexion d’un nouveau compte, vos propres messages ou tout contenu créé par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans la zone des messages qui l’ont déclenchée : elle ne lit que les messages de cette zone et n’utilise que ce que The Machine y a appris. Comme pour toute routine, les brouillons sont proposés dans une tâche.

Les vérifications simples passent d’abord : type de message, expéditeur et zone. Un petit modèle d’IA ne lit les nouveaux messages que si vos instructions doivent être interprétées, par exemple « signale un bug ». Il les examine par lots, avec une limite quotidienne, pour limiter les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déclenché une autre ne peut pas en déclencher de nouvelle pendant 12 heures. Un message privé Slack compte comme une conversation ; dans un canal, ce sont les fils de discussion qui comptent. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle lit.

Une exécution en attente prend en compte les nouveaux messages de sa conversation. Si des messages arrivent en même temps dans plusieurs conversations, chacune déclenche sa propre exécution, l’une après l’autre.

Sa carte indique le nombre d’exécutions quotidiennes, jusqu’à 50 sauf si vous choisissez une autre valeur. **Changer le moment** permet de définir le nombre d’exécutions par jour : 20, 50, 100 ou Sans limite. Une fois le quota quotidien atteint, la carte indique « En pause pour aujourd’hui » et précise le nombre de messages ignorés. Augmentez la limite pour reprendre immédiatement.

Avec l’option Sans limite, le quota quotidien de messages vérifiés par le petit modèle et votre budget d’utilisation restent applicables. Le budget quotidien propre à chaque routine s’applique aussi : une fois épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à des instructions du type « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine recommence avec les prochains messages reçus.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement, puis chaque matin à 7:30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte indique ses instructions comme pour toute routine. **Modifier** permet de changer ses instructions ou son nom.

Si GitHub ou Stripe est connecté, la liste commence par un exemple de routine déclenchée par un événement :

- « Chaque fois qu’une vérification échoue sur main dans GitHub, dis-moi ce qui n’a pas marché et pourquoi »
- « Chaque fois qu’un paiement Stripe échoue, rédige un e-mail aimable au client »

**Ajouter** commence par afficher le résultat du test sur l’historique. Sélectionnez **Ajouter** à cet endroit pour activer la routine. Son résultat s’affiche sur sa carte et dans une notification. Un brouillon est proposé dans une tâche. L’exemple disparaît dès qu’une de vos routines s’exécute sur ce service.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçu et ce que la routine ferait, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si 5 e-mails ou plus ont été déplacés manuellement vers le spam en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la routine ne sera plus proposée. Un modèle que vous aviez déjà utilisé ne sera jamais reproposé.

**Tri des newsletters** crée une tâche par zone (Travail et Personnel), avec les newsletters de la veille. Pour chacune, choisissez **Garder** ou **Se désabonner**. La désinscription utilise le lien de désabonnement en un clic de la liste, ou envoie un e-mail depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Les identifiants, captchas et choix éventuels sont de votre ressort : la ligne en indique la raison et propose **Ouvrir la page de désabonnement**.

Vous voulez simplement que les messages d’une liste ne créent pas de tâches, tout en continuant à les recevoir ? Dans le chat de l’un de ces messages, dites : « Aucun message de cette liste ne doit créer de tâche ».

Les reçus, commandes et avis de paiement sont ignorés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont classés sous le nom de leur auteur. La routine ne vous désabonne jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par zone contenant les e-mails d’expéditeurs inconnus qui semblent être du spam. Pour chacun, choisissez **Spam** ou **Pas du spam**. Outlook déplace les spams dans les courriers indésirables et Gmail les signale comme spam. La routine vérifie les e-mails toutes les heures, généralement avant que vous les consultiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer d’e-mails vers le spam. Dans ce cas, **Spam** affiche un lien pour le signaler dans Gmail, et The Machine retient que l’expéditeur est un expéditeur de spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez écrit. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

Un expéditeur que vous avez marqué **Pas du spam** ne sera plus signalé dans cette boîte aux lettres. Si un expéditeur que vous avez marqué comme spam, dans la tâche ou dans votre boîte aux lettres, vous écrit de nouveau, son message apparaît dans la tâche suivante sous **Déjà signalé comme spam**, avec **Spam** déjà sélectionné. Un seul toucher suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les messages que vous avez vous-même déplacés vers le spam aident aussi la routine à repérer les e-mails similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Talk](talk-live.md). Touchez un expéditeur pour lire l’e-mail d’abord : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, les images provenant du Web ne se chargent pas, pour que l’expéditeur ne sache pas que vous l’avez ouverte.

Les expéditeurs pour lesquels vous avez fait un choix ne seront plus signalés. Si vous ne recevez ni newsletter ni spam pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez fait un choix pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour les quelques articles de newsletter qui méritent votre attention et les regroupe dans une tâche. Une courte phrase explique pourquoi chaque article vous intéresse. Touchez un article pour lire l’e-mail ou utilisez **Ouvrir dans votre messagerie**. La routine ne traite que les newsletters, jamais les e-mails de personnes, les reçus, les expéditeurs dont vous vous êtes désabonné ou les messages que vous avez déjà lus. Si rien ne se démarque, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse en fonction des messages que vous ouvrez, que vous marquez d’une étoile ou que vous archivez sans les avoir lus, ainsi que des choix **Plus comme ça** et **Moins comme ça** sur chaque article. Les sujets qui orientent la sélection figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Touchez × pour en supprimer un, ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. Il n’envoie jamais de notification.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter. Elle pose une seule question courte à votre IA à leur sujet, avec une limite quotidienne, pour limiter les coûts. **Changer le moment** permet de définir l’heure. Une fois ses instructions modifiées, la routine fonctionne comme n’importe quelle routine, selon vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche contient un court message de vœux rédigé dans l’endroit où vous échangez habituellement avec cette personne, comme son chat WhatsApp ou votre fil d’e-mails, et dans sa langue. Le message ne part que lorsque vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, consultés chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine que vous hébergez vous-même et d’un champ de date intitulé Birthday sur une personne dans le Graph. Si aucun anniversaire n’est encore renseigné, le résultat indique **Aucune information sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de consulter la page des anniversaires de Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés, puis lit le nom et la date d’anniversaire de chaque ami. Elle indique le nombre d’anniversaires trouvés et les personnes correspondant à des profils de votre Graph, d’après leurs prénom et nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seul **Enregistrer** les ajoute, sur la page de chaque personne : sa date d’anniversaire et, si elle n’a pas encore de photo, sa photo de profil Facebook. Une date d’anniversaire ou une photo que vous avez déjà renseignée est conservée. Une photo existante n’est jamais remplacée. Aucune information n’est écrite sur Facebook.

La routine ne consulte pas à nouveau Facebook automatiquement. Pour cela, touchez **Importer à nouveau** sur la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, touchez **Se connecter à Facebook** sur la tâche et connectez-vous. Une fois la session ouverte, la page est consultée automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans le Graph d’aucun de vos contacts sont comptabilisés, et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, y compris après l’enregistrement : chaque personne est ajoutée avec son nom et sa date d’anniversaire, jamais partagés avec un Fleet Travail. Les noms déjà associés à une personne de votre Graph, ou à une personne que vous avez supprimée définitivement, sont ignorés. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

**Annuler** sur la tâche supprime exactement les personnes ajoutées, y compris après **Importer à nouveau**.

**Abonnements et essais** consulte une fois par mois les reçus, factures et avis de renouvellement dans vos e-mails, puis regroupe vos abonnements dans une tâche : leur coût, leur prochaine date de paiement et un indicateur si un essai se termine ou si le prix augmente. Seuls les abonnements identifiés avec certitude sont affichés. Si rien n’est trouvé, aucune tâche n’est créée.

Pour chaque abonnement, choisissez **Garder** ou **Résilier**. Un abonnement que vous gardez ne sera plus signalé, sauf si son prix change. **Résilier** affiche la page de résiliation ou propose un brouillon demandant la résiliation. Le message ne part que lorsque vous l’envoyez. Entre deux exécutions, la routine effectue une vérification quotidienne et crée une tâche si un essai ou un renouvellement est prévu dans les 7 jours.

Pour que la résiliation soit effectuée sur le site, par exemple pour passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut autorisation : The Machine effectue l’opération dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation. Consultez [Faire](do-it.md).

**Garder le contact** vous rappelle de temps en temps de contacter un proche, uniquement lorsqu’il y a une vraie raison. Sur sa carte, choisissez les personnes à inclure dans une courte liste de contacts avec qui vous échangez vous-même dans les deux sens depuis des mois. Vous pouvez aussi toucher **Quelqu’un d’autre** pour chercher une autre personne de votre Graph par nom ou adresse. Entrée ajoute le meilleur résultat et Échap ferme la fenêtre. Les contacts professionnels et les collègues ne sont pas affichés. Touchez × pour retirer une personne.

Un rappel n’est envoyé que si vous n’avez pas échangé depuis beaucoup plus longtemps que d’habitude et qu’il y a quelque chose de précis à dire : une nouvelle partagée, y compris dans le récap de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Les nouvelles associées à une date encore à venir, comme un déménagement le mois prochain, sont vérifiées de nouveau juste après cette date, en tenant compte des derniers messages. Une tâche indique la raison et contient un court message rédigé dans l’endroit où vous échangez habituellement avec cette personne, dans sa langue. Il ne part que lorsque vous l’envoyez. Si vous n’avez rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine et un par personne par mois. Elle n’en envoie aucun à une personne avec qui vous avez échangé récemment. **Pas nécessaire** sur un rappel retarde le prochain rappel pour cette personne. Chaque fois que vous sélectionnez cette option, le délai s’allonge.

La routine n’envoie jamais de notification et reste dans Personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur le travail (ce qui est arrivé dans vos comptes Travail, ou une promesse ou un fait professionnel) et rédige ses messages dans une conversation personnelle, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche sur le site avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, sans “pour pièces” ». Chaque recherche est une routine distincte. Ajoutez-en une autre pour lancer une nouvelle recherche.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots à exclure sont d’abord vérifiés par du code simple.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue l’état de l’article à partir de la photo et de la description, ainsi que le vendeur en fonction de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche, avec pour chacune une photo, un titre, un prix et une conclusion en une ligne. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le compteur augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Marquez la tâche comme terminée pour que la prochaine trouvaille crée une nouvelle tâche. Une exécution qui ne trouve rien d’intéressant ne change rien.

La routine reste modérée et peu coûteuse : une consultation des résultats par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question posée à votre IA avec une photo. La première exécution vérifie les quelques annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes ne présentent que les nouveautés.

Si le site vous demande de vous connecter, affiche un contrôle anti-robot ou bloque la consultation, une tâche vous l’indique et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le contrôle vous-même. La prochaine exécution relancera la consultation. The Machine ne se connecte jamais et ne résout jamais de contrôle à votre place. Elle ne contacte jamais les vendeurs, ne fait pas d’offre et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet de changer l’adresse ou les filtres. **Changer le moment** permet de choisir un autre rythme, par exemple « toutes les 6 heures ».

**Réachats** consulte les confirmations de commande de boutiques en ligne dans vos e-mails et repère les articles que vous achetez régulièrement, comme le café, la nourriture pour animaux ou les vitamines. Quand il est probable que vous deviez en racheter, une tâche indique l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit bien du même article. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même article à intervalles réguliers. Un achat ponctuel ou un délai inhabituel ne crée donc aucune tâche. Pour l’instant, la routine consulte les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande provenant de ces boutiques, dans le cadre d’une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez de nouveau l’article, la tâche ouverte est clôturée.

**Relier les points** compare côte à côte les fils de discussion récents, une fois par semaine, pour repérer des éléments qui n’apparaissent qu’en rapprochant des fils distincts. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages associés et propose un brouillon ou un plan. Travail et Personnel ne sont jamais mélangés. Une correspondance incertaine, une date déjà passée ou une information déjà traitée par une tâche ne crée aucune tâche. Les fils déjà associés ne le sont pas une seconde fois. Si rien de clair n’est trouvé pendant la semaine, la routine indique **Rien de nouveau**.

La routine ne lit chaque fil qu’une fois, puis le consulte de nouveau uniquement à l’arrivée d’un nouveau message. Une semaine ne nécessite donc que quelques courtes questions à votre IA. **Lancer maintenant** lance la routine immédiatement. **Essayer** dans **Modifier** affiche ce qu’elle produirait, sans créer de tâches.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages avec les anciens, dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres services), y compris entre eux : un message WhatsApp peut modifier le sens d’un e-mail envoyé des mois plus tôt. Travail et Personnel ne sont jamais comparés. Cette routine n’est pas encore disponible pour tout le monde. Elle apparaît sous Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut lever une objection d’un acheteur, une recommandation peut répondre à un nouveau besoin, ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

Une tâche indique clairement ce qui a changé et par rapport à quoi, par exemple « Acme indique maintenant que l’exportation est disponible. Dans son e-mail de mars, elle disait qu’elle ne l’était pas » ou « votre message WhatsApp de mars ». Elle contient les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les anniversaires, les newsletters et les messages de suivi ne créent aucune tâche. **Pas nécessaire** écarte le fil concerné, même si une autre mise à jour arrive. La routine vérifie un échantillon et crée au maximum quatre tâches par semaine. Elle peut donc manquer une correspondance. **Arrêter** met fin aux vérifications.

**Découvertes** cherche chaque semaine sur le Web des informations susceptibles de changer vos actions : une subvention ou une échéance liée à votre travail, une règle qui touche un projet ou un meilleur outil pour un problème indiqué dans vos tâches. La recherche s’appuie sur vos projets, les tâches laissées ouvertes pendant plusieurs jours, les informations apprises à votre sujet et vos centres d’intérêt pour le récap. Il est courant de ne rien trouver. Dans ce cas, aucune tâche n’est créée.

Travail et Personnel sont examinés séparément. Chaque découverte crée une tâche discrète dans la zone correspondante, avec une courte explication et des liens vers les sources. La routine ne recherche jamais deux fois la même chose dans la même semaine et ne vous affiche jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’oriente. Deux découvertes sur le même sujet l’arrêtent. **Faire** sur une découverte permet uniquement de consulter les informations et de rédiger un brouillon. Toute inscription ou tout envoi attend votre autorisation.

Les recherches n’envoient que des mots anglais courants, des mots tirés des sujets de votre récap, ainsi que l’année en cours ou la suivante. Par exemple : « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. La modification des instructions oriente les recherches, mais la routine continue à utiliser son propre code. Ces instructions ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà utilisé par votre Machine. Chaque exécution a une limite de recherches et d’utilisation de l’IA, et s’arrête lorsqu’elle l’atteint.

Tant que la routine d’un modèle conserve les instructions du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait d’IA. Par exemple, Tri du spam commence par lister en code les nouveaux messages d’expéditeurs inconnus et ne pose une courte question à votre IA que si nécessaire. Garder le contact ne pose de questions qu’au sujet de la ou des deux personnes sélectionnées. Un nouveau nom conserve ce fonctionnement. Une fois ses instructions modifiées, la routine fonctionne comme toute autre routine, selon vos instructions.

Tri des newsletters et Tri du spam continuent à créer une seule tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et propose au maximum un brouillon, plutôt qu’une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit les instructions du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit les informations nécessaires, par exemple vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines ne font que lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les contenus consultés ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse créée pour transmettre ce qu’elles ont lu. Seul un modèle modifie les e-mails, et uniquement après votre confirmation dans sa tâche.

Quand le résultat d’une routine doit être une publication ou un message, elle effectue toutes les étapes précédentes, puis affiche le brouillon, par exemple **Publication à venir sur X :**. Après une vraie exécution, le brouillon apparaît dans une tâche que vous devez approuver. Un essai l’affiche uniquement dans le résultat.

Son nom indique le sujet et l’endroit où le contenu sera publié. **Depuis votre routine**, sous son nom, permet d’ouvrir la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication** : il prépare le contenu sans le publier. Vous pouvez le publier à partir du résultat. Si The Machine ne peut pas le publier à votre place, le bouton correspondant ouvre la page où vous pourrez le faire.

La tâche est créée dans la zone du compte utilisé pour l’envoi, par exemple Travail pour le compte X de votre entreprise. Elle ne vous propose donc jamais de la déplacer.

Une routine peut suivre vos [compétences](skills.md) activées, choisies en fonction de son objectif. Seules celles qui sont adaptées sont consultées dans leur intégralité. Le résultat les indique sous **Utilisées :**. Une compétence ne permet jamais à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines figurent sous **Vos routines**, après les suggestions éventuelles. Un long résultat est réduit à un aperçu. Sélectionnez **Afficher plus** ou touchez le résultat pour l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut rédiger une recette pour automatiser les opérations de lecture répétitives, comme les e-mails à consulter ou les modifications GitHub à vérifier. Les exécutions suivantes commencent par ces vérifications en code simple. L’IA sélectionne ensuite les éléments pertinents et rédige le résultat, avec moins de tokens. Une recette ne fait que lire. Si elle cesse de fonctionner, la routine reprend la lecture automatiquement et corrige la recette. Celle-ci apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Une routine démarre environ une minute après l’heure prévue. Si deux routines doivent s’exécuter en même temps, elles passent l’une après l’autre. Toutes attendent si le quota d’utilisation de votre forfait d’IA est faible, comme les autres tâches en arrière-plan.

Sur un petit ordinateur équipé d’OpenClaw, une routine peut attendre la fin de la vérification de vos messages pendant une demi-heure au maximum.

**Lancer maintenant** exécute la routine immédiatement, avant les prochaines exécutions programmées. Le résultat apparaît sur la carte dès qu’il est prêt. Si une exécution reste bloquée ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la prochaine tentative aura lieu lors de l’exécution suivante.

Si une exécution est interrompue par un redémarrage, une perte de connexion ou un service d’IA trop occupé, votre Machine réessaie le même jour, après 1, 10, 30 et 120 minutes, puis lorsque le quota de votre forfait d’IA le permet. La carte indique l’heure de la prochaine tentative. Cela reste l’unique exécution de cette date : vous ne recevrez donc jamais deux résultats. Vous ne voulez pas attendre ? Sélectionnez **Lancer maintenant**.

Si la routine échoue encore ou que la journée est terminée, la carte en indique la raison. **Lancer maintenant** permet de la relancer. Pour une routine déclenchée par un événement, sélectionnez **Relancer**.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son fonctionnement. Son horaire et ses résultats précédents sont conservés. **Changer le moment** permet de définir un nouveau rythme avec vos propres mots, par exemple « chaque jour de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi appuyer sur Échap ou cliquer à l’extérieur pour annuler.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles instructions et affiche le résultat. La routine ne change pas tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur la carte. Les routines en pause figurent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous sélectionnez **Demander des modifications** sur la tâche d’une routine ou que vous écrivez dans son chat, et que votre demande concerne toutes les exécutions, par exemple « n’utilise jamais d’emoji », la tâche vous propose **Modifier aussi la routine**, sur la tâche et dans son chat sous la réponse. Vous pouvez consulter les modifications apportées aux instructions de la routine. Elles ne sont appliquées que si vous sélectionnez **Modifier**. **Laisser ainsi** conserve la routine telle quelle. Une demande qui ne concerne que le brouillon n’affiche pas cette option.

## Avancé : étapes de script

Aucun script n’est nécessaire : indiquez avec vos propres mots ce que la routine doit faire et votre Machine s’occupe du reste.

Les utilisateurs avancés peuvent aussi faire exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en contient déjà. **Récupérer les données** exécute d’abord une commande dans son dossier (votre dossier personnel si aucun dossier n’est indiqué), pendant la durée maximale indiquée en secondes. Le résultat de la commande est transmis à la routine. Si aucune instruction n’est donnée, ce résultat est affiché tel quel.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est introuvable ou inaccessible, ou si une page de recherche est manquante. Si c’est le cas, elle vous en informe une fois et attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent une fois la configuration réparée. Une routine que vous avez mise en pause reste en pause.

Les interruptions temporaires, les limites d’utilisation, les délais d’attente du navigateur et **Rien de nouveau** ne suspendent pas une routine. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat après l’exécution. Si la commande se termine sur une erreur, le résultat indique **N’a pas marché**, suivi du message de la vérification. Une commande Récupérer les données qui échoue affiche le même message.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script sont personnelles et ne peuvent être configurées que sur votre tableau de bord. Un essai et **Essayer** exécutent aussi Récupérer les données et vous l’indiquent. Ils n’envoient et ne conservent toujours rien. Une routine n’envoie jamais rien : les étapes de script doivent donc se limiter à la lecture.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches programmées dans OpenClaw, votre Machine les détecte sans jamais les modifier et propose celles qui conviennent comme routines sous **Suggérée**. Chacune a été exécutée une fois, vous voyez donc un résultat réel.

Elle conserve les modifications que vous avez apportées à la tâche et exclut ce que celle-ci a envoyé ou publié. Si la tâche a exécuté un script ou lu les résultats recueillis par un script, celui-ci est repris sous Récupérer les données. **Ajouter** crée une routine. **Non merci** empêche toute nouvelle proposition pour cette tâche. Une tâche qui vous rappelait de faire quelque chose est plutôt proposée comme tâche récurrente dans Tâches.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment** dans son menu ⋯ permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute avec ses instructions actuelles pour afficher des résultats plus récents, par exemple après un week-end calme. La routine se contente de lire, ne s’exécute qu’une fois par sélection, et le nouveau résultat remplace l’ancien.

Si le chat d’une tâche a créé une tâche de ce type pour vous, celle-ci est également proposée sous **Suggérée**, avec un lien vers la tâche d’origine. En sélectionnant **Ajouter**, l’ancienne tâche est désactivée dans la même action, pour éviter une double exécution.

Au maximum trois autres suggestions peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne la désactive que si vous sélectionnez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle repère notamment :

- une même demande répétée au moins trois fois de suite, par exemple « résume les demandes d’assistance en cours » chaque lundi ;
- un e-mail envoyé régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualité reçus chaque semaine ;
- un canal Slack très actif où d’autres personnes écrivent chaque semaine ;
- des e-mails transférés un par un à la même personne, comme des e-mails de l’école et des associations à votre partenaire. Un récap hebdomadaire lui évite de devoir les transférer ;
- une même demande à laquelle vous répondez régulièrement, comme une validation mensuelle pour une même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour vous donner un résultat concret. Pensez à un récap d’équipe, un résumé avant un appel hebdomadaire, un point sur l’assistance ou le développement, un suivi de vos chiffres ou un récap des newsletters reçues.

La routine ne suggère que ce qui vous est propre et présente un intérêt évident : un récap d’actualités ne porte que sur vos newsletters, jamais sur l’actualité générale. Si rien ne convient, aucune suggestion n’est proposée.

La routine vérifie au maximum une fois par jour et propose au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche la suggestion de réapparaître. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, pour que Travail et Personnel ne soient pas mélangés. Tout reste sur votre Machine. Une tâche que vous terminez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Tout dépend de qui effectue la tâche à chaque fois. Si c’est vous, une [tâche récurrente](recurring.md) revient au moment prévu. Si c’est votre Machine, créez une routine, même si vous devez encore approuver le brouillon. Si vous en faites la demande dans un chat, la bonne option est choisie automatiquement. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles affaires n’avancent plus »."}
