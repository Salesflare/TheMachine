---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue toute seule, à intervalles réguliers, comme un récap de vos affaires en cours chaque lundi. Elle ne fait que lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: af2b203f2cc05f8c
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis indiquez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, fais le récap de mes affaires en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Puis appuyez sur **Ajouter**.

Si vous ne précisez pas d’heure, elle s’exécute à 8 h. L’heure est celle de votre Machine. La première fois qu’elle s’exécute, elle reçoit un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant de l’enregistrer. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la programme à intervalles réguliers, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## En demander une dans un chat

Dans le chat d’une tâche, dans votre chat avec The Machine ou dans [Talk](talk-live.md), demandez simplement : « on peut répéter ça toutes les semaines ? », « garde un œil là-dessus », « fais ça chaque premier lundi jusqu’au 15 juin ». Elle est activée tout de suite, sans test, et le chat affiche son nom, sa fréquence et sa prochaine exécution, avec **Ouvrir** et **Modifier**.

Une routine demandée depuis une tâche s’appuie sur celle-ci : à chaque exécution, elle lit le résultat de la tâche et voit à qui vous avez déjà écrit. Ainsi, personne ne reçoit deux fois le même message. La tâche indique « Répétition chaque mercredi », même une fois terminée. Touchez-la pour ouvrir la routine.

Lorsqu’une exécution doit rédiger des messages, jusqu’à trois sont regroupés dans une tâche, prêts à être lus et **Envoyer**. Rien n’est envoyé automatiquement. Un résultat sans message vous est envoyé sous forme de notification, et une exécution qui ne trouve rien de nouveau reste silencieuse.

Posez vos questions de la même façon : « qu’est-ce que tu fais pour moi chaque semaine ? », « mets-la à 9 heures », « mets-la en pause », « lance-la maintenant », « arrête de répéter ». Quand une réponse indique qu’une action est programmée, c’est bien le cas : avant de vous l’afficher, The Machine vérifie la réponse par rapport à vos routines.

## Quand un événement se produit

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et l’action à effectuer : « chaque fois qu’un client signale un bug, vérifie s’il existe déjà des signalements dans GitHub et prépare une réponse ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si son montant dépasse 1 000, ajoute-la à ma feuille de calcul ».

Son test est un **Tester sur l’historique** : la routine liste les messages des 14 derniers jours qui l’auraient déclenchée, sans rien exécuter. Dans une boîte de réception très active, elle vérifie les quelques centaines de messages les plus récents et indique jusqu’à quelle date elle a pu remonter. Si vos messages commencent plus tard, par exemple parce que vous venez de connecter une boîte mail, elle indique leur date de début. Le bouton **Tester sur l’historique** de sa fiche relance le test. La fiche indique **Quand** et ce qui se passe, au lieu d’une fréquence.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent qu’elle a trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a laissé de côté. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** la lance sur un autre message.

Pour lancer une compétence de cette façon, sélectionnez **Exécuter quand…** dans Learning > Skills. La fiche de la routine indique le nom de la compétence.

La routine surveille les e-mails et les chats, sauf si vous indiquez un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« n’importe qui chez acme.com ») pour limiter la surveillance à ces expéditeurs. Indiquez une entreprise, Work ou Personal pour rester dans cet espace.

Elle ne surveille que les messages reçus après que vous l’avez ajoutée ou reprise. Elle ne s’exécute jamais pour l’historique importé, les premiers messages récupérés à la connexion d’un compte, vos propres messages ou tout contenu créé par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et n’utilise que ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme pour n’importe quelle routine.

Les vérifications simples passent d’abord : le type de message, son expéditeur et son espace. Ce n’est que lorsque vos consignes demandent une interprétation, par exemple « signale un bug », qu’un petit modèle d’IA lit les nouveaux messages, par lots et dans une limite quotidienne, pour réduire les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déjà déclenché une ne peut pas en déclencher une autre avant 12 heures. Un message privé Slack compte comme une conversation, et un canal est traité selon ses fils de discussion. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle lit. Une exécution encore en attente prend en compte les nouveaux messages.

La fiche indique le nombre d’exécutions quotidiennes : jusqu’à 50, sauf si vous choisissez une autre limite. **Changer le moment** permet de définir Runs a day sur 20, 50, 100 ou No limit. Quand la limite quotidienne est atteinte, la fiche indique En pause pour aujourd’hui et compte les messages laissés de côté. Augmenter la limite relance immédiatement la routine.

