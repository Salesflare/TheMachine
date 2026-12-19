---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue toute seule, à intervalles réguliers, comme un récap de vos ventes en cours chaque lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 71506a80bed96b89
---
## En créer une

Ouvrez **Routines** dans la barre latérale et indiquez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, récapitule mes ventes en cours » ou « tous les matins en semaine, liste les e-mails auxquels je dois encore répondre ». Appuyez ensuite sur **Ajouter**.

Sans horaire indiqué, elle s’exécute à 8 h. L’heure est celle de votre Machine. La première exécution lui donne un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant de l’enregistrer. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** active la routine à la fréquence choisie, **Modifier** permet d’essayer d’autres termes ou un nouveau nom, et **Annuler** la supprime.

## Quand un événement se produit

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », indiquez ce qui se passe, ajoutez une virgule, puis précisez quoi faire : « chaque fois qu’un client signale un bug, vérifie s’il existe déjà des signalements sur GitHub et prépare un suivi ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à mon tableau ».

Le test s’appelle **Tester sur l’historique** : il liste les messages des 14 derniers jours qui l’auraient déclenchée. Rien ne s’exécute. Dans une boîte de réception très active, la vérification porte sur les quelques centaines de messages les plus récents et indique jusqu’où elle a remonté. Si vos messages commencent plus tard, par exemple parce qu’une boîte mail vient d’être connectée, elle indique à partir de quand. L’option **Tester sur l’historique** de sa fiche relance le test. Sa fiche affiche **Quand** et l’événement qui la déclenche, au lieu d’une fréquence.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a ignoré. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** passe à un autre message.

Pour lancer une compétence de cette façon, choisissez **Exécuter quand…** dans Learning > Skills. La fiche indique le nom de la compétence.

Elle consulte les e-mails et les chats, sauf si vos termes précisent un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« n’importe qui chez acme.com ») pour ne surveiller que ces messages. Précisez une entreprise, Travail ou Personnel pour limiter la recherche à cet espace.

Elle ne consulte que les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, les premiers messages récupérés à la connexion d’un compte, vos propres messages ni les contenus créés par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et n’utilise que ce que The Machine y a appris. Comme pour les autres routines, les brouillons attendent que vous les consultiez dans une tâche.

Les vérifications simples passent d’abord : type de message, expéditeur et espace concerné. Ce n’est que lorsque vos termes demandent une interprétation, par exemple « signale un bug », qu’un petit modèle d’IA lit les nouveaux messages, par lots et dans la limite quotidienne prévue, afin de réduire les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déjà déclenché une autre n’en déclenche pas pendant 12 heures. Un message direct Slack compte comme une conversation. Pour un canal, chaque fil compte comme une conversation. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, et le petit modèle lit cette réponse. Si une exécution est toujours en attente, les nouveaux messages lui sont ajoutés.

Sa fiche indique le nombre d’exécutions par jour, jusqu’à 50 sauf si vous choisissez une autre limite. Dans **Changer le moment**, l’option Nombre d’exécutions par jour propose 20, 50, 100 ou Pas de limite. Une fois la limite quotidienne atteinte, la fiche affiche En pause pour aujourd’hui et indique le nombre de messages ignorés. Augmentez la limite pour la relancer immédiatement.

Avec Pas de limite, la limite quotidienne de messages vérifiés par le petit modèle et votre budget d’utilisation restent applicables. Le budget d’utilisation quotidien propre à chaque routine s’applique aussi : une fois épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’une fréquence à une formule du type « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après avoir appuyé sur **Reprendre**, la routine repart à la réception des prochains messages.

## Modèles

