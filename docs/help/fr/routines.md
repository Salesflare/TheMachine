---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme un récap de vos affaires en cours chaque lundi. Elle se contente de lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 5748955876c052a3
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis indiquez en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, résume mes affaires en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans horaire précis, elle s’exécute à 8 h. Elle suit l’horloge de votre Machine. Son premier résultat lui donne un nom court.

**Ajouter** commence par un test, pour vous montrer le résultat avant de la conserver. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la programme selon le rythme choisi, **Modifier** vous permet d’essayer d’autres termes ou un nouveau nom, et **Annuler** la supprime.

## Quand un événement se produit

Une routine peut aussi se déclencher à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et ce qu’il faut faire : « chaque fois qu’un client signale un bug, vérifie sur GitHub si des signalements existent déjà et prépare une réponse ». Ajoutez une condition avec « uniquement si » : « chaque fois qu’une facture arrive, uniquement si elle dépasse 1 000, ajoute-la à mon tableau ».

Le test s’appelle **Tester sur l’historique** : il liste les messages des 14 derniers jours qui l’auraient déclenchée, sans rien exécuter. Dans une boîte de réception très active, elle vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a remonté. Si vos messages ne commencent que plus tard, par exemple pour une boîte récemment connectée, elle indique à partir de quand. L’option **Tester sur l’historique** sur sa carte relance le test. Sa carte indique **Quand** et ce qui se passe, à la place d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, ainsi que ce qu’elle a lu et écarté. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** utilise un autre message.

Pour exécuter une compétence de cette façon, choisissez **Exécuter quand…** dans Learning > Skills. La carte de la routine indique le nom de la compétence.

Elle examine les e-mails et les chats, sauf si vos termes précisent un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« n’importe qui chez acme.com ») pour surveiller uniquement ces messages. Précisez une entreprise, Work ou Personal pour vous limiter à cette zone.

Elle ne regarde que les messages reçus après l’ajout ou la reprise de la routine. Elle ne s’exécute jamais sur l’historique importé, les premiers messages récupérés à la connexion d’un nouveau compte, vos propres messages ni ceux créés par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans la zone des messages qui l’ont déclenchée : elle ne lit que les messages de cette zone et n’utilise que ce que The Machine y a appris. Comme pour toute routine, ses brouillons vous attendent dans une tâche.

Les vérifications simples passent d’abord : le type de message, son expéditeur et sa zone. Ce n’est que lorsque vos termes nécessitent une interprétation, comme « signale un bug », qu’un petit modèle d’IA lit les nouveaux messages, par lots et dans la limite d’un quota journalier, pour limiter les coûts.

Les messages d’une même conversation ne déclenchent qu’une seule exécution, et une conversation qui en a déclenché une autre ne peut pas en déclencher avant 12 heures. Un message privé Slack compte comme une conversation ; pour un canal, chaque fil compte comme une conversation. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle lit. Si une exécution est toujours en attente, elle inclut les nouveaux messages.

Sa carte indique le nombre d’exécutions par jour : jusqu’à 50, sauf si vous choisissez un autre nombre. L’option **Changer le moment** propose les limites suivantes : 20, 50, 100 ou Aucune limite. Une fois la limite journalière atteinte, la carte indique **En pause** pour aujourd’hui et compte les messages écartés. Relever la limite relance la routine immédiatement.

Avec l’option Aucune limite, le quota journalier de messages vérifiés par le petit modèle et votre budget d’utilisation s’appliquent toujours. Chaque routine a également son propre budget d’utilisation journalier : une fois celui-ci épuisé, elle est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme aux termes « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine redémarre à la réception du prochain message.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prédéfinie. Elle s’exécute tout de suite, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche ses termes, comme pour toute routine. **Modifier** permet de les changer, ainsi que son nom.

Quand de nombreuses newsletters arrivent et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien sont arrivées et ce que la routine ferait, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement vers le spam en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. **Non merci** signifie que la routine ne sera plus proposée. C’est également le cas d’un modèle que vous aviez déjà utilisé.

