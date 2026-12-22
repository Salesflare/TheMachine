---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme un récap de vos affaires en cours chaque lundi. Elle ne fait que lire.
covers: tab:routines
code: routines.py, machine/app/routines.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, machine/app/birthdays.py, birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, subscriptions.py, machine/app/subscriptions.py, stay_in_touch.py, machine/app/stay_in_touch.py, secondhand.py, machine/app/secondhand.py, reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 4ffb1efd4f537bf3
---
## En créer une

Dans la barre latérale, ouvrez **Routines** et indiquez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, récapitule mes affaires en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Si vous ne précisez pas d’heure, la routine s’exécute à 8 h. Elle utilise l’heure de votre Machine. Lors de sa première exécution, elle reçoit un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant de conserver la routine. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la maintient à son rythme, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Quand quelque chose se passe

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et ce qu’il faut faire : « chaque fois qu’un client signale un bug, vérifie s’il existe déjà des signalements sur GitHub et prépare une réponse ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à mon tableau ».

Son test est un **Tester sur l’historique** : il liste les messages des 14 derniers jours qui l’auraient déclenchée, sans rien exécuter. Dans une boîte de réception très active, il vérifie les quelques centaines de messages les plus récents et indique jusqu’où il a remonté. Si vos messages commencent plus tard, par exemple parce qu’une boîte mail vient d’être connectée, il indique où ils commencent. Le bouton **Tester sur l’historique** de sa carte relance le test. La carte affiche **Quand** et ce qui se passe, à la place d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a laissé de côté. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** passe à un autre message.

Pour lancer une compétence de cette façon, sélectionnez **Exécuter quand…** sur cette compétence dans Apprentissage > Compétences. La carte de la routine indique le nom de la compétence.

La routine examine les e-mails et les chats, sauf si vous précisez un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour ne surveiller que ces messages. Indiquez une entreprise, Travail ou Personnel pour vous limiter à cet espace.

Elle ne prend en compte que les messages reçus après que vous l’avez ajoutée ou reprise. Elle ne s’exécute jamais sur l’historique importé, sur les messages récupérés lors de la première connexion d’un compte, sur vos propres messages ni sur ce que The Machine a créé, comme le brouillon d’une routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et n’utilise que ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme ceux de toute autre routine.

Les vérifications simples passent en premier : le type de message, son expéditeur et son espace. Ce n’est que lorsque vos consignes demandent une interprétation, comme « signale un bug », qu’un petit modèle d’IA lit les nouveaux messages. Il les traite par lots, avec une limite quotidienne, pour réduire les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déjà déclenché une autre n’en déclenche pas avant 12 heures. Un message privé Slack compte comme une conversation, tandis qu’un canal est traité par fil de discussion. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, et le petit modèle lit cette réponse. Si une exécution est encore en attente, elle prend aussi en compte les nouveaux messages.

La carte indique le nombre d’exécutions lancées par jour : jusqu’à 50, sauf si vous choisissez un autre nombre. Dans **Changer le moment**, vous pouvez définir le nombre d’exécutions par jour : 20, 50, 100 ou aucune limite. Une fois le quota quotidien atteint, la carte indique « En pause pour aujourd’hui » et compte les messages laissés de côté. Augmentez la limite pour relancer la routine immédiatement.

Même sans limite, le plafond quotidien de messages vérifiés par le petit modèle et votre budget d’utilisation s’appliquent. Chaque routine a aussi son propre budget d’utilisation quotidien. Une fois celui-ci épuisé, elle est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à des consignes du type « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après avoir sélectionné **Reprendre**, la routine repart à partir des prochains messages reçus.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement une fois, puis chaque matin à 7 h 30. Tri du spam s’exécute toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, et Abonnements et essais une fois par mois. Sa carte affiche ses consignes, comme pour toute routine. **Modifier** permet de les changer ou de modifier son nom.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé, une ligne apparaît au-dessus de vos tâches lorsque vous en recevez au moins 25 par semaine, d’au moins 5 expéditeurs. Elle indique leur nombre et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si vous avez déplacé manuellement au moins 5 e-mails vers les spams en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. **Non merci** signifie que la routine ne sera plus proposée. C’est aussi le cas pour un modèle que vous avez déjà utilisé.

