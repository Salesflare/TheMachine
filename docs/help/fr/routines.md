---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue toute seule à intervalles réguliers, comme le récap du lundi sur vos affaires en cours. Elle se contente de lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: e1300bc2603b37e8
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis décrivez en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, fais le point sur mes affaires en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Appuyez ensuite sur **Ajouter**.

Si vous ne précisez pas d’heure, la routine s’exécute à 8 h. L’heure correspond à celle de votre Machine. À sa première exécution, elle reçoit un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant que vous la conserviez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la fait suivre son rythme, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## En demander une dans un chat

Dans le chat d’une tâche, dans votre chat avec The Machine ou dans [Discussion](talk-live.md), demandez simplement : « on peut refaire ça chaque semaine ? », « surveille ça », « fais ça chaque premier lundi jusqu’au 15 juin ». Elle est activée immédiatement, sans test. Le chat affiche son nom, son rythme et la prochaine exécution, avec **Ouvrir** et **Modifier**.

Une routine demandée pour une tâche s’appuie sur celle-ci : à chaque exécution, elle lit le résultat de la tâche et voit à qui vous avez déjà écrit, pour éviter d’envoyer deux fois le même message. La tâche indique « Se répète chaque mercredi », même une fois terminée. Appuyez dessus pour ouvrir la routine.

Si une exécution doit préparer des messages, jusqu’à trois messages sont réunis dans une seule tâche, prêts à être lus et **Envoyer**. Rien n’est envoyé automatiquement. Un résultat sans message vous est transmis sous forme de notification. Si la routine ne trouve rien de nouveau, elle ne vous dérange pas.

Posez vos questions de la même manière : « qu’est-ce que tu fais pour moi chaque semaine ? », « passe ça à 9 h », « mets-la en pause », « lance-la maintenant », « arrête de répéter ». Quand une réponse indique qu’une tâche est planifiée, c’est bien le cas : The Machine vérifie la réponse par rapport à vos routines avant de vous l’afficher.

## Quand quelque chose se produit

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », indiquez ce qui se passe, ajoutez une virgule, puis précisez quoi faire : « chaque fois qu’un client signale un bug, cherche les signalements existants dans GitHub et prépare une réponse ». Vous pouvez ajouter une condition avec « uniquement si » : « chaque fois que je reçois une facture, uniquement si elle dépasse 1 000, ajoute-la à ma feuille de calcul ».

Le test est un **Tester sur l’historique** : il liste les messages des 14 derniers jours qui auraient déclenché la routine, sans rien exécuter. Dans une boîte de réception très active, il vérifie les quelques centaines de messages les plus récents et indique jusqu’où il a pu remonter. Si vos messages commencent plus récemment, par exemple si vous venez de connecter une boîte mail, il indique à partir de quand. **Tester sur l’historique** sur sa carte relance le test. La carte indique **Quand** et ce qui se passe, au lieu d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le dernier message trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a ignoré. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** la lance sur un autre message.

Pour lancer une compétence de cette façon, choisissez **Exécuter quand…** sur celle-ci dans Apprentissage > Compétences. La carte porte le nom de la compétence.

La routine examine les e-mails et les chats, sauf si vos mots indiquent un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour surveiller uniquement ces messages. Précisez une entreprise, Travail ou Personnel pour rester dans cet espace.

Elle examine uniquement les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, les messages ajoutés lors de la première synchronisation d’un compte nouvellement connecté, vos propres messages, ni tout contenu créé par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et n’utilise que ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme ceux de n’importe quelle routine.

Les vérifications simples ont lieu d’abord : le type de message, son expéditeur et son espace. Un petit modèle d’IA ne lit les nouveaux messages que si vos instructions nécessitent une interprétation, par exemple « signale un bug ». Il les examine par lots et avec une limite quotidienne, pour limiter les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déclenché une autre ne peut pas en déclencher de nouvelle pendant 12 heures. Un message privé Slack compte comme une conversation, tandis qu’un canal est divisé par fils de discussion. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle examine.