**Tri des newsletters** crée une tâche par zone (travail et personnel) contenant les newsletters reçues la veille. Pour chacune, choisissez **Garder** ou **Se désabonner**. La désinscription utilise le lien de désabonnement en un clic de la liste, ou l’e-mail de désabonnement envoyé depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne depuis la page de la liste, dans son propre navigateur. Si la page demande une connexion, un captcha ou des choix, vous devrez vous en charger : la ligne en indique la raison, avec **Ouvrir la page de désabonnement**.

Vous voulez simplement qu’une liste ne génère aucune tâche, tout en gardant ses e-mails ? Dans le chat de l’un de ses messages, dites : « Aucun message de cette liste ne nécessite de tâche. »

Les reçus, les commandes et les avis de paiement sont exclus. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont répertoriés sous le nom de leur auteur. Vous n’êtes jamais désabonné du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par zone avec les e-mails d’expéditeurs inconnus qui semblent être du spam. Pour chacun, choisissez **Spam** ou **Pas du spam**. Outlook déplace les spams vers le courrier indésirable et Gmail les signale comme spam. La routine vérifie les messages toutes les heures : les spams sont généralement repérés avant que vous ne les voyiez. Les nouveaux spams s’ajoutent à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails vers le spam. Dans ce cas, **Spam** fournit un lien pour les signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

Vous ne serez plus interrogé au sujet d’un expéditeur pour lequel vous avez choisi **Pas du spam** dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, depuis la tâche ou votre boîte de réception, parvient de nouveau jusqu’à cette boîte, il apparaît dans la prochaine tâche avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un seul clic suffit à confirmer.

L’option **Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les messages que vous avez vous-même déplacés vers le spam aident aussi la routine à repérer les e-mails similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Talk](talk-live.md). Touchez un expéditeur pour lire l’e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, les images provenant du Web ne se chargent pas, pour que l’expéditeur ne puisse pas savoir que vous avez ouvert le message.

Vous ne serez plus interrogé au sujet des expéditeurs pour lesquels vous avez déjà fait un choix. Si aucun spam ou aucune newsletter n’arrive pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois votre choix fait pour chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour les quelques articles de newsletter qui valent votre temps et les rassemble dans une seule tâche. Pour chacun, une phrase explique pourquoi il vous intéresse. Touchez un article pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. La routine ne traite que les newsletters, jamais les e-mails de personnes, les reçus ou les messages d’expéditeurs dont vous vous êtes désabonné. Elle exclut aussi ce que vous avez déjà lu. Si rien ne ressort, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse à partir des messages que vous ouvrez, ajoutez aux favoris ou archivez sans les avoir lus, ainsi qu’avec les options **Plus comme ça** et **Moins comme ça** pour chaque article sélectionné. Les sujets qu’elle recherche figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Touchez × pour en supprimer un ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert et n’envoie jamais de notification.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, dans la limite d’un quota journalier, pour limiter les coûts. **Changer le moment** permet de définir l’heure. Si vous modifiez les termes, la routine s’exécute ensuite comme n’importe quelle autre, selon vos indications.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Pour chacune, un court message de vœux est rédigé dans le canal que vous utilisez habituellement, comme son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Il ne sera envoyé que lorsque vous l’enverrez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date intitulé Birthday sur une personne dans le Graph. Si aucun anniversaire n’est encore enregistré, le résultat indique **Aucune date d’anniversaire pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et la date d’anniversaire de chaque ami. Elle indique le nombre de résultats et les personnes associées à des contacts de votre Graph d’après leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seule l’option **Enregistrer** les conserve, sur la page de chaque personne : l’anniversaire et la photo de profil Facebook, si la personne n’a pas encore de photo. Un anniversaire ou une photo que vous avez définis reste inchangé, et une photo existante n’est jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne relit pas la page automatiquement. Pour le faire, utilisez **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Sinon, touchez **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans aucun Graph sont comptabilisés, avec quelques noms. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après l’enregistrement : chacun avec son nom et son anniversaire, sans jamais les partager avec un Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou qui ont été supprimées définitivement, sont ignorées. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