Avec No limit, la limite quotidienne de messages vérifiés par le petit modèle et votre budget d’utilisation s’appliquent toujours, tout comme le budget quotidien propre à chaque routine. Une fois ce budget épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’une fréquence à des consignes du type « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après avoir appuyé sur **Reprendre**, la routine reprend à partir des prochains messages reçus.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute tout de suite, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa fiche affiche ses consignes comme pour n’importe quelle routine. **Modifier** permet de les changer ou de modifier son nom.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus par semaine, provenant d’au moins 5 expéditeurs), une ligne apparaît au-dessus de vos tâches. Elle indique leur nombre et ce que la routine ferait, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si vous avez déplacé manuellement au moins 5 e-mails dans le dossier spam en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. Si vous choisissez **Non merci**, la suggestion ne réapparaît plus. Les modèles que vous aviez déjà eus ne sont jamais proposés.

**Tri des newsletters** crée une tâche par espace (travail et personnel) avec les newsletters reçues au cours de la dernière journée. Pour chacune, vous pouvez choisir **Garder** ou **Se désabonner**. Pour vous désabonner, la routine utilise le lien de désabonnement en un clic de la liste ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Si la page demande une connexion, un captcha ou un choix, c’est à vous de vous en occuper. La ligne vous en indique la raison, avec **Ouvrir la page de désabonnement**.

Vous ne voulez pas de tâches pour les e-mails d’une liste, mais souhaitez continuer à les recevoir ? Dans le chat de l’un de ces e-mails, dites : « Rien dans cette liste ne doit créer de tâche ».

Les reçus, commandes et avis de paiement sont exclus. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont classés sous le nom de leur expéditeur et ne vous désabonnent jamais du groupe. Si l’expéditeur n’a pas de lien de désabonnement, la ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace contenant les e-mails d’expéditeurs inconnus qui semblent être du spam. Pour chacun, vous pouvez choisir **Spam** ou **Pas du spam**. Outlook déplace les messages indésirables dans le dossier Courrier indésirable, et Gmail les signale comme spam. La routine vérifie les e-mails toutes les heures, le spam est donc généralement déjà repéré quand vous arrivez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Si Gmail est connecté en lecture seule, comme sur une Machine hébergée, les e-mails ne peuvent pas être déplacés dans le dossier spam. Dans ce cas, **Spam** affiche un lien pour signaler le message dans Gmail, et The Machine mémorise l’expéditeur comme étant du spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont classés sous le nom de leur expéditeur, jamais sous celui du groupe.

Vous ne serez plus invité à propos d’un expéditeur que vous avez marqué **Pas du spam** dans cette boîte mail. Si un expéditeur que vous avez signalé comme spam, depuis la tâche ou votre boîte mail, parvient à nouveau dans cette boîte, son e-mail apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un seul toucher suffit pour confirmer.

L’option **Spam** ne déplace que cet e-mail, jamais les autres messages de la conversation. Les e-mails reçus par un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez vous-même déplacés dans le dossier spam aident aussi la routine à repérer les messages similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Talk](talk-live.md). Touchez le nom d’un expéditeur pour lire d’abord l’e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, les images provenant du Web ne se chargent pas, afin que l’expéditeur ne sache pas que vous avez ouvert le message.

Vous ne serez plus interrogé au sujet des expéditeurs auxquels vous avez répondu. Si une journée ne contient ni newsletter ni spam, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Quand vous avez répondu pour tous les expéditeurs, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne une fois par jour, dans une seule tâche, quelques articles de newsletters qui méritent votre attention. Pour chacun, une ligne explique pourquoi il vous concerne. Touchez-le pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. La routine ne sélectionne que des newsletters, jamais des e-mails de personnes, des reçus ou des expéditeurs dont vous vous êtes désabonné, ni des messages déjà lus. Si rien ne se démarque, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse à partir des messages que vous ouvrez, étoilez ou archivez sans les lire, ainsi qu’avec les options **Plus comme ça** et **Moins comme ça** de chaque suggestion. Les sujets qu’elle sélectionne sont indiqués sur la fiche de la routine, sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est encore ouvert. Il n’envoie jamais de notification.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter. Elle pose ensuite à votre IA une courte question à leur sujet, dans une limite quotidienne, pour réduire les coûts. **Changer le moment** permet de définir l’heure. Une fois ses consignes modifiées, elle fonctionne comme n’importe quelle routine, en suivant vos consignes.

