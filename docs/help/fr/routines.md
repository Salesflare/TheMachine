---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue automatiquement, à intervalles réguliers, comme un récapitulatif de vos affaires en cours le lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: c8e833890b9be29a
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis indiquez en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, récapitule mes affaires en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Si vous n’indiquez pas d’heure, la routine s’exécute à 8 h. L’heure est celle de votre Machine. La première fois qu’elle s’exécute, elle reçoit un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant que vous la gardiez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** l’active selon le rythme défini, **Modifier** vous permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Quand un événement se produit

Une routine peut aussi s’exécuter à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et ce qu’il faut faire : « chaque fois qu’un client signale un bug, vérifie s’il existe déjà des signalements sur GitHub et prépare une réponse ». Ajoutez une condition avec « uniquement si » : « chaque fois qu’une facture arrive, uniquement si elle dépasse 1 000, ajoute-la à mon tableau ».

Le test est un **Tester sur l’historique** : il liste les messages des 14 derniers jours qui l’auraient déclenchée, sans rien exécuter. Dans une boîte de réception très active, il vérifie les derniers centaines de messages et indique jusqu’où il a remonté. Si vos messages commencent plus tard, par exemple dans une boîte récemment connectée, il indique où ils commencent. Sélectionnez de nouveau **Tester sur l’historique** sur sa carte pour relancer le test. Sa carte indique **Quand** et l’événement déclencheur, au lieu d’un rythme.

**Essayez-la sur la plus récente** l’exécute ensuite réellement sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a ignoré. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** passe à un autre message.

Pour exécuter une compétence de cette façon, sélectionnez **Exécuter quand…** dans Paramètres > Compétences. La carte indique le nom de la compétence.

La routine examine les e-mails et les chats, sauf si vos instructions précisent un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour surveiller uniquement ces messages. Précisez une entreprise, Travail ou Personnel pour rester dans cet espace.

Elle ne regarde que les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, les premiers messages importés lors de la connexion d’un compte, vos propres messages ou ceux créés par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et n’utilise que ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme pour toute routine.

Les vérifications simples passent d’abord : le type de message, son expéditeur et son espace. Ce n’est que si vos instructions nécessitent une interprétation, par exemple « signale un bug », qu’un petit modèle d’IA lit les nouveaux messages, par lots et dans la limite d’un quota quotidien, pour réduire les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déjà déclenché une autre n’en déclenche pas pendant 12 heures. Un message direct Slack compte comme une conversation. Dans un canal, chaque fil de discussion compte comme une conversation. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, et le petit modèle lit cette réponse. Si une exécution est encore en attente, les nouveaux messages y sont ajoutés.

La carte indique le nombre d’exécutions par jour, jusqu’à 50 sauf si vous choisissez un autre nombre. Dans **Changer le moment**, vous pouvez définir le nombre d’exécutions par jour : 20, 50, 100 ou sans limite. Quand le quota quotidien est atteint, la carte indique **En pause** pour la journée et compte les messages ignorés. Augmenter la limite relance la routine immédiatement.

Même sans limite, le quota quotidien de messages vérifiés par le petit modèle et votre budget d’utilisation s’appliquent toujours. Le budget d’utilisation quotidien de chaque routine s’applique aussi : une fois épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à des instructions du type « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après avoir sélectionné **Reprendre**, la routine repart à la réception des prochains messages.

## Modèles