L’option **Annuler** dans la tâche supprime précisément ces personnes, même après **Importer à nouveau**.

**Abonnements et essais** lit une fois par mois vos reçus, factures et avis de renouvellement, puis rassemble vos abonnements dans une seule tâche : leur coût, la date du prochain prélèvement et un indicateur en cas de fin d’essai ou d’augmentation de prix. Seuls les abonnements identifiés avec certitude sont répertoriés. Si aucun n’est trouvé, aucune tâche n’est créée.

Pour chacun, choisissez **Garder** ou **Résilier**. Un abonnement conservé ne vous sera pas reproposé, sauf si son prix change. **Résilier** ouvre la page de résiliation ou prépare un message pour demander la résiliation. Le message ne partira que lorsque vous l’enverrez. Entre deux vérifications, la routine vérifie chaque jour et crée une tâche lorsqu’un essai ou un renouvellement sera facturé dans les 7 jours.

Pour effectuer l’opération sur le site, par exemple passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine s’en charge dans son navigateur, et toute opération qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de prendre des nouvelles d’un proche, uniquement s’il y a une vraie raison de le faire. Sur sa carte, choisissez les personnes dans une courte liste de contacts avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Vous pouvez aussi toucher **Quelqu’un d’autre** pour rechercher par nom ou adresse toute autre personne de votre Graph. Entrée ajoute le premier résultat et Échap ferme la liste. Les contacts professionnels et les collègues n’y figurent pas. Touchez × pour supprimer une personne.

La routine vous relance uniquement si vous n’avez pas échangé depuis bien plus longtemps que d’habitude et s’il y a quelque chose de précis à dire : une nouvelle partagée, y compris dans le récap de sa page, une promesse qui n’a pas été tenue ou un message auquel vous n’avez jamais répondu.

Les nouvelles qui concernent une date future, comme un déménagement le mois prochain, sont vérifiées de nouveau juste après cette date, avec les derniers messages échangés. La routine crée une seule tâche, qui indique la raison et contient un court message rédigé dans le canal que vous utilisez habituellement, dans la langue de la personne. Il ne sera envoyé que lorsque vous l’enverrez. Si vous n’avez rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux relances par semaine, une par personne et par mois, et aucune aux personnes avec qui vous avez échangé récemment. L’option **Pas nécessaire** sur une relance attend plus longtemps avant de vous proposer cette personne à nouveau. Le délai s’allonge à chaque fois.

Elle n’envoie jamais de notification et reste dans Personal : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des informations professionnelles (ce qui est arrivé dans vos comptes Work, ou une promesse ou un fait professionnel) et rédige les messages dans une conversation non professionnelle, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche sur le site avec les filtres souhaités, copiez l’adresse des résultats et collez-la après **Ajouter**. Vous pouvez ajouter des filtres avec vos propres termes, par exemple « moins de 300, dans un rayon de 30 km, pas “pour pièces” ». Chaque recherche constitue une routine à part. Ajoutez-en une autre pour lancer une autre recherche.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les termes à exclure sont d’abord vérifiés par du code simple.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue son état à partir de la photo et de la description, ainsi que le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une seule tâche, avec pour chacune une photo, un titre, un prix et une brève évaluation. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que cette tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme terminée pour que la prochaine trouvaille en crée une nouvelle. Une vérification sans résultat intéressant ne change rien.