**Anniversaires** crée une tâche pour chaque personne proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Pour chacune, un court message de vœux est rédigé dans le moyen de communication que vous utilisez habituellement avec elle, par exemple son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Le message est envoyé uniquement si vous l’envoyez. Si personne ne fête son anniversaire, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine hébergée par vos soins et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucun anniversaire n’est encore enregistré, le résultat indique **Aucune info sur les anniversaires pour l’instant** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, la fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et la date d’anniversaire de chaque ami. Elle indique le nombre de personnes trouvées et celles qui correspondent à des personnes de votre Graph, d’après leur prénom et leur nom. Si plusieurs personnes portent le même nom, elles sont ignorées et répertoriées.

Seul **Enregistrer** ajoute les informations sur la page de chaque personne : son anniversaire et sa photo de profil Facebook si elle n’a pas encore de photo. Un anniversaire ou une photo que vous avez déjà ajoutés restent inchangés, et une photo existante n’est jamais remplacée. Aucune information n’est enregistrée sur Facebook.

La routine ne relit pas les anniversaires automatiquement. Pour le faire, choisissez **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, touchez **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois connecté, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après avoir enregistré les autres : chacun avec son nom et son anniversaire, sans jamais les partager avec une Fleet Travail. Une personne déjà présente dans votre Graph, ou que vous avez supprimée définitivement, est ignorée. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime exactement les personnes ajoutées, y compris après **Importer à nouveau**.

**Abonnements et essais** lit vos reçus, factures et avis de renouvellement une fois par mois, puis rassemble vos abonnements dans une seule tâche. Pour chacun, la tâche indique son prix, la date du prochain prélèvement et signale la fin d’un essai ou une hausse de prix. Seuls les abonnements dont la détection est certaine sont affichés. Si aucun n’est trouvé, aucune tâche n’est créée.

Pour chaque abonnement, choisissez **Garder** ou **Résilier**. Un abonnement conservé ne vous sera plus proposé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon pour demander la résiliation. Le message ne part que si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement est prévu dans les 7 jours.

Pour que la résiliation soit effectuée sur le site, par exemple pour passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine s’en occupe dans son navigateur, et toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de prendre des nouvelles de vos proches, uniquement s’il y a une vraie raison de le faire. Sur sa fiche, sélectionnez les personnes concernées dans une courte liste de contacts avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Vous pouvez aussi toucher **Quelqu’un d’autre** pour rechercher une autre personne de votre Graph par nom ou adresse. Appuyez sur Entrée pour ajouter le meilleur résultat, sur Échap pour fermer. Les contacts professionnels et les collègues ne sont pas affichés. Supprimez une personne avec ×.

Un rappel ne s’affiche que si vous n’avez pas échangé depuis bien plus longtemps que d’habitude et qu’il y a une raison précise de reprendre contact : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Si la nouvelle concerne une date à venir, comme un déménagement le mois prochain, la routine la vérifie à nouveau juste après cette date, avec les derniers messages. Une seule tâche indique la raison et propose un court message rédigé dans le moyen de communication que vous utilisez habituellement avec cette personne, dans sa langue. Le message part uniquement si vous l’envoyez. Si vous n’avez rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne par mois, et aucun à une personne avec qui vous avez parlé récemment. **Pas nécessaire** sur un rappel fait attendre plus longtemps avant de vous le reproposer pour cette personne, et ce délai augmente à chaque fois.

La routine n’envoie jamais de notification et reste dans l’espace personnel : elle n’est jamais partagée avec une Fleet Travail, ne se base jamais sur votre travail (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait professionnel) et rédige ses messages dans une conversation hors travail, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche sur le site avec les filtres souhaités, puis copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Si vous le souhaitez, ajoutez des filtres avec vos propres mots, par exemple « moins de 300, dans un rayon de 30 km, sans “pour pièces” ». Chaque recherche a sa propre routine. Ajoutez-en une nouvelle pour chaque recherche supplémentaire.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots à exclure sont d’abord vérifiés avec du code simple.

Chaque nouvelle annonce retenue est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont rassemblées dans une tâche, avec pour chacune sa photo, son titre, son prix et une brève évaluation. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le compteur augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Une fois la tâche terminée, la prochaine trouvaille crée une nouvelle tâche. Une exécution qui ne trouve rien d’intéressant ne change rien.