Sous **Modèles**, au bas de la page Routines, **Ajouter** active une routine prédéfinie. Elle s’exécute aussitôt, puis tous les matins à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche ses instructions, comme pour n’importe quelle routine, et **Modifier** permet de les changer ou de modifier son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (au moins 25 en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique leur nombre et ce que la routine ferait, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement vers le spam en une semaine. **Activer** l’ajoute comme **Ajouter** le ferait ici. **Non merci** signifie que la proposition ne reviendra pas. Elle ne sera pas proposée non plus si vous l’aviez déjà refusée.

**Tri des newsletters** crée une tâche par espace (travail et personnel) contenant les newsletters du jour précédent. Chacune propose **Garder** ou **Se désabonner**. La désinscription utilise le lien en un clic de la liste ou, si l’envoi est activé, un e-mail de désinscription envoyé depuis votre adresse. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Si la page demande une connexion, un captcha ou un choix, c’est à vous de vous en occuper : la ligne indique pourquoi et propose **Ouvrir la page de désabonnement**.

Vous ne voulez pas de tâches pour une liste, mais souhaitez garder ses e-mails ? Écrivez « Aucun e-mail de cette liste ne nécessite de tâche » dans le chat de l’un de ses e-mails.

Les reçus, les commandes et les avis de paiement sont ignorés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur n’a pas de procédure de désabonnement, la ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace contenant les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Chacun propose **Spam** ou **Pas du spam**. Outlook déplace les spams dans les courriers indésirables et Gmail les signale comme spam. La routine vérifie les e-mails toutes les heures, le spam est donc généralement repéré avant que vous ne le voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails vers les spams. Dans ce cas, **Spam** ouvre un lien pour les signaler dans Gmail, et The Machine retient que l’expéditeur est un spammeur. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** au lieu de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

Vous ne serez plus interrogé sur un expéditeur que vous avez marqué **Pas du spam** dans cette boîte de réception. Si un expéditeur que vous avez marqué comme spam, dans la tâche ou dans votre boîte de réception, parvient de nouveau dans cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un seul clic suffit pour confirmer.

**Spam** ne déplace que l’e-mail concerné, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez déplacés vous-même vers les spams aident aussi la routine à repérer les messages similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Parler](talk-live.md). Sélectionnez un expéditeur pour lire son e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, ses images provenant du Web ne se chargent pas, afin que l’expéditeur ne sache pas que vous l’avez ouverte.

Vous ne serez plus interrogé sur les expéditeurs pour lesquels vous avez déjà fait un choix. S’il n’y a aucune newsletter ou aucun spam à traiter pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez fait un choix pour chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, quelques articles de newsletters qui méritent votre attention. Une phrase indique pourquoi chacun vous concerne. Sélectionnez un article pour lire l’e-mail ou utilisez **Ouvrir dans votre messagerie**. La routine ne retient que les newsletters, jamais les e-mails de personnes, les reçus ou les expéditeurs dont vous vous êtes désabonné, et jamais les e-mails que vous avez déjà lus. Si aucun article ne sort du lot, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse à partir des e-mails que vous ouvrez, marquez d’une étoile ou archivez sans les lire, ainsi qu’avec **Plus comme ça** et **Moins comme ça** sur chaque sélection. Les sujets qu’elle sélectionne apparaissent sur la carte de sa routine sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez vos propres sujets. Ceux en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert et n’envoie jamais de notification.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une seule question courte à votre IA à leur sujet, dans la limite d’un quota quotidien, pour réduire les coûts. **Changer le moment** permet de régler l’heure. Une fois ses instructions modifiées, la routine s’exécute comme toute autre routine, à partir de vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche contient un court message de vœux rédigé dans l’endroit où vous échangez habituellement, par exemple dans leur chat WhatsApp ou votre fil d’e-mails, et dans leur langue. Le message n’est envoyé que si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucun de ces endroits ne contient encore d’anniversaire, le résultat indique **Aucune information sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Sélectionnez **Importer**. The Machine ouvre la page dans son navigateur, la fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. Elle indique le nombre de personnes trouvées et celles qui correspondent à des personnes de votre Graph d’après leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seule l’action **Enregistrer** les ajoute sur la page de chaque personne : l’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Un anniversaire ou une photo que vous y avez déjà ajoutés sont conservés. Une photo existante n’est jamais remplacée. Aucune information n’est écrite sur Facebook.

La routine ne relit pas la page automatiquement. Sélectionnez **Importer à nouveau** dans la tâche pour le faire. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, sélectionnez **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après l’action Enregistrer : chacun avec son nom et son anniversaire, sans jamais les partager avec un Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou qui y figuraient avant d’être supprimées définitivement, sont ignorées. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

L’action **Annuler** de la tâche supprime exactement ces personnes, même après avoir sélectionné **Importer à nouveau**.

**Abonnements et essais** examine une fois par mois vos reçus, factures et avis de renouvellement, puis rassemble vos abonnements dans une seule tâche : le prix de chacun, la date du prochain prélèvement et un indicateur si un essai se termine ou si le prix augmente. Seuls les abonnements identifiés avec certitude sont affichés. Si rien n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chacun. Un abonnement conservé ne sera plus signalé, sauf si son prix change. **Résilier** ouvre la page de résiliation ou prépare une demande de résiliation, qui ne sera envoyée que si vous l’envoyez. Entre deux vérifications, la routine vérifie chaque jour et crée une tâche lorsqu’un essai ou un renouvellement doit être payé dans les 7 jours.