La routine reste raisonnable et peu coûteuse : une seule lecture des résultats par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour sur l’ensemble de vos recherches. Chaque vérification pose une seule courte question à votre IA et inclut une photo. La première exécution vérifie les quelques annonces les plus récentes et considère les autres comme déjà vues. Les suivantes ne rapportent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un test anti-robot ou bloque la lecture, une tâche vous l’indique avec **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le test vous-même. La prochaine exécution relancera la lecture. The Machine ne se connecte jamais et ne résout jamais de test à votre place. Elle ne contacte jamais les vendeurs, ne fait pas d’offres et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet de changer l’adresse ou les filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les achats que vous faites régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Quand vous devriez bientôt en racheter, la routine crée une tâche avec l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité lorsque The Machine peut confirmer qu’il s’agit du bon produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même article à intervalles réguliers. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour le moment, la routine lit les boutiques qui utilisent Shopify. Votre IA lit uniquement les nouveaux e-mails de commande de ces boutiques, en posant une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez de nouveau l’article, la tâche ouverte est clôturée.

**Relier les points** compare chaque semaine vos conversations récentes pour repérer des informations professionnelles qui n’apparaissent qu’en rapprochant plusieurs fils. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages qu’elle rapproche et contient un brouillon ou un plan prêt à l’emploi. Elle ne mélange jamais Work et Personal. Si le lien est faible, si la date est passée ou si une tâche couvre déjà le sujet, aucune nouvelle tâche n’est créée. Les fils déjà rapprochés ne le sont pas une deuxième fois. Si rien de probant n’est trouvé dans la semaine, la routine indique **Rien de nouveau**.

La routine lit chaque fil une fois, puis le relit uniquement à l’arrivée d’un nouveau message. Une semaine d’utilisation ne coûte donc que quelques courtes questions à votre IA. **Lancer maintenant** lance une vérification immédiate. **Essayer** dans **Modifier** affiche les tâches qu’elle créerait, sans en créer.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens, dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres services), y compris entre services : un message WhatsApp peut changer le sens d’un e-mail envoyé plusieurs mois auparavant. Les messages Work et Personal ne sont jamais comparés. La routine n’est pas encore disponible pour tout le monde : elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut avoir levé une objection d’un acheteur, une recommandation peut répondre à un nouveau besoin ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

Une tâche indique clairement ce qui a changé et par rapport à quoi, par exemple « Acme annonce maintenant que l’export est disponible ; dans son e-mail de mars, il manquait » ou « votre message WhatsApp de mars ». Elle inclut les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les anniversaires, les newsletters et les messages de suivi ne créent aucune tâche. L’option **Pas nécessaire** écarte définitivement le fil précédent, même si une autre mise à jour arrive. La routine vérifie un échantillon et crée au maximum quatre tâches par semaine. Elle peut donc manquer une correspondance. **Arrêter** met fin aux vérifications.

**Découvertes** cherche sur le Web, une fois par semaine, des informations susceptibles de changer votre façon de travailler : une subvention ou une échéance liée à votre activité, une règle qui concerne un projet ou un meilleur outil pour un problème indiqué dans vos tâches. La routine se base sur vos projets, les tâches restées ouvertes plusieurs jours, ce qu’elle a appris à votre sujet et vos centres d’intérêt pour les récapitulatifs. Il est courant qu’elle ne trouve rien. Dans ce cas, aucune tâche n’est créée.

Work et Personal sont examinés séparément. Chaque trouvaille crée une tâche discrète dans la zone correspondante, avec une brève explication et des liens vers les sources. La routine ne recherche jamais deux fois la même chose dans une semaine et ne vous montre jamais deux fois la même page. L’option **Pas nécessaire**, accompagnée d’une raison, l’aide à affiner ses résultats. Deux trouvailles sur le même sujet mettent fin aux recherches sur celui-ci. **Faire** sur une trouvaille permet uniquement de lire et de rédiger. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots en anglais courant, des termes issus des sujets de vos récapitulatifs et l’année en cours ou l’année suivante, par exemple « small software firm innovation grant ». Tous les autres termes sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Modifier les termes oriente les recherches, mais celles-ci continuent d’utiliser leur propre code. Ces modifications ne changent jamais les informations envoyées lors d’une recherche.

Les recherches passent par le moteur de recherche Web déjà configuré sur votre Machine. Chaque exécution est limitée en nombre de recherches et en utilisation de l’IA, et s’arrête lorsqu’elle atteint cette limite.