La routine est conçue pour rester discrète et peu coûteuse : une seule lecture de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question à votre IA avec une photo. Lors de la première exécution, la routine vérifie les quelques annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes ne rapportent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un contrôle anti-robot ou bloque la lecture, une tâche vous l’indique, avec **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou effectuez vous-même le contrôle. La routine relira la page à sa prochaine exécution. The Machine ne se connecte jamais et ne passe jamais un contrôle à votre place. Elle ne contacte pas les vendeurs, ne fait pas d’offres et n’achète rien.

**Modifier la recherche** sur la fiche de la routine permet d’indiquer une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de modifier la fréquence, par exemple pour la régler sur « toutes les 6 heures ».

**Réachats** lit les confirmations de commande de boutiques en ligne dans vos e-mails et repère les achats récurrents, comme du café, de la nourriture pour animaux ou des vitamines. Quand un nouvel achat est probablement nécessaire, la routine crée une tâche avec l’article, la boutique, le dernier prix et la date de votre dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut vérifier qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine doit repérer au moins trois commandes du même article à intervalles réguliers. Un achat unique ou un intervalle inhabituel ne crée donc pas de tâche. Pour l’instant, elle ne lit que les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, à raison d’une courte question par exécution. Ces tâches n’envoient jamais de notification. Le prochain achat du même article clôt la tâche ouverte.

**Relier les points** examine côte à côte vos fils de discussion récents une fois par semaine pour repérer des éléments qui ne ressortent que lorsqu’on rapproche plusieurs conversations. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages rapprochés et propose un brouillon ou un plan. Les espaces Travail et Personnel ne sont jamais mélangés. Un lien trop incertain, une date déjà passée ou un sujet déjà traité dans une tâche ne génèrent aucune tâche. Les fils déjà rapprochés ne le sont pas une seconde fois. Si rien ne ressort clairement pendant la semaine, le résultat indique **Rien de nouveau**.

La routine ne lit chaque fil qu’une fois, puis ne le relit qu’à l’arrivée d’un nouveau message. Une semaine ne demande donc que quelques courtes questions à votre IA. **Lancer maintenant** lance la routine tout de suite. **Essayer** dans **Modifier** affiche les tâches qu’elle créerait, sans en créer.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres), y compris entre ces services : un message WhatsApp peut changer le sens d’un e-mail envoyé quelques mois plus tôt. Les espaces Travail et Personnel ne sont jamais comparés. Cette routine n’est pas encore disponible pour tout le monde : elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut lever une objection d’un acheteur, une recommandation peut répondre à un nouveau besoin, ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

Une tâche explique clairement ce qui a changé et avec quoi la comparaison a été faite, par exemple : « Acme indique maintenant que l’export est disponible ; dans son e-mail de mars, il manquait encore » ou « votre message WhatsApp de mars ». Elle contient les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les anniversaires, les newsletters et les actualités qui n’apportent rien de nouveau ne créent pas de tâche. **Pas nécessaire** exclut le fil précédent, même si une autre mise à jour arrive. La routine vérifie un échantillon et crée au maximum quatre tâches par semaine. Elle peut donc manquer une correspondance. **Arrêter** met fin aux vérifications.

**Découvertes** fait chaque semaine des recherches sur le Web pour trouver ce qui pourrait changer vos actions : une subvention ou une échéance liée à votre travail, une règle qui touche un projet ou un meilleur outil pour résoudre un problème dans vos tâches. La routine s’appuie sur vos projets, les tâches qui restent ouvertes depuis plusieurs jours, ce qu’elle a appris sur vous et les sujets de votre récap. Il est fréquent qu’elle ne trouve rien. Dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont examinés séparément. Chaque trouvaille crée une tâche discrète dans l’espace concerné, avec une brève explication et des liens vers ses sources. La routine ne recherche jamais deux fois la même chose au cours d’une semaine et ne vous affiche jamais deux fois la même page. **Pas nécessaire** accompagné d’une raison l’aide à affiner ses recherches. Deux tâches sur un même sujet les interrompent. **Faire** sur une trouvaille permet uniquement de lire et de rédiger. Toute inscription ou tout envoi attend votre accord.

Les recherches utilisent uniquement des mots anglais simples, des mots provenant des sujets de votre récap et l’année en cours ou la suivante. Par exemple : « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, numéros et adresses. Les mots que vous modifiez orientent les recherches, mais la routine s’exécute toujours avec son propre code. Ils ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà configuré sur votre Machine. Chaque exécution est soumise à une limite de recherches et d’utilisation de l’IA, et s’arrête lorsqu’elle l’atteint.

