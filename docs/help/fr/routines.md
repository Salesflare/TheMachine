---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue automatiquement à intervalles réguliers, comme le récap du lundi sur vos transactions en cours. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: f778e30313d2c38d
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis décrivez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, récapitule mes transactions en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Appuyez ensuite sur **Ajouter**.

Si vous ne précisez pas d’heure, la routine s’exécute à 8 h. Elle utilise l’heure de votre Machine. Lors de sa première exécution, elle reçoit un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant que vous gardiez la routine. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** l’active selon le rythme choisi, **Modifier** vous permet d’essayer d’autres formulations ou un nouveau nom, et **Annuler** la supprime.

## Quand un événement se produit

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et ce qu’il faut faire : « chaque fois qu’un client signale un bug, vérifie dans GitHub si le problème a déjà été signalé et prépare une réponse ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si son montant dépasse 1 000, ajoute-la à mon tableau ».

Le test s’appelle **Tester sur l’historique** : il liste les messages des 14 derniers jours qui auraient déclenché la routine, sans rien exécuter. Dans une boîte de réception chargée, la routine vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a pu remonter. Si vos messages commencent plus tard, par exemple parce que la boîte a été connectée récemment, elle indique où ils commencent. **Tester sur l’historique**, sur sa carte, relance le test. La carte indique **Quand** et ce qui se passe, au lieu d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a laissé de côté. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** lance la routine sur un autre message.

Pour lancer une compétence de cette façon, choisissez **Exécuter quand…** sur celle-ci dans Apprentissage > Compétences. La carte de la routine porte le nom de la compétence.

La routine examine les e-mails et les chats, sauf si votre formulation précise un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« n’importe qui chez acme.com ») pour ne surveiller que ces messages. Indiquez une entreprise, Travail ou Personnel pour limiter la routine à cette zone.

Elle ne regarde que les messages reçus après que vous l’avez ajoutée ou reprise. Elle ne s’exécute jamais sur l’historique importé, les messages récupérés lors de la première connexion d’un compte, vos propres messages ni aucun contenu créé par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans la zone des messages qui l’ont déclenchée : elle ne lit que les messages de cette zone et n’utilise que ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme ceux de toute routine.

Les vérifications simples passent d’abord : le type de message, son expéditeur et sa zone. Ce n’est que lorsque votre formulation demande une interprétation, comme « signale un bug », qu’un petit modèle d’IA lit les nouveaux messages. Il les traite par lots et avec une limite quotidienne pour réduire les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déclenché une autre ne peut pas en déclencher de nouvelle avant 12 heures. Un message direct Slack compte comme une conversation ; dans un canal, les fils de discussion sont traités séparément. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, et le petit modèle la lit. Si une exécution est encore en attente, elle prend aussi en compte les nouveaux messages.

La carte indique le nombre d’exécutions par jour : jusqu’à 50, sauf si vous choisissez une autre limite. Dans **Changer le moment**, vous pouvez régler le nombre d’exécutions par jour sur 20, 50, 100 ou Pas de limite. Quand le quota quotidien est atteint, la carte indique « En pause aujourd’hui » et compte les messages ignorés. Augmentez la limite pour relancer la routine immédiatement.

Avec Pas de limite, le plafond quotidien de messages vérifiés par le petit modèle et votre budget d’utilisation s’appliquent toujours, tout comme le budget quotidien propre à chaque routine : une fois épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme aux mots « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine repart avec les prochains messages reçus.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prédéfinie. Elle s’exécute une fois tout de suite, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche sa formulation, comme pour toute routine, et **Modifier** permet de changer sa formulation ou son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçu et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement dans le spam en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la routine ne sera plus proposée. C’est aussi le cas d’un modèle que vous aviez déjà utilisé.