Tant que la routine d’un modèle conserve les termes du modèle, elle utilise son propre code, sans consommer votre forfait IA (Tri du spam répertorie d’abord les nouveaux messages d’expéditeurs inconnus grâce au code, et ne pose une courte question à votre IA que si nécessaire ; Garder le contact ne porte que sur une ou deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Si vous modifiez les termes, la routine s’exécute ensuite comme n’importe quelle autre, selon vos indications.

Tri des newsletters et Tri du spam créent toujours la même tâche, avec un choix pour chaque e-mail. Si vous modifiez Anniversaires, le résultat est affiché avec au maximum un brouillon, et non une tâche par personne. Dans **Modifier**, **Revenir au modèle** rétablit les termes du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat dans la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec la raison) ou **N’a pas marché** (avec la raison). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les contenus lus ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse inventée pour transmettre ce qu’elles ont lu. Seul un modèle peut modifier des e-mails, et uniquement ce que vous confirmez dans sa tâche.

Si une routine doit publier un message ou un post, elle effectue tout ce qui précède cette étape et affiche le brouillon, par exemple **Publication à venir sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche pour que vous puissiez l’approuver. Un test affiche uniquement le brouillon.

Son nom indique le sujet et sa destination. L’option **Depuis votre routine** en dessous ouvre la routine. Son bouton indique l’étape, par exemple **Préparer une publication** : la routine la prépare, mais ne publie rien. Publiez le contenu depuis le résultat. Si The Machine ne peut pas le publier à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche est créée dans la zone du compte depuis lequel le contenu sera envoyé, par exemple Work pour le compte X de votre entreprise. Elle ne vous demandera donc jamais de la déplacer.

Une routine peut suivre vos [compétences](skills.md) activées, choisies selon son objectif : elle ne lit en entier que celles qui sont pertinentes. Le résultat les indique sous **Utilisées :**. Une compétence ne fait jamais envoyer de contenu ni modifier quoi que ce soit par une routine.

Vos routines figurent sous **Vos routines**, après les suggestions éventuelles. Les longs résultats sont réduits à un aperçu. Touchez **Afficher plus**, ou le résultat lui-même, pour le développer.

Chaque exécution connaît le résultat précédent et peut donc indiquer les changements depuis.

Après une exécution réussie, votre Machine peut écrire une recette pour automatiser les lectures qui se répètent, comme les e-mails ou les changements GitHub à vérifier. Les exécutions suivantes commencent par ces vérifications, écrites en code simple. L’IA n’a plus qu’à sélectionner les éléments pertinents et à rédiger le résultat, avec moins de tokens. Une recette se contente de lire. Si elle ne fonctionne plus, la routine reprend la lecture elle-même et la corrige. La recette figure sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Les routines s’exécutent une à la fois et attendent lorsque le quota de votre forfait IA est bas, comme pour tous les processus en arrière-plan. **Lancer maintenant** lance immédiatement la routine, avant celles programmées. Son résultat apparaît sur la carte dès qu’il est prêt. Si une exécution se bloque ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son fonctionnement. Son horaire et ses résultats précédents sont conservés. **Changer le moment** permet d’indiquer un autre rythme avec vos propres termes, comme « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi annuler avec Échap ou en cliquant à l’extérieur.

Dans **Modifier**, **Essayer** exécute une fois les nouveaux termes et affiche le résultat sur place. La routine ne change pas tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur sa carte. Les routines en pause figurent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Quand vous sélectionnez **Demander des modifications** sur la tâche d’une routine ou que vous écrivez dans son chat, si votre remarque concerne toutes les exécutions, par exemple « ne jamais utiliser d’émojis », la tâche vous propose **Modifier aussi la routine**, sur la tâche et dans son chat, sous la réponse. Vous pouvez alors voir ce qui sera modifié dans les termes de la routine. Elle ne changera que lorsque vous toucherez **Modifier**. **Laisser ainsi** la garde en l’état. Une correction qui concerne uniquement le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez avec vos propres mots ce que la routine doit faire, et votre Machine s’occupe du reste.

