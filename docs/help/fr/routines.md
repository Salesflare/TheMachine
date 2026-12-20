---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme le récap du lundi sur vos ventes en cours. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 6a600b66594e1c12
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis indiquez en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, récapitule mes ventes en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans heure précisée, elle s’exécute à 8 h. Elle utilise l’heure de votre Machine. Son premier résultat lui donne un nom court.

**Ajouter** lance d’abord un test, pour que vous voyiez le résultat avant de la garder. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la lance à intervalles réguliers, **Modifier** permet d’essayer d’autres mots ou un nouveau nom et **Annuler** la supprime.

## Quand un événement se produit

Une routine peut aussi se lancer à l’arrivée d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et ce qu’il faut faire : « chaque fois qu’un client signale un bug, vérifie sur GitHub s’il existe déjà des signalements et prépare une réponse ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à ma feuille de calcul ».

Le test s’appelle **Tester sur l’historique** : il liste les messages des 14 derniers jours qui l’auraient déclenchée, sans rien exécuter. Dans une boîte de réception très active, elle vérifie les quelques centaines de messages les plus récents et indique jusqu’à quelle date elle a pu remonter. Si vos messages commencent plus tard, comme pour une boîte récemment connectée, elle indique à partir de quand. **Tester sur l’historique**, sur sa carte, relance le test. Sa carte indique **Quand** et ce qui se passe, au lieu d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a laissé de côté. Elle n’envoie ni n’enregistre rien. **Essayez avec le prochain** lance la routine sur un autre message.

Pour lancer une compétence de cette façon, sélectionnez **Exécuter quand…** sur sa fiche dans Apprentissage > Compétences. La carte de la routine indique le nom de la compétence.

Elle examine les e-mails et les chats, sauf si vous indiquez un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour ne surveiller que ceux-ci. Précisez une entreprise, Travail ou Personnel pour limiter la routine à cette section.

Elle ne regarde que les messages reçus après son ajout ou sa reprise. Elle ne se lance jamais pour l’historique importé, ce qu’un compte récemment connecté importe la première fois, vos propres messages ou tout contenu créé par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans la section des messages qui l’ont déclenchée : elle ne lit que les messages de cette section et utilise uniquement ce que The Machine y a appris. Comme pour toute routine, ses brouillons vous attendent dans une tâche.

Les vérifications simples passent d’abord : le type de message, son expéditeur et sa section. Ce n’est que lorsque vos mots nécessitent une interprétation, comme « signale un bug », qu’un petit modèle d’IA lit les nouveaux messages, par lots et avec une limite quotidienne, pour limiter les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déclenché une ne peut pas en déclencher une autre pendant 12 heures. Un message direct sur Slack compte comme une conversation ; dans un canal, les fils de discussion sont considérés comme des conversations distinctes. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que lit le petit modèle. Si une exécution est encore en attente, elle prend aussi en compte les nouveaux messages.

Sa carte indique le nombre d’exécutions quotidiennes : jusqu’à 50, sauf si vous choisissez une autre limite. Dans **Changer le moment**, le paramètre Exécutions par jour propose 20, 50, 100 ou Aucune limite. Une fois la limite quotidienne atteinte, la carte indique En pause pour aujourd’hui et compte les messages laissés de côté. Augmentez la limite pour relancer la routine immédiatement.

Avec Aucune limite, la limite quotidienne de messages vérifiés par le petit modèle et votre budget d’utilisation restent en vigueur. Le budget quotidien d’utilisation propre à chaque routine s’applique aussi : une fois épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à des instructions du type « chaque fois que… ». **Mettre en pause** l’empêche de surveiller les messages. Après **Reprendre**, elle reprend à partir des prochains messages reçus.

## Modèles

Dans **Modèles**, en bas de Routines, **Ajouter** active une routine prédéfinie. Elle s’exécute tout de suite, puis tous les matins à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche ses instructions, comme pour toute routine, et **Modifier** permet de les changer ou de modifier son nom.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçu et ce que la routine ferait, avec les boutons **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement vers le spam en une semaine. **Activer** l’ajoute comme **Ajouter** le ferait ici. **Non merci** signifie que la routine ne sera plus proposée. C’est aussi le cas d’un modèle que vous avez déjà utilisé.

