---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue toute seule, à intervalles réguliers, comme un récap de vos affaires en cours chaque lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: ca907ca675d6b334
---
## En créer une

Ouvrez **Routines** dans la barre latérale et indiquez en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, récapitule mes affaires en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis appuyez sur **Ajouter**.

Sans horaire, elle s’exécute à 8 h. L’heure est celle de votre Machine. La première exécution lui donne un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant que vous la gardiez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la programme au rythme choisi, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Quand quelque chose se passe

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », puis décrivez ce qui se passe, ajoutez une virgule et indiquez quoi faire : « chaque fois qu’un client signale un bug, vérifie s’il existe déjà des signalements sur GitHub et prépare un message de suivi ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à mon tableau ».

Le test s’appelle **Tester sur l’historique** : il liste les messages des 14 derniers jours qui auraient déclenché la routine, sans rien exécuter. Dans une boîte de réception très active, elle vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a pu remonter. Si vos messages commencent plus tard, par exemple parce qu’une boîte vient d’être connectée, elle indique où ils commencent. Le bouton **Tester sur l’historique** de sa fiche relance le test. Sa fiche affiche **Quand** et la description de l’événement, à la place d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, ce qu’elle a lu et ce qu’elle a ignoré. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** passe à un autre message.

Pour lancer une compétence de cette façon, choisissez **Exécuter quand…** dans Learning > Skills. Sa fiche indique le nom de la compétence.

La routine examine les e-mails et les chats, sauf si vos mots précisent un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour surveiller uniquement ces messages. Précisez une entreprise, Work ou Personal pour rester dans cet espace.

Elle ne regarde que les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, les premiers messages récupérés à la connexion d’un compte, vos propres messages ou ceux créés par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et utilise uniquement ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme ceux de n’importe quelle routine.

Les vérifications simples passent d’abord : le type de message, son expéditeur et son espace. Un petit modèle d’IA ne lit les nouveaux messages que si vos mots nécessitent une interprétation, comme « signale un bug ». Il les examine par lots et avec une limite quotidienne, pour que cela reste économique.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déclenché une autre ne peut pas en déclencher une nouvelle pendant 12 heures. Un message direct Slack compte comme une conversation ; dans un canal, ce sont les fils de discussion qui comptent. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, et le petit modèle la lit. Une exécution qui attend encore prend en compte les nouveaux messages.

Sa fiche indique le nombre d’exécutions par jour : jusqu’à 50, sauf si vous choisissez un autre nombre. **Changer le moment** propose les options Exécutions par jour : 20, 50, 100 ou Aucune limite. Une fois le quota quotidien atteint, la fiche indique En pause pour aujourd’hui et compte les messages ignorés. Augmenter la limite la relance immédiatement.

Avec l’option Aucune limite, la limite quotidienne de messages examinés par le petit modèle et votre budget d’utilisation restent applicables, tout comme le budget d’utilisation quotidien propre à chaque routine. Une fois ce budget épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à une règle « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine repart à la réception du prochain message.

## Modèles

Dans **Modèles**, en bas de Routines, **Ajouter** active une routine prédéfinie. Elle s’exécute tout de suite une première fois, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa fiche affiche sa description, comme pour n’importe quelle routine. **Modifier** permet de changer cette description ou son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçu et ce que la routine ferait, avec les boutons **Activer** et **Non merci**.

Tri du spam est proposé de la même manière si au moins 5 e-mails ont été déplacés manuellement dans le spam en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la proposition ne s’affichera plus. Les modèles que vous avez déjà utilisés ne sont jamais proposés.

**Tri des newsletters** crée une tâche par espace (travail et personnel) qui répertorie les newsletters de la dernière journée. Chacune propose **Garder** ou **Se désabonner**. Le désabonnement utilise le lien en un clic de la liste, ou l’e-mail de désabonnement envoyé depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. C’est à vous de vous connecter, de passer le captcha ou de faire les choix demandés. La ligne indique pourquoi, avec **Ouvrir la page de désabonnement**.

Vous voulez éviter les tâches générées par une liste sans cesser de recevoir ses e-mails ? Dites « Rien de cette liste ne nécessite de tâche » dans le chat de l’un de ses messages.