Pour les utilisateurs avancés, une routine peut également exécuter vos propres commandes sur votre Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** n’apparaît que si la routine contient déjà des étapes. **Récupérer les données** exécute d’abord une commande dans le dossier indiqué (votre dossier personnel si le champ est vide), pendant une durée maximale en secondes. Le résultat de la commande est transmis à la routine. Si aucun terme n’est fourni, le résultat de la commande constitue le résultat de la routine.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est absent ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous en informe une fois et attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent dès que tout fonctionne à nouveau. Une routine mise en pause reste en pause.

Les pannes temporaires, les limites d’utilisation, les délais d’attente du navigateur et l’état **Rien de nouveau** ne suspendent pas une routine. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée, après l’exécution. Si elle échoue, le résultat indique **N’a pas marché** et affiche le message de la vérification. Une commande Récupérer les données qui échoue affiche le même résultat.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de pipes ni de variables. Les étapes de script vous appartiennent et ne sont configurées que sur votre tableau de bord. Les tests et **Essayer** exécutent aussi Récupérer les données et l’indiquent. Ils n’envoient et ne conservent toujours rien. Une routine n’envoie jamais rien : une étape de script doit donc uniquement lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches programmées dans OpenClaw, votre Machine les lit (sans jamais les modifier) et propose celles qui conviennent sous forme de routines, dans **Suggérée**. Chacune a déjà été exécutée une fois, pour que vous puissiez voir un vrai résultat.

Votre Machine conserve vos corrections de la tâche et exclut ce qu’elle a envoyé ou publié. Si une tâche exécutait un script ou lisait le résultat d’un script, celui-ci est ajouté sous forme de Récupérer les données. **Ajouter** crée une routine. **Non merci** signifie que cette tâche ne sera plus proposée. Une tâche qui vous rappelait de faire quelque chose est plutôt proposée comme tâche récurrente dans To-dos.

Avant d’ajouter une suggestion, utilisez **Modifier** et **Changer le moment** dans son menu ⋯ pour la modifier comme n’importe quelle routine. **Relancer** l’exécute immédiatement avec ses termes actuels, pour afficher des résultats plus récents, par exemple après un week-end calme. La routine se contente de lire. Elle s’exécute une fois par sélection et son nouveau résultat remplace l’ancien.

Au maximum trois suggestions peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle n’est désactivée que si vous sélectionnez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose sous forme de routines dans **Suggérée**, même sans OpenClaw. Elle recherche les cas suivants :

- la même demande, répétée au moins trois fois de suite, comme « résume les tickets d’assistance en cours » tous les lundis ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualité reçus chaque semaine ;
- un canal Slack très actif où les autres écrivent chaque semaine ;
- des e-mails que vous transférez un par un à la même personne, comme des e-mails de l’école et du club à votre partenaire. Un récap hebdomadaire lui évite de recevoir chaque transfert ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour que vous puissiez voir un vrai résultat. Pensez à un récap d’équipe, à un bref compte rendu avant un appel hebdomadaire, à un résumé des demandes d’assistance ou de développement, à un aperçu de vos chiffres ou à un récap des newsletters que vous recevez.

La routine ne propose que ce qui vous concerne précisément et vous sera clairement utile : un récap d’actualités ne porte que sur vos propres newsletters, jamais sur un contenu généraliste. Si rien ne convient, aucune suggestion n’est créée.

Elle vérifie au maximum une fois par jour et propose au plus une nouvelle suggestion par semaine, sans notification. **Non merci** signifie qu’elle ne sera plus proposée. Les transferts et les réponses restent associés au compte utilisé pour les envoyer, afin de ne pas mélanger Work et Personal. Tout reste sur votre Machine. Une tâche que vous clôturez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois », et une routine pour « chaque vendredi, indique-moi les affaires qui n’avancent plus ».