Si une exécution est toujours en attente, elle inclut les nouveaux messages reçus dans la conversation. Quand des messages arrivent dans plusieurs conversations à la fois, chacune déclenche sa propre exécution, l’une après l’autre.

La carte indique le nombre d’exécutions lancées par jour : jusqu’à 50, sauf si vous choisissez un autre nombre. Dans **Changer le moment**, vous pouvez choisir le nombre d’exécutions par jour : 20, 50, 100 ou aucune limite. Une fois le nombre d’exécutions quotidiennes atteint, la carte indique « En pause pour aujourd’hui » et compte les messages ignorés. Augmentez la limite pour relancer la routine immédiatement.

Même avec l’option « Aucune limite », la limite quotidienne de messages vérifiés par le petit modèle et votre budget d’utilisation restent en vigueur. Chaque routine a aussi son propre budget d’utilisation quotidien. Une fois celui-ci épuisé, elle est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme aux instructions « chaque fois que… », et inversement. **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine repart à partir des prochains messages reçus.

## Modèles

Dans **Modèles**, au bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche ses instructions comme celles de n’importe quelle routine. **Modifier** permet de changer ses instructions ou son nom.

Sur une nouvelle Machine, certains modèles sont peut-être déjà activés : Anniversaires, Abonnements et essais, et Découvertes. Chacun s’active tout seul quand les informations nécessaires sont disponibles : un anniversaire connu, des prélèvements dans vos anciens e-mails, ou un sujet à rechercher et une IA capable de faire des recherches sur le Web.

La carte indique **The Machine l’a activée pour vous** et sa première tâche propose **Désactiver**. Un modèle que vous avez déjà eu, mis en pause ou arrêté ne se réactive jamais automatiquement.

Si GitHub ou Stripe est connecté, la liste commence par un exemple de routine déclenchée par un événement :

- « Chaque fois qu’une vérification échoue sur main dans GitHub, explique-moi ce qui n’a pas marché et pourquoi »
- « Chaque fois qu’un paiement Stripe échoue, rédige un e-mail aimable au client »

**Ajouter** affiche d’abord le test sur l’historique. **Ajouter** dans ce test active ensuite la routine. Les informations qu’elle vous transmet figurent sur sa carte et dans une notification. Un brouillon vous attend dans une tâche. L’exemple disparaît dès qu’une de vos routines s’exécute sur ce service.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçues et ce que la routine ferait, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même manière si vous avez déplacé manuellement au moins 5 e-mails vers le spam en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que le modèle ne vous sera plus proposé. Il en va de même pour un modèle que vous avez déjà eu.

**Tri des newsletters** crée une tâche par espace, professionnel et personnel, avec les newsletters reçues la veille. Pour chacune, choisissez **Garder** ou **Se désabonner**. Le désabonnement utilise le lien de désabonnement en un clic de la liste, ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Vous devez vous occuper vous-même d’une connexion, d’un captcha ou des options sur la page : la ligne indique pourquoi, avec **Ouvrir la page de désabonnement**.

Vous voulez simplement qu’une liste ne crée pas de tâches, tout en continuant à recevoir ses e-mails ? Dans le chat d’un de ces e-mails, dites : « Aucun e-mail de cette liste ne nécessite de tâche ».

Les reçus, les commandes et les avis de paiement sont ignorés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, sa ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Pour chacun, choisissez **Spam** ou **Pas du spam**. Outlook déplace les spams dans Courrier indésirable et Gmail les signale comme spam. La routine vérifie les messages toutes les heures, donc les spams sont généralement repérés avant que vous ne les voyiez. Les nouveaux spams s’ajoutent à la même tâche tant qu’elle est ouverte.

Si Gmail est connecté en lecture seule, comme sur une Machine hébergée, il est impossible d’y déplacer un e-mail vers le spam. Dans ce cas, **Spam** fournit un lien pour le signaler dans Gmail, et The Machine mémorise que l’expéditeur est un spammeur. Si aucun compte e-mail n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur auteur, et jamais au groupe.

