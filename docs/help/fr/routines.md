---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme un récapitulatif de vos affaires en cours le lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a4464241bbed8708
---
## En créer une

Ouvrez **Routines** dans la barre latérale et indiquez en une phrase ce qu’elle doit faire et quand : « tous les lundis à 9 h, fais le point sur mes affaires en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Puis **Ajouter**.

Sans horaire précisé, elle se lance à 8 h. L’heure correspond à celle de votre Machine. Lors de sa première exécution, elle reçoit un nom court.

**Ajouter** commence par un test, pour vous montrer le résultat avant de conserver la routine. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la garde au rythme choisi, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Quand quelque chose se passe

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et ce qu’il faut faire : « chaque fois qu’un client signale un bug, vérifie s’il existe déjà des signalements sur GitHub et prépare une réponse de suivi ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à ma feuille ».

Son test est un **Tester sur l’historique** : la routine liste les messages des 14 derniers jours qui l’auraient déclenchée, sans rien exécuter. Dans une boîte de réception très active, elle vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a remonté. Si vos messages ne commencent que plus tard, par exemple si une boîte mail vient d’être connectée, elle indique où ils commencent. **Tester sur l’historique** sur sa fiche relance le test. Sa fiche affiche **Quand** et ce qui se passe, à la place d’un rythme.

Elle examine les e-mails et les chats, sauf si vos mots indiquent un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour ne surveiller que ces messages. Indiquez une entreprise, Work ou Personal pour rester dans cet espace.

Elle ne regarde que les messages reçus après son ajout ou sa reprise. Elle ne se lance jamais pour l’historique importé, ce qu’un compte nouvellement connecté importe au départ, vos propres messages ou tout contenu créé par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et n’utilise que ce que The Machine y a appris. Comme pour toute routine, ses brouillons vous attendent dans une tâche.

Les vérifications simples passent d’abord : le type de message, son expéditeur et son espace. Un petit modèle d’IA ne lit les nouveaux messages que lorsque vos mots nécessitent une interprétation, comme « signale un bug ». Il les traite par lots et avec une limite quotidienne, pour réduire les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déclenché une ne peut pas en déclencher une autre pendant 12 heures. Un message direct Slack compte comme une conversation ; un canal est traité selon ses fils de discussion. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle lit. Une exécution encore en attente prend en compte les nouveaux messages.

Sa fiche indique le nombre d’exécutions quotidiennes : jusqu’à 50, sauf si vous choisissez un autre nombre. **Changer le moment** propose les options Nombre d’exécutions par jour : 20, 50, 100 ou Pas de limite. Une fois le quota quotidien atteint, la fiche affiche En pause pour aujourd’hui et indique le nombre de messages ignorés. Augmentez la limite pour relancer la routine immédiatement.

Même avec Pas de limite, le plafond quotidien de messages vérifiés par le petit modèle et votre budget d’utilisation restent applicables. Chaque routine a aussi son propre budget d’utilisation quotidien. Une fois ce budget épuisé, elle est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à une consigne du type « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine repart à partir des prochains messages reçus.

## Modèles

Dans **Modèles**, en bas de Routines, **Ajouter** active une routine prédéfinie. Elle s’exécute immédiatement une fois, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa fiche affiche son texte comme celui de n’importe quelle routine, et **Modifier** permet de changer ses mots ou son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique leur nombre et ce que ferait la routine, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement dans les spams au cours d’une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la routine ne sera plus proposée. C’est aussi le cas d’un modèle que vous avez déjà utilisé.

**Tri des newsletters** crée une tâche par espace (travail et personnel), avec les newsletters reçues au cours de la dernière journée. Pour chacune, vous pouvez choisir **Garder** ou **Se désabonner**. Le désabonnement utilise le lien de désabonnement en un clic de la liste, ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. La connexion, le captcha ou les choix à faire sur cette page sont de votre ressort : la ligne indique pourquoi, avec **Ouvrir la page de désabonnement**.

Vous voulez seulement éviter de créer des tâches à partir d’une liste, sans cesser de recevoir ses e-mails ? Écrivez « Aucun message de cette liste ne doit créer de tâche » dans le chat de l’un de ces messages.