**Tri des newsletters** crée une tâche par section (travail et personnel) contenant les newsletters reçues au cours de la dernière journée. Chacune propose **Garder** ou **Se désabonner**. La désinscription utilise le lien de désabonnement en un clic de la liste, ou l’e-mail de désabonnement envoyé depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Si la page demande une connexion, un captcha ou des choix, c’est à vous de vous en occuper : la ligne en indique la raison et propose **Ouvrir la page de désabonnement**.

Vous ne voulez pas de tâches pour les e-mails d’une liste, mais souhaitez continuer à les recevoir ? Dans le chat de l’un de ces e-mails, dites : « Aucun message de cette liste ne nécessite de tâche ».

Les reçus, les commandes et les avis de paiement sont exclus. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, sa ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par section contenant les e-mails d’expéditeurs inconnus qui semblent être du spam. Chacun propose **Spam** ou **Pas du spam**. Outlook déplace les spams dans Courrier indésirable et Gmail les signale comme spam. La routine vérifie les e-mails toutes les heures : les spams sont donc généralement repérés avant que vous ne les voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer d’e-mails vers le spam. Dans ce cas, **Spam** fournit un lien pour signaler le message dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

La routine ne vous interroge plus sur un expéditeur auquel vous avez répondu **Pas du spam** dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, parvient de nouveau dans cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un clic suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les messages que vous avez vous-même déplacés vers le spam l’aident aussi à repérer des e-mails similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Parler](talk-live.md). Touchez un expéditeur pour lire son e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, ses images provenant du Web ne se chargent pas, pour que l’expéditeur ne sache pas que vous l’avez ouverte.

La routine ne vous interroge plus sur les expéditeurs auxquels vous avez répondu. Si une journée ne comporte aucune newsletter ou aucun spam, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez répondu pour tous les expéditeurs, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, les quelques articles de newsletters qui méritent votre attention. Chacun indique en une ligne pourquoi il vous intéresse. Touchez un article pour lire l’e-mail ou sélectionnez **Ouvrir dans votre messagerie**. La routine ne traite que les newsletters, jamais les e-mails de personnes, les reçus ou les expéditeurs auxquels vous vous êtes désabonné, ni les messages que vous avez déjà lus. Si aucun article ne se démarque, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse d’après ce que vous ouvrez, que vous ajoutez à vos favoris ou que vous archivez sans le lire, ainsi que vos choix **Plus comme ça** et **Moins comme ça** pour chaque article. Les sujets utilisés pour la sélection figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Touchez × pour en supprimer un ou ajoutez vos propres sujets. Les sujets en pointillé ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. Il n’envoie jamais de notification.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, avec une limite quotidienne pour limiter les coûts. **Changer le moment** permet de régler l’heure. Une fois les instructions modifiées, la routine s’exécute comme toute autre routine, selon vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts habituels. Chaque tâche contient un court message de vœux rédigé dans l’endroit où vous leur parlez d’habitude, comme leur chat WhatsApp ou votre fil de discussion par e-mail, dans leur langue. Le message est envoyé uniquement si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires viennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucune source ne contient encore d’anniversaire, le résultat indique **Aucune information sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’au chargement de tous les mois et récupère le nom et l’anniversaire de chaque ami. Elle indique le nombre d’anniversaires trouvés et les correspondances avec des personnes de votre Graph, d’après leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et signalés dans la liste.

Seule l’action **Enregistrer** les ajoute, sur la page de chaque personne : la date d’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Une date d’anniversaire ou une photo que vous avez ajoutée reste inchangée, et une photo déjà présente n’est jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne relit jamais la page automatiquement : touchez **Importer à nouveau** dans la tâche pour le faire. Vous devez être connecté à Facebook dans le navigateur. Si ce n’est pas le cas, touchez **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la routine lit la page automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans aucun Graph sont comptés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous à la fois, même après avoir enregistré : chacun avec son nom et sa date d’anniversaire, sans jamais les partager avec une Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou qui ont été supprimées définitivement, sont ignorées. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime exactement ces personnes, même après avoir sélectionné **Importer à nouveau**.