**Tri des newsletters** crée une tâche par espace, professionnel et personnel, avec les newsletters de la journée écoulée. Chacune propose **Garder** ou **Se désabonner**. La désinscription utilise le lien de désabonnement en un clic de la liste, ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. La connexion, le captcha ou les choix à effectuer sur cette page sont de votre ressort. La ligne indique la raison et propose **Ouvrir la page de désabonnement**.

Vous voulez simplement éviter de créer des tâches pour une liste, tout en gardant ses e-mails ? Dans le chat de l’un de ses messages, dites : « Aucun message de cette liste ne nécessite de tâche ».

Les reçus, les commandes et les avis de paiement sont ignorés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont listés sous le nom de leur auteur. La routine ne vous désabonne jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Chacun propose **Spam** ou **Pas du spam**. Outlook déplace les spams dans les courriers indésirables et Gmail les signale comme spams. La vérification a lieu toutes les heures : les spams sont donc généralement repérés avant que vous les consultiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Si Gmail est connecté en lecture seule, comme sur une Machine hébergée, les e-mails ne peuvent pas être déplacés vers les spams. Dans ce cas, **Spam** fournit un lien pour les signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur auteur, jamais au groupe.

Un expéditeur que vous avez marqué **Pas du spam** ne vous sera plus signalé dans cette boîte mail. Si un expéditeur que vous avez marqué comme spam, dans la tâche ou dans votre boîte mail, parvient à nouveau jusqu’à cette boîte, il apparaît dans la tâche suivante sous le libellé **Déjà signalé comme spam**, avec **Spam** déjà sélectionné. Un seul appui suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails envoyés via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez déplacés vous-même vers les spams aident aussi la routine à repérer les messages similaires.

Rien ne change tant que vous ne confirmez pas dans la tâche ou que vous ne dites pas oui dans [Discussion](talk-live.md). Appuyez sur un expéditeur pour lire d’abord l’e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant que ses images se chargent. Depuis Tri du spam, les images provenant du Web ne se chargent pas, afin que l’expéditeur ne puisse pas savoir que vous avez ouvert le message.

Les expéditeurs pour lesquels vous avez fait un choix ne vous sont plus présentés. Si vous ne recevez aucune newsletter ni aucun spam pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez fait un choix pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, les quelques articles de newsletter qui méritent votre attention. Une phrase explique l’intérêt de chacun. Appuyez sur un article pour lire l’e-mail ou sélectionnez **Ouvrir dans votre messagerie**. La routine ne prend en compte que les newsletters, jamais les e-mails de personnes, les reçus, les expéditeurs dont vous vous êtes désabonné ni les messages que vous avez déjà lus. Si rien ne se démarque, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse grâce aux messages que vous ouvrez, que vous marquez d’une étoile ou que vous archivez sans les lire, ainsi qu’aux options **Plus comme ça** et **Moins comme ça** pour chaque sélection. Les sujets qu’elle utilise sont affichés sur la carte de la routine, sous **Plus de** et **Moins de**. Retirez-en un avec × ou ajoutez les vôtres. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. Aucune notification n’est envoyée.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter. Elle pose une courte question à votre IA à leur sujet, dans la limite d’un quota quotidien, pour réduire les coûts. **Changer le moment** permet de régler son heure. Dès que vous modifiez ses consignes, elle s’exécute comme toute autre routine, selon vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chacun est accompagné d’un court message de vœux rédigé dans le service où vous échangez habituellement avec cette personne, comme son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Le message est envoyé uniquement si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas, notamment les événements d’anniversaire et l’agenda Anniversaires de Google, lus chaque matin même lorsqu’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook. Ils peuvent aussi venir de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucun anniversaire n’est encore enregistré, le résultat indique **Aucune info sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche propose de lire la page des anniversaires de Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, fait défiler le contenu jusqu’à ce que tous les mois soient chargés et lit le nom et l’anniversaire de chaque ami. Elle indique combien d’anniversaires ont été trouvés et quelles personnes correspondent à des contacts de votre Graph, selon leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et signalés dans la liste.