**Tri des newsletters** crée une tâche par zone (Travail et Personnel) avec les newsletters reçues la veille. Pour chacune, vous pouvez choisir **Garder** ou **Se désabonner**. Pour vous désabonner, la routine utilise le lien de désabonnement en un clic de la liste, ou l’e-mail de désabonnement envoyé depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Si la page demande une connexion, un captcha ou un choix, c’est à vous de vous en occuper : la ligne en indique la raison avec **Ouvrir la page de désabonnement**.

Vous ne voulez pas de tâches pour une liste, mais souhaitez continuer à recevoir ses e-mails ? Dans le chat de l’un de ses e-mails, dites : « Aucun e-mail de cette liste ne nécessite de tâche ».

Les reçus, les commandes et les avis de paiement sont exclus. Les e-mails envoyés via une adresse de groupe, comme un Google Group, sont répertoriés sous le nom de leur auteur. Ils ne vous désabonnent jamais du groupe. Si l’expéditeur ne propose pas son propre désabonnement, la ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par zone avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Pour chaque message, choisissez **Spam** ou **Pas du spam**. Outlook déplace les spams dans le dossier Courrier indésirable et Gmail les signale comme spam. La routine vérifie les messages toutes les heures, pour repérer généralement les spams avant que vous ne les voyiez. Les nouveaux spams s’ajoutent à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne permet pas de déplacer les e-mails dans le spam. Dans ce cas, **Spam** affiche un lien pour signaler le message dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** au lieu de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails envoyés via une adresse de groupe, comme un Google Group, sont associés à leur auteur, jamais au groupe.

Vous ne serez plus interrogé sur un expéditeur que vous avez marqué **Pas du spam** dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, depuis la tâche ou votre boîte de réception, parvient de nouveau dans cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un appui suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails envoyés via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les messages que vous avez vous-même déplacés dans le spam aident aussi la routine à repérer les e-mails similaires.

Rien ne change avant votre confirmation dans la tâche ou votre accord dans [Discussion](talk-live.md). Appuyez sur un expéditeur pour lire l’e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, les images provenant du Web ne se chargent pas, afin que l’expéditeur ne sache pas que vous avez ouvert le message.

La routine ne vous interroge plus sur les expéditeurs dont vous avez décidé du sort. Si vous ne recevez ni newsletter ni spam un jour donné, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez décidé du sort de chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, les quelques articles de newsletter qui méritent votre attention. Pour chacun, une phrase explique pourquoi il vous concerne. Appuyez dessus pour lire l’e-mail ou utilisez **Ouvrir dans votre messagerie**. Seules les newsletters sont incluses, jamais les e-mails de personnes, les reçus ou les expéditeurs dont vous vous êtes désabonné, ni les messages que vous avez déjà lus. Si aucun article ne se démarque, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse en fonction des messages que vous ouvrez, étoilez ou archivez sans les lire, et de vos choix **Plus comme ça** et **Moins comme ça** pour chaque article. Les sujets sélectionnés sont affichés sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. Il n’envoie jamais de notification.