**Abonnements et essais** lit une fois par mois vos reçus, factures et avis de renouvellement, puis regroupe vos abonnements dans une seule tâche : leur prix, la date du prochain prélèvement et un signalement si un essai se termine ou si le prix augmente. Seuls les abonnements identifiés avec certitude sont affichés. Si aucun n’est trouvé, aucune tâche n’est créée.

Pour chaque abonnement, sélectionnez **Garder** ou **Résilier**. La routine ne vous interroge plus sur un abonnement conservé, sauf si son prix change. **Résilier** fournit la page de résiliation du service ou un brouillon pour lui demander de résilier l’abonnement. Le message est envoyé uniquement si vous l’envoyez. Entre deux vérifications mensuelles, la routine contrôle chaque jour les essais et les renouvellements. Elle crée une tâche si un prélèvement est prévu dans les 7 jours.

Pour résilier sur le site du service, par exemple pour passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine effectue l’opération dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation (voir [Effectuer une action](do-it.md)).

**Garder le contact** vous rappelle de temps à autre de reprendre contact avec un proche, uniquement s’il y a une bonne raison. Sur sa carte, choisissez qui inclure dans une courte liste de personnes avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Vous pouvez aussi toucher **Quelqu’un d’autre** pour rechercher par nom ou adresse toute autre personne de votre Graph. Entrée ajoute le premier résultat et Échap ferme la fenêtre. Les contacts professionnels et les collègues n’apparaissent pas. Touchez × pour supprimer une personne.

Une relance n’apparaît que si vous n’avez pas parlé à cette personne depuis bien plus longtemps que d’habitude et qu’il y a une raison précise de le faire : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date encore à venir, comme un déménagement le mois prochain, elle est réexaminée juste après cette date, à la lumière de ses derniers messages. Une seule tâche indique la raison et propose un court message rédigé dans l’endroit où vous parlez habituellement, dans la langue de la personne. Le message est envoyé uniquement si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux relances par semaine, une par personne et par mois, et aucune à une personne à qui vous avez parlé récemment. **Pas nécessaire** sur une relance repousse la prochaine relance pour cette personne, et chaque sélection la repousse davantage.

La routine n’envoie jamais de notification et reste dans la section Personnel : elle n’est jamais partagée avec une Fleet Travail, ne se base jamais sur des éléments professionnels (ce qui est arrivé sur vos comptes professionnels, ou une promesse ou un fait concernant le travail) et rédige les messages dans une conversation non professionnelle, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de petites annonces, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez la recherche avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Si vous le souhaitez, ajoutez des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche a sa propre routine : ajoutez-en une autre pour une nouvelle recherche.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots que vous avez exclus sont d’abord vérifiés en code simple.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur d’après ses avis, sa note et l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une seule tâche, chacune accompagnée de sa photo, de son titre, de son prix et d’un bref avis. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Une fois la tâche marquée comme terminée, la prochaine trouvaille crée une nouvelle tâche. Une exécution sans bonne trouvaille ne change rien.

La routine reste sobre et économique : une seule lecture de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre elles, et au maximum 40 annonces vérifiées par jour pour toutes vos recherches. Chaque vérification consiste en une courte question à votre IA avec une photo. La première exécution vérifie les quelques annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes n’affichent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un test anti-robot ou empêche la lecture, une tâche vous l’indique et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le test vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne résout jamais de test à votre place. Elle ne contacte jamais de vendeur, ne fait jamais d’offre et n’achète jamais rien.

**Modifier la recherche** sur la carte de la routine permet de modifier l’adresse ou les filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les articles que vous rachetez régulièrement, comme le café, la nourriture pour animaux ou les vitamines. Lorsqu’il est probablement temps d’en racheter, la routine crée une tâche indiquant l’article, la boutique, le dernier prix payé et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit du bon produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur la page de la boutique. The Machine n’achète jamais rien à votre place.