Seul **Enregistrer** les ajoute à la page de chaque personne : l’anniversaire et la photo de profil Facebook, si la personne n’a pas encore de photo. Les anniversaires et photos que vous avez déjà ajoutés restent en place, et une photo existante n’est jamais remplacée. Aucune information n’est écrite sur Facebook.

La routine ne relit pas la page automatiquement. Pour cela, appuyez sur **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche, puis connectez-vous. Une fois connecté, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans aucun Graph sont comptés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, y compris après avoir sélectionné Enregistrer. Chacun est ajouté avec son nom et son anniversaire, sans jamais être partagé avec un Fleet Travail. Les noms déjà présents dans votre Graph, ou qui figuraient dans le Graph d’une personne que vous avez supprimée définitivement, sont ignorés. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

L’option **Annuler** de la tâche supprime exactement ces personnes, y compris après **Importer à nouveau**.

**Abonnements et essais** analyse vos reçus, factures et avis de renouvellement une fois par mois, puis rassemble vos abonnements dans une seule tâche. Pour chacun, elle indique son prix, la date du prochain prélèvement et signale la fin d’un essai ou une hausse de prix. Seuls les abonnements identifiés avec certitude sont listés. Si rien n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chacun. Un abonnement conservé ne vous sera plus proposé, sauf si son prix change. **Résilier** fournit la page de résiliation ou un brouillon pour en faire la demande. Il ne sera envoyé que si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour les essais et les renouvellements prévus dans les 7 jours et crée une tâche le cas échéant.

Pour effectuer une action sur le site du fournisseur, comme passer à une formule gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine effectue l’action dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation. Consultez [Faire](do-it.md).

**Garder le contact** vous rappelle de temps en temps de contacter un proche, uniquement s’il y a une vraie raison. Sur sa carte, choisissez les personnes concernées dans une courte liste de contacts avec qui vous échangez vous-même dans les deux sens depuis plusieurs mois, ou appuyez sur **Quelqu’un d’autre** pour trouver une autre personne de votre Graph par son nom ou son adresse. Appuyez sur Entrée pour ajouter le premier résultat, ou sur Échap pour fermer. Les contacts professionnels et les collègues ne figurent pas dans la liste. Supprimez une personne avec ×.

Un rappel est envoyé uniquement si vous n’avez pas échangé depuis bien plus longtemps que d’habitude et qu’il y a quelque chose de précis à dire : une nouvelle partagée, y compris dans le récap de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Les nouvelles associées à une date encore à venir, comme un déménagement le mois prochain, sont réexaminées juste après cette date, avec les derniers messages. La routine crée une tâche avec la raison du rappel et un court message rédigé dans le service où vous échangez habituellement, dans la langue de la personne. Le message est envoyé uniquement si vous l’envoyez. Si vous n’avez rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne et par mois, et aucun à une personne avec qui vous avez récemment échangé. **Pas nécessaire** sur un rappel allonge le délai avant le prochain rappel pour cette personne, et ce délai augmente à chaque fois.

La routine n’envoie jamais de notification et reste dans Personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des éléments professionnels, comme ce qui a été reçu dans vos comptes professionnels ou une promesse ou un fait lié au travail, et rédige les messages dans une conversation personnelle si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Effectuez une recherche sur le site avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Vous pouvez ajouter des filtres en indiquant vos propres critères, comme « moins de 300, à moins de 30 km, sans “pour pièces” ». Chaque recherche est une routine distincte. Ajoutez-la à nouveau pour en créer une autre.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots à exclure sont d’abord vérifiés avec du code simple.

Chaque nouvelle annonce retenue est ouverte. Votre IA évalue son état d’après la photo et la description, ainsi que le vendeur d’après ses avis, sa note et l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une seule tâche, avec pour chacune une photo, un titre, un prix et un verdict en une ligne. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, leur nombre augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Marquez la tâche comme terminée pour que la prochaine trouvaille en ouvre une nouvelle. Si une exécution ne trouve rien d’intéressant, rien ne change.