Les reçus, commandes et avis de paiement sont ignorés. Les e-mails reçus via une adresse de groupe, comme un groupe Google, sont répertoriés sous le nom de leur auteur. Vous ne serez jamais désabonné du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui semblent être du spam. Pour chacun, vous pouvez choisir **Spam** ou **Pas du spam**. Outlook déplace les spams dans Courrier indésirable et Gmail les signale comme spam. La vérification a lieu toutes les heures, alors les spams sont généralement repérés avant que vous ne les voyiez. Les nouveaux spams s’ajoutent à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer d’e-mails dans les spams. Dans ce cas, **Spam** affiche un lien pour les signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un groupe Google, sont associés à leur auteur, jamais au groupe.

Un expéditeur pour lequel vous avez choisi **Pas du spam** ne vous sera plus signalé dans cette boîte mail. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte mail, parvient de nouveau dans cette boîte, son message apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un seul appui suffit pour confirmer.

**Spam** ne déplace que l’e-mail en question, jamais le reste de sa conversation. Les e-mails envoyés via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous déplacez vous-même dans les spams aident aussi la routine à repérer les messages similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Discussion](talk-live.md). Touchez un expéditeur pour lire l’e-mail d’abord : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Dans Tri du spam, les images provenant du Web ne se chargent pas, pour que l’expéditeur ne sache pas que vous avez ouvert le message.

Les expéditeurs pour lesquels vous avez fait un choix ne vous sont plus signalés. Une journée sans newsletter ou spam ne crée aucune tâche, et ces tâches n’envoient jamais de notification.

Une fois que vous avez choisi pour chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, les quelques articles de newsletter qui valent votre temps. Chaque article indique en une ligne pourquoi il vous intéresse. Touchez-le pour lire l’e-mail ou utilisez **Ouvrir dans votre messagerie**. Seules les newsletters sont prises en compte : jamais les e-mails de personnes, les reçus, les expéditeurs dont vous vous êtes désabonné ni les messages déjà lus. Si aucun article ne se démarque, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse à partir des messages que vous ouvrez, marquez d’une étoile ou archivez sans les lire, ainsi que de vos choix **Plus comme ça** et **Moins comme ça** pour chaque article. Les sujets qu’elle sélectionne apparaissent sur la fiche de sa routine, sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert et n’envoie jamais de notification.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, avec une limite quotidienne pour réduire les coûts. **Changer le moment** permet de régler l’heure. Dès que vous modifiez son texte, la routine fonctionne comme n’importe quelle autre, selon vos consignes.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme des amis, des membres de votre famille et des contacts réguliers. Chaque tâche comprend un court message de vœux, rédigé dans l’endroit où vous échangez habituellement avec la personne, comme son chat WhatsApp ou votre fil de discussion par e-mail, et dans sa langue. Le message ne part que si vous l’envoyez. Une journée sans anniversaire ne crée aucune tâche.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire de Google et l’agenda Anniversaires, consultés chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucun anniversaire n’est encore renseigné, le résultat affiche **Aucune information sur les anniversaires** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche propose de consulter la page des anniversaires de Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés et relève le nom et l’anniversaire de chaque ami. Elle indique le nombre d’anniversaires trouvés et les personnes qui correspondent à des personnes de votre Graph selon leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seul **Enregistrer** les ajoute, sur la page de chaque personne : son anniversaire et sa photo de profil Facebook si elle n’a pas encore de photo. Un anniversaire ou une photo que vous ajoutez reste en place, et une photo existante n’est jamais remplacée. Aucune information n’est écrite sur Facebook.

La routine ne relit pas la page toute seule : **Importer à nouveau** dans la tâche le permet. Vous devez être connecté à Facebook dans le navigateur. Si ce n’est pas le cas, touchez **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la connexion établie, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptabilisés, avec quelques noms. **Ajouter … comme contacts personnels** les ajoute tous en une fois, y compris après **Enregistrer** : chacun avec son nom et son anniversaire, sans jamais les partager avec une Fleet Travail. Un nom déjà attribué à une personne de votre Graph, ou à une personne que vous avez supprimée définitivement, est ignoré. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime exactement ces personnes, même après **Importer à nouveau**.

**Abonnements et essais** lit vos reçus, factures et avis de renouvellement une fois par mois, puis regroupe vos abonnements dans une seule tâche : le prix de chacun, la date du prochain prélèvement et un indicateur en cas de fin d’essai ou d’augmentation de prix. Seuls les abonnements identifiés avec certitude sont répertoriés. Si aucun n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. La routine ne vous demandera plus quoi faire pour un abonnement conservé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon pour demander la résiliation. Le message ne part que si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour et crée une tâche lorsqu’un essai ou un renouvellement sera facturé dans les 7 jours.

