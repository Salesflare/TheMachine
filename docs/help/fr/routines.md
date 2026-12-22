---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme un récap de vos affaires en cours le lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 91889b84628bdffb
---
## En créer une

Ouvrez **Routines** dans la barre latérale et dites en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, résume mes affaires en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans heure précisée, elle s’exécute à 8 h. Elle utilise l’heure de votre Machine. Lors de sa première exécution, elle reçoit un nom court.

La première étape est un essai : **Ajouter** lance une exécution de test pour vous montrer le résultat avant que vous la gardiez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** l’active et elle suit son rythme, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Quand un événement se produit

Une routine peut aussi s’exécuter à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et quoi faire : « chaque fois qu’un client signale un bug, vérifie s’il y a déjà des signalements sur GitHub et prépare une réponse ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à mon tableau ».

Son essai est une **Tester sur l’historique** : la routine liste les messages des 14 derniers jours qui l’auraient déclenchée, sans rien exécuter. Dans une boîte de réception très active, elle vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a remonté. Si vos messages commencent plus tard, par exemple dans une boîte e-mail que vous venez de connecter, elle indique où ils commencent. **Tester sur l’historique** sur sa carte relance le test. Sa carte indique **Quand** et ce qui se passe, au lieu d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et écarté. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** passe à un autre message.

Pour exécuter une compétence de cette façon, sélectionnez **Exécuter quand…** sur celle-ci dans Apprentissage > Compétences. La carte de la routine indique le nom de la compétence.

La routine examine les e-mails et les chats, sauf si vos mots précisent un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour surveiller uniquement ces messages. Précisez une entreprise, Travail ou Personnel pour rester dans le domaine concerné.

Elle n’examine que les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, sur ce qu’un compte nouvellement connecté importe au départ, sur vos propres messages ni sur quoi que ce soit créé par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans le domaine des messages qui l’ont déclenchée : la routine ne lit que les messages de ce domaine et n’utilise que ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme pour toute routine.

Les vérifications simples passent en premier : le type de message, son expéditeur et son domaine. Un petit modèle d’IA ne lit les nouveaux messages que si vos mots nécessitent une interprétation, comme « signale un bug ». Il les traite par lots, avec une limite quotidienne, pour limiter les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déclenché une autre ne peut pas en déclencher de nouvelle pendant 12 heures. Un message privé Slack compte comme une conversation, tandis que, dans un canal, chaque fil compte comme une conversation. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle lit. Si une exécution est encore en attente, elle récupère les nouveaux messages.

La carte indique le nombre maximal d’exécutions par jour : jusqu’à 50, sauf si vous choisissez un autre nombre. **Changer le moment** propose les options Exécutions par jour : 20, 50, 100 ou Aucune limite. Quand le nombre d’exécutions de la journée est atteint, la carte indique En pause pour aujourd’hui et compte les messages écartés. Augmentez la limite pour la relancer immédiatement.

Même avec Aucune limite, les limites quotidiennes de messages vérifiés par le petit modèle et votre budget d’utilisation s’appliquent. Le budget d’utilisation quotidien de chaque routine s’applique aussi : une fois épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme aux conditions formulées avec « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine repart à la réception du prochain message.

## Modèles

Sous **Modèles**, en bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche ses consignes comme pour n’importe quelle routine, et **Modifier** permet de les changer ou de modifier son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus par semaine, provenant d’au moins 5 expéditeurs), une ligne apparaît au-dessus de vos tâches. Elle indique combien vous en avez reçues et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement dans le spam en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. **Non merci** signifie que la routine ne sera plus proposée. C’est aussi le cas d’un modèle que vous avez déjà utilisé.

**Tri des newsletters** crée une tâche par domaine (travail et personnel) avec les newsletters de la journée précédente, chacune accompagnée des options **Garder** ou **Se désabonner**. La désinscription utilise le lien de désabonnement en un clic de la liste ou, si l’envoi est activé, un e-mail de désabonnement envoyé depuis votre adresse. Sinon, The Machine se désabonne depuis la page de la liste, dans son propre navigateur. Si vous devez vous connecter, résoudre un captcha ou faire un choix sur cette page, la ligne en indique la raison et propose **Ouvrir la page de désabonnement**.