Tant qu’une routine de modèle conserve les consignes du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait d’IA. Par exemple, Tri du spam répertorie d’abord en code les nouveaux e-mails d’expéditeurs inconnus, puis ne pose qu’une courte question à votre IA s’il y en a. Garder le contact ne pose des questions qu’à propos des une ou deux personnes sélectionnées. Un nouveau nom ne change rien à cela. Une fois ses consignes modifiées, la routine fonctionne comme n’importe quelle autre, selon vos consignes.

Tri des newsletters et Tri du spam créent toujours une tâche avec un choix pour chaque e-mail. Si vous modifiez Anniversaires, la routine affiche son résultat et propose au maximum un brouillon, au lieu d’une tâche par personne. **Revenir au modèle** dans **Modifier** restaure les consignes d’origine.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, par exemple vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** avec une explication, ou **N’a pas marché** avec une explication. Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines ne font que lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient pas et ne modifient rien. Elles ouvrent les pages trouvées dans les contenus lus ou les résultats d’une recherche, les adresses de pages simples et les sites connus. Elles n’ouvrent jamais une adresse inventée pour y transmettre ce qu’elles ont lu. Seul un modèle peut modifier des e-mails, et uniquement après confirmation dans sa tâche.

Si le travail d’une routine aboutit à une publication ou à un message, elle effectue toutes les étapes précédentes, puis affiche le brouillon, par exemple **Publier sur X :**. Après une exécution réelle, vous recevez une tâche à valider. Un test ne fait que l’afficher.

Son nom indique le sujet et sa destination. **Depuis votre routine**, en dessous, ouvre la routine. Le bouton décrit l’étape, par exemple **Préparer une publication** : il prépare le contenu, mais ne le publie pas. Vous pouvez publier depuis le résultat. Si The Machine ne peut pas publier à votre place, le bouton du résultat ouvre la page où vous pourrez le faire.

La tâche est créée dans l’espace du compte depuis lequel le contenu sera envoyé, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, sélectionnées en fonction du travail de la routine. Seules les compétences pertinentes sont consultées intégralement. Le résultat les indique sous **Utilisées :**. Une compétence ne peut jamais demander à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines se trouvent sous **Vos routines**, en dessous des suggestions éventuelles. Les longs résultats sont réduits à un aperçu. **Afficher plus**, ou un toucher sur le résultat, permet de l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer elle-même une recette pour les étapes de lecture identiques à chaque fois, par exemple les e-mails ou les changements GitHub à vérifier. Aux exécutions suivantes, ces étapes sont d’abord effectuées en code simple. L’IA sélectionne uniquement les informations pertinentes et rédige le résultat, avec moins de jetons. Une recette ne fait que lire. Si elle cesse de fonctionner, la routine reprend automatiquement la lecture et la corrige. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date ne donne lieu qu’à une exécution, même après un redémarrage.

Les routines s’exécutent une par une et attendent lorsque le niveau d’utilisation de votre forfait d’IA est bas, comme pour toutes les tâches en arrière-plan. **Lancer maintenant** lance la routine tout de suite, avant les exécutions programmées. Son résultat apparaît sur la fiche dès qu’il est prêt. Si une exécution se bloque ou ne peut pas démarrer dans la journée, elle indique qu’elle n’a pas marché et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son fonctionnement. Sa fréquence et ses résultats restent inchangés. **Changer le moment** permet d’indiquer une nouvelle fréquence avec vos propres mots, par exemple « chaque jour de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur ordinateur, Échap ou un clic à l’extérieur annule aussi les changements.

Dans **Modifier**, **Essayer** lance une fois la routine avec les nouvelles consignes et affiche le résultat. La routine ne change pas tant que vous n’avez pas appuyé sur **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous choisissiez **Reprendre** sur sa fiche. Les routines en pause se trouvent sous **En pause**, en dessous de vos routines. Rien de ce qui a été manqué pendant la pause ne sera exécuté ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Lorsque vous choisissez **Demander des modifications** dans la tâche d’une routine ou que vous écrivez dans son chat, et que votre commentaire s’applique à toutes les exécutions, par exemple « n’utilise jamais d’émoji », la tâche propose **Modifier aussi la routine**. L’option apparaît dans la tâche et dans son chat, sous la réponse. Elle indique les changements apportés aux consignes de la routine. La routine ne change que si vous touchez **Modifier**. **Laisser ainsi** conserve la routine en l’état. Si votre demande ne concerne que le brouillon, aucune option ne s’affiche.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez la routine avec vos propres mots et votre Machine se charge du reste.