La routine a besoin d’au moins trois commandes du même article, à un rythme régulier. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour le moment, elle lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, en posant une courte question par exécution. Ces tâches n’envoient jamais de notification. Le nouvel achat de l’article clôt la tâche ouverte.

**Relier les points** examine côte à côte vos conversations récentes une fois par semaine, pour trouver des éléments professionnels qui n’apparaissent qu’en rapprochant plusieurs conversations distinctes. Par exemple, trois clients signalent le même bug et une autre conversation contient la solution, ou une date familiale coïncide avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages mis en relation et contient un brouillon ou un plan prêt à l’emploi. Les sections Travail et Personnel ne sont jamais mélangées. Une correspondance fragile, une date déjà passée ou un sujet déjà couvert par une tâche ne crée aucune tâche. Les conversations déjà mises en relation ne le sont pas une seconde fois. Si rien ne ressort clairement pendant la semaine, la routine indique **Rien de nouveau**.

Elle ne lit chaque conversation qu’une fois, puis ne la relit que lorsqu’un nouveau message arrive. Votre IA ne traite donc que quelques courtes questions par semaine. **Lancer maintenant** lance la routine immédiatement. **Essayer** dans **Modifier** montre ce qu’elle créerait sans créer de tâche.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres), y compris entre ces services : un message WhatsApp peut modifier le sens d’un e-mail envoyé des mois plus tôt. Les sections Travail et Personnel ne sont jamais comparées. Cette fonctionnalité n’est pas encore disponible pour tout le monde : elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut avoir levé une objection d’un acheteur, une recommandation peut répondre à un nouveau besoin, ou une décision que vous avez expliquée peut reposer sur une supposition qui n’est plus vraie.

Une tâche indique clairement ce qui a changé et par rapport à quoi, par exemple « Acme indique maintenant que l’exportation est disponible ; dans son e-mail de mars, elle ne l’était pas » ou « votre message WhatsApp de mars », avec les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les anniversaires, les newsletters et les actualités sans changement ne créent aucune tâche. **Pas nécessaire** exclut la conversation précédente, même si une nouvelle mise à jour arrive. La routine vérifie un échantillon et crée au maximum quatre tâches par semaine. Elle peut donc manquer certaines correspondances. **Arrêter** met fin aux vérifications.

**Découvertes** cherche chaque semaine sur le Web ce qui pourrait changer votre façon de faire : une subvention ou une date limite qui correspond à votre travail, une règle qui concerne un projet, un meilleur outil pour résoudre un problème dans vos tâches. La routine s’appuie sur vos projets, les tâches laissées ouvertes pendant plusieurs jours, ce qu’elle a appris à votre sujet et vos centres d’intérêt pour les récapitulatifs. Il est courant qu’elle ne trouve rien. Dans ce cas, aucune tâche n’est créée.

Les sections Travail et Personnel sont examinées séparément, et chaque trouvaille devient une tâche discrète dans la section correspondante, avec une brève explication et des liens vers ses sources. La routine ne cherche jamais deux fois la même chose en une semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, permet de l’orienter. Deux trouvailles sur un sujet suffisent à l’arrêter. **Faire** sur une trouvaille permet uniquement de la lire et de préparer un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots simples en anglais, des mots tirés des sujets de vos récapitulatifs et l’année en cours ou suivante, comme « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, numéros et adresses. Vos modifications orientent les recherches, mais la routine utilise toujours son propre code et elles ne changent jamais les données susceptibles d’être envoyées dans une recherche.

Les recherches passent par le moteur de recherche Web déjà utilisé par votre Machine. Chaque exécution comporte une limite de recherches et d’utilisation de l’IA, et s’arrête lorsqu’elle l’atteint.