Vous voulez seulement éviter les tâches provenant d’une liste, tout en gardant ses e-mails ? Écrivez « Cette liste ne doit générer aucune tâche » dans le chat de l’un de ses messages.

Les reçus, les commandes et les avis de paiement sont écartés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, sa ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par domaine avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Pour chacun, vous pouvez choisir **Spam** ou **Pas du spam**. Outlook déplace les spams dans les courriers indésirables et Gmail les signale comme spam. La routine vérifie les messages toutes les heures, le spam est donc généralement repéré avant que vous ne le voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails dans le spam. Dans ce cas, **Spam** affiche un lien pour signaler le message dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle propose **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur auteur, jamais au groupe.

Si vous avez choisi **Pas du spam** pour un expéditeur, la routine ne vous le signalera plus dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, parvient à nouveau dans cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Il suffit d’appuyer une fois pour confirmer.

L’option **Spam** déplace uniquement cet e-mail, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réexaminés à chaque fois. Les e-mails que vous avez vous-même déplacés dans le spam aident aussi la routine à repérer les messages similaires.

Rien ne change avant que vous ne confirmiez dans la tâche ou que vous ne répondiez oui dans [la discussion](talk-live.md). Appuyez sur un expéditeur pour lire son e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Dans Tri du spam, les images du Web ne se chargent pas, afin que l’expéditeur ne puisse pas voir que vous avez ouvert son e-mail.

Les expéditeurs pour lesquels vous avez fait un choix ne vous sont pas proposés à nouveau. Si vous ne recevez ni newsletter ni spam pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez choisi pour tous les expéditeurs, la tâche indique qu’elle est terminée et propose l’action **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, les quelques articles de newsletter qui méritent votre attention. Chaque article indique en une ligne pourquoi il vous intéresse. Appuyez dessus pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. La routine ne traite que les newsletters, jamais les e-mails de personnes, les reçus ou les expéditeurs dont vous vous êtes désabonné, ni les messages que vous avez déjà lus. Si aucun article ne sort du lot, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse à partir des messages que vous ouvrez, étoilez ou archivez sans les avoir lus, ainsi que des choix **Plus comme ça** et **Moins comme ça** pour chaque sélection. Les sujets retenus figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert, et aucune notification n’est envoyée.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet. Une limite quotidienne s’applique pour limiter les coûts. **Changer le moment** permet de régler l’heure. Dès que vous modifiez ses consignes, la routine fonctionne comme les autres, selon vos consignes.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche contient un court message de vœux rédigé dans votre conversation habituelle avec la personne, par exemple son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Le message ne part que si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, consultés chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucun anniversaire n’est encore renseigné, le résultat indique **Pas encore d’informations sur les anniversaires** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de consulter la page des anniversaires de Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés, puis lit le nom et la date d’anniversaire de chaque ami. Elle indique le nombre d’anniversaires trouvés et les personnes associées dans votre Graph, selon leur prénom et leur nom. Les noms qui correspondent à plusieurs personnes sont ignorés et répertoriés.

Seule l’action **Enregistrer** les conserve, sur la page de chaque personne : la date d’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Les anniversaires et photos que vous avez déjà renseignés sont conservés, et une photo existante n’est jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne relit pas la page automatiquement. Pour le faire, appuyez sur **Importer à nouveau** dans la tâche. Vous devez être connecté à Facebook dans le navigateur. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois connecté, la routine lit la page automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptés, avec quelques noms. **Ajouter … comme contacts personnels** les ajoute tous en une fois, y compris après l’enregistrement : chacun avec son nom et sa date d’anniversaire, sans jamais les partager avec une Fleet Travail. Les noms déjà présents dans votre Graph, ainsi que ceux des personnes que vous avez supprimées définitivement, sont ignorés. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

