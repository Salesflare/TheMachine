---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme le récap de vos ventes en cours chaque lundi. Elle se contente de lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: bb080dc28d63bb65
---
## En créer une

Ouvrez **Routines** dans la barre latérale et indiquez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, récapitule mes ventes en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis appuyez sur **Ajouter**.

Si vous ne précisez pas d’heure, la routine s’exécute à 8 h. L’heure est celle de votre Machine. Sa première exécution lui donne un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant que vous la gardiez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la fait suivre son rythme, **Modifier** vous permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## En demander une dans un chat

Dans le chat d’une tâche, votre chat avec The Machine ou [Talk](talk-live.md), demandez simplement : « on peut répéter ça chaque semaine ? », « surveille ça », « fais ça chaque premier lundi jusqu’au 15 juin ». La routine est activée tout de suite, sans test, et le chat affiche son nom, son rythme et sa prochaine exécution, avec **Ouvrir** et **Modifier**.

Une routine demandée depuis une tâche s’appuie sur celle-ci : à chaque exécution, elle lit le résultat de la tâche et les personnes à qui vous avez déjà écrit, pour éviter d’envoyer deux fois le même message. La tâche indique « Répétée chaque mercredi », même une fois terminée. Touchez-la pour ouvrir la routine.

Lorsqu’une exécution doit rédiger des messages, jusqu’à trois sont regroupés dans une tâche, prêts à être lus et **Envoyer**. Rien n’est envoyé automatiquement. Si le résultat ne contient pas de message, vous recevez une notification. Si la routine ne trouve rien de nouveau, elle ne fait rien.

Vous pouvez aussi poser des questions de la même façon : « que fais-tu pour moi chaque semaine ? », « mets ça à 9 h », « mets-la en pause », « lance-la maintenant », « arrête de répéter ». Quand une réponse indique qu’une tâche est programmée, c’est bien le cas : The Machine vérifie la réponse par rapport à vos routines avant de vous l’afficher.

## Quand un événement se produit

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », puis décrivez l’événement, ajoutez une virgule et indiquez quoi faire : « chaque fois qu’un client signale un bug, vérifie si des rapports similaires existent sur GitHub et prépare une réponse de suivi ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si son montant dépasse 1 000, ajoute-la à ma feuille ».

Le test s’appelle **Tester sur l’historique** : il liste les messages des 14 derniers jours qui auraient déclenché la routine, sans rien exécuter. Si votre boîte de réception est très active, la routine vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a pu remonter. Si vos messages commencent plus tard, par exemple dans une boîte récemment connectée, elle indique à partir de quand. **Tester sur l’historique**, sur sa fiche, relance le test. La fiche indique **Quand** et décrit l’événement, au lieu d’afficher un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a laissé de côté. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** la lance sur un autre message.

Pour lancer une compétence de cette façon, choisissez **Exécuter quand…** sur sa fiche dans Apprentissage > Compétences. La fiche de la routine indique le nom de la compétence.

La routine surveille les e-mails et les chats, sauf si vos mots mentionnent un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour ne surveiller que ces messages. Précisez Travail ou Personnel pour limiter la routine à cette zone.

Elle ne surveille que les messages reçus après l’ajout ou la reprise de la routine. Elle ne se lance jamais pour l’historique importé, les premiers messages récupérés lors de la connexion d’un compte, vos propres messages ou ce que The Machine a créé, comme le brouillon d’une routine.

Chaque exécution reste dans la zone des messages qui l’ont déclenchée : elle ne lit que les messages de cette zone et n’utilise que ce que The Machine y a appris. Les brouillons attendent dans une tâche, comme pour n’importe quelle routine.

Les vérifications simples passent d’abord : le type de message, son expéditeur et sa zone. Un petit modèle d’IA ne lit les nouveaux messages que lorsque vos mots nécessitent une interprétation, par exemple « signale un bug ». Il les traite par lots, avec une limite quotidienne, pour réduire les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déclenché une ne peut pas en déclencher une autre pendant 12 heures. Un message direct sur Slack compte comme une conversation, tandis qu’un canal est traité par fil de discussion. La nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle lit. Si une exécution est encore en attente, elle prend aussi en compte les nouveaux messages.

La fiche indique le nombre d’exécutions quotidiennes : jusqu’à 50, sauf si vous choisissez une autre limite. **Changer le moment** affiche l’option Exécutions par jour : 20, 50, 100 ou Sans limite. Une fois la limite quotidienne atteinte, la fiche indique En pause aujourd’hui et compte les messages ignorés. Augmentez la limite pour relancer la routine immédiatement.