La routine lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, dans la limite d’un quota quotidien pour réduire les coûts. **Changer le moment** permet de régler son heure. Si vous modifiez sa formulation, elle s’exécute comme toute autre routine, selon vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Pour chacun, un court message de vœux est rédigé dans le canal où vous échangez habituellement, comme son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Il n’est envoyé que si vous l’envoyez vous-même. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (événements d’anniversaire Google et agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucun anniversaire n’est encore enregistré, le résultat indique **Aucune information sur les anniversaires** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche propose de lire la page des anniversaires Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et la date d’anniversaire de chaque ami. La tâche indique combien de personnes ont été trouvées et lesquelles correspondent à des personnes de votre Graph, d’après leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seul **Enregistrer** les ajoute, sur la page de chaque personne : son anniversaire et, si elle n’a pas encore de photo, sa photo de profil Facebook. Les anniversaires et photos que vous avez déjà renseignés restent tels quels, et une photo existante n’est jamais remplacée. Aucune information n’est ajoutée à Facebook.

La routine ne relit pas la page automatiquement : **Importer à nouveau**, sur la tâche, le permet. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois connecté, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui n’existent pas dans votre Graph sont comptabilisés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, y compris après **Enregistrer** : chacun avec son nom et sa date d’anniversaire, sans jamais les partager avec une Fleet Travail. Une personne déjà présente dans votre Graph, ou que vous aviez supprimée définitivement, est ignorée. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime exactement les personnes ajoutées, y compris après **Importer à nouveau**.

**Abonnements et essais** lit vos reçus, factures et avis de renouvellement une fois par mois et rassemble vos abonnements dans une tâche : le prix de chacun, la date du prochain prélèvement et un indicateur si un essai se termine ou si le prix augmente. Seuls les abonnements identifiés avec certitude sont répertoriés. Si aucun n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. Vous ne serez plus interrogé sur un abonnement que vous gardez, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon demandant la résiliation, qui ne sera envoyé que si vous l’envoyez vous-même. Entre deux exécutions, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement est prévu dans les 7 jours.

Pour effectuer la résiliation sur le site de l’abonnement, par exemple pour passer à une offre gratuite, demandez-le dans le chat de la tâche. Cette demande vaut votre accord : The Machine s’en charge dans son navigateur, et toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de reprendre contact avec un proche, uniquement quand il y a une bonne raison. Sur la carte, choisissez des personnes dans une courte liste de contacts avec qui vous échangez directement dans les deux sens depuis plusieurs mois, ou appuyez sur **Quelqu’un d’autre** pour rechercher n’importe quelle autre personne de votre Graph par nom ou adresse. Entrée ajoute le premier résultat ; Échap ferme la liste. Les contacts professionnels et les collègues n’apparaissent pas. Supprimez une personne avec ×.

Un rappel n’apparaît que si vous n’avez pas parlé à cette personne depuis bien plus longtemps que d’habitude et qu’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Les nouvelles associées à une date encore à venir, comme un déménagement le mois prochain, sont réexaminées juste après cette date, avec les messages les plus récents. La tâche indique la raison et contient un court message rédigé dans le canal où vous échangez habituellement, dans sa langue. Il ne sera envoyé que si vous l’envoyez vous-même. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne et par mois, et aucun à une personne avec qui vous avez parlé récemment. **Pas nécessaire** sur un rappel fait attendre plus longtemps avant le prochain rappel pour cette personne, et ce délai augmente à chaque fois.

La routine n’envoie jamais de notification et reste dans Personnel : elle n’est jamais partagée avec une Fleet Travail, ne s’appuie jamais sur des informations professionnelles (ce qui a été reçu sur vos comptes Travail, ou une promesse ou un fait concernant le travail) et rédige le message dans une conversation personnelle, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez la recherche sur le site avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Si vous le souhaitez, précisez des filtres avec vos propres mots, par exemple « moins de 300, dans un rayon de 30 km, pas “pour pièces” ». Chaque recherche est une routine distincte : ajoutez-en une autre pour une nouvelle recherche.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les termes à exclure sont d’abord vérifiés par du code simple.

Chaque nouvelle annonce qui passe ces filtres est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche, chacune avec sa photo, son titre, son prix et une brève évaluation. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille crée une nouvelle tâche. Si une exécution ne trouve rien d’intéressant, rien ne change.

La routine reste raisonnable et peu coûteuse : une consultation de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre elles, et au maximum 40 annonces vérifiées par jour, toutes vos recherches confondues. Chaque vérification consiste en une courte question posée à votre IA avec une photo. Lors de la première exécution, la routine vérifie les quelques annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes ne présentent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous l’indique et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez la vérification vous-même. La routine reprendra la lecture lors de sa prochaine exécution. The Machine ne se connecte jamais à votre place, ne résout jamais de vérification et ne contacte jamais de vendeur, ne fait jamais d’offre et n’achète jamais rien.

**Modifier la recherche** sur la carte de la routine permet d’entrer une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les produits que vous achetez régulièrement, comme le café, la nourriture pour animaux ou les vitamines. Quand un réachat semble bientôt nécessaire, la routine crée une tâche indiquant le produit, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même produit et la même quantité, quand The Machine peut vérifier qu’il s’agit bien du même produit. Sinon, elle ouvre la page du produit. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien pour vous.

Il faut au moins trois commandes du même produit, espacées à intervalles réguliers. Un achat unique ou un intervalle inhabituel ne crée donc pas de tâche. Pour le moment, la routine lit les e-mails des boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques et ne pose qu’une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez de nouveau le produit, la tâche ouverte est clôturée.

**Relier les points** compare chaque semaine vos fils de discussion récents pour repérer des éléments qui ne ressortent qu’en rapprochant plusieurs conversations. Par exemple, trois clients signalent le même bug et une autre conversation en contient la solution, ou une date familiale coïncide avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages mis en relation et propose un brouillon ou un plan. Travail et Personnel ne sont jamais mélangés. Aucun résultat n’est créé si le lien est faible, si la date est passée ou si une tâche couvre déjà le sujet. Les fils déjà rapprochés ne le sont pas de nouveau. Si rien ne ressort clairement pendant la semaine, la routine indique **Rien de nouveau**.

Elle lit chaque fil une fois, puis ne le relit qu’à la réception d’un nouveau message. Une semaine ne coûte donc que quelques courtes questions à votre IA. **Lancer maintenant** exécute la routine tout de suite. **Essayer** dans **Modifier** montre ce qu’elle produirait, sans créer de tâche.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux e-mails avec les anciens e-mails de la même boîte de réception. Cette routine n’est pas encore disponible pour tout le monde : elle apparaît dans Modèles uniquement sur les Machines où elle a été activée. Une fonctionnalité que vous avez lancée peut lever une objection d’un acheteur, une recommandation peut répondre à un nouveau besoin ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

La tâche indique clairement ce qui a changé et par rapport à quoi, par exemple : « Acme indique maintenant que l’export est disponible ; dans son e-mail de mars, il était indiqué qu’il manquait », avec les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les suivis, les anniversaires, les newsletters et les nouvelles sans changement ne créent pas de tâche. **Pas nécessaire** exclut le fil concerné, même si une autre mise à jour arrive. La routine n’examine qu’un échantillon et crée au maximum quatre tâches par semaine : elle peut donc manquer une correspondance. **Arrêter** met fin aux vérifications.

**Découvertes** cherche chaque semaine sur le Web ce qui pourrait changer votre façon d’agir : une subvention ou une échéance liée à votre travail, une règle qui concerne un projet ou un meilleur outil pour résoudre un problème lié à vos tâches. La routine s’appuie sur vos projets, les tâches laissées ouvertes pendant plusieurs jours, ce qu’elle a appris à votre sujet et les sujets de vos récapitulatifs. Il est fréquent qu’elle ne trouve rien ; dans ce cas, aucune tâche n’est créée.

Travail et Personnel sont examinés séparément. Chaque trouvaille crée une tâche discrète dans la zone correspondante, avec une courte explication et des liens vers ses sources. La routine ne recherche jamais deux fois la même chose au cours d’une semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’aide à affiner ses recherches. Deux refus sur un même sujet suffisent à l’arrêter. **Faire** sur une trouvaille permet uniquement de lire et de rédiger : toute inscription ou tout envoi attend votre accord.

Une recherche n’envoie que des mots simples en anglais, des mots tirés des sujets de vos récapitulatifs et l’année en cours ou la suivante, comme « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Les mots que vous modifiez orientent les recherches, mais la routine continue d’utiliser son propre code. Ils ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà configuré sur votre Machine. Chaque exécution a une limite de recherches et d’utilisation de l’IA, et s’arrête lorsqu’elle l’atteint.

Tant que la routine d’un modèle conserve la formulation du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait d’IA. Par exemple, Tri du spam répertorie d’abord en code les nouveaux e-mails d’expéditeurs inconnus et ne pose une courte question à votre IA que s’il y en a. Garder le contact ne pose de questions que sur les une ou deux personnes sélectionnées. Si vous modifiez sa formulation, la routine s’exécute comme toute autre, selon vos instructions.

Tri des newsletters et Tri du spam créent toujours une seule tâche, avec un choix pour chaque e-mail. Si vous modifiez Anniversaires, le résultat contient au maximum un brouillon, et non une tâche par personne. **Revenir au modèle** dans **Modifier** restaure la formulation d’origine.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec la raison) ou **N’a pas marché** (avec la raison). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent à personne, ne publient rien et ne modifient rien. Elles ouvrent des pages trouvées dans les contenus lus ou dans une recherche, des adresses de pages simples et des sites connus, jamais une adresse inventée pour transmettre le contenu lu. Seul un modèle modifie les e-mails, et uniquement après votre confirmation dans sa tâche.