L’action **Annuler** dans la tâche supprime exactement ces personnes, y compris après **Importer à nouveau**.

**Abonnements et essais** consulte une fois par mois vos reçus, factures et avis de renouvellement, puis rassemble vos abonnements dans une tâche. Pour chacun, elle indique le prix, la date du prochain prélèvement et signale la fin d’une période d’essai ou une hausse de prix. Seuls les abonnements détectés avec certitude sont répertoriés. Si aucun n’est détecté, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chacun. La routine ne vous redemandera pas votre choix pour un abonnement conservé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon de demande de résiliation, qui ne part que si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour et crée une tâche lorsqu’un essai ou un renouvellement est prévu dans les 7 jours.

Pour résilier directement sur le site, par exemple en passant à une offre gratuite, posez la question dans le chat de la tâche. Votre demande vaut accord : The Machine effectue l’opération dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation. Consultez [Faire](do-it.md).

**Garder le contact** vous invite de temps en temps à reprendre contact avec un proche, uniquement quand il y a une vraie raison. Sur sa carte, choisissez les personnes à inclure dans une courte liste de contacts avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Vous pouvez aussi appuyer sur **Quelqu’un d’autre** pour trouver une autre personne de votre Graph par nom ou adresse. Entrée ajoute le premier résultat, Échap ferme la liste. Les contacts professionnels et les collègues n’y figurent pas. Supprimez une personne avec ×.

La routine vous relance uniquement si vous n’avez pas parlé à quelqu’un depuis bien plus longtemps que d’habitude et qu’il y a quelque chose de précis à dire : une nouvelle partagée, y compris dans le résumé de sa page, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, la routine la réexamine juste après cette date, en tenant compte des derniers messages. Elle crée une seule tâche avec la raison et un court message rédigé dans votre conversation habituelle avec la personne, dans sa langue. Le message ne part que si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux relances par semaine, une par personne et par mois, et aucune à une personne avec qui vous avez parlé récemment. Choisir **Pas nécessaire** pour une relance retarde davantage la prochaine pour cette personne, et le délai augmente à chaque fois.

La routine n’envoie jamais de notification et reste dans le domaine Personnel : elle n’est jamais partagée avec une Fleet Travail, ne s’appuie jamais sur des éléments professionnels (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait professionnel) et rédige ses messages dans une conversation hors du travail, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche avec les filtres voulus, copiez l’adresse des résultats et collez-la après **Ajouter**. Si vous le souhaitez, ajoutez des filtres avec vos propres mots, comme « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche est une routine distincte. Ajoutez-en une autre pour surveiller une nouvelle recherche.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots exclus sont d’abord vérifiés avec du code simple.

Pour chaque nouvelle annonce retenue, la routine l’ouvre. Votre IA évalue l’état de l’article à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont rassemblées dans une tâche, chacune avec sa photo, son titre, son prix et une conclusion en une ligne. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut, leur nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille en crée une nouvelle. Une exécution sans bonne trouvaille ne change rien.

La routine reste prudente et peu coûteuse : une lecture des résultats par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre elles, et au maximum 40 annonces vérifiées par jour pour toutes vos recherches. Chaque vérification consiste en une courte question posée à votre IA avec une photo. Lors de la première exécution, la routine vérifie les annonces les plus récentes et marque les autres comme vues. Les exécutions suivantes ne rapportent que les nouveautés.

Si le site vous demande de vous connecter, affiche un test anti-robot ou bloque la lecture, une tâche vous le signale avec l’option **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le test vous-même. La prochaine exécution relancera la lecture. The Machine ne se connecte jamais et ne résout jamais de test à votre place. Elle ne contacte jamais un vendeur, ne fait jamais d’offre et n’achète jamais rien.