Même avec Sans limite, la limite quotidienne de messages vérifiés par le petit modèle et votre budget d’utilisation s’appliquent toujours. Chaque routine a aussi son propre budget quotidien d’utilisation. Une fois celui-ci épuisé, elle est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à une consigne du type « chaque fois que… », ou l’inverse. **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine repart à partir des prochains messages reçus.

## Modèles

Dans **Modèles**, en bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute tout de suite une fois, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa fiche affiche son texte comme pour n’importe quelle routine, et **Modifier** vous permet de changer le texte ou le nom.

Lorsque GitHub ou Stripe est connecté, la liste commence par un exemple de routine déclenchée par un événement :

- « Chaque fois qu’une vérification échoue sur main dans GitHub, explique-moi ce qui a échoué et pourquoi »
- « Chaque fois qu’un paiement Stripe échoue, rédige un e-mail sympa au client »

**Ajouter** affiche d’abord le résultat du test sur l’historique. Appuyez sur **Ajouter** sur ce résultat pour conserver la routine. La fiche affiche ce qu’elle vous indique, et une notification vous le signale. Un brouillon attend dans une tâche. L’exemple disparaît dès qu’une de vos routines s’exécute sur ce service.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique leur nombre et ce que la routine ferait, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement vers le spam en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. **Non merci** signifie qu’il ne sera plus proposé. Un modèle déjà utilisé ne vous sera jamais reproposé.

**Tri des newsletters** crée une tâche par zone (Travail et Personnel) contenant les newsletters de la veille. Pour chacune, choisissez **Garder** ou **Se désabonner**. Le désabonnement utilise le lien de désabonnement en un clic de la liste, ou envoie un e-mail depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne depuis la page de la liste dans son propre navigateur. À vous de gérer la connexion, le captcha ou les choix sur cette page : la ligne indique pourquoi, avec **Ouvrir la page de désabonnement**.

Vous voulez seulement éviter les tâches venant d’une liste, sans supprimer ses e-mails ? Dans le chat d’une de ces newsletters, écrivez : « Rien de cette liste ne nécessite de tâche ».

Les reçus, les commandes et les avis de paiement sont ignorés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont répertoriés sous le nom de leur auteur. Ils ne vous désabonnent jamais du groupe. Si l’expéditeur n’a pas de lien de désabonnement, la ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par zone contenant les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Pour chacun, choisissez **Spam** ou **Pas du spam**. Outlook déplace les spams dans Courrier indésirable et Gmail les signale comme spam. La vérification a lieu toutes les heures, donc les spams sont généralement repérés avant que vous les voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails vers le spam. Dans ce cas, **Spam** affiche un lien pour le signaler dans Gmail et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** au lieu de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

Vous ne serez plus interrogé dans cette boîte de réception au sujet d’un expéditeur marqué **Pas du spam**. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, vous écrit de nouveau, son message apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Une seule pression suffit pour confirmer.

**Spam** ne déplace que l’e-mail en question, jamais le reste de sa conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez vous-même déplacés vers le spam aident aussi la routine à repérer les messages similaires.

Rien ne change avant votre confirmation dans la tâche ou votre réponse affirmative dans [Talk](talk-live.md). Touchez un expéditeur pour lire son e-mail d’abord : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, les images provenant du Web ne se chargent pas, afin que l’expéditeur ne sache pas que vous l’avez ouverte.

Vous ne serez plus interrogé au sujet des expéditeurs pour lesquels vous avez déjà fait un choix. S’il n’y a ni newsletter ni spam un jour donné, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois le choix fait pour chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne une fois par jour les quelques articles de newsletter qui méritent votre attention et les regroupe dans une tâche. Une phrase explique pourquoi chaque article vous concerne. Touchez-le pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. La routine ne traite que les newsletters, jamais les e-mails de personnes, les reçus, les expéditeurs dont vous vous êtes désabonné ni les messages déjà lus. Si aucun article ne ressort, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse à partir des articles que vous ouvrez, ajoutez aux favoris ou archivez sans les lire, ainsi qu’avec **Plus comme ça** et **Moins comme ça** sur chaque sélection. Les sujets qu’elle sélectionne figurent sur la fiche de la routine sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est encore ouvert et n’envoie jamais de notification.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter. Elle pose une question courte à votre IA à leur sujet, avec une limite quotidienne pour réduire les coûts. **Changer le moment** permet de définir l’heure. Si vous modifiez le texte, la routine fonctionne comme n’importe quelle routine créée à partir de vos consignes.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Pour chacun, un court message de vœux est rédigé dans le canal que vous utilisez habituellement avec cette personne, comme son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Il ne sera envoyé que si vous l’envoyez. Si personne ne fête son anniversaire, aucune tâche n’est créée.