La routine reste simple et peu coûteuse : une seule lecture des résultats par exécution, 6 annonces ouvertes au maximum par exécution avec une pause entre chacune, et 40 annonces vérifiées par jour au maximum pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question posée à votre IA avec une photo. La première exécution vérifie les quelques annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes ne présentent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un test pour vérifier que vous n’êtes pas un robot ou bloque la lecture, une tâche vous le signale et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le test vous-même. La routine réessaiera à sa prochaine exécution. The Machine ne se connecte jamais et ne passe jamais de test à votre place. Elle ne contacte jamais les vendeurs, ne fait pas d’offre et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet de saisir une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de choisir un autre rythme, par exemple « toutes les 6 heures ».

**Réachats** analyse les confirmations de commande de boutiques en ligne dans votre messagerie et repère les articles que vous achetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Lorsqu’un nouvel achat est probablement nécessaire, la routine crée une tâche avec le produit, le magasin, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement du magasin](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit du bon produit. Sinon, elle ouvre la page du produit. Vérifiez la commande et payez sur le site du magasin. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même produit à intervalles réguliers. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour le moment, la routine analyse les boutiques qui utilisent Shopify. Votre IA lit uniquement les nouveaux e-mails de commande envoyés par ces boutiques, en posant une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez à nouveau le produit, la tâche ouverte est fermée.

**Relier les points** analyse chaque semaine vos conversations récentes côte à côte pour repérer des éléments qui n’apparaissent qu’en rapprochant des conversations distinctes. Par exemple, trois clients signalent le même bug et une autre conversation contient sa solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages qu’elle rapproche et propose un brouillon ou un plan prêt à l’emploi. Les espaces Travail et Personnel ne sont jamais mélangés. Aucun rapprochement n’est fait si le lien est trop faible, si la date est passée ou si une tâche couvre déjà le sujet. Les conversations déjà rapprochées ne le sont plus. Si rien de clair n’est trouvé dans la semaine, la routine indique **Rien de nouveau**.

Chaque conversation n’est lue qu’une fois, puis uniquement à l’arrivée d’un nouveau message. La routine ne pose donc que quelques courtes questions à votre IA par semaine. **Lancer maintenant** lance une recherche tout de suite. **Essayer** dans **Modifier** montre les tâches qui seraient créées, sans en créer.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens, dans vos e-mails et vos chats, notamment Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres services, ainsi qu’entre ces services. Un message WhatsApp peut ainsi modifier le sens d’un e-mail envoyé plusieurs mois plus tôt. Travail et Personnel ne sont jamais comparés. La routine n’est pas encore disponible pour tout le monde : elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut lever une objection d’un acheteur, une recommandation peut répondre à un nouveau besoin ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

Une tâche explique clairement ce qui a changé et avec quoi la comparaison est faite, par exemple « Acme indique maintenant que l’export est disponible, alors que son e-mail de mars disait qu’il manquait » ou « votre message WhatsApp de mars ». Elle inclut les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les anniversaires, les newsletters et les autres messages de suivi ne créent pas de tâche. **Pas nécessaire** exclut la conversation concernée, même si une nouvelle information arrive. La routine vérifie un échantillon et crée au maximum quatre tâches par semaine : elle peut donc manquer un rapprochement. **Arrêter** met fin aux vérifications.

**Découvertes** effectue chaque semaine une recherche sur le Web pour trouver ce qui pourrait changer vos décisions : une subvention ou une échéance liée à votre travail, une règle qui concerne un projet ou un meilleur outil pour résoudre un problème mentionné dans vos tâches. Elle s’appuie sur vos projets, les tâches laissées ouvertes pendant plusieurs jours, ce qu’elle a appris sur vous et les sujets de vos récapitulatifs. Il est fréquent qu’elle ne trouve rien. Dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont traités séparément. Chaque trouvaille donne lieu à une tâche discrète dans l’espace concerné, avec une brève explication et des liens vers les sources. La routine ne recherche jamais deux fois la même chose dans une semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, permet d’orienter les résultats. Deux tâches sur un même sujet suffisent à y mettre fin. **Faire** sur une trouvaille sert uniquement à la lire et à rédiger un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots anglais simples, des mots issus des sujets de vos récapitulatifs et l’année en cours ou la suivante, par exemple « subvention pour l’innovation d’une petite entreprise de logiciels ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Les mots que vous modifiez orientent les recherches, mais la routine s’exécute toujours avec son propre code. Ils ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches utilisent le moteur de recherche Web déjà configuré sur votre Machine. Chaque exécution est soumise à un quota de recherches et d’utilisation de l’IA. Elle s’arrête lorsque ce quota est atteint.

Tant que la routine d’un modèle conserve ses consignes d’origine, elle s’exécute avec son propre code, sans utiliser votre forfait d’IA. Par exemple, Tri du spam liste d’abord les nouveaux e-mails d’expéditeurs inconnus avec du code, puis ne pose une courte question à votre IA que si elle en trouve. Garder le contact ne pose de questions que sur les une ou deux personnes sélectionnées. Dès que vous modifiez ses consignes, la routine s’exécute comme toute autre routine, selon vos instructions.

Tri des newsletters et Tri du spam créent toujours une seule tâche avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au maximum un brouillon, au lieu de créer une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit les consignes d’origine.

## Fonctionnement des routines

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** avec une explication, ou **N’a pas marché** avec une explication. Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines ne font que lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient pas et ne modifient rien. Elles ouvrent les pages trouvées dans les contenus lus ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse inventée pour y transmettre des informations lues. Seul un modèle peut modifier des e-mails, et uniquement ce que vous confirmez dans sa tâche.

Si la routine doit publier ou envoyer un message, elle effectue toutes les étapes précédentes puis affiche le brouillon, par exemple **Publication sur X à préparer :**. Après une véritable exécution, le brouillon apparaît dans une tâche pour que vous puissiez l’approuver. Un test ne fait que l’afficher.

Son nom indique le sujet et la destination. L’option **Depuis votre routine** située en dessous permet d’ouvrir la routine. Son bouton décrit l’étape, par exemple **Préparer une publication** : le contenu est préparé, mais rien n’est publié. Vous pouvez le publier depuis le résultat. Si The Machine ne peut pas le faire à votre place, le bouton du résultat ouvre la page où vous pourrez le faire.

La tâche est créée dans l’espace du compte depuis lequel le contenu sera envoyé, par exemple Travail pour le compte X de votre entreprise. Elle ne vous propose donc jamais de la déplacer.

Une exécution peut suivre les [compétences](skills.md) activées qui correspondent à la tâche de la routine. Seules les compétences pertinentes sont lues en entier. Le résultat les liste sous **Utilisées :**. Une compétence ne peut jamais demander à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines figurent sous **Vos routines**, en dessous des suggestions éventuelles. Les résultats longs sont réduits à un aperçu. **Afficher plus**, ou un appui sur le résultat, permet de l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer elle-même une recette pour les éléments à lire de la même façon à chaque fois, comme les e-mails ou les changements GitHub à vérifier. Lors des exécutions suivantes, ces éléments sont d’abord lus avec du code simple. L’IA sélectionne ensuite ce qui compte et rédige le résultat, en utilisant moins de jetons. Une recette ne fait que lire. Si elle cesse de fonctionner, la routine lit elle-même les éléments et la corrige. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas. Seule la plus récente est lancée, une seule fois. Chaque date ne donne lieu qu’à une exécution, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent lorsque le quota de votre forfait d’IA est bas, comme toutes les tâches en arrière-plan. **Lancer maintenant** démarre immédiatement la routine, avant les exécutions planifiées. Le résultat s’affiche sur la carte lorsqu’il est prêt. Si une exécution est bloquée ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et sa tâche. Son rythme et ses résultats précédents sont conservés. **Changer le moment** permet d’indiquer un nouveau rythme avec vos propres mots, comme « chaque jour de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, Échap ou un clic à l’extérieur permet aussi d’annuler.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles consignes et affiche le résultat. La routine ne change pas tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur la carte. Les routines en pause apparaissent sous **En pause**, en dessous de vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous sélectionnez **Demander des modifications** dans la tâche d’une routine ou écrivez dans son chat, et que votre demande concerne toutes les exécutions, par exemple « n’utilise jamais d’émojis », la tâche propose **Modifier aussi la routine**. Cette option figure sur la tâche et dans son chat, sous la réponse. Elle indique les changements apportés aux consignes de la routine. La routine ne change que si vous sélectionnez **Modifier**. **Laisser ainsi** conserve les consignes actuelles. Une correction qui concerne uniquement le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire. Indiquez avec vos propres mots ce que la routine doit faire, et votre Machine s’occupe du reste.

Pour les utilisateurs expérimentés, une routine peut aussi exécuter vos propres commandes sur votre Machine. Dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement lorsque la routine en contient. **Récupérer les données** exécute d’abord une commande dans le dossier indiqué, ou dans votre dossier personnel s’il n’y en a pas, pendant la durée maximale indiquée en secondes. Ce que la commande affiche est transmis à la routine. Si aucune consigne n’est donnée, le texte affiché constitue le résultat.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous en informe une fois, puis attend. Ouvrez la routine pour la corriger. Les exécutions automatiques reprennent lorsque le problème est résolu. Une routine que vous avez mise en pause reste en pause.

Les pannes temporaires, les limites d’utilisation, les délais d’attente du navigateur et l’état **Rien de nouveau** ne mettent pas une routine en pause. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine sur une erreur, la routine affiche **N’a pas marché** avec le message de la vérification. Une commande **Récupérer les données** qui échoue affiche le même résultat.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de pipes ni de variables. Les étapes de script vous appartiennent et ne sont définies que dans votre tableau de bord. Un test et **Essayer** exécutent aussi la commande **Récupérer les données** et vous l’indiquent. Rien n’est envoyé ni conservé. Une routine n’envoie jamais rien. Les étapes de script ne doivent donc servir qu’à lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier et propose celles qui conviennent comme routines, sous **Suggérée**. Chacune a déjà été exécutée une fois. Vous pouvez donc voir un vrai résultat.

La routine conserve vos corrections et exclut les contenus envoyés ou publiés par la tâche. Une tâche qui exécutait un script, ou lisait les données recueillies par un script, le conserve dans **Récupérer les données**. **Ajouter** en fait une routine. **Non merci** permet de ne plus vous proposer cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt dans la page Tâches, sous forme de tâche récurrente.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment** dans son menu ⋯ permettent de l’ajuster comme n’importe quelle routine. **Relancer** l’exécute immédiatement avec ses consignes actuelles pour obtenir des résultats plus récents, par exemple après un week-end calme. La routine ne fait que lire et ne s’exécute qu’une fois par appui. Le nouveau résultat remplace l’ancien.

Trois suggestions au maximum peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?**. L’ancienne tâche n’est désactivée que si vous sélectionnez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches actives.

## Selon votre activité

Votre Machine repère aussi les tâches que vous effectuez régulièrement et vous les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle repère notamment :

- une même demande formulée au moins trois fois de suite, comme « récapitule les tickets d’assistance ouverts » chaque lundi ;
- un e-mail envoyé régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’information reçus chaque semaine ;
- un canal Slack actif où d’autres personnes écrivent chaque semaine ;
- des e-mails transférés un par un à la même personne, comme des messages de l’école ou d’un club envoyés à votre partenaire. Un récap hebdomadaire lui évite de devoir les transférer ;
- une même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce que la routine a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a déjà été exécutée une fois. Vous pouvez donc voir un vrai résultat. Pensez à un récap d’équipe, à un briefing avant un appel hebdomadaire, à un résumé de l’assistance ou du développement, à un point sur vos chiffres ou à un récap de vos newsletters.

La routine ne suggère que des tâches qui vous sont propres et clairement utiles : un récap d’actualités ne porte que sur vos propres newsletters, jamais sur un contenu générique. Si aucune tâche ne convient, aucune suggestion n’est proposée.

Elle vérifie au maximum une fois par jour et propose au plus une nouvelle suggestion par semaine, sans notification. **Non merci** empêche le retour de cette suggestion. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés. Les espaces Travail et Personnel ne sont donc pas mélangés. Tout reste sur votre Machine. Une tâche que vous fermez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue seule et vous présente. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles affaires n’ont pas avancé ».»}رسponder