Les reçus, les commandes et les avis de paiement sont ignorés. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont classés sous le nom de leur auteur. Vous ne serez jamais désabonné du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Chaque e-mail propose **Spam** ou **Pas du spam**. Outlook déplace les spams dans le courrier indésirable et Gmail les signale comme spam. La vérification a lieu toutes les heures, les spams sont donc généralement détectés avant que vous ne les voyiez. Les nouveaux spams s’ajoutent à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails vers le spam. Dans ce cas, **Spam** affiche un lien pour signaler l’e-mail dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

On ne vous demande plus votre avis sur un expéditeur auquel vous avez répondu **Pas du spam** dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, y parvient à nouveau, son message apparaît dans la prochaine tâche avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un seul appui suffit pour confirmer.

**Spam** ne déplace que l’e-mail sélectionné, jamais le reste de la conversation. Les e-mails reçus par un groupe ou une liste de diffusion sont réexaminés à chaque fois. Les e-mails que vous avez vous-même déplacés dans le spam l’aident aussi à repérer les messages similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Talk](talk-live.md). Appuyez sur un expéditeur pour lire son e-mail avant de décider : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, les images provenant du Web ne se chargent pas, pour que l’expéditeur ne sache pas que vous avez ouvert son message.

On ne vous demande plus votre avis sur les expéditeurs pour lesquels vous avez déjà décidé. Une journée sans newsletter ni spam ne génère aucune tâche, et ces tâches n’envoient jamais de notification.

Une fois que vous avez décidé pour chaque expéditeur, la tâche indique qu’elle est terminée et le bouton **Marquer comme fait** apparaît.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, quelques articles de newsletter qui valent le détour. Chacun explique en une ligne pourquoi il vous intéresse. Appuyez dessus pour lire l’e-mail, ou utilisez **Ouvrir dans votre messagerie**. La sélection porte uniquement sur les newsletters, jamais sur les e-mails de personnes, les reçus, les expéditeurs dont vous vous êtes désabonné ou les messages que vous avez déjà lus. Si rien ne se démarque, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse à partir des éléments que vous ouvrez, auxquels vous ajoutez une étoile ou que vous archivez sans les lire, ainsi que de vos choix **Plus comme ça** et **Moins comme ça** pour chaque sélection. Les sujets utilisés pour la sélection apparaissent sur la fiche de la routine, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez les vôtres. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. Aucune notification n’est envoyée.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter. Elle pose une courte question à votre IA à leur sujet, avec une limite quotidienne pour que cela reste économique. **Changer le moment** permet de régler l’heure. Une fois sa description modifiée, la routine fonctionne comme n’importe quelle autre, selon vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme des amis, des membres de votre famille et des contacts réguliers. Chaque tâche contient un court message de vœux rédigé dans le canal que vous utilisez habituellement avec cette personne, comme son chat WhatsApp ou votre fil de discussion par e-mail, dans sa langue. Le message ne part que lorsque vous l’envoyez. Aucun anniversaire ce jour-là, aucune tâche.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucune source ne contient encore de date d’anniversaire, le résultat indique **Pas encore d’informations sur les anniversaires** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et la date d’anniversaire de chaque ami. Elle indique le nombre de dates trouvées et les personnes qui correspondent à des contacts de votre Graph, d’après leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et affichés dans la liste.

Seul **Enregistrer** ajoute les informations à la page de chaque personne : sa date d’anniversaire et sa photo de profil Facebook si elle n’a pas encore de photo. Les dates et photos que vous ajoutez restent en place, et une photo existante n’est jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne relit pas la page automatiquement. Appuyez sur **Importer à nouveau** dans la tâche pour le faire. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans aucun Graph sont comptés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après l’enregistrement : chacun avec son nom et sa date d’anniversaire, sans jamais les partager avec un Fleet Travail. Les personnes dont le nom existe déjà dans votre Graph, ou que vous avez supprimées définitivement, sont ignorées. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

Le bouton **Annuler** de la tâche supprime exactement ces personnes, même après **Importer à nouveau**.

**Abonnements et essais** lit une fois par mois les reçus, factures et avis de renouvellement dans vos e-mails, puis rassemble vos abonnements dans une seule tâche : le prix de chacun, sa prochaine date de prélèvement et un indicateur si un essai se termine ou si le prix augmente. Seuls les abonnements identifiés avec certitude sont affichés. Si aucun n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. On ne vous demande plus quoi faire pour un abonnement conservé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon de message demandant la résiliation. Le message ne part que lorsque vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour les prélèvements prévus dans les 7 prochains jours pour un essai ou un renouvellement, et crée une tâche si elle en trouve.