Les anniversaires viennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucun anniversaire n’est encore enregistré, le résultat indique **Aucune info sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, la fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. Elle indique le nombre de personnes trouvées et celles qui correspondent à des personnes de votre Graph par leur prénom et leur nom. Les noms correspondant à plusieurs personnes sont ignorés et répertoriés.

Seul **Enregistrer** les ajoute à la page de chaque personne : l’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Les anniversaires et photos que vous avez ajoutés restent inchangés. Une photo déjà présente n’est jamais remplacée. Aucune donnée n’est écrite sur Facebook.

La routine ne relit pas la page automatiquement. Pour le faire, appuyez sur **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptabilisés, avec quelques noms. **Ajouter … comme contacts personnels** les ajoute tous en une seule fois, même après l’enregistrement : leur nom et leur anniversaire ne sont jamais partagés avec un Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou qui ont été supprimées définitivement, sont ignorées. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime exactement ces personnes, même après **Importer à nouveau**.

**Abonnements et essais** lit vos reçus, factures et avis de renouvellement une fois par mois, puis regroupe vos abonnements dans une tâche : leur prix, la date du prochain prélèvement et un indicateur si un essai se termine ou si le prix augmente. Seuls les abonnements identifiés avec certitude sont listés. Si rien n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. Un abonnement conservé ne sera pas proposé de nouveau, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon d’e-mail demandant la résiliation, qui ne sera envoyé que si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement entraîne un prélèvement dans les 7 jours.

Pour effectuer une action sur le site, comme passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine s’en charge dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de reprendre contact avec un proche, uniquement s’il y a une bonne raison. Sur sa fiche, choisissez les personnes concernées dans une courte liste de personnes avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Vous pouvez aussi appuyer sur **Quelqu’un d’autre** pour rechercher par nom ou adresse toute autre personne de votre Graph. Entrée ajoute le premier résultat. Échap ferme la liste. Les contacts professionnels et les collègues ne s’affichent pas. Pour supprimer une personne, appuyez sur ×.

Un rappel n’apparaît que si vous n’avez pas parlé à la personne depuis bien plus longtemps que d’habitude et qu’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, la routine la vérifie de nouveau juste après cette date avec les messages les plus récents. Une tâche indique la raison et propose un court message dans le canal que vous utilisez habituellement avec cette personne, dans sa langue. Il ne sera envoyé que si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne par mois, et aucun aux personnes avec qui vous avez échangé récemment. **Pas nécessaire** sur un rappel attend plus longtemps avant de vous relancer au sujet de cette personne, et l’attente s’allonge à chaque fois.

Elle n’envoie jamais de notification et reste dans Personnel : elle n’est jamais partagée avec un Fleet Travail, ne se base jamais sur des informations professionnelles (ce qui est arrivé dans vos comptes Travail ou une promesse ou un fait professionnel) et rédige ses messages dans une conversation hors travail, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Vous pouvez préciser des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche correspond à une routine distincte : ajoutez-en une autre pour une nouvelle recherche.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les termes exclus sont d’abord vérifiés par un code simple.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue l’état de l’objet à partir de sa photo et de sa description, et le vendeur selon ses avis, sa note et l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche, chacune avec sa photo, son titre, son prix et une brève évaluation. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, son nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme terminée pour que la prochaine trouvaille en crée une nouvelle. Une exécution sans annonce intéressante ne change rien.

La routine reste discrète et peu coûteuse : une lecture de la recherche par exécution, au plus 6 annonces ouvertes par exécution avec une pause entre elles, et au plus 40 annonces vérifiées par jour, toutes recherches confondues. Chaque vérification correspond à une courte question posée à votre IA avec une photo. La première exécution vérifie les annonces les plus récentes et marque les autres comme déjà vues. Les exécutions suivantes ne récupèrent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un contrôle anti-robot ou bloque la lecture, une tâche vous l’indique avec **Ouvrir** pour accéder à la page dans le navigateur de The Machine. Connectez-vous ou passez le contrôle vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne passe jamais les contrôles à votre place. Elle ne contacte jamais de vendeur, ne fait pas d’offre et n’achète rien.