Pour effectuer la résiliation sur le site, par exemple passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine effectue l’opération dans son navigateur et vous demande confirmation avant toute action qui dépasse votre demande (voir [Faire](do-it.md)).

**Garder le contact** vous invite de temps en temps à reprendre contact avec un proche, uniquement lorsqu’il y a une vraie raison. Sur sa fiche, choisissez les personnes à inclure dans une courte liste de contacts avec qui vous échangez vous-même dans les deux sens depuis plusieurs mois, ou touchez **Quelqu’un d’autre** pour chercher par nom ou adresse parmi toutes les personnes de votre Graph. Entrée ajoute le premier résultat et Échap ferme la fenêtre. Les contacts professionnels et collègues n’apparaissent pas dans la liste. Supprimez une personne avec ×.

La routine vous relance uniquement si vous n’avez pas échangé depuis bien plus longtemps que d’habitude et qu’il y a quelque chose de précis à dire : une nouvelle qu’on vous a annoncée, y compris dans le récap sur sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Les nouvelles concernant une date encore à venir, comme un déménagement le mois prochain, sont réexaminées juste après cette date avec les derniers messages. La tâche indique la raison et contient un court message rédigé dans l’endroit où vous échangez habituellement avec la personne, et dans sa langue. Il ne part que si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux relances par semaine, une par personne et par mois, et aucune à une personne avec qui vous avez échangé récemment. **Pas nécessaire** sur une relance permet d’attendre plus longtemps avant de vous relancer pour cette personne, et le délai s’allonge à chaque fois.