Pour effectuer l’opération sur le site, par exemple passer à une formule gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine effectue l’opération dans son navigateur, et toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous invite de temps à autre à reprendre contact avec un proche, mais seulement s’il y a une bonne raison. Sur sa fiche, choisissez les personnes à inclure dans une courte liste de contacts avec qui vous échangez vous-même, dans les deux sens et depuis plusieurs mois. Vous pouvez aussi appuyer sur **Quelqu’un d’autre** pour rechercher par nom ou adresse toute autre personne de votre Graph. Appuyez sur Entrée pour ajouter le premier résultat et sur Échap pour fermer. Les contacts professionnels et les collègues ne s’affichent pas. Supprimez une personne avec ×.

Une relance n’apparaît que si vous n’avez pas parlé à la personne depuis bien plus longtemps que d’habitude et qu’il y a une raison précise de le faire : une nouvelle qu’elle vous a annoncée, y compris dans le récap de sa page, une promesse encore en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, la routine la réexamine juste après cette date, en tenant compte des messages récents. Elle crée une tâche avec la raison de la relance et un court message rédigé dans le canal que vous utilisez habituellement avec cette personne, dans sa langue. Le message ne part que lorsque vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux relances par semaine, une par personne et par mois, et aucune à une personne avec qui vous avez parlé récemment. **Pas nécessaire** sur une relance signifie que la routine attendra plus longtemps avant de vous proposer de recontacter cette personne, et encore plus longtemps à chaque fois.

Aucune notification n’est envoyée, et la routine reste dans Personal : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des activités professionnelles (messages reçus dans vos comptes Work ou promesses et faits liés au travail) et rédige ses messages dans une conversation personnelle si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Faites une recherche avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Ajoutez des filtres avec vos propres mots si vous le souhaitez, par exemple « moins de 300, dans un rayon de 30 km, pas “pour pièces” ». Chaque recherche constitue une routine distincte. Ajoutez-en une autre pour votre prochaine recherche.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots que vous souhaitez exclure sont d’abord vérifiés par du code simple.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue son état à partir de la photo et de la description, ainsi que le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont rassemblées dans une tâche, chacune avec sa photo, son titre, son prix et une évaluation en une ligne. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille en crée une nouvelle. Une exécution sans résultat intéressant ne change rien.

La routine reste légère et économique : une seule lecture de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre elles, et au maximum 40 annonces vérifiées par jour pour toutes vos recherches. Chaque vérification correspond à une courte question posée à votre IA, avec une photo. La première exécution vérifie les annonces les plus récentes et marque les autres comme déjà vues. Les exécutions suivantes ne rapportent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou empêche la lecture, une tâche vous l’indique et propose le bouton **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez la vérification vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne passe jamais une vérification à votre place. Elle ne contacte pas les vendeurs, ne fait pas d’offre et n’achète rien.

**Modifier la recherche** sur la fiche de la routine permet de changer l’adresse ou les filtres. **Changer le moment** permet de modifier le rythme, par exemple « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les articles que vous rachetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Lorsqu’un nouvel achat devient probable, la routine crée une tâche avec l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut vérifier qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez la commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine a besoin d’au moins trois commandes du même article à intervalles réguliers. Un achat ponctuel ou une interruption inhabituelle ne génère donc aucune tâche. Pour l’instant, elle lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, avec une courte question par exécution. Ces tâches n’envoient jamais de notification. Une nouvelle commande du même article ferme la tâche ouverte.

**Relier les points** examine chaque semaine vos fils de discussion récents côte à côte, pour repérer des éléments qui ne prennent sens qu’une fois plusieurs conversations rapprochées. Par exemple, trois clients signalent le même bug et un autre fil contient sa solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages qu’elle rapproche et propose un brouillon ou un plan prêt à l’emploi. Les espaces Work et Personal ne sont jamais mélangés. Aucun lien faible, aucune date déjà passée et aucun sujet déjà couvert par une tâche ne génèrent de tâche. Un fil déjà rapproché d’un autre ne l’est pas une seconde fois. Si rien ne ressort clairement cette semaine, le résultat indique **Rien de nouveau**.

La routine lit chaque fil une fois, puis le relit uniquement si un nouveau message arrive. Elle ne pose donc que quelques courtes questions à votre IA par semaine. **Lancer maintenant** l’exécute immédiatement. **Essayer** dans **Modifier** montre ce qu’elle ferait, sans créer de tâche.