**Modifier la recherche** sur la fiche de la routine permet de changer l’adresse ou les filtres. **Changer le moment** permet de choisir un autre rythme, par exemple « toutes les 6 heures ».

**Réachats** lit les confirmations de commande de boutiques en ligne dans vos e-mails et repère les articles que vous rachetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Quand le prochain achat approche, une tâche indique l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même article à intervalles réguliers. Un achat ponctuel ou un écart inhabituel ne crée donc aucune tâche. Pour le moment, la routine ne lit que les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques et ne pose qu’une courte question par exécution. Ces tâches n’envoient jamais de notification. Une nouvelle commande de l’article clôt la tâche ouverte.

**Relier les points** lit côte à côte vos fils récents une fois par semaine pour repérer un travail qui n’apparaît qu’en rapprochant des conversations distinctes. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au plus quatre tâches par semaine. Chacune cite les messages qu’elle met en relation et propose un brouillon ou un plan. Travail et Personnel ne sont jamais mélangés. Si le lien est faible, que la date est passée ou qu’une tâche couvre déjà le sujet, aucune tâche n’est créée. Les fils déjà rapprochés ne le sont pas une seconde fois. Si rien de pertinent n’est trouvé dans la semaine, la routine indique **Rien de nouveau**.

Chaque fil n’est lu qu’une fois, puis de nouveau seulement à l’arrivée d’un nouveau message. Une semaine nécessite donc quelques courtes questions à votre IA. **Lancer maintenant** lance la routine tout de suite. **Essayer** dans **Modifier** montre ce qu’elle créerait, sans créer de tâche.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens, dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres services), y compris entre eux : un message WhatsApp peut modifier le sens d’un e-mail envoyé plusieurs mois auparavant. Travail et Personnel ne sont jamais comparés. Cette routine n’est pas encore disponible pour tout le monde. Elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée pourrait lever une objection d’un acheteur, une recommandation pourrait répondre à un nouveau besoin, ou une décision que vous avez expliquée pourrait reposer sur une hypothèse qui n’est plus valable.

Une tâche indique clairement ce qui a changé et avec quoi la comparaison est faite, par exemple « Acme annonce maintenant que l’export est disponible. Dans son e-mail de mars, il était indiqué qu’il manquait » ou « votre message WhatsApp de mars », avec les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les suivis, les anniversaires et les newsletters ne créent aucune tâche. **Pas nécessaire** exclut le fil concerné, même si une autre mise à jour arrive. La routine vérifie un échantillon et crée au plus quatre tâches par semaine. Elle peut donc manquer une correspondance. **Arrêter** met fin aux vérifications.

**Découvertes** recherche une fois par semaine sur le Web des éléments susceptibles de changer ce que vous faites : une subvention ou une échéance qui concerne votre travail, une règle qui touche un projet ou un meilleur outil pour résoudre un problème mentionné dans vos tâches. La recherche s’appuie sur vos projets, les tâches restées ouvertes plusieurs jours, ce qu’elle a appris à votre sujet et vos centres d’intérêt pour le récap. Il est courant de ne rien trouver : aucune tâche n’est alors créée.

Travail et Personnel sont examinés séparément. Chaque découverte est une tâche discrète dans la zone concernée, avec une brève explication et des liens vers ses sources. La routine ne recherche jamais deux fois la même chose dans la semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’aide à affiner les résultats. Deux découvertes sur un même sujet l’arrêtent. **Faire** sur une découverte lance uniquement une lecture et la rédaction d’un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots simples en anglais, des mots tirés des sujets de votre récap et des références à cette année ou à l’année prochaine, comme « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Les changements de texte orientent les recherches, mais la routine utilise toujours son propre code et ne modifie jamais les informations envoyées dans une recherche.

Les recherches utilisent le moteur de recherche Web déjà configuré sur votre Machine. Chaque exécution est limitée en nombre de recherches et en utilisation de l’IA. Elle s’arrête lorsqu’elle atteint ces limites.

Tant que la routine d’un modèle conserve le texte du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait IA. (Tri du spam commence par lister en code les nouveaux e-mails d’expéditeurs inconnus et ne pose qu’une courte question à votre IA s’il y en a. Garder le contact ne pose des questions que sur les une ou deux personnes sélectionnées.) Si vous modifiez le texte, la routine fonctionne comme n’importe quelle routine créée à partir de vos consignes.