On ne vous demande plus quoi faire dans cette boîte mail pour un expéditeur que vous avez marqué **Pas du spam**. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte mail, vous écrit à nouveau, son message apparaît dans la prochaine tâche avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un appui suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont examinés à nouveau à chaque fois. Les messages que vous avez déplacés vous-même vers le spam l’aident aussi à repérer les e-mails similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Discussion](talk-live.md). Appuyez sur l’expéditeur pour lire l’e-mail d’abord : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant que ses images se chargent. Depuis Tri du spam, les images provenant du Web ne se chargent pas, donc l’expéditeur ne peut pas voir que vous l’avez ouverte.

On ne vous demande plus quoi faire pour les expéditeurs auxquels vous avez déjà répondu. Une journée sans newsletter ni spam ne crée aucune tâche, et ces tâches ne déclenchent jamais de notification.

Une fois tous les expéditeurs traités, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour les quelques articles de newsletter qui méritent votre attention et les regroupe dans une tâche. Une phrase explique pourquoi chaque article vous intéresse. Appuyez dessus pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. Seules les newsletters sont incluses : jamais les e-mails de personnes, les reçus, les expéditeurs dont vous vous êtes désabonné ou les messages que vous avez déjà lus. Si aucun article ne se démarque, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse à partir des e-mails que vous ouvrez, que vous étoilez ou que vous archivez sans les lire, ainsi que des choix **Plus comme ça** et **Moins comme ça** sur chaque article. Les sujets qu’elle sélectionne figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez les vôtres. Les sujets en pointillés ont été appris par la routine. Un nouveau récap remplace celui qui est ouvert. Aucune notification n’est envoyée.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une question courte à votre IA à leur sujet, avec une limite quotidienne pour limiter les coûts. **Changer le moment** permet de définir l’heure. Dès que vous modifiez les instructions, la routine fonctionne comme n’importe quelle autre et suit vos instructions.

**Anniversaires** crée une tâche pour chaque personne proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche contient un court message de vœux rédigé dans le canal que vous utilisez habituellement pour lui parler, par exemple son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Le message n’est envoyé que si vous l’envoyez. Aucun anniversaire aujourd’hui ? Aucune tâche.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucun anniversaire n’est encore enregistré dans ces sources, le résultat indique **Aucune information d’anniversaire pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. Elle indique combien d’anniversaires ont été trouvés et lesquels correspondent à des personnes dans votre Graph, d’après leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et listés.

Seul **Enregistrer** les ajoute, sur la page de chaque personne : son anniversaire et sa photo de profil Facebook si elle n’a pas encore de photo. L’anniversaire ou la photo que vous ajoutez restera en place, et une photo déjà présente ne sera jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne lit plus la page toute seule : **Importer à nouveau** dans la tâche permet de le faire. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptabilisés, et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après avoir appuyé sur Enregistrer : chacun avec son nom et son anniversaire, sans jamais les partager avec un Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou qui figuraient dans une personne que vous avez supprimée définitivement, sont ignorées. Les rappels d’anniversaire concernent toujours uniquement les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime précisément ces personnes, même après **Importer à nouveau**.

**Abonnements et essais** lit vos reçus, factures et avis de renouvellement une fois par mois, puis regroupe vos abonnements dans une tâche : le coût de chacun, sa prochaine date de facturation et un indicateur si un essai se termine ou si le prix augmente. Seuls les abonnements que la routine a identifiés avec certitude sont listés. Si elle n’en trouve aucun, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. La routine ne vous repose pas la question pour un abonnement conservé, sauf si son prix change. **Résilier** fournit la page de résiliation ou un brouillon pour demander la résiliation. Le message est envoyé uniquement si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour si un essai ou un renouvellement sera facturé dans les 7 jours et crée une tâche dans ce cas.