Les utilisateurs expérimentés peuvent aussi faire exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** n’affiche les étapes que si la routine en comporte déjà. **Récupérer les données** lance d’abord une commande, dans son dossier (votre dossier personnel s’il n’est pas précisé), pendant la durée maximale indiquée en secondes. La sortie de la commande est transmise à la routine. Si aucune consigne ne suit, la sortie devient le résultat.

Après deux échecs similaires, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est introuvable ou inaccessible, ou si une page de recherche est manquante. Le cas échéant, elle vous en informe une fois, puis attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent une fois la configuration réparée. Une routine que vous avez mise en pause reste en pause.

Les pannes temporaires, les limites d’utilisation, les délais d’attente du navigateur et les résultats **Rien de nouveau** ne mettent pas une routine en attente. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine avec une erreur, l’exécution indique **N’a pas marché** et affiche le message de la vérification. Une commande Récupérer les données qui échoue donne le même résultat.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script sont les vôtres et ne sont configurées que sur votre tableau de bord. Un test et **Essayer** exécutent aussi Récupérer les données et l’indiquent. Ils n’envoient et n’enregistrent toujours rien. Une routine n’envoie jamais rien : une étape de script doit donc se limiter à lire.

## Depuis vos tâches OpenClaw

Si vous avez créé des tâches programmées dans OpenClaw, votre Machine les lit, sans jamais les modifier, et vous propose celles qui peuvent devenir des routines sous **Suggérée**. Chacune a déjà été exécutée une fois, vous pouvez donc voir un vrai résultat.

La routine conserve vos corrections et supprime les éléments envoyés ou publiés par la tâche. Si une tâche exécutait un script, ou lisait les résultats d’un script, elle les ajoute en tant que données à récupérer. **Ajouter** la transforme en routine. **Non merci** empêche toute nouvelle suggestion de cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt dans To-dos comme une suggestion de tâche récurrente.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment** dans son menu ⋯ permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute maintenant avec ses consignes actuelles, pour voir des résultats plus récents, par exemple après un week-end calme. La routine ne fait que lire, s’exécute une fois par toucher et remplace le résultat précédent par le nouveau.

Si le chat d’une tâche vous a déjà permis de créer une tâche de ce type, elle apparaît aussi sous **Suggérée**, avec un lien vers la tâche d’origine. **Ajouter** désactive alors l’ancienne tâche au même moment, pour éviter les doublons.

Jusqu’à trois autres suggestions peuvent être en attente. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne la désactive que si vous touchez **Désactiver**. Vous pouvez ensuite la réactiver dans OpenClaw. **Garder** laisse les deux tâches s’exécuter.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle recherche :

- la même demande répétée trois fois ou plus, par exemple « fais le récap des tickets d’assistance en cours » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- les newsletters et les e-mails d’actualité qui arrivent chaque semaine ;
- un canal Slack très actif auquel d’autres personnes écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme les messages de l’école et des activités extrascolaires que vous envoyez à votre partenaire. Un récap hebdomadaire lui évite les transferts ;
- une même demande à laquelle vous répondez régulièrement, comme une autorisation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». La routine a déjà été exécutée une fois, vous pouvez donc voir un vrai résultat. Pensez à un récap d’équipe, à un brief avant un appel hebdomadaire, à un résumé de l’assistance ou du développement, à un suivi de vos chiffres ou à un récap des newsletters reçues.

La routine ne propose que des tâches qui vous sont propres et clairement utiles : un récap d’actualité porte uniquement sur vos propres newsletters, jamais sur des actualités génériques. Si rien ne correspond, aucune suggestion n’est créée.

La routine vérifie les habitudes au maximum une fois par jour et propose au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche le retour de cette suggestion. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, pour ne pas mélanger Travail et Personnel. Tout reste sur votre Machine. Une tâche que vous terminez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Tout dépend de la personne qui effectue le travail à chaque fois. Si c’est vous, une [tâche récurrente](recurring.md) vous la rappelle. Si c’est votre Machine, créez une routine, même si vous devez encore approuver son brouillon. Si vous en faites la demande dans un chat, la routine choisit la bonne option. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, dis-moi quelles affaires sont au point mort ».