La routine n’envoie jamais de notification et reste dans l’espace Personnel : elle n’est jamais partagée avec une Fleet Travail, ne s’appuie jamais sur le travail (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige ses messages dans une conversation personnelle lorsque vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez la recherche sur le site avec les filtres voulus, copiez l’adresse des résultats et collez-la après **Ajouter**. Vous pouvez ajouter des filtres en langage naturel, par exemple « moins de 300, à moins de 30 km, pas de “pour pièces” ». Chaque recherche est une routine distincte : ajoutez-en une autre pour lancer la recherche suivante.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots à exclure sont d’abord vérifiés à l’aide de code simple.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche, chacune avec sa photo, son titre, son prix et une évaluation d’une ligne. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut, son compteur augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille en crée une nouvelle. Une exécution sans annonce intéressante ne change rien.

La routine reste raisonnable et peu coûteuse : une seule lecture de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification pose une courte question à votre IA avec une photo. La première exécution vérifie les quelques annonces les plus récentes et considère le reste comme déjà vu. Les exécutions suivantes ne ramènent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous l’indique avec **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou effectuez vous-même la vérification sur la page. La prochaine exécution relancera la lecture. The Machine ne se connecte jamais et ne passe jamais une vérification à votre place. Elle ne contacte jamais un vendeur, ne fait pas d’offre et n’achète rien.

**Modifier la recherche** sur la fiche de la routine permet de saisir une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de choisir un autre rythme, par exemple « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les articles que vous rachetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Lorsqu’il est probable que vous deviez bientôt en racheter un, la routine crée une tâche avec l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité lorsque The Machine peut confirmer qu’il s’agit du bon article. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même article à un rythme régulier. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour l’instant, la routine lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques et pose une courte question par exécution. Ces tâches n’envoient jamais de notification. Une nouvelle commande de l’article clôt la tâche ouverte.

**Relier les points** examine côte à côte vos fils de discussion récents une fois par semaine, à la recherche d’éléments qui ne prennent sens qu’en rapprochant plusieurs conversations. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine, chacune citant les messages associés et proposant un brouillon ou un plan. Les espaces Travail et Personnel ne sont jamais mélangés. Un lien peu évident, une date déjà passée ou un sujet déjà couvert par une tâche ne donne lieu à aucune nouvelle tâche. Les fils déjà associés ne le sont pas à nouveau. Si rien de clair ne ressort pendant la semaine, la routine affiche **Rien de nouveau**.

Elle ne lit chaque fil qu’une fois, puis ne le relit qu’à l’arrivée d’un nouveau message. Votre IA ne traite donc que quelques courtes questions par semaine. **Lancer maintenant** lance la routine immédiatement. **Essayer** dans **Modifier** montre ce qu’elle créerait, sans créer de tâche.

**Découvertes** cherche sur le Web, une fois par semaine, des informations susceptibles de changer votre façon de faire : une subvention ou une date limite correspondant à votre travail, une règle qui concerne un projet ou un meilleur outil pour résoudre un problème mentionné dans vos tâches. La recherche s’appuie sur vos projets, les tâches restées ouvertes plusieurs jours, ce que la routine a appris à votre sujet et les sujets de vos récaps. Il est fréquent qu’elle ne trouve rien ; dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont examinés séparément. Chaque trouvaille crée une tâche discrète dans l’espace concerné, avec une brève explication et des liens vers les sources. La routine ne recherche jamais deux fois la même chose dans la même semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’aide à affiner ses recherches. Deux tâches sur un même sujet suffisent à les arrêter. **Faire** sur une trouvaille sert uniquement à lire et à rédiger un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots courants en anglais, des mots tirés des sujets de vos récaps et l’année en cours ou la suivante, par exemple « subvention pour l’innovation d’une petite entreprise de logiciels ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Les changements de texte orientent les recherches, mais la routine continue de fonctionner avec son propre code. Ils ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le service de recherche Web déjà configuré sur votre Machine. Chaque exécution a une limite de recherches et d’utilisation de l’IA, et s’arrête lorsqu’elle l’atteint.

Tant que la routine d’un modèle conserve le texte du modèle, elle fonctionne avec son propre code, sans utiliser votre forfait d’IA (Tri du spam commence par répertorier en code les nouveaux e-mails d’expéditeurs inconnus et ne pose qu’une courte question à votre IA s’il y en a ; Garder le contact pose uniquement une question sur la ou les deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Dès que vous modifiez son texte, la routine fonctionne comme les autres, selon vos consignes.

Tri des newsletters et Tri du spam créent toujours une seule tâche avec un choix pour chaque e-mail. Si vous modifiez Anniversaires, la routine affiche son résultat et crée au maximum un brouillon, et non une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit le texte du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat dans la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages repérées dans les contenus lus ou dans une recherche, les adresses de pages ordinaires et les sites connus, jamais une adresse fabriquée pour transmettre ce qu’elles ont lu. Seul un modèle modifie les e-mails, et uniquement après votre confirmation dans sa tâche.

Quand une routine doit publier ou envoyer un message, elle effectue toutes les étapes précédant l’envoi et affiche le brouillon, par exemple **Publication prévue sur X :**. Après une exécution réelle, elle vous le propose dans une tâche à approuver. Un test affiche seulement le brouillon.

Son nom indique son sujet et sa destination. **Depuis votre routine**, sous son nom, ouvre la routine. Le bouton nomme l’étape, par exemple **Préparer une publication** : le contenu est préparé, mais rien n’est publié. Vous le publiez depuis le résultat. Si The Machine ne peut pas le faire à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche est créée dans l’espace du compte utilisé pour l’envoi, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, choisies en fonction du travail de la routine. Seules les compétences pertinentes sont lues intégralement. Le résultat les répertorie sous **Utilisées :**. Une compétence ne fait jamais envoyer ou modifier quoi que ce soit à une routine.

Vos routines apparaissent sous **Vos routines**, après les suggestions éventuelles. Les résultats longs sont repliés pour n’afficher qu’un aperçu. **Afficher plus**, ou un appui sur le résultat, permet de le développer.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer automatiquement une recette pour les étapes de lecture qui restent les mêmes, comme les e-mails ou les changements GitHub à consulter. Les prochaines exécutions commencent par les lire avec du code simple. L’IA sélectionne uniquement ce qui compte et le rédige, avec moins de jetons. Une recette se contente de lire. Si elle cesse de fonctionner, l’exécution reprend automatiquement et la corrige. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une seule fois. Chaque date ne donne lieu qu’à une exécution, même après un redémarrage.

Les routines s’exécutent une par une et attendent lorsque le quota d’utilisation de votre forfait d’IA est faible, comme pour toutes les tâches en arrière-plan. **Lancer maintenant** lance la routine immédiatement, avant les exécutions planifiées. Le résultat apparaît sur la fiche dès qu’il est prêt. Si une exécution est bloquée ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son fonctionnement. Son calendrier et ses résultats précédents restent inchangés. **Changer le moment** permet de saisir un nouveau rythme en langage naturel, par exemple « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, Échap ou un clic à l’extérieur permet aussi d’annuler.

Dans **Modifier**, **Essayer** exécute une fois le nouveau texte et affiche le résultat. La routine reste inchangée tant que vous n’avez pas appuyé sur **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous appuyiez sur **Reprendre** sur sa fiche. Les routines en pause apparaissent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met fin définitivement à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Quand vous utilisez **Demander des modifications** sur la tâche d’une routine ou que vous écrivez dans son chat, et que votre demande concerne toutes les exécutions, par exemple « n’utilise jamais d’émoji », la tâche vous propose **Modifier aussi la routine**, sur la tâche et dans son chat, sous la réponse. Elle indique les changements apportés au texte de la routine, qui ne sont appliqués que si vous touchez **Modifier**. **Laisser ainsi** ne change rien. Une correction portant uniquement sur le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez avec vos propres mots ce que la routine doit faire, et votre Machine s’occupe du reste.

Pour les utilisateurs avancés, une routine peut aussi exécuter vos propres commandes sur votre Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en contient. **Récupérer les données** exécute d’abord une commande dans son dossier (votre dossier personnel s’il n’est pas indiqué), pendant la durée en secondes définie au maximum. Le résultat de la commande est transmis à l’exécution. Sans texte d’instruction, le résultat de la commande devient le résultat de la routine.

**Vérification** reçoit le résultat de l’exécution en entrée. Si la commande se termine avec une erreur, l’exécution affiche **N’a pas marché** et indique le résultat de la vérification. Une erreur de la commande Récupérer les données est signalée de la même façon.

Une commande doit tenir sur une ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script sont sous votre responsabilité et ne sont configurées que sur votre tableau de bord. Les tests et **Essayer** exécutent aussi Récupérer les données et l’indiquent. Ils n’envoient et ne conservent toujours rien. Une routine n’envoie jamais rien : une étape de script doit donc uniquement lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit, sans jamais les modifier, et propose celles qui peuvent devenir des routines sous **Suggérée**. Chacune a déjà été exécutée une fois, vous voyez donc un vrai résultat.

La routine conserve vos corrections et exclut les contenus qu’elle a envoyés ou publiés. Si une tâche a exécuté un script ou lu des données recueillies par une tâche de script, elles sont ajoutées comme Récupérer les données. **Ajouter** en fait une routine. **Non merci** signifie que cette tâche ne vous sera plus jamais proposée. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt sous Tâches, sous forme de proposition de tâche récurrente.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment** dans son menu ⋯ permettent de l’ajuster comme n’importe quelle routine. **Relancer** l’exécute avec son texte actuel pour obtenir des résultats plus récents, par exemple après un week-end calme. Elle se contente de lire, s’exécute une fois par appui et remplace l’ancien résultat par le nouveau.

Trois suggestions au maximum peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?** Elle est désactivée uniquement si vous touchez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle recherche :

- la même demande, trois fois ou plus de suite, comme « fais le point sur les tickets d’assistance ouverts » tous les lundis ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- les newsletters et les e-mails de mise à jour reçus chaque semaine ;
- un canal Slack très actif où d’autres personnes écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme les e-mails de l’école et du club transférés à votre partenaire : un récap hebdomadaire lui éviterait ces transferts ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, comme « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour vous montrer un résultat réel. Pensez à un récap d’équipe, à un résumé avant un appel hebdomadaire, à un bilan de l’assistance ou du développement, à un suivi de vos chiffres ou à un récap des newsletters reçues.

La routine ne propose que ce qui vous est propre et clairement utile : un récap d’actualités ne porte que sur vos newsletters, jamais sur des actualités génériques. Si aucune routine ne convient, aucune suggestion n’apparaît.

Elle vérifie au maximum une fois par jour et ajoute au maximum une nouvelle suggestion par semaine, sans envoyer de notification. **Non merci** empêche le retour de cette suggestion. Les transferts et les réponses restent associés au compte qui les a envoyés. Les espaces Travail et Personnel ne sont donc pas mélangés. Toutes les données restent sur votre Machine. Une tâche que vous clôturez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue seule et vous présente ensuite. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « tous les vendredis, indique-moi quelles affaires sont au point mort ».