Tri des newsletters et Tri du spam continuent de créer la même tâche, avec un choix pour chaque e-mail. Si vous modifiez Anniversaires, le résultat contient au plus un brouillon et non une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit le texte du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, par exemple vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat est considérée comme ayant échoué, jamais comme terminée.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les éléments lus ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse fabriquée pour transporter ce qu’elles ont lu. Seul un modèle peut modifier vos e-mails, et uniquement ce que vous confirmez dans sa tâche.

Si une routine doit publier un message ou en envoyer un, elle effectue toutes les étapes précédentes et affiche le brouillon, par exemple **À publier sur X :**. Après une véritable exécution, le brouillon apparaît dans une tâche, à approuver. Un test ne fait que l’afficher.

Le nom indique le sujet de la routine et l’endroit où le résultat sera envoyé. **Depuis votre routine**, sous le nom, ouvre la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication** : cela prépare la publication, sans rien publier. Vous la publiez depuis le résultat. Si The Machine ne peut pas le faire à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche est créée dans la zone du compte depuis lequel le résultat sera envoyé, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demandera donc jamais de la déplacer.

Une routine peut suivre vos [compétences](skills.md) activées, selon la tâche à effectuer : seules celles qui s’y rapportent sont lues en entier. Le résultat les indique sous **Utilisées :**. Une compétence ne peut jamais demander à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines apparaissent sous **Vos routines**, après les suggestions éventuelles. Les résultats longs sont repliés et affichés sous forme d’aperçu. **Afficher plus**, ou un appui sur le résultat, permet de l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour les vérifications qui se répètent, comme les e-mails ou les modifications GitHub à consulter. Les prochaines exécutions commencent par ces vérifications, écrites dans un code simple. L’IA sélectionne ensuite les éléments importants et les rédige, avec moins de jetons. Une recette se contente de lire. Si elle cesse de fonctionner, la routine reprend la lecture automatiquement et la corrige. Elle apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date ne donne lieu qu’à une seule exécution, même après un redémarrage.

Une routine démarre environ une minute après l’heure prévue. Si deux routines doivent se lancer en même temps, elles s’exécutent l’une après l’autre. Comme pour toutes les tâches en arrière-plan, elles attendent si le solde d’utilisation de votre forfait IA est faible.

Sur un petit ordinateur équipé d’OpenClaw, une routine peut attendre la fin d’une vérification de vos messages, pendant une demi-heure au maximum.

**Lancer maintenant** lance la routine tout de suite, avant les exécutions programmées. Le résultat apparaît sur la fiche dès qu’il est prêt. Si une exécution se bloque ou ne peut pas démarrer ce jour-là, elle indique qu’elle n’a pas marché et la prochaine exécution réessaie.

Si une exécution est interrompue par un redémarrage, une perte de connexion ou un service d’IA trop occupé, votre Machine réessaie le jour même : après 1, 10, 30 et 120 minutes, puis dès que votre forfait IA le permet. La fiche indique l’heure prévue. Il s’agit toujours de l’unique exécution de la journée, vous ne recevez donc jamais deux résultats. Vous ne voulez pas attendre ? Appuyez sur **Lancer maintenant**.

Si l’exécution échoue encore ou si la journée est terminée, la fiche indique pourquoi. **Lancer maintenant** (ou **Relancer** pour une routine déclenchée par un événement) permet de la lancer une nouvelle fois.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** change son nom et son fonctionnement. Son horaire et les résultats précédents sont conservés. **Changer le moment** permet de définir un nouveau rythme avec vos propres mots, par exemple « chaque jour de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, Échap ou un clic à l’extérieur annule également les changements.

Dans **Modifier**, **Essayer** lance une fois la routine avec le nouveau texte et affiche le résultat. La routine ne change pas tant que vous n’avez pas appuyé sur **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous choisissiez **Reprendre** sur la fiche. Les routines en pause apparaissent sous **En pause**, après vos routines. Rien de ce qui a été manqué pendant la pause ne sera exécuté ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Lorsque vous choisissez **Demander des modifications** sur la tâche d’une routine ou que vous écrivez dans son chat, si votre remarque concerne toutes les exécutions, par exemple « n’utilise jamais d’émoji », la tâche propose **Modifier aussi la routine**. L’option apparaît dans la tâche et dans son chat, sous la réponse. La routine indique les changements apportés à son texte. Ils ne sont appliqués que si vous appuyez sur **Modifier**. **Laisser ainsi** conserve le texte actuel. Une correction qui ne concerne que le brouillon n’affiche pas cette option.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez avec vos propres mots ce que la routine doit faire et votre Machine s’occupe du reste.