Dans **Modèles**, au bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute une fois immédiatement, puis tous les matins à 7 h 30. Tri du spam s’exécute toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points et Découvertes une fois par semaine, et Abonnements et essais une fois par mois. Sa fiche présente ses termes comme pour toute routine. **Modifier** permet de les changer ou de renommer la routine.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (au moins 25 par semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçues et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement vers le spam en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. **Non merci** signifie que la suggestion ne s’affichera plus. Elle ne s’affichera pas non plus pour un modèle que vous avez déjà utilisé.

**Tri des newsletters** crée une tâche par espace, Travail et Personnel, contenant les newsletters reçues la veille. Pour chacune, vous pouvez choisir **Garder** ou **Se désabonner**. Le désabonnement utilise le lien de désabonnement en un clic de la liste ou, si l’envoi est activé, l’e-mail de désabonnement envoyé depuis votre adresse. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Les identifiants, captcha ou choix à faire sur cette page sont de votre ressort : la ligne indique pourquoi et propose **Ouvrir la page de désabonnement**.

Vous ne voulez pas de tâches pour une liste, mais souhaitez garder ses e-mails ? Écrivez « Rien de cette liste ne nécessite une tâche » dans le chat d’un de ses e-mails.

Les reçus, commandes et avis de paiement sont ignorés. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont classés sous le nom de leur auteur. Ils ne vous désabonnent jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace, avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Pour chacun, choisissez **Spam** ou **Pas du spam**. Outlook déplace les spams dans le dossier Courrier indésirable et Gmail les signale comme spam. La vérification a lieu toutes les heures, donc les spams sont généralement repérés avant que vous les consultiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails vers le spam. Dans ce cas, **Spam** affiche un lien pour le signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle propose **Connecter vos e-mails** au lieu de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme conversation que dans un fil auquel vous avez participé. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont classés sous le nom de leur auteur, jamais sous celui du groupe.

Vous ne serez plus interrogé dans cette boîte mail au sujet d’un expéditeur que vous avez marqué **Pas du spam**. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte mail, parvient de nouveau à cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un appui suffit à confirmer.

**Spam** ne déplace que l’e-mail concerné, jamais le reste de la conversation. Les e-mails reçus par un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez vous-même déplacés dans le spam l’aident aussi à repérer les messages similaires.

Rien ne change avant votre confirmation dans la tâche ou votre accord dans [Discuter](talk-live.md). Appuyez sur un expéditeur pour lire son e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Dans Tri du spam, les images provenant du Web ne se chargent pas, afin que l’expéditeur ne puisse pas savoir que vous avez ouvert son message.

Vous ne serez plus interrogé au sujet des expéditeurs pour lesquels vous avez déjà fait un choix. Si aucun newsletter ni spam n’arrive pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois votre choix fait pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, quelques articles de newsletter qui pourraient vous intéresser. Chacun explique en une ligne pourquoi il vous concerne. Appuyez dessus pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. Seules les newsletters sont prises en compte, jamais les e-mails de personnes, les reçus, les expéditeurs dont vous vous êtes désabonné ni les messages déjà lus. Si aucun article ne se démarque, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse en fonction des éléments que vous ouvrez, ajoutez aux favoris ou archivez sans les lire, ainsi que des choix **Plus comme ça** et **Moins comme ça** pour chaque sélection. Les sujets pris en compte figurent sur la fiche de la routine, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez-en un. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est encore ouvert et n’envoie jamais de notification.

Elle ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, dans la limite quotidienne prévue, afin de réduire les coûts. **Changer le moment** permet de régler l’heure. Une fois les termes modifiés, la routine s’exécute comme toute autre routine selon vos termes.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche comprend un court message de vœux rédigé dans le canal où vous échangez généralement avec cette personne, comme son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Le message n’est envoyé que si vous l’envoyez. Si personne ne fête son anniversaire, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucune de ces sources ne contient encore d’anniversaire, le résultat affiche **Aucune information sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, la fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et la date d’anniversaire de chaque ami. La tâche indique combien de dates ont été trouvées et quels amis correspondent à des personnes de votre Graph, d’après leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seul **Enregistrer** les ajoute, sur la page de chaque personne : la date d’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Une date d’anniversaire ou une photo que vous avez définie sur cette page est conservée. Une photo déjà présente n’est jamais remplacée. Aucune information n’est enregistrée sur Facebook.

La routine ne relit pas la page automatiquement. Pour la relancer, appuyez sur **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans aucun Graph sont comptabilisés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, y compris après avoir appuyé sur Enregistrer. Chaque contact est ajouté avec son nom et sa date d’anniversaire, sans jamais être partagé avec un Fleet Travail. Les noms déjà présents dans votre Graph, ou ceux des personnes que vous avez supprimées définitivement, sont ignorés. Les rappels d’anniversaire concernent toujours uniquement les personnes à qui vous écrivez.

L’option **Annuler** de la tâche supprime précisément les contacts ajoutés, même après avoir appuyé sur **Importer à nouveau**.

**Abonnements et essais** lit vos reçus, factures et avis de renouvellement une fois par mois, puis réunit vos abonnements dans une seule tâche. Pour chacun, la tâche indique le prix, la prochaine date de prélèvement et signale la fin d’un essai ou une hausse de prix. Seuls les abonnements identifiés avec certitude sont affichés. Si rien n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. Un abonnement conservé ne sera plus signalé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon pour demander la résiliation, qui ne sera envoyé que si vous l’envoyez. Entre deux exécutions mensuelles, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement doit être facturé dans les 7 jours.

Pour effectuer l’opération sur le site, par exemple passer à une formule gratuite, demandez-le dans le chat de la tâche. Cette demande vaut votre accord : The Machine effectue l’opération dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de reprendre contact avec un proche, uniquement lorsqu’il y a une bonne raison de le faire. Sur la fiche, choisissez les personnes à inclure dans une courte liste de contacts avec qui vous échangez vous-même, dans les deux sens et depuis plusieurs mois. Vous pouvez aussi appuyer sur **Quelqu’un d’autre** pour rechercher par nom ou adresse toute autre personne de votre Graph. Entrée ajoute le premier résultat et Échap ferme la liste. Les contacts professionnels et les collègues n’y figurent pas. Supprimez une personne avec ×.

Un rappel n’apparaît que si vous n’avez pas parlé à la personne depuis bien plus longtemps que d’habitude et qu’il y a un sujet précis à aborder : une nouvelle qu’elle vous a annoncée, y compris dans le récap de sa page, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Les nouvelles liées à une date à venir, comme un déménagement le mois prochain, sont réévaluées juste après cette date, à partir des messages les plus récents. La tâche indique le motif et contient un court message rédigé dans le canal où vous échangez généralement avec cette personne, dans sa langue. Le message ne sera envoyé que si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine et un par personne et par mois. Elle n’en envoie aucun à une personne avec qui vous avez échangé récemment. **Pas nécessaire** sur un rappel retarde le prochain rappel pour cette personne, et chaque fois un peu plus longtemps.

Elle n’envoie jamais de notification et reste dans l’espace Personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des informations professionnelles, qu’il s’agisse de contenus reçus dans vos comptes Travail ou d’une promesse ou d’un fait lié au travail, et rédige les messages dans une conversation personnelle si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Faites une recherche avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Vous pouvez ajouter des filtres avec vos propres termes, par exemple « moins de 300, à moins de 30 km, sans “pour pièces” ». Chaque recherche correspond à une routine distincte. Ajoutez-en une autre pour la recherche suivante.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les termes à exclure sont d’abord vérifiés à l’aide de code classique.

Chaque nouvelle annonce retenue est ouverte. Votre IA évalue l’état de l’article à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont réunies dans une seule tâche, chacune avec sa photo, son titre, son prix et une brève évaluation. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme terminée pour que la prochaine trouvaille crée une nouvelle tâche. Une exécution sans annonce intéressante ne change rien.

La routine reste légère et économique : une seule lecture de la recherche par exécution, au plus 6 annonces ouvertes par exécution avec une pause entre chacune, et au plus 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question posée à votre IA, accompagnée d’une photo. La première exécution vérifie les annonces les plus récentes et considère les autres comme déjà vues. Les suivantes ne présentent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un contrôle anti-robot ou bloque la lecture, une tâche vous le signale et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou effectuez le contrôle vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne résout jamais les contrôles à votre place. Elle ne contacte pas les vendeurs, ne fait pas d’offres et n’achète rien.

**Modifier la recherche** sur la fiche de la routine permet de saisir une nouvelle adresse ou de modifier les filtres. **Changer le moment** permet de choisir une autre fréquence, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les articles que vous rachetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Lorsqu’un nouvel achat semble bientôt nécessaire, la routine crée une tâche avec l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit du bon produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine a besoin d’au moins trois commandes du même article à intervalles réguliers. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour le moment, elle lit les commandes des boutiques utilisant Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques et pose une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez à nouveau l’article, la tâche ouverte est clôturée.

**Relier les points** compare chaque semaine vos fils de discussion récents pour repérer des éléments qui ne prennent sens qu’une fois réunis. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages rapprochés et contient un brouillon ou un plan prêt à l’emploi. Travail et Personnel ne sont jamais mélangés. Un lien peu évident, une date déjà passée ou un sujet déjà traité dans une tâche n’en créent pas. Les fils déjà rapprochés ne le sont pas une deuxième fois. Si rien de concluant n’est trouvé pendant la semaine, la routine affiche **Rien de nouveau**.

Elle ne lit chaque fil qu’une fois, puis seulement lorsqu’un nouveau message arrive. Une semaine ne nécessite donc que quelques courtes questions à votre IA. **Lancer maintenant** lance une recherche immédiatement. **Essayer** dans **Modifier** montre ce que la routine produirait, sans créer de tâches.

**Découvertes** recherche chaque semaine sur le Web des informations susceptibles de changer vos décisions : une subvention ou une échéance liée à votre travail, une règle qui concerne un projet ou un meilleur outil pour un problème signalé dans vos tâches. La recherche s’appuie sur vos projets, les tâches restées ouvertes plusieurs jours, ce qu’elle a appris à votre sujet et les centres d’intérêt de votre récap. Il est courant de ne rien trouver. Dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont examinés séparément. Chaque découverte crée une tâche discrète dans l’espace concerné, avec une courte explication et des liens vers les sources. La routine ne recherche pas deux fois le même sujet au cours d’une semaine et ne vous montre jamais deux fois la même page. En indiquant **Pas nécessaire** avec une raison, vous orientez la recherche. Deux découvertes sur le même sujet y mettent fin. **Faire** sur une découverte sert uniquement à lire et rédiger. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des termes en anglais courant, des mots issus des sujets de votre récap et l’année en cours ou suivante, par exemple « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, numéros et adresses. Modifier les termes oriente les recherches, mais la routine continue d’utiliser son propre code. Ces modifications ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà configuré sur votre Machine. Chaque exécution est limitée en nombre de recherches et en utilisation de l’IA. Elle s’arrête une fois cette limite atteinte.

Tant qu’une routine de modèle conserve les termes du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait IA. Par exemple, Tri du spam liste d’abord en code les nouveaux messages d’expéditeurs inconnus et ne pose une courte question à votre IA que s’il y en a. Garder le contact ne pose de question que sur la ou les deux personnes sélectionnées. Un nouveau nom ne change rien à cela. Une fois les termes modifiés, la routine s’exécute comme toute autre routine selon vos termes.

Tri des newsletters et Tri du spam continuent de créer une seule tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et un seul brouillon au maximum, et non une tâche par personne. **Revenir au modèle** dans **Modifier** restaure les termes du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** avec une explication, ou **N’a pas marché** avec une explication. Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : elles consultent vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient pas de messages, n’y répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les contenus lus ou au cours d’une recherche, les adresses de pages classiques et les sites connus, mais jamais une adresse inventée pour transmettre ce qu’elles ont lu. Seul un modèle modifie les e-mails, et uniquement après votre confirmation dans sa tâche.

Si une routine doit publier ou envoyer un message, elle effectue toutes les étapes précédentes, puis affiche le brouillon, par exemple **Publication sur X à préparer :**. Après une exécution réelle, le brouillon apparaît dans une tâche à valider. Un test affiche uniquement le brouillon.

Son nom indique le sujet et la destination. L’option **Depuis votre routine**, sous le nom, ouvre la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication** : la publication est préparée, mais rien n’est publié. Publiez depuis le résultat. Si The Machine ne peut pas publier à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche est créée dans l’espace du compte utilisé pour l’envoi, par exemple Travail pour le compte X de votre entreprise. Vous n’aurez donc pas à la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, choisies en fonction de son objectif. Seules les compétences pertinentes sont consultées dans leur intégralité. Le résultat les indique sous **Utilisées :**. Une compétence ne peut jamais demander à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines apparaissent sous **Vos routines**, après les suggestions éventuelles. Les longs résultats sont réduits à un aperçu. **Afficher plus**, ou un appui sur le résultat, permet de l’ouvrir.

Chaque exécution tient compte du résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour les tâches de lecture identiques à chaque exécution, comme les e-mails ou les modifications GitHub à consulter. Les exécutions suivantes commencent par lire ces éléments à l’aide de code classique. L’IA sélectionne ensuite ce qui compte et rédige le résultat en utilisant moins de jetons. Une recette se contente de lire. Si elle cesse de fonctionner, l’exécution reprend automatiquement et la corrige. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, elle ne rattrape pas toutes les exécutions manquées : seule la plus récente est lancée, une fois. Chaque date ne donne lieu qu’à une seule exécution, même après un redémarrage.

Les routines s’exécutent une à la fois et attendent lorsque le niveau d’utilisation de votre forfait IA est bas, comme les autres tâches en arrière-plan. **Lancer maintenant** lance la routine immédiatement, avant les exécutions programmées. Le résultat apparaît sur la fiche dès qu’il est prêt. Si une exécution est bloquée ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son fonctionnement. La fréquence et les résultats précédents sont conservés. **Changer le moment** permet de définir une nouvelle fréquence avec vos propres termes, par exemple « tous les jours de la semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, Échap ou un clic en dehors de la fenêtre annule aussi les modifications.

Dans **Modifier**, **Essayer** exécute une fois les nouveaux termes et affiche le résultat. La routine reste inchangée tant que vous n’appuyez pas sur **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous appuyiez sur **Reprendre** sur la fiche. Les routines en pause apparaissent sous **En pause**, en dessous de vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met fin définitivement à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous choisissez **Demander des modifications** dans la tâche d’une routine, ou écrivez dans son chat, et que votre remarque concerne toutes les exécutions, par exemple « n’utilise jamais d’émoji », la tâche propose **Modifier aussi la routine**, sur la tâche et dans le chat sous la réponse. Elle vous montre les changements proposés. La routine ne change que si vous appuyez sur **Modifier**. **Laisser ainsi** conserve la routine. Si la correction ne concerne que le brouillon, aucune option n’est proposée.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez avec vos propres termes ce que la routine doit faire et votre Machine se charge du reste.

Les utilisateurs avancés peuvent aussi faire exécuter leurs propres commandes sur leur Machine : choisissez **Avancé : étapes de script** dans le menu ⋯. **Modifier** n’apparaît que lorsqu’une routine contient déjà des étapes. **Récupérer les données** exécute d’abord une commande dans le dossier indiqué, ou dans votre dossier personnel si le champ est vide, pendant le nombre de secondes prévu au maximum. Le résultat affiché est transmis à l’exécution. Si aucun texte n’est indiqué, ce résultat est utilisé tel quel.

Après deux échecs similaires, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous le signale une fois et attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent quand tout fonctionne. Une routine mise en pause le reste.

Les interruptions temporaires, les limites d’utilisation, les délais d’attente du navigateur et **Rien de nouveau** ne suspendent pas une routine. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine avec une erreur, l’exécution affiche **N’a pas marché**, suivi du message de la vérification. Une commande Récupérer les données qui échoue affiche le même résultat.

Une commande tient sur une ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script sont définies par vous, uniquement sur votre tableau de bord. Un test et une exécution avec **Essayer** lancent aussi Récupérer les données et le précisent. Rien n’est envoyé ni conservé. Une routine n’envoie jamais rien, donc une étape de script doit uniquement lire.

## Depuis vos tâches OpenClaw

Si vous avez créé des tâches programmées dans OpenClaw, votre Machine les lit sans jamais les modifier et vous propose celles qui peuvent devenir des routines, sous **Suggérée**. Chacune a déjà été exécutée une fois. Vous voyez donc un vrai résultat.

Elle conserve les corrections apportées à la tâche et ignore ce qu’elle a envoyé ou publié. Si une tâche exécutait un script, ou lisait les données recueillies par un script, celui-ci est ajouté comme Récupérer les données. **Ajouter** transforme la tâche en routine. **Non merci** signifie que cette tâche ne sera plus proposée. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt comme une proposition de tâche récurrente dans To-dos.

Avant d’ajouter une suggestion, utilisez **Modifier** et **Changer le moment** dans son menu ⋯ pour la modifier comme n’importe quelle routine. **Relancer** l’exécute immédiatement avec ses termes actuels pour afficher des résultats plus récents, par exemple après un week-end calme. Elle se contente de lire, s’exécute une fois par appui et remplace l’ancien résultat par le nouveau.

Trois suggestions au maximum peuvent être en attente. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle est désactivée uniquement si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## D’après vos habitudes

Votre Machine repère aussi les tâches que vous effectuez à intervalles réguliers et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle repère notamment :

- une même demande répétée au moins trois fois de suite, comme « récapitule les tickets d’assistance ouverts » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- les newsletters et e-mails d’actualité reçus chaque semaine ;
- un canal Slack actif dans lequel d’autres personnes écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme les e-mails de l’école ou d’un club à votre partenaire. Leur envoyer un récap hebdomadaire vous évite de les transférer ;
- une même demande à laquelle vous répondez régulièrement, comme une validation mensuelle pour la même personne.

Chaque suggestion explique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a déjà été exécutée une fois. Vous voyez donc un vrai résultat. Pensez à un récap d’équipe, à une note de préparation avant un appel hebdomadaire, à un résumé des demandes d’assistance ou de développement, à un aperçu de vos chiffres ou à un récap de vos newsletters.

Seules les suggestions qui vous sont propres et clairement utiles sont proposées. Par exemple, un récap d’actualités ne porte que sur vos propres newsletters, jamais sur des sujets généraux. Si rien ne correspond, aucune suggestion n’est affichée.

La recherche est effectuée au plus une fois par jour et une seule nouvelle suggestion est proposée par semaine, sans notification. **Non merci** empêche définitivement le retour de cette suggestion. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, afin de ne jamais mélanger Travail et Personnel. Tout reste sur votre Machine. Une tâche que vous fermez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue toute seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois », et une routine pour « chaque vendredi, indique-moi quelles ventes sont au point mort ».