Quand une routine doit publier ou envoyer un message, elle effectue toutes les étapes précédentes, puis affiche le brouillon, par exemple **Publierait sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche pour approbation. Un test affiche simplement le brouillon.

Son nom indique le sujet et l’endroit où le résultat sera publié. Le lien **Depuis votre routine** en dessous permet d’ouvrir la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication** : il prépare le contenu, sans rien publier. Vous pouvez le publier depuis le résultat. Si The Machine ne peut pas le publier à votre place, le bouton ouvre la page où vous pourrez le faire.

La tâche apparaît dans la zone du compte depuis lequel le contenu sera envoyé, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, choisies en fonction de la tâche de la routine : seules celles qui sont pertinentes sont lues en entier. Le résultat les répertorie sous **Utilisées :**. Une compétence ne peut jamais faire envoyer ou modifier quoi que ce soit par une routine.

Vos routines apparaissent sous **Vos routines**, après les suggestions éventuelles. Un résultat long est réduit à un court aperçu. **Afficher plus**, ou un appui sur le résultat, permet de l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut écrire elle-même une recette pour les étapes de lecture qui se répètent, par exemple les e-mails ou les modifications GitHub à vérifier. Lors des exécutions suivantes, la recette effectue d’abord ces étapes avec du code simple. L’IA sélectionne ensuite les éléments pertinents et les rédige, en utilisant moins de jetons. Une recette se contente de lire. Si elle ne fonctionne plus, l’exécution reprend automatiquement la lecture et la corrige. Elle apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date ne donne lieu qu’à une seule exécution, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent si votre forfait d’IA est presque épuisé, comme toutes les tâches en arrière-plan. **Lancer maintenant** exécute la routine immédiatement, avant les exécutions planifiées. Le résultat apparaît sur la carte lorsqu’il est prêt. Si une exécution se bloque ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la suivante réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son fonctionnement ; son horaire et ses résultats précédents restent inchangés. **Changer le moment** permet de choisir un nouveau rythme avec vos propres mots, par exemple « chaque jour de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur ordinateur, Échap ou un clic en dehors de la fenêtre annule aussi les modifications.