Les utilisateurs avancés peuvent aussi faire exécuter leurs propres commandes sur leur Machine. Choisissez **Avancé : étapes de script** dans le menu ⋯. **Modifier** affiche les étapes uniquement si la routine en contient. **Récupérer les données** exécute d’abord une commande, dans le dossier indiqué (votre dossier personnel si le champ est vide), pendant la durée maximale indiquée en secondes. Le résultat de la commande est transmis à l’exécution. Si aucune consigne n’est indiquée, ce résultat est celui de la routine.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous prévient une fois et attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent quand tout fonctionne à nouveau. Une routine mise en pause reste en pause.

Les interruptions temporaires, les limites d’utilisation, les délais d’attente du navigateur et **Rien de nouveau** ne suspendent pas une routine. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine avec une erreur, le résultat indique **N’a pas marché** et affiche le message de la vérification. Une commande Récupérer les données qui échoue affiche le même message.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script sont les vôtres et ne sont définies que dans votre tableau de bord. Un test et **Essayer** exécutent aussi Récupérer les données et vous l’indiquent. Ils n’envoient et n’enregistrent toujours rien. Une routine n’envoie jamais rien : une étape de script doit donc uniquement lire.

## Depuis vos tâches OpenClaw

Si vous avez déjà créé des tâches programmées dans OpenClaw, votre Machine les lit sans jamais les modifier et vous propose celles qui conviennent sous **Suggérée**. Chacune ayant été exécutée une fois, vous pouvez consulter un vrai résultat.

La routine conserve vos corrections et ignore ce qu’elle a envoyé ou publié. Si une tâche a exécuté un script ou lu des données récupérées par un script, celui-ci est ajouté comme étape Récupérer les données. **Ajouter** la transforme en routine. **Non merci** signifie que cette tâche ne vous sera plus proposée. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt dans Tâches, sous forme de proposition de tâche récurrente.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment** dans son menu ⋯ permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute maintenant avec son texte actuel pour afficher des résultats plus récents, par exemple après un week-end calme. Elle se contente de lire, s’exécute une fois par appui et remplace l’ancien résultat par le nouveau.

Si le chat d’une tâche a créé une telle tâche OpenClaw auparavant, elle apparaît aussi sous **Suggérée**, avec un lien vers la tâche concernée. **Ajouter** désactive alors l’ancienne tâche en même temps, pour éviter une double exécution.

Trois autres suggestions au maximum peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne la désactive que si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et vous les propose sous **Suggérée**, même sans OpenClaw. Elle repère notamment :

- la même demande au moins trois fois de suite, comme « récapitule les tickets d’assistance ouverts » chaque lundi ;
- un e-mail envoyé régulièrement, comme un rapport hebdomadaire à votre équipe ;
- les newsletters et les e-mails d’actualités qui arrivent chaque semaine ;
- un canal Slack actif dans lequel d’autres personnes écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme les messages de l’école ou des activités des enfants à votre partenaire. Un récap hebdomadaire lui évite de recevoir chaque message séparément ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour vous montrer un vrai résultat. Pensez à un récap d’équipe, un brief avant un appel hebdomadaire, un récap de l’assistance ou du développement, un suivi de vos chiffres ou un récap des newsletters que vous recevez.

La routine ne suggère que ce qui vous est propre et clairement utile : un récap d’actualités ne concerne que vos propres newsletters, jamais un récap générique. Si rien ne convient, aucune suggestion n’est proposée.

Elle vérifie au plus une fois par jour et propose au plus une nouvelle suggestion par semaine, sans notification. **Non merci** signifie que la suggestion ne réapparaîtra pas. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, afin que Travail et Personnel ne soient pas mélangés. Tout reste sur votre Machine. Une tâche que vous fermez régulièrement donne plutôt lieu à une proposition de tâche récurrente.

## Routines et tâches récurrentes

Tout dépend de la personne qui effectue le travail. Si c’est vous, une [tâche récurrente](recurring.md) revient à intervalles réguliers. Si c’est votre Machine, il s’agit d’une routine, même si vous devez encore approuver son brouillon. Quand vous le demandez dans un chat, la routine choisit la bonne option. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles ventes sont au point mort ».