**Découvertes** cherche chaque semaine sur le Web des informations susceptibles de changer votre façon d’agir : une subvention ou une échéance adaptée à votre travail, une règle qui concerne un projet ou un meilleur outil pour résoudre un problème figurant dans vos tâches. Elle s’appuie sur vos projets, les tâches laissées ouvertes plusieurs jours, ce qu’elle a appris à votre sujet et les sujets de vos récaps. Il est courant de ne rien trouver. Dans ce cas, aucune tâche n’est créée.

Les espaces Work et Personal sont examinés séparément. Chaque découverte crée une tâche discrète dans l’espace correspondant, avec une courte explication et des liens vers ses sources. La routine ne recherche pas deux fois la même chose dans une semaine et ne vous montre pas deux fois la même page. **Pas nécessaire** accompagné d’une raison l’aide à mieux cibler ses recherches. Deux tâches sur un même sujet suffisent à les arrêter. **Faire** sur une découverte ne fait que lire et rédiger un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots simples en anglais, des mots tirés des sujets de vos récaps et l’année en cours ou la suivante, par exemple « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Modifier la description oriente les recherches, mais la routine continue de s’exécuter avec son propre code. La description ne modifie jamais les informations qu’une recherche peut transmettre.

Les recherches passent par le service de recherche Web déjà configuré sur votre Machine. Chaque exécution est limitée en nombre de recherches et d’utilisations de l’IA, et s’arrête lorsqu’elle atteint la limite.

Tant qu’une routine de modèle conserve les instructions du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait IA. Tri du spam répertorie d’abord avec du code les nouveaux e-mails d’expéditeurs inconnus, puis ne pose une courte question à votre IA que si nécessaire. Garder le contact pose uniquement une question sur la ou les deux personnes sélectionnées. Un nouveau nom ne change rien à cela. Une fois les instructions modifiées, la routine fonctionne comme n’importe quelle autre, en suivant vos consignes.

Tri des newsletters et Tri du spam continuent de créer la même tâche, avec un choix pour chaque e-mail. Si vous modifiez Anniversaires, le résultat contient au maximum un brouillon et ne crée pas une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit les instructions du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** avec une explication, ou **N’a pas marché** avec une explication. Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme terminée.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les contenus lus ou dans une recherche, les adresses de page simples et les sites connus. Elles n’ouvrent jamais une adresse créée pour transmettre ce qu’elles ont lu. Seul un modèle peut modifier des e-mails, et uniquement ce que vous confirmez dans sa tâche.

Si une routine doit publier ou envoyer un message, elle effectue toutes les étapes précédentes, puis affiche le brouillon, par exemple **Publication à venir sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche que vous pouvez approuver. Un test ne fait que l’afficher.

Son nom indique le sujet et la destination. L’option **Depuis votre routine** en dessous ouvre la routine. Le bouton indique l’étape, par exemple **Préparer une publication** : il prépare la publication sans rien publier. Vous pouvez la publier depuis le résultat. Si The Machine ne peut pas le faire à votre place, le bouton ouvre la page où vous pourrez le faire.

La tâche est créée dans l’espace du compte utilisé pour l’envoi, par exemple Work pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, sélectionnées selon ce que fait la routine. Seules les compétences pertinentes sont lues en entier. Le résultat les indique sous **Utilisées :**. Une compétence ne peut jamais faire envoyer ou modifier quoi que ce soit par une routine.

Vos routines figurent sous **Vos routines**, après les suggestions éventuelles. Les longs résultats sont réduits à un aperçu. **Afficher plus**, ou un appui sur le résultat, permet de l’ouvrir.