**Modifier la recherche** sur la carte de la routine permet de saisir une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande de boutiques en ligne dans vos e-mails et repère les articles que vous achetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Quand vous êtes susceptible d’en avoir bientôt besoin, la routine crée une tâche avec l’article, la boutique, le dernier prix payé et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, lorsque The Machine peut confirmer qu’il s’agit bien du bon produit. Sinon, elle ouvre la page de l’article. Vérifiez les détails et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine a besoin d’au moins trois commandes du même article à intervalles réguliers. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour l’instant, elle lit les e-mails des boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande provenant de ces boutiques, en posant une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez à nouveau l’article, la tâche ouverte est clôturée.

**Relier les points** examine côte à côte vos fils de discussion récents, une fois par semaine, pour repérer des informations qu’on ne découvre qu’en rapprochant plusieurs fils. Par exemple, trois clients signalent le même bug et un autre fil en donne la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages mis en relation et propose un brouillon ou un plan. Le professionnel et le personnel ne sont jamais mélangés. Si le lien est fragile, si la date est déjà passée ou si une tâche couvre déjà le sujet, aucune tâche n’est créée. Les fils déjà rapprochés ne le sont pas une deuxième fois. Si rien de clair ne ressort de la semaine, la routine indique **Rien de nouveau**.

La routine lit chaque fil une fois, puis le relit uniquement à la réception d’un nouveau message. Une semaine représente donc quelques courtes questions posées à votre IA. **Lancer maintenant** lance la routine immédiatement. **Essayer** dans **Modifier** montre ce qu’elle créerait sans créer de tâche.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres services), y compris entre services : un message WhatsApp peut changer le sens d’un e-mail envoyé plusieurs mois plus tôt. Le professionnel et le personnel ne sont jamais comparés. Cette routine n’est pas encore disponible pour tout le monde : elle apparaît sous Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut lever une objection d’un acheteur, une recommandation peut répondre à un nouveau besoin, ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

Une tâche décrit clairement ce qui a changé et par rapport à quoi, par exemple « Acme indique maintenant que l’exportation est disponible ; leur e-mail de mars disait qu’elle ne l’était pas » ou « votre message WhatsApp de mars », avec les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles de suivi, les anniversaires, les newsletters et les actualités sans changement ne créent aucune tâche. **Pas nécessaire** exclut le fil précédent, même si une autre mise à jour arrive. La routine examine un échantillon et crée au maximum quatre tâches par semaine. Elle peut donc manquer certains rapprochements. **Arrêter** met fin aux vérifications.

**Découvertes** cherche chaque semaine sur le Web des informations susceptibles de changer votre façon de faire : une subvention ou une date limite adaptée à votre travail, une règle qui concerne un projet, un meilleur outil pour résoudre un problème figurant dans vos tâches. La routine s’appuie sur vos projets, les tâches restées ouvertes pendant plusieurs jours, ce qu’elle a appris sur vous et vos centres d’intérêt dans votre récap. Il est courant qu’elle ne trouve rien. Dans ce cas, aucune tâche n’est créée.

Les domaines Professionnel et Personnel sont examinés séparément. Chaque trouvaille est présentée comme une tâche discrète dans le domaine concerné, avec une courte explication et des liens vers ses sources. La routine ne recherche jamais deux fois la même chose au cours d’une semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’aide à affiner ses recherches. Deux trouvailles sur le même sujet l’arrêtent. **Faire** sur une trouvaille permet uniquement de lire et de rédiger. Une inscription ou un envoi attend votre accord.

Les recherches n’envoient que des mots simples en anglais, des mots tirés des sujets de votre récap et l’année en cours ou la suivante, par exemple « small software firm innovation grant ». Tous les autres mots sont exclus : les noms de personnes, d’entreprises, de projets et de lieux, les domaines d’e-mail, les nombres et les adresses. Les mots que vous modifiez orientent les recherches, mais la routine continue de fonctionner avec son propre code. Ils ne changent jamais ce qu’une recherche peut envoyer.

Les recherches utilisent le service de recherche Web déjà configuré sur votre Machine. Chaque exécution est soumise à une limite de recherches et d’utilisation de l’IA, et s’arrête lorsqu’elle l’atteint.