Tant qu’une routine de modèle conserve les instructions du modèle, elle utilise son propre code, sans consommer votre forfait d’IA (Tri du spam liste d’abord en code simple les nouveaux e-mails d’expéditeurs inconnus et ne pose une courte question à votre IA que si nécessaire ; Garder le contact ne pose une question que sur la ou les deux personnes sélectionnées). La routine conserve son fonctionnement si vous lui donnez un nouveau nom. Une fois ses instructions modifiées, elle s’exécute comme toute routine, selon vos instructions.

Tri des newsletters et Tri du spam continuent à créer une seule tâche avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au maximum un brouillon, pas une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit les instructions du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit les informations nécessaires, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent à personne, ne publient rien et ne modifient rien. Elles ouvrent des pages trouvées dans les éléments lus ou dans une recherche, des adresses de page simples et des sites connus, jamais une adresse créée pour transmettre ce qu’elles ont lu. Seul un modèle peut modifier des e-mails, et uniquement ce que vous confirmez dans sa tâche.

Si une routine doit publier ou envoyer un message, elle effectue toutes les étapes préalables et affiche le brouillon, par exemple **Publication à venir sur X :**. Après une exécution réelle, elle crée une tâche pour vous permettre de l’approuver. Un test affiche uniquement le résultat.

Son nom indique son sujet et sa destination. **Depuis votre routine**, sous ce nom, ouvre la routine. Son bouton indique l’étape, par exemple **Préparer une publication** : le contenu est préparé, mais rien n’est publié. Vous le publiez depuis le résultat. Si The Machine ne peut pas le publier à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche est créée dans la section correspondant au compte utilisé pour l’envoi, par exemple Travail pour le compte X de votre entreprise. Vous n’aurez donc jamais besoin de demander à la déplacer.

Une routine peut suivre vos [compétences](skills.md) activées, en fonction de son activité : seules les compétences pertinentes sont lues en entier. Le résultat les indique sous **Utilisées :**. Une compétence ne fait jamais envoyer ni modifier quoi que ce soit par une routine.

Vos routines apparaissent sous **Vos routines**, après les suggestions éventuelles. Les longs résultats sont repliés en un aperçu. Touchez un résultat ou sélectionnez **Afficher plus** pour l’ouvrir.

Chaque exécution connaît le résultat précédent et peut indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer automatiquement une recette pour les vérifications identiques à chaque fois, comme les e-mails ou les changements GitHub à examiner. Les exécutions suivantes commencent par ces vérifications en code simple. L’IA sélectionne uniquement les éléments importants et rédige le résultat, avec moins de jetons. Une recette se contente de lire. Si elle ne fonctionne plus, la routine effectue elle-même les vérifications et la corrige. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date ne donne lieu qu’à une seule exécution, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent si votre forfait d’IA approche de sa limite d’utilisation, comme pour tout travail en arrière-plan. **Lancer maintenant** lance immédiatement la routine, avant les exécutions programmées. Son résultat apparaît sur la carte dès qu’il est prêt. Si une exécution se bloque ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et ses tâches. Son calendrier et ses résultats précédents restent inchangés. **Changer le moment** permet de choisir un nouveau rythme avec vos propres mots, comme « tous les jours de la semaine à 8 h ». Les deux menus proposent **Enregistrer** et **Annuler**. Sur un ordinateur, Échap ou un clic à l’extérieur permet aussi d’annuler.

Dans **Modifier**, **Essayer** lance une fois la routine avec les nouvelles instructions et affiche le résultat. La routine reste inchangée jusqu’à ce que vous sélectionniez **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur sa carte. Les routines en pause apparaissent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous sélectionnez **Demander des modifications** dans la tâche d’une routine ou écrivez dans son chat, et que votre remarque concerne toutes ses exécutions, par exemple « n’utilise jamais d’émoji », la tâche vous propose **Modifier aussi la routine**, dans la tâche et dans son chat sous la réponse. Vous voyez les changements apportés aux instructions de la routine. Celle-ci ne change que si vous touchez **Modifier**. **Laisser ainsi** conserve la routine. Une correction qui ne concerne que le brouillon ne déclenche aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : expliquez avec vos propres mots ce qu’une routine doit faire et votre Machine s’occupe du reste.