Pour effectuer une action sur le site du service, comme passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine le fait dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de reprendre contact avec une personne proche, mais uniquement s’il y a une vraie raison. Sur la carte, choisissez les personnes concernées dans une courte liste de contacts avec qui vous écrivez vous-même dans les deux sens depuis plusieurs mois. Vous pouvez aussi appuyer sur **Quelqu’un d’autre** pour chercher une autre personne de votre Graph par nom ou adresse. Entrée ajoute le premier résultat, Échap ferme la liste. Les contacts professionnels et les collègues n’y figurent pas. Supprimez une personne avec ×.

La routine ne vous relance que si vous n’avez pas parlé à cette personne depuis bien plus longtemps que d’habitude et s’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, la routine la vérifie à nouveau juste après cette date, en tenant compte des messages les plus récents. La tâche indique la raison et contient un court message rédigé dans le canal que vous utilisez habituellement avec cette personne, dans sa langue. Il est envoyé uniquement si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux relances par semaine, une par personne et par mois, et aucune à une personne avec qui vous avez parlé récemment. **Pas nécessaire** sur une relance signifie que la routine attend plus longtemps avant de vous relancer pour cette personne, et encore plus longtemps à chaque fois.

Elle n’envoie jamais de notification et reste dans l’espace Personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des activités professionnelles (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait lié au travail), et rédige ses messages dans une conversation hors travail si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Effectuez la recherche avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Si vous le souhaitez, ajoutez des filtres avec vos propres mots, par exemple « moins de 300, dans un rayon de 30 km, sans “pour pièces” ». Chaque recherche constitue une routine à part. Ajoutez-en une nouvelle pour lancer une autre recherche.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots à exclure sont d’abord vérifiés par du code classique.

Chaque nouvelle annonce qui passe ces filtres est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les bonnes annonces sont réunies dans une tâche, avec pour chacune une photo, un titre, un prix et une évaluation en une ligne. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en tête de liste, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille en crée une nouvelle. Une exécution sans bonne annonce ne change rien.

La routine reste simple et peu coûteuse : une seule lecture des résultats de recherche par exécution, 6 annonces ouvertes au maximum avec une pause entre chacune, et 40 annonces vérifiées par jour au maximum pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question posée à votre IA, avec une photo. La première exécution vérifie les annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes ne rapportent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification antirobot ou bloque la lecture, une tâche vous l’indique, avec **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez la vérification vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne passe jamais de vérification à votre place. Elle ne contacte jamais un vendeur, ne fait pas d’offre et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet de changer l’adresse ou les filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande de boutiques en ligne dans vos e-mails et repère les achats répétés, comme le café, la nourriture pour animaux ou les vitamines. Quand il est probablement temps d’en racheter, la routine crée une tâche indiquant l’article, la boutique, le dernier prix payé et la date de votre dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut vérifier qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même article, à un rythme régulier. Un achat ponctuel ou un délai inhabituel ne crée donc aucune tâche. Pour le moment, la routine lit les commandes des boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, en posant une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez à nouveau l’article, la tâche ouverte est fermée.

**Relier les points** lit chaque semaine vos fils de discussion récents côte à côte pour repérer des sujets qui ne se révèlent que lorsque plusieurs fils sont rapprochés. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages rapprochés et contient un brouillon ou un plan prêt à l’emploi. Les espaces Travail et Personnel ne sont jamais mélangés. Elle ne crée aucune tâche si le lien est incertain, si une date est déjà passée ou si une tâche couvre déjà le sujet. Les fils rapprochés une fois ne le sont plus. Si rien de clair n’est trouvé dans la semaine, la routine indique **Rien de nouveau**.

Elle ne lit chaque fil qu’une fois, puis le relit uniquement à la réception d’un nouveau message. Votre IA ne traite donc que quelques courtes questions par semaine. **Lancer maintenant** lance la routine immédiatement. **Essayer** dans **Modifier** montre ce qu’elle ferait, sans créer de tâches.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens, dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres), y compris entre eux : un message WhatsApp peut modifier le sens d’un e-mail envoyé des mois plus tôt. Les espaces Travail et Personnel ne sont jamais comparés. Cette fonctionnalité n’est pas encore disponible pour tout le monde. Elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée pourrait lever les objections d’un acheteur, une recommandation pourrait répondre à un nouveau besoin, ou une décision que vous avez expliquée pourrait s’appuyer sur une hypothèse désormais fausse.