Tant qu’une routine de modèle conserve les consignes du modèle, elle fonctionne avec son propre code, sans utiliser votre forfait d’IA. Par exemple, Tri du spam répertorie d’abord avec du code les nouveaux messages d’expéditeurs inconnus et ne pose une courte question à votre IA que s’il y en a. Garder le contact pose des questions uniquement sur une ou deux personnes sélectionnées. Si vous lui donnez un nouveau nom, ses consignes ne changent pas. Dès que vous modifiez ses consignes, la routine fonctionne comme les autres, en suivant vos consignes.

Tri des newsletters et Tri du spam continuent à créer la même tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au maximum un brouillon, pas une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit les consignes du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, par exemple vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** avec une explication ou **N’a pas marché** avec une explication. Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme terminée.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans leurs lectures ou dans une recherche, les adresses de pages simples et les sites connus. Elles n’ouvrent jamais une adresse inventée pour transmettre ce qu’elles ont lu. Seul un modèle modifie les e-mails, et uniquement après votre confirmation dans sa tâche.

Quand une routine doit publier ou envoyer un message, elle effectue toutes les étapes jusqu’à la publication ou l’envoi, puis affiche le brouillon, par exemple **Publication sur X à préparer :**. Après une véritable exécution, le brouillon vous est proposé dans une tâche pour approbation. Un essai ne fait que l’afficher.

Son nom indique le sujet et l’endroit où il sera publié. L’option **Depuis votre routine**, en dessous, ouvre la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication** : il prépare le contenu sans rien publier. Publiez-le depuis le résultat. Si The Machine ne peut pas le faire à votre place, le bouton du résultat ouvre la page où vous pouvez le faire.

La tâche est créée dans le domaine du compte utilisé pour l’envoi, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, choisies selon la tâche de la routine. Seules les compétences pertinentes sont lues intégralement. Le résultat les répertorie sous **Utilisées :**. Une compétence ne fait jamais envoyer ni modifier quoi que ce soit par une routine.

Vos routines apparaissent sous **Vos routines**, après les suggestions éventuelles. Les longs résultats sont réduits à un aperçu. **Afficher plus**, ou un appui sur le résultat, permet de le développer.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour les étapes de lecture qui restent les mêmes, par exemple les e-mails ou les changements GitHub à vérifier. Les prochaines exécutions commencent par ces étapes, en utilisant du code simple. L’IA sélectionne ensuite les éléments pertinents et rédige le résultat en utilisant moins de jetons. Une recette se contente de lire. Si elle cesse de fonctionner, la routine reprend la lecture automatiquement et la corrige. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas. Seule la plus récente est lancée, une fois. Chaque date ne donne lieu qu’à une seule exécution, même après un redémarrage.

Les routines s’exécutent une à la fois et attendent lorsque le quota de votre forfait d’IA est faible, comme toutes les tâches exécutées en arrière-plan. **Lancer maintenant** lance la routine immédiatement, avant les exécutions prévues. Son résultat apparaît sur la carte dès qu’il est prêt. Si une exécution se bloque ou ne peut pas démarrer dans la journée, elle est signalée comme un échec et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer le nom et les consignes. Les horaires et les résultats obtenus jusque-là sont conservés. **Changer le moment** permet de définir un nouveau rythme avec vos propres mots, par exemple « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi annuler avec Échap ou en cliquant à l’extérieur.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles consignes et affiche le résultat. La routine reste inchangée jusqu’à ce que vous sélectionniez **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur la carte. Les routines en pause apparaissent sous **En pause**, après vos routines. Rien de ce qui a été manqué pendant la pause ne sera exécuté ensuite. **Arrêter** supprime définitivement une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Quand vous choisissez **Demander des modifications** dans la tâche d’une routine ou que vous écrivez dans son chat, et que votre remarque concerne toutes les exécutions, par exemple « n’utilise jamais d’émoji », la tâche vous propose **Modifier aussi la routine**, sur la tâche et dans son chat, sous la réponse. Elle indique les changements prévus dans les consignes de la routine, qui ne seront appliqués que si vous appuyez sur **Modifier**. **Laisser ainsi** conserve la routine telle quelle. Une correction qui ne concerne que le brouillon n’entraîne aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez la routine avec vos propres mots et votre Machine se charge du reste.