Dans **Modifier**, **Essayer** exécute une fois la nouvelle formulation et affiche le résultat. La routine reste inchangée tant que vous n’avez pas appuyé sur **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous appuyiez sur **Reprendre** sur sa carte. Les routines en pause se trouvent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées par la suite. **Arrêter** met fin à une routine définitivement.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Quand vous choisissez **Demander des modifications** sur la tâche d’une routine, ou que vous écrivez dans son chat, et que votre remarque s’applique à toutes ses exécutions, par exemple « ne mets jamais d’émoji », la tâche propose **Modifier aussi la routine**, sur la tâche et dans le chat, sous la réponse. Elle indique les changements à apporter à la formulation de la routine. Celle-ci ne change que si vous appuyez sur **Modifier**. **Laisser ainsi** conserve la routine en l’état. Une correction qui concerne uniquement le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez avec vos propres mots ce que la routine doit faire, et votre Machine se charge du reste.

Les utilisateurs expérimentés peuvent aussi faire exécuter leurs propres commandes sur leur Machine : dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** n’affiche ces étapes que si la routine en contient déjà. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si aucun n’est indiqué), pendant la durée maximale en secondes configurée. Le résultat de la commande est transmis à la routine. Si aucune instruction n’est définie, le résultat de la commande devient le résultat de la routine.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous en informe une fois et attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent dès que la configuration fonctionne de nouveau. Une routine mise en pause reste en pause.