Une tâche explique clairement le changement et indique à quoi il se rapporte, par exemple « Acme indique maintenant que l’exportation est disponible. Dans son e-mail de mars, elle disait qu’elle manquait » ou « votre message WhatsApp de mars ». Elle contient les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les suivis, les anniversaires et les newsletters ne créent aucune tâche. **Pas nécessaire** exclut le fil précédent, même si une autre mise à jour arrive. La routine vérifie un échantillon et crée au maximum quatre tâches par semaine. Elle peut donc manquer certains rapprochements. **Arrêter** met fin aux vérifications.

**Découvertes** cherche chaque semaine sur le Web des informations qui pourraient changer ce que vous faites : une subvention ou une échéance liée à votre travail, une règle qui touche un projet, ou un meilleur outil pour résoudre un problème mentionné dans vos tâches. La recherche s’appuie sur vos projets, les tâches restées ouvertes plusieurs jours, ce que la routine a appris à votre sujet et les sujets de votre récap. Il est fréquent qu’elle ne trouve rien. Dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont examinés séparément. Chaque découverte devient une tâche discrète dans l’espace correspondant, avec une courte explication et des liens vers ses sources. La routine ne recherche jamais deux fois le même sujet dans la semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’aide à affiner ses résultats. Deux découvertes sur le même sujet l’arrêtent. **Faire** sur une découverte permet uniquement de lire et de rédiger. Il faut votre accord pour s’inscrire ou envoyer un message.

Les recherches envoient uniquement des mots en anglais courant, des mots de vos sujets de récap, ainsi que l’année en cours ou la suivante, par exemple « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, numéros et adresses. Les instructions modifiées influencent les recherches, mais la routine continue à utiliser son propre code. Elles ne changent jamais les informations qu’une recherche peut transmettre.

Les recherches passent par le service de recherche Web déjà configuré sur votre Machine : votre session ChatGPT ou Claude, ou un fournisseur de recherche configuré dans OpenClaw, si vous en avez un. Chaque exécution est limitée en nombre de recherches et en utilisation de l’IA, et s’arrête quand la limite est atteinte.

L’IA incluse et une clé d’API ne permettent pas de faire des recherches pour cette routine. Dans ce cas, rien n’est recherché, aucune IA n’est utilisée et le résultat indique comment activer la recherche.

Tant que la routine d’un modèle conserve les instructions du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait d’IA. Par exemple, Tri du spam commence par lister en code les nouveaux messages d’expéditeurs inconnus et ne pose une courte question à votre IA que s’il y en a. Garder le contact ne pose une question qu’au sujet d’une ou deux personnes sélectionnées. Dès que vous modifiez les instructions, la routine fonctionne comme n’importe quelle autre et suit vos instructions.

Tri des newsletters et Tri du spam continuent à créer la même tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et un brouillon au maximum, et non une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit les instructions du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit les informations nécessaires, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat compte comme un échec, jamais comme une exécution réussie.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient pas de message, n’y répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans vos contenus ou dans une recherche, des adresses de pages ordinaires et des sites connus, mais jamais une adresse fabriquée pour transmettre ce qu’elles ont lu. Seul un modèle peut modifier vos e-mails, et uniquement ce que vous confirmez dans sa tâche.

Quand une routine doit publier ou envoyer un message, elle effectue toutes les étapes jusqu’à cette action et affiche le brouillon, par exemple **Publication sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche, à approuver. Un test affiche uniquement le brouillon.