Les utilisateurs avancés peuvent aussi faire exécuter leurs propres commandes sur leur Machine par une routine. Dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** n’affiche les étapes que si la routine en contient déjà. **Récupérer les données** exécute d’abord une commande dans son dossier, ou dans votre dossier personnel si le champ est vide, pendant la durée indiquée en secondes au maximum. Le résultat de la commande est transmis à l’exécution. Si vous ne donnez aucune consigne, ce résultat est affiché tel quel.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous en informe une fois et attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent dès que la configuration fonctionne de nouveau. Une routine que vous avez mise en pause reste en pause.

Les pannes temporaires, les limites d’utilisation, les délais d’attente du navigateur et **Rien de nouveau** ne mettent pas une routine en pause. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat après l’exécution. Si elle se termine par une erreur, l’exécution affiche **N’a pas marché** et le message de vérification. Une commande Récupérer les données qui échoue donne le même résultat.

Une commande tient sur une ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script vous appartiennent et sont configurées uniquement sur votre tableau de bord. Un essai et une exécution lancée avec **Essayer** exécutent aussi Récupérer les données et l’indiquent. Rien n’est envoyé ni conservé. Une routine n’envoie jamais rien, donc une étape de script doit se contenter de lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit, sans jamais les modifier, et vous propose celles qui conviennent comme routines sous **Suggérée**. Chacune a déjà été exécutée une fois, vous pouvez donc voir un vrai résultat.

La routine conserve les corrections apportées à la tâche et exclut les éléments qu’elle a envoyés ou publiés. Une tâche qui exécutait un script, ou lisait des données récupérées par un script, conserve celui-ci comme étape Récupérer les données. **Ajouter** la transforme en routine. **Non merci** signifie que cette tâche ne vous sera plus proposée. Une tâche qui vous rappelait de faire quelque chose est plutôt proposée comme tâche récurrente dans Tâches.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine avec **Modifier** et **Changer le moment**, dans son menu ⋯. **Relancer** l’exécute maintenant avec ses consignes actuelles pour afficher des résultats plus récents, par exemple après un week-end calme. La routine se contente de lire et s’exécute une fois par appui. Son nouveau résultat remplace l’ancien.

Trois suggestions au maximum peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne la désactive que si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches actives.

## À partir de vos activités

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même si vous n’utilisez pas OpenClaw. Elle recherche notamment :

- la même demande formulée au moins trois fois de suite, par exemple « résume les tickets d’assistance ouverts » tous les lundis ;
- un e-mail envoyé régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualités reçus chaque semaine ;
- un canal Slack très actif auquel d’autres personnes écrivent chaque semaine ;
- des e-mails transférés un par un à la même personne, comme les messages de l’école et du club envoyés à votre partenaire. Un récap hebdomadaire lui évite de les transférer ;
- une même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour vous montrer un vrai résultat. Pensez à un récap d’équipe, à un brief avant un appel hebdomadaire, à un résumé de l’assistance ou du développement, à un suivi de vos chiffres ou à un récap des newsletters que vous recevez.

La routine ne propose que des éléments qui vous sont propres et clairement utiles : un récap d’actualités ne porte que sur vos newsletters, jamais sur un sujet général. Si rien ne convient, aucune suggestion n’apparaît.

La routine vérifie au maximum une fois par jour et propose au maximum une nouvelle suggestion par semaine, sans envoyer de notification. **Non merci** signifie que la suggestion ne reviendra pas. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, afin de ne pas mélanger le professionnel et le personnel. Tout reste sur votre Machine. Une tâche que vous clôturez régulièrement vous est proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « indique-moi chaque vendredi quelles affaires sont au point mort ».