Les pannes temporaires, les limites d’utilisation, les délais d’attente du navigateur et **Rien de nouveau** ne mettent pas une routine en pause. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat de l’exécution en entrée. Si la commande de vérification se termine avec une erreur, l’exécution indique **N’a pas marché** et affiche le message de la vérification. Une commande Récupérer les données qui échoue affiche le même résultat.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script sont propres à votre routine et ne sont configurées que sur votre tableau de bord. Un test et **Essayer** exécutent aussi Récupérer les données et l’indiquent, mais ils n’envoient et ne conservent toujours rien. Une routine n’envoie jamais rien : ses étapes de script doivent donc se limiter à la lecture.

## Depuis vos tâches OpenClaw

Si vous avez déjà créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier et vous propose celles qui conviennent comme routines, sous **Suggérée**. Chacune ayant déjà été exécutée une fois, vous pouvez voir un résultat réel.

La routine conserve vos corrections et exclut ce que la tâche a envoyé ou publié. Si une tâche exécutait un script, ou lisait des données recueillies par une tâche avec script, elle l’intègre sous Récupérer les données. **Ajouter** en fait une routine. **Non merci** empêche toute nouvelle proposition pour cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt comme une proposition de tâche récurrente dans Tâches.

Avant d’ajouter une suggestion, vous pouvez la modifier comme toute routine à l’aide de **Modifier** et **Changer le moment** dans le menu ⋯. **Relancer** l’exécute avec sa formulation actuelle pour afficher des résultats plus récents, par exemple après un week-end calme. La routine se contente de lire, s’exécute une fois par appui, et son nouveau résultat remplace l’ancien.

Trois suggestions au maximum peuvent être proposées à la fois. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?** Elle ne sera désactivée que si vous appuyez sur **Désactiver**. Vous pourrez la réactiver dans OpenClaw. **Garder** laisse les deux tâches s’exécuter.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et vous les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle recherche :

- la même demande formulée au moins trois fois de suite, comme « récapitule les tickets d’assistance ouverts » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails de mise à jour reçus chaque semaine ;
- un canal Slack très actif où d’autres personnes écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme les e-mails de l’école et des activités envoyés à votre partenaire : un récap hebdomadaire lui évite de les transférer ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion explique ce qui a été repéré, par exemple « Demande formulée 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a été exécutée une fois pour que vous puissiez voir un résultat réel. Pensez à un récap d’équipe, à un résumé avant un appel hebdomadaire, à un récap des demandes d’assistance ou de développement, à un suivi de vos chiffres ou à un récap des newsletters que vous recevez.

La routine ne propose que des tâches qui vous sont propres et qui sont clairement utiles : un récap d’actualités porte uniquement sur vos propres newsletters, jamais sur des actualités génériques. Si aucune tâche ne convient, aucune suggestion n’est proposée.

La routine vérifie au maximum une fois par jour et propose au plus une nouvelle suggestion par semaine, sans notification. **Non merci** empêche le retour de cette suggestion. Les transferts et les réponses restent associés au compte utilisé pour les envoyer, afin de ne pas mélanger Travail et Personnel. Tout reste sur votre Machine. Une tâche que vous clôturez à intervalles réguliers est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue et vous présente automatiquement. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles transactions n’ont plus avancé ».