Son nom indique de quoi elle parle et où le contenu est destiné. **Depuis votre routine**, juste en dessous, permet d’ouvrir la routine. Son bouton décrit l’étape, par exemple **Préparer une publication** : il prépare le contenu sans rien publier. Vous pouvez publier le résultat directement. Si The Machine ne peut pas le publier à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche apparaît dans l’espace du compte qui servira à envoyer le contenu, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une exécution peut suivre les [compétences](skills.md) activées, en fonction du travail de la routine. Seules les compétences pertinentes sont lues en entier. Le résultat les liste sous **Utilisé :**. Une compétence ne fait jamais envoyer de message ni modifier quoi que ce soit à une routine.

Vos routines figurent sous **Vos routines**, après les suggestions. Un long résultat est replié pour afficher un aperçu. **Afficher plus**, ou un appui sur l’aperçu, permet de le développer.

Chaque exécution tient compte du dernier résultat pour pouvoir indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une procédure pour automatiser les étapes de lecture qui restent identiques, comme les e-mails ou les changements GitHub à examiner. Les exécutions suivantes commencent par suivre cette procédure en code classique. L’IA se contente de sélectionner ce qui compte et de le rédiger, en utilisant moins de jetons. Une procédure se contente de lire. Si elle ne fonctionne plus, la routine s’exécute toute seule et la corrige. La procédure apparaît sous **Avancé : étapes de script**, dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente s’exécute, une seule fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Une routine démarre environ une minute après l’heure prévue. Si deux routines doivent démarrer en même temps, elles s’exécutent l’une après l’autre. Comme tous les processus en arrière-plan, elles attendent si le solde d’utilisation de votre forfait d’IA est faible.

Sur un petit ordinateur avec OpenClaw, une routine peut attendre la fin de la vérification de vos messages, jusqu’à une demi-heure.

**Lancer maintenant** lance la routine immédiatement, avant les exécutions planifiées. Le résultat apparaît sur sa carte dès qu’il est prêt. Si une exécution est bloquée ou ne peut pas démarrer ce jour-là, elle est indiquée comme ayant échoué, et la prochaine exécution réessaie.

Si une exécution est interrompue par un redémarrage, une perte de connexion ou un service d’IA trop occupé, votre Machine réessaie le même jour : après 1, 10, 30 et 120 minutes, puis dès que votre forfait d’IA le permet. La carte indique l’heure de la prochaine tentative. Cela compte toujours comme l’unique exécution de la journée : vous ne recevez jamais deux résultats. Vous ne voulez pas attendre ? Appuyez sur **Lancer maintenant**.

Si l’exécution échoue encore ou que la journée est terminée, la carte indique pourquoi. **Lancer maintenant** relance la routine une fois de plus. Pour une routine déclenchée par un événement, choisissez **Relancer**.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et ses instructions. Son rythme et les résultats obtenus restent inchangés. **Changer le moment** permet de choisir un nouveau rythme en langage courant, par exemple « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi appuyer sur Échap ou cliquer à l’extérieur pour annuler.

Dans **Modifier**, **Essayer** lance une fois la routine avec les nouvelles instructions et affiche le résultat. Elle ne change pas tant que vous n’appuyez pas sur **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous appuyiez sur **Reprendre** sur la carte. Les routines en pause figurent sous **En pause**, après vos routines. Rien de ce qui aurait dû se passer pendant la pause ne sera exécuté ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Quand vous choisissez **Demander des modifications** dans la tâche d’une routine, ou que vous écrivez dans son chat, et que votre demande concerne toutes les exécutions, comme « n’utilise jamais d’émoji », la tâche propose **Modifier aussi la routine**, dans la tâche et dans son chat, sous la réponse. La routine affiche les changements apportés à ses instructions. Elle n’est modifiée que si vous appuyez sur **Modifier**. **Laisser ainsi** la laisse inchangée. Une correction qui ne concerne que le brouillon n’est pas proposée.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez simplement avec vos propres mots ce que la routine doit faire et votre Machine s’occupe du reste.