Pour effectuer la démarche sur le site, par exemple passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine effectue la démarche dans son navigateur, et toute action qui dépasse votre demande attend votre confirmation (voir [Effectuer une action](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de prendre des nouvelles d’un proche, uniquement s’il y a une vraie raison. Sur sa carte, choisissez les personnes concernées dans une courte liste de personnes avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Vous pouvez aussi sélectionner **Quelqu’un d’autre** pour rechercher une autre personne de votre Graph par son nom ou son adresse. Entrée ajoute le premier résultat et Échap ferme la fenêtre. Les contacts professionnels et les collègues n’apparaissent pas. Supprimez une personne avec ×.

Un rappel n’apparaît que si vous n’avez pas échangé avec la personne depuis bien plus longtemps que d’habitude et qu’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le résumé de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Une nouvelle avec une date à venir, comme un déménagement le mois prochain, est réexaminée juste après cette date, avec les messages les plus récents. Une tâche indique la raison et contient un court message rédigé dans l’endroit où vous échangez habituellement, dans la langue de la personne. Le message n’est envoyé que si vous l’envoyez. Si vous n’avez rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne et par mois, et aucun à une personne avec qui vous avez échangé récemment. Sélectionner **Pas nécessaire** sur un rappel prolonge le délai avant le prochain rappel pour cette personne, et ce délai s’allonge encore à chaque fois.

La routine n’envoie jamais de notification et reste dans l’espace Personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des éléments professionnels (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige ses messages dans une conversation personnelle, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Vous pouvez ajouter des filtres en langage naturel, par exemple « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche est une routine distincte. Ajoutez-en une autre pour en créer une nouvelle.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots que vous avez exclus sont d’abord vérifiés à l’aide de code simple.

Chaque nouvelle annonce retenue est ouverte. Votre IA évalue son état à partir de la photo et de la description, ainsi que le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les bonnes annonces sont rassemblées dans une seule tâche, avec leur photo, leur titre, leur prix et une brève évaluation. Sélectionnez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille en crée une nouvelle. Si une exécution ne trouve rien d’intéressant, rien ne change.

La routine reste raisonnable et peu coûteuse : une lecture de la recherche par exécution, au plus 6 annonces ouvertes par exécution avec une pause entre chacune, et au plus 40 annonces vérifiées par jour pour toutes vos recherches. Chaque vérification pose une seule question courte à votre IA avec une photo. La première exécution vérifie les annonces les plus récentes et marque les autres comme vues. Les suivantes ne rapportent que les nouveautés.

Si le site vous demande de vous connecter, affiche un contrôle antirobot ou empêche la lecture, une tâche vous l’indique et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le contrôle vous-même. La prochaine exécution relancera la lecture. The Machine ne se connecte jamais à votre place, ne résout jamais de contrôle pour vous et ne contacte jamais de vendeur, ne fait jamais d’offre et n’achète jamais rien.

**Modifier la recherche** sur la carte de la routine permet de saisir une nouvelle adresse ou de modifier les filtres. **Changer le moment** permet de choisir un autre rythme, par exemple « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère ce que vous achetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Lorsqu’un nouvel achat est probablement nécessaire, une tâche indique l’article, le magasin, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement du magasin](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez la commande et payez sur le site du magasin. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même article à intervalles réguliers. Un achat ponctuel ou un intervalle inhabituel ne crée donc aucune tâche. Pour le moment, la routine lit les commandes des boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques et pose une seule question courte par exécution. Ces tâches n’envoient jamais de notification. Une nouvelle commande du même article clôt la tâche ouverte.

**Relier les points** examine côte à côte vos fils de discussion récents une fois par semaine et cherche des informations utiles qui ne ressortent qu’en combinant plusieurs fils. Par exemple, trois clients signalent le même bug et un autre fil contient sa solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages mis en relation et contient un brouillon ou un plan prêt à l’emploi. Les espaces Travail et Personnel ne sont jamais combinés. Si le lien est faible, si la date est passée ou si une tâche couvre déjà le sujet, aucune tâche n’est créée. Les fils déjà associés ne le sont plus. Si rien de clair n’est trouvé pendant la semaine, la routine indique **Rien de nouveau**.

Elle lit chaque fil une fois, puis ne le relit qu’à l’arrivée d’un nouveau message. Une semaine représente donc quelques questions courtes à votre IA. **Lancer maintenant** lance la routine immédiatement. **Essayer** dans **Modifier** montre ce qu’elle produirait, sans créer de tâche.

**Découvertes** cherche sur le Web, une fois par semaine, des informations susceptibles de changer ce que vous faites : une subvention ou une échéance adaptée à votre travail, une règle qui concerne un projet ou un meilleur outil pour un problème mentionné dans vos tâches. Elle s’appuie sur vos projets, les tâches laissées ouvertes pendant plusieurs jours, ce qu’elle a appris sur vous et les sujets de votre récap. Il est courant de ne rien trouver. Dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont examinés séparément. Chaque découverte crée une tâche discrète dans l’espace correspondant, avec une brève explication et des liens vers ses sources. La routine ne recherche pas deux fois la même chose dans la semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’aide à affiner ses recherches. Deux retours sur un même sujet suffisent à les arrêter. **Faire** une découverte permet uniquement de lire et de préparer un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots simples en anglais, des mots tirés des sujets de votre récap et l’année en cours ou la suivante, par exemple « small software firm innovation grant ». Tous les autres mots sont omis : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Modifier les instructions oriente les recherches, mais la routine continue de fonctionner avec son propre code. Cela ne change jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà configuré sur votre Machine. Chaque exécution a une limite de recherches et d’utilisation de l’IA, et s’arrête lorsqu’elle l’atteint.

Tant que la routine d’un modèle conserve les instructions du modèle, elle utilise son propre code, sans le forfait de votre IA (Tri du spam liste d’abord en code les nouveaux e-mails d’expéditeurs inconnus et ne pose une question courte à votre IA que si nécessaire. Garder le contact ne pose de questions que sur les une ou deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Une fois ses instructions modifiées, la routine s’exécute comme les autres, à partir de vos instructions.

Tri des newsletters et Tri du spam créent toujours une seule tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au plus un brouillon, et non une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit les instructions du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient pas et ne modifient rien. Elles ouvrent les pages trouvées dans les éléments lus ou dans une recherche, les adresses de pages ordinaires et les sites connus. Elles n’ouvrent jamais une adresse inventée pour transmettre les informations lues. Seul un modèle peut modifier des e-mails, et uniquement après votre confirmation dans sa tâche.

Si une routine doit publier un message ou envoyer un e-mail, elle effectue toutes les étapes précédentes, puis affiche un brouillon, par exemple **Publication à préparer sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche que vous pouvez approuver. Un test ne fait que l’afficher.

Son nom indique le sujet et sa destination. **Depuis votre routine**, affiché en dessous, ouvre la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication** : il prépare le contenu sans rien publier. Vous pouvez le publier depuis le résultat. Si The Machine ne peut pas le faire à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche commence dans l’espace du compte depuis lequel le message sera envoyé, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, choisies selon ce que fait la routine. Seules les compétences pertinentes sont consultées en entier. Le résultat les indique sous **Utilisées :**. Une compétence ne peut jamais faire envoyer de message ni modifier quoi que ce soit par une routine.

Vos routines apparaissent sous **Vos routines**, sous les suggestions éventuelles. Les longs résultats sont réduits à un aperçu. Sélectionnez **Afficher plus** ou le résultat pour l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour les éléments à lire qui restent identiques d’une fois à l’autre, comme les e-mails ou les modifications GitHub à consulter. Les exécutions suivantes commencent par les lire à l’aide de code simple. L’IA sélectionne ensuite ce qui compte et rédige le résultat en utilisant moins de jetons. Une recette ne fait que lire. Si elle cesse de fonctionner, la routine relit les éléments par elle-même et corrige la recette. Celle-ci apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est exécutée, une fois. Chaque date ne donne lieu qu’à une seule exécution, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent si le quota d’utilisation de votre forfait d’IA est faible, comme les autres tâches en arrière-plan. **Lancer maintenant** exécute la routine immédiatement, avant les exécutions programmées. Le résultat apparaît sur la carte dès qu’il est prêt. Si une exécution est bloquée ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la suivante réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et ce qu’elle fait. Son horaire et ses résultats précédents sont conservés. **Changer le moment** permet de définir un nouveau rythme en langage naturel, par exemple « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur ordinateur, vous pouvez aussi annuler avec Échap ou en cliquant à l’extérieur.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles instructions et affiche le résultat. La routine reste inchangée tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur la carte. Les routines en pause apparaissent sous **En pause**, sous vos routines. Rien de ce qui s’est passé pendant la pause n’est traité à la reprise. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Quand vous sélectionnez **Demander des modifications** sur une tâche de routine ou que vous écrivez dans son chat, et que votre remarque concerne toutes les exécutions, par exemple « ne jamais utiliser d’émojis », la tâche propose **Modifier aussi la routine**, sur la tâche et dans son chat, sous la réponse. Elle montre les changements apportés aux instructions de la routine. Celle-ci n’est modifiée que si vous sélectionnez **Modifier**. **Laisser ainsi** conserve la routine telle quelle. Une correction qui concerne uniquement le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : indiquez avec vos propres mots ce qu’une routine doit faire et votre Machine s’occupe du reste.

Les utilisateurs expérimentés peuvent aussi exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** n’apparaît que si la routine contient déjà des étapes. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si le champ est vide), pendant la durée maximale définie en secondes. Le résultat affiché par la commande est transmis à l’exécution. Si aucune instruction n’est donnée, ce résultat devient le résultat de la routine.

**Vérification** reçoit le résultat de l’exécution en entrée. Si la commande se termine avec une erreur, l’exécution indique **N’a pas marché** et affiche le message de vérification. Une commande Récupérer les données qui échoue affiche le même résultat.

Une commande tient sur une ligne et s’exécute sans shell : pas de tube ni de variable. Les étapes de script sont sous votre responsabilité et ne sont configurées que sur votre tableau de bord. Un test ou **Essayer** exécute aussi Récupérer les données et l’indique. Rien n’est envoyé ni conservé. Une routine n’envoie jamais rien. Une étape de script doit donc uniquement lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier et propose celles qui conviennent comme routines, sous **Suggérée**. Chacune a été exécutée une fois, vous voyez donc un résultat réel.

La routine conserve vos corrections et omet les éléments envoyés ou publiés. Si une tâche exécutait un script ou lisait les données recueillies par un script, elle les importe dans Récupérer les données. **Ajouter** la transforme en routine. **Non merci** empêche que cette tâche soit proposée de nouveau. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt dans Tâches, sous forme de proposition de tâche récurrente.

Avant d’ajouter une suggestion, vous pouvez utiliser **Modifier** et **Changer le moment** dans son menu ⋯ pour l’adapter comme n’importe quelle routine. **Relancer** l’exécute immédiatement avec ses instructions actuelles pour afficher des résultats plus récents, par exemple après un week-end calme. Elle se contente de lire, s’exécute une fois par clic et son nouveau résultat remplace le précédent.

Trois suggestions au maximum peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne sera désactivée que si vous sélectionnez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et vous les propose sous forme de routine, sous **Suggérée**, même si vous n’utilisez pas OpenClaw. Elle repère :

- une même demande répétée au moins trois fois de suite, par exemple « récapitule les tickets d’assistance ouverts » tous les lundis ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- les newsletters et les e-mails d’actualité qui reviennent chaque semaine ;
- un canal Slack très actif où les autres écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme les e-mails de l’école et du club à votre partenaire : un récap hebdomadaire lui évite de les transférer ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour une même personne.

Chaque suggestion indique ce qui a été repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour vous montrer un résultat réel. Pensez à un récap d’équipe, à un briefing avant un appel hebdomadaire, à un résumé de l’assistance ou du développement, à un aperçu de vos chiffres ou à un récap des newsletters reçues.

La routine ne propose que des suggestions qui vous concernent directement et sont clairement utiles : un récap d’actualités ne porte que sur vos newsletters, jamais sur des actualités génériques. Si rien ne convient, aucune suggestion n’est créée.

Elle effectue au maximum une vérification par jour et propose au plus une nouvelle suggestion par semaine, sans notification. **Non merci** empêche le retour de cette suggestion. Les transferts et les réponses restent associés au compte utilisé pour les envoyer, afin que Travail et Personnel ne soient pas mélangés. Tout reste sur votre Machine. Une tâche que vous fermez régulièrement apparaît plutôt sous forme de proposition de tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue automatiquement et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi les affaires qui n’avancent plus ».