Chaque exécution connaît le résultat précédent et peut ainsi indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut écrire une recette pour les étapes de lecture identiques à chaque fois, comme les e-mails ou les changements GitHub à examiner. Les exécutions suivantes commencent par les lire avec du code simple. L’IA sélectionne uniquement les éléments pertinents et rédige le résultat, en utilisant moins de jetons. Une recette se contente de lire. Si elle cesse de fonctionner, l’exécution reprend automatiquement et la corrige. Elle apparaît sous **Avancé : étapes de script**, dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, elle ne rattrape pas les exécutions manquées en les enchaînant. Seule la plus récente est lancée, une fois. Chaque date ne donne lieu qu’à une seule exécution, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent lorsque l’utilisation de votre forfait IA est limitée, comme toutes les tâches en arrière-plan. **Lancer maintenant** lance la routine immédiatement, avant les exécutions programmées. Son résultat apparaît sur la fiche dès qu’il est prêt. Si une exécution reste bloquée ou ne peut pas démarrer ce jour-là, elle est indiquée comme ayant échoué et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** change son nom et son fonctionnement. Son horaire et ses résultats précédents restent inchangés. **Changer le moment** permet de définir un nouveau rythme avec vos propres mots, par exemple « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, Échap ou un clic à l’extérieur annule aussi les changements.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles instructions et affiche le résultat. La routine ne change pas tant que vous n’avez pas appuyé sur **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous appuyiez sur **Reprendre** sur sa fiche. Les routines en pause figurent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées à la reprise. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Lorsque vous choisissez **Demander des modifications** dans la tâche d’une routine ou que vous écrivez dans son chat, votre remarque peut concerner toutes ses exécutions, par exemple « n’utilise jamais d’emoji ». La tâche propose alors **Modifier aussi la routine**, dans la tâche et dans son chat, sous la réponse. Elle indique les changements apportés aux instructions de la routine, qui ne sont appliqués que lorsque vous appuyez sur **Modifier**. **Laisser ainsi** ne change rien. Une correction qui concerne uniquement ce brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire. Décrivez avec vos propres mots ce que la routine doit faire, et votre Machine s’occupe du reste.

Si vous êtes un utilisateur avancé, une routine peut aussi exécuter vos propres commandes sur votre Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en contient déjà. **Récupérer les données** lance d’abord une commande dans son dossier (votre dossier personnel si rien n’est indiqué), pendant une durée maximale exprimée en secondes. Le contenu affiché est transmis à l’exécution pour être traité. Si la commande n’affiche aucune instruction, ce contenu devient le résultat.

**Vérification** reçoit le résultat en entrée après l’exécution. Si la commande se termine avec une erreur, l’exécution affiche **N’a pas marché** avec le message de la vérification. Une commande Récupérer les données qui échoue affiche le même résultat.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script vous appartiennent et ne sont configurées que sur votre tableau de bord. Un test ou une exécution avec **Essayer** lance aussi Récupérer les données et vous le signale. Rien n’est envoyé ni conservé. Une routine n’envoie jamais rien : ses étapes de script doivent donc se limiter à la lecture.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier, puis propose celles qui conviennent comme routines sous **Suggérée**. Chacune a été exécutée une fois, afin de vous montrer un vrai résultat.

La routine conserve vos corrections apportées à la tâche et ignore ce qu’elle a envoyé ou publié. Si la tâche exécutait un script ou lisait le résultat d’un script, celui-ci est repris sous Récupérer les données. **Ajouter** crée une routine. **Non merci** empêche de reproposer cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt dans To-dos comme une proposition de tâche récurrente.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine avec **Modifier** et **Changer le moment**, dans son menu ⋯. **Relancer** l’exécute avec ses instructions actuelles pour afficher des résultats plus récents, par exemple après un week-end calme. Elle ne fait que lire, s’exécute une fois par appui et remplace l’ancien résultat par le nouveau.

Trois suggestions au maximum peuvent être en attente. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne la désactive que si vous appuyez sur **Désactiver**. Vous pourrez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## D’après vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même si vous n’utilisez pas OpenClaw. Elle recherche :

- la même demande au moins trois fois de suite, comme « récapitule les tickets de support ouverts » tous les lundis ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails de mise à jour reçus chaque semaine ;
- un canal Slack très actif où d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un par un à la même personne, comme des messages de l’école ou d’un club que vous envoyez à votre partenaire : un récap hebdomadaire lui évite de recevoir tous ces transferts ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a été exécutée une fois pour vous montrer un vrai résultat. Vous pouvez par exemple créer un récap d’équipe, un briefing avant un appel hebdomadaire, un récap du support ou du développement, un suivi de vos chiffres ou un récap des newsletters que vous recevez.

La routine ne propose que des tâches qui vous sont propres et clairement utiles : un récap d’actualités porte uniquement sur vos newsletters, jamais sur des actualités générales. Si rien ne convient, aucune suggestion n’est affichée.

La routine examine vos habitudes au maximum une fois par jour et ajoute au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche définitivement de reproposer cette suggestion. Les transferts et les réponses restent associés au compte utilisé pour les envoyer. Work et Personal ne sont donc jamais mélangés. Tout reste sur votre Machine. Une tâche que vous clôturez régulièrement donne plutôt lieu à une proposition de tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue toute seule et vous présente. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles affaires n’ont plus bougé ».