Les utilisateurs avancés peuvent aussi faire exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** n’affiche les commandes que si la routine en contient. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si le champ est vide), pendant la durée indiquée, au maximum. Le résultat de la commande est transmis à l’exécution. Si aucune instruction n’est donnée, le résultat de la commande devient le résultat de la routine.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous le signale une fois et attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprendront quand la configuration fonctionnera de nouveau. Une routine que vous avez mise en pause le reste.

Les interruptions temporaires, les limites d’utilisation, les délais d’attente du navigateur et **Rien de nouveau** ne mettent pas une routine en pause. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat après l’exécution. Si elle se termine avec une erreur, le résultat indique **N’a pas marché** et affiche le message de vérification. Une commande Récupérer les données qui échoue produit le même résultat.

Chaque commande tient sur une ligne et s’exécute sans interpréteur de commandes : pas de tubes ni de variables. Les étapes de script vous appartiennent et se configurent uniquement sur votre tableau de bord. Un test et **Essayer** exécutent aussi la commande Récupérer les données et l’indiquent. Ils n’envoient et n’enregistrent toujours rien. Une routine n’envoie jamais de contenu. Une étape de script doit donc uniquement lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier et vous propose celles qui peuvent devenir des routines, sous **Suggérée**. Chacune ayant déjà été exécutée une fois, vous pouvez voir un résultat concret.

La routine conserve vos corrections, mais ignore le contenu envoyé ou publié. Si une tâche exécutait un script ou lisait les résultats d’un script, elle les reprend sous Récupérer les données. **Ajouter** transforme la tâche en routine. **Non merci** empêche de vous proposer à nouveau cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt dans Tâches sous forme de tâche récurrente.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine à l’aide de **Modifier** et **Changer le moment** dans son menu ⋯. **Relancer** l’exécute avec ses instructions actuelles pour obtenir des résultats plus récents, par exemple après un week-end calme. Elle se contente de lire, ne s’exécute qu’une fois par appui et son nouveau résultat remplace l’ancien.

Si le chat d’une tâche avait créé une telle tâche OpenClaw, elle apparaît aussi sous **Suggérée**, avec un lien vers cette tâche. En appuyant sur **Ajouter**, l’ancienne tâche est désactivée immédiatement, pour éviter qu’elle ne s’exécute deux fois.

Jusqu’à trois autres suggestions peuvent être en attente. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?** Elle ne la désactive que si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches activées.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et vous les propose sous **Suggérée**, même sans OpenClaw. Elle recherche :

- la même demande répétée au moins trois fois de suite, comme « fais le point sur les tickets de support ouverts » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails de mise à jour qui arrivent chaque semaine ;
- un canal Slack actif dans lequel d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un par un à la même personne, par exemple les e-mails de l’école et du club à votre partenaire : un récap hebdomadaire lui évite de les transférer ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce que la routine a repéré, par exemple « Demande répétée 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a déjà été exécutée une fois, ce qui vous permet de voir un résultat concret. Pensez à un récap d’équipe, à un résumé avant un appel hebdomadaire, à un récap du support ou du développement, au suivi de vos chiffres ou à un récap des newsletters que vous recevez.

Elle ne propose que les routines qui vous sont propres et clairement utiles : un récap de l’actualité, par exemple, porte uniquement sur vos propres newsletters, jamais sur l’actualité générale. Si rien ne convient, aucune suggestion n’est proposée.

La routine ne fait cette vérification qu’une fois par jour au maximum et propose au plus une nouvelle suggestion par semaine, sans notification. **Non merci** empêche de vous proposer à nouveau cette suggestion. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés. Les espaces Travail et Personnel ne sont donc pas mélangés. Tout reste sur votre Machine. Une tâche que vous terminez régulièrement est plutôt proposée sous forme de tâche récurrente.

## Routines et tâches récurrentes

Tout dépend de qui s’occupe du travail à chaque fois. Si c’est vous, une [tâche récurrente](recurring.md) vous la rappelle. Si c’est votre Machine, créez une routine, même si vous devez encore approuver son brouillon. Si vous le demandez dans un chat, elle choisit l’option adaptée. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles affaires n’avancent plus ».