Pour les utilisateurs expérimentés, une routine peut aussi exécuter vos propres commandes sur votre Machine : dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en contient. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si le champ est vide), pendant la durée maximale indiquée en secondes. Le résultat de la commande est transmis à l’exécution. Sans instruction, ce résultat est affiché tel quel.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous en informe une fois et attend. Ouvrez la routine pour résoudre le problème. Les exécutions automatiques reprennent dès que tout fonctionne à nouveau. Une routine mise en pause reste en pause.

Les interruptions temporaires, les limites d’utilisation, les délais d’attente du navigateur et **Rien de nouveau** ne suspendent pas une routine. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine avec une erreur, le résultat indique **N’a pas marché** et affiche le message de la vérification. Une commande Récupérer les données qui échoue produit le même résultat.

Chaque commande tient sur une seule ligne et s’exécute sans shell : pas de pipelines ni de variables. Vous seul pouvez définir des étapes de script, dans votre tableau de bord. Un test et **Essayer** exécutent aussi Récupérer les données et vous l’indiquent. Ils n’envoient et n’enregistrent toujours rien. Une routine n’envoie jamais rien : une étape de script doit donc se limiter à la lecture.

## Depuis vos tâches OpenClaw

Si vous avez créé des tâches programmées dans OpenClaw, votre Machine les lit (sans jamais les modifier) et vous propose celles qui conviennent comme routines sous **Suggérée**. Chacune a été exécutée une fois, pour que vous puissiez voir un résultat réel.

La routine conserve les corrections apportées à la tâche et exclut ce qu’elle a envoyé ou publié. Si une tâche exécutait un script ou lisait le résultat d’un script, elle l’ajoute comme étape Récupérer les données. **Ajouter** la transforme en routine. **Non merci** signifie que cette tâche ne sera plus proposée. Une tâche qui vous rappelait de faire quelque chose est plutôt proposée comme tâche récurrente dans Tâches.

Avant d’ajouter une suggestion, les options **Modifier** et **Changer le moment** du menu ⋯ permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute immédiatement avec ses instructions actuelles pour afficher des résultats plus récents, par exemple après un week-end calme. Elle se contente de lire, ne s’exécute qu’une fois par sélection et remplace l’ancien résultat par le nouveau.

Vous pouvez avoir trois suggestions en attente au maximum. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne la désactive que si vous sélectionnez **Désactiver**. Vous pouvez ensuite la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## D’après vos habitudes

Votre Machine remarque aussi les tâches que vous faites régulièrement et vous les propose comme routines sous **Suggérée**, même si vous n’utilisez pas OpenClaw. Elle repère :

- une même demande faite au moins trois fois de suite, comme « résume les demandes d’assistance en cours » chaque lundi ;
- un e-mail envoyé régulièrement, comme un rapport hebdomadaire à votre équipe ;
- les newsletters et les e-mails de mise à jour reçus chaque semaine ;
- un canal Slack actif dans lequel d’autres personnes écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme les messages de l’école ou du club que vous envoyez à votre partenaire : un récap hebdomadaire lui évite de les recevoir un par un ;
- une même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour une même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour que vous puissiez voir un résultat réel. Pensez à un récap pour l’équipe, un résumé avant un appel hebdomadaire, un récap de l’assistance ou du développement, un aperçu de vos chiffres ou un récap des newsletters reçues.

La routine ne suggère que ce qui vous est propre et présente un intérêt évident : un récap d’actualités porte uniquement sur vos newsletters, jamais sur l’actualité en général. Si rien ne convient, aucune suggestion n’est créée.

Elle effectue au maximum une vérification par jour et propose au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** signifie que la suggestion ne sera pas proposée à nouveau. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés : les sections Travail et Personnel ne sont pas mélangées. Tout reste sur votre Machine. Une tâche récurrente que vous clôturez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « indique-moi chaque vendredi quelles ventes n’avancent plus ».
