---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme le récap de vos offres en cours du lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 14a9ab1cb7cf756e
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis décrivez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, récapitule mes offres en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Si vous ne précisez pas d’heure, elle s’exécute à 8 h. Elle suit l’horloge de votre Machine. Lors de sa première exécution, elle reçoit un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant de l’enregistrer. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la programme selon le rythme choisi, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute tout de suite, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche son texte, comme pour toute routine, et **Modifier** permet de le changer, ainsi que son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), un message au-dessus de vos tâches indique combien vous en avez reçues et ce que la routine ferait. Il propose **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement dans le dossier spam en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la proposition ne s’affichera plus. Un modèle que vous avez déjà utilisé ne vous sera jamais proposé.

**Tri des newsletters** crée une tâche par catégorie (travail et personnel) avec les newsletters reçues au cours de la dernière journée. Pour chacune, vous pouvez choisir **Garder** ou **Se désabonner**. Le désabonnement utilise le lien de désabonnement en un clic de la liste, ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Si la page demande une connexion, un captcha ou des choix, vous devez vous en charger : la ligne explique pourquoi et propose **Ouvrir la page de désabonnement**.

Vous voulez simplement éviter de recevoir des tâches pour une liste, tout en gardant ses e-mails ? Écrivez « Rien de cette liste ne nécessite de tâche » dans le chat de l’un de ses e-mails.

Les reçus, commandes et notifications de paiement sont exclus. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, et le désabonnement ne vous retire jamais du groupe. Si l’expéditeur ne propose pas son propre lien de désabonnement, la ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par catégorie avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Pour chacun, vous pouvez choisir **Spam** ou **Pas du spam**. Outlook déplace les messages dans le dossier Courrier indésirable et Gmail les signale comme spam. La routine vérifie les e-mails toutes les heures, le spam est donc généralement repéré avant que vous ne le voyiez. Les nouveaux messages indésirables s’ajoutent à la même tâche tant qu’elle est ouverte.

Si Gmail est connecté en lecture seule, comme sur une Machine hébergée, les e-mails ne peuvent pas être déplacés dans le dossier spam. Dans ce cas, **Spam** affiche un lien pour signaler le message dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

Vous ne serez plus interrogé dans cette boîte de réception au sujet d’un expéditeur que vous avez marqué **Pas du spam**. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, vous écrit à nouveau, son e-mail apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Il suffit d’appuyer une fois pour confirmer.

L’option **Spam** ne déplace que cet e-mail, jamais les autres messages de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous déplacez vous-même dans le dossier spam aident aussi à repérer les messages similaires.

Rien ne change tant que vous ne confirmez pas dans la tâche ou ne dites pas oui dans [Talk](talk-live.md). Appuyez sur un expéditeur pour lire d’abord son e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant que ses images chargent. Dans Tri du spam, les images du Web ne se chargent pas, pour que l’expéditeur ne sache pas que vous avez ouvert le message.

Vous ne serez plus interrogé au sujet des expéditeurs pour lesquels vous avez déjà fait un choix. Si vous ne recevez aucune newsletter ou aucun spam pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez fait un choix pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour les quelques articles de newsletters qui valent votre temps et les rassemble dans une seule tâche. Chaque article est accompagné d’une phrase qui explique pourquoi il vous intéresse. Appuyez dessus pour lire l’e-mail ou utilisez **Ouvrir dans votre messagerie**. La routine ne sélectionne que des newsletters, jamais des e-mails de personnes, des reçus ou des expéditeurs dont vous vous êtes désabonné. Elle exclut aussi les messages que vous avez déjà lus. Si rien ne sort du lot, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse en fonction des messages que vous ouvrez, marquez d’une étoile ou archivez sans les lire, ainsi que de vos choix **Plus comme ça** et **Moins comme ça** sur chaque sélection. Les sujets qu’elle recherche figurent sur la carte de sa routine, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez-en un. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est encore ouvert et n’envoie jamais de notification.

Elle ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, dans la limite d’un quota quotidien pour réduire les coûts. **Changer le moment** permet de définir l’heure. Une fois son texte modifié, la routine s’exécute comme les autres, à partir de vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts habituels. Chaque tâche comprend un court message de vœux rédigé dans le canal que vous utilisez habituellement avec cette personne, comme son chat WhatsApp ou votre fil d’e-mails, et dans sa langue. Le message n’est envoyé que lorsque vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires viennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, consultés chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine hébergée par vos soins et d’un champ de date nommé Birthday sur une personne du Graph. Si aucun anniversaire n’a encore été trouvé, le résultat indique **Aucune info sur les anniversaires pour l’instant** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, fait défiler jusqu’à ce que tous les mois soient chargés et relève le nom et la date d’anniversaire de chaque ami. Elle indique combien de dates ont été trouvées et lesquelles correspondent à des personnes de votre Graph, d’après leur prénom et leur nom. Si plusieurs personnes portent le même nom, la correspondance est ignorée et signalée.

Seul **Enregistrer** ajoute les informations sur la page de chaque personne : son anniversaire et sa photo de profil Facebook si elle n’a pas encore de photo. Une date d’anniversaire ou une photo que vous avez déjà définie est conservée, et une photo existante n’est jamais remplacée. Aucune information n’est écrite sur Facebook.

La page n’est jamais relue automatiquement. Pour la relire, utilisez **Importer à nouveau** dans la tâche. Vous devez être connecté à Facebook dans le navigateur. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois connecté, The Machine lit la page automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne sont pas dans votre Graph sont comptabilisés, avec quelques noms. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après avoir appuyé sur Enregistrer : chacun avec son nom et son anniversaire, sans jamais les partager avec un Fleet Travail. Les personnes dont le nom est déjà présent dans votre Graph, ou que vous aviez supprimées définitivement, sont ignorées. Les rappels d’anniversaire restent réservés aux personnes à qui vous écrivez.

L’option **Annuler** de la tâche retire précisément les personnes ajoutées, y compris après avoir utilisé **Importer à nouveau**.

**Abonnements et essais** lit une fois par mois vos reçus, factures et avis de renouvellement, puis rassemble vos abonnements dans une seule tâche. Pour chacun, la tâche indique son coût, la date du prochain prélèvement et signale la fin d’un essai ou une hausse de prix. Seuls les abonnements dont la détection est certaine sont affichés. Si rien n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. Vous ne serez plus interrogé au sujet d’un abonnement conservé, sauf si son prix change. **Résilier** fournit la page de résiliation ou un brouillon de demande de résiliation, qui ne sera envoyé que si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement arrive à échéance dans les 7 jours.

Pour que la résiliation soit effectuée sur le site, par exemple pour passer à un forfait gratuit, demandez-le dans le chat de la tâche. Cette demande vaut votre accord : The Machine effectue la démarche dans son navigateur, et toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de prendre des nouvelles d’un proche, uniquement s’il y a une bonne raison. Sur sa carte, choisissez les personnes concernées dans une courte liste de gens avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Supprimez une personne avec ×.

Un rappel n’est envoyé que si cela fait bien plus longtemps que d’habitude que vous n’avez pas parlé à la personne, et qu’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse qui n’a pas encore été tenue ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, elle est réexaminée juste après cette date, avec les derniers messages échangés. Une seule tâche est créée, avec la raison du rappel et un court message rédigé dans le canal que vous utilisez habituellement avec cette personne, dans sa langue. Le message n’est envoyé que lorsque vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne par mois, et aucun à une personne avec qui vous avez parlé récemment. L’option **Pas nécessaire** sur un rappel fait attendre plus longtemps avant le prochain rappel pour cette personne. Le délai s’allonge à chaque fois.

Elle n’envoie jamais de notification et reste dans l’espace Personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des informations professionnelles (ce qui a été reçu dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige ses messages dans une conversation personnelle si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche sur le site avec les filtres voulus, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Si vous le souhaitez, ajoutez des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, sans “pour pièces” ». Chaque recherche est une routine distincte : ajoutez-en une autre pour la recherche suivante.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots que vous avez exclus sont d’abord vérifiés par du code simple.

Chaque nouvelle annonce qui passe ces filtres est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont réunies dans une tâche, chacune avec sa photo, son titre, son prix et une brève évaluation. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille crée une nouvelle tâche. Une exécution sans annonce intéressante ne change rien.

La routine reste discrète et peu coûteuse : une seule lecture des résultats par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question à votre IA et une photo. La première exécution vérifie les annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes ne relèvent donc que les nouveautés.

Si le site demande de vous connecter, affiche un test anti-robot ou bloque la lecture, une tâche vous le signale et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le test vous-même. La routine relira la page lors de sa prochaine exécution. The Machine ne se connecte jamais à votre place, ne résout jamais les tests et ne contacte jamais les vendeurs, ne mise pas et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet d’utiliser une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de modifier le rythme, par exemple en choisissant « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les articles que vous achetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Lorsqu’il est probablement temps d’en racheter un, une tâche indique l’article, la boutique, son dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, lorsque The Machine peut confirmer qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine a besoin d’au moins trois commandes du même article à intervalles réguliers. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour l’instant, elle lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, au moyen d’une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez à nouveau l’article, la tâche ouverte est clôturée.

**Relier les points** compare une fois par semaine vos fils de discussion récents pour repérer les choses à faire qui n’apparaissent qu’en réunissant plusieurs fils. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date en famille entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine, chacune avec les messages associés et un brouillon ou un plan prêt à l’emploi. Les espaces Travail et Personnel ne sont jamais mélangés. Aucun résultat n’est créé si le lien est trop faible, si la date est passée ou si une tâche couvre déjà le sujet. Les fils déjà associés ne le sont pas une seconde fois. Si rien de concluant n’est trouvé dans la semaine, le message **Rien de nouveau** s’affiche.

Chaque fil n’est lu qu’une fois, puis uniquement à l’arrivée d’un nouveau message. Une semaine ne nécessite donc que quelques courtes questions à votre IA. **Lancer maintenant** démarre une recherche immédiate. **Essayer** dans **Modifier** montre ce que la routine créerait, sans créer de tâche.

**Découvertes** effectue une recherche sur le Web une fois par semaine pour trouver ce qui pourrait changer votre façon de travailler : une subvention ou une échéance adaptée à votre activité, une règle qui concerne un projet ou un meilleur outil pour résoudre un problème dans vos tâches. La recherche s’appuie sur vos projets, les tâches qui restent ouvertes plusieurs jours, ce qu’elle a appris à votre sujet et les centres d’intérêt de votre récap. Il est normal de ne rien trouver. Dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont examinés séparément. Chaque découverte crée une tâche discrète dans l’espace correspondant, avec une brève explication et des liens vers les sources. La routine ne recherche jamais deux fois la même chose au cours d’une semaine et ne vous montre jamais deux fois la même page. L’option **Pas nécessaire** avec une explication l’aide à affiner ses recherches, et deux découvertes sur un sujet suffisent à les arrêter. **Faire** sur une découverte permet uniquement de lire et de rédiger un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots courants en anglais, des mots tirés des sujets de votre récap et l’année en cours ou suivante, par exemple « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Les modifications de texte orientent les recherches, mais la routine continue de s’exécuter avec son propre code. Elles ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà configuré sur votre Machine. Chaque exécution est limitée en nombre de recherches et en utilisation de l’IA, et s’arrête dès que cette limite est atteinte.

Tant qu’une routine de modèle conserve le texte du modèle, elle utilise son propre code, sans utiliser votre forfait d’IA. Par exemple, Tri du spam répertorie d’abord les nouveaux e-mails d’expéditeurs inconnus à l’aide de code, puis pose une courte question à votre IA uniquement si nécessaire. Garder le contact ne pose de questions que sur la ou les deux personnes sélectionnées. Un nouveau nom ne change rien. Une fois le texte modifié, la routine s’exécute comme les autres, à partir de vos instructions.

Tri des newsletters et Tri du spam continuent de créer une seule tâche avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au maximum un brouillon, pas une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit le texte d’origine.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit les informations nécessaires, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat compte comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, les pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les éléments lus ou au cours d’une recherche, les adresses de pages ordinaires et les sites connus, jamais une adresse créée pour transmettre les informations qu’elles ont lues. Seul un modèle peut modifier des e-mails, et uniquement ce que vous confirmez dans sa tâche.

Si une routine doit publier un message ou en envoyer un, elle effectue toutes les étapes précédentes et affiche le brouillon, par exemple **Publication prévue sur X :**. Après une véritable exécution, le brouillon apparaît sous forme de tâche à approuver. Un test ne fait que l’afficher.

Le nom indique le sujet et l’endroit où le résultat sera publié. L’option **Depuis votre routine** en dessous ouvre la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication** : il prépare le contenu sans rien publier. Vous le publiez depuis le résultat. Si The Machine ne peut pas le faire à votre place, le bouton ouvre la page où vous pouvez le publier.

La tâche est créée dans l’espace du compte depuis lequel le contenu sera publié, par exemple Travail pour le compte X de votre entreprise. Il ne vous sera donc jamais demandé de la déplacer.

Une routine peut suivre vos [compétences](skills.md) activées, en fonction de ce qu’elle fait. Seules celles qui s’appliquent sont lues en entier. Le résultat les répertorie sous **Utilisées :**. Une compétence ne fait jamais envoyer de message ni modifier quoi que ce soit par une routine.

Vos routines se trouvent sous **Vos routines**, après les suggestions éventuelles. Les résultats longs sont réduits à un aperçu. Sélectionnez **Afficher plus** ou appuyez sur l’aperçu pour l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour les lectures à répéter, comme les e-mails ou les changements GitHub à vérifier. Les exécutions suivantes commencent par cette lecture en code simple. L’IA sélectionne les éléments pertinents et rédige le résultat en utilisant moins de jetons. Une recette se contente de lire. Si elle ne fonctionne plus, la routine reprend la lecture elle-même et corrige la recette. Celle-ci apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Les routines s’exécutent une à la fois et attendent lorsque votre forfait d’IA est peu utilisé, comme toutes les tâches en arrière-plan. **Lancer maintenant** démarre la routine immédiatement. Son résultat apparaît sur la carte dès qu’il est prêt.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et ce qu’elle fait. Son horaire et ses résultats précédents sont conservés. **Changer le moment** permet de définir un nouveau rythme avec vos propres mots, par exemple « chaque jour de la semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi annuler avec Échap ou en cliquant à l’extérieur.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles instructions et affiche le résultat. La routine reste inchangée tant que vous n’avez pas appuyé sur **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous appuyiez sur **Reprendre** sur sa carte. Les routines en pause se trouvent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Lorsque vous utilisez **Demander des modifications** sur la tâche d’une routine ou que vous écrivez dans son chat, votre remarque peut concerner toutes les exécutions, par exemple « ne jamais utiliser d’emoji ». Dans ce cas, la tâche propose **Modifier aussi la routine**, sur la tâche et dans son chat, sous la réponse. Elle indique les changements à apporter au texte de la routine. Celle-ci ne change que si vous appuyez sur **Modifier**. **Laisser ainsi** conserve la routine telle quelle. Une correction qui ne concerne que le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez ce que la routine doit faire avec vos propres mots, et votre Machine s’occupe du reste.

Les utilisateurs avancés peuvent aussi faire exécuter leurs propres commandes sur leur Machine par une routine. Dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en contient. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si le champ est vide), pendant la durée maximale indiquée en secondes. Le résultat de la commande est transmis à la routine. Si aucune instruction n’est donnée, ce résultat est utilisé comme résultat final.

**Vérification** reçoit le résultat en entrée après l’exécution. Si la commande se termine par une erreur, le résultat indique **N’a pas marché** et affiche le message de la vérification. Une commande Récupérer les données qui échoue affiche le même résultat.

Une commande doit tenir sur une ligne et est exécutée sans interpréteur de commandes : pas de tubes ni de variables. Vous définissez vous-même les étapes de script, uniquement dans votre tableau de bord. Un test ou **Essayer** exécute aussi Récupérer les données et l’indique. Rien n’est envoyé ni conservé. Une routine n’envoie jamais rien, ses étapes de script doivent donc se limiter à la lecture.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit, sans jamais les modifier, et propose celles qui conviennent sous forme de routines, dans **Suggérée**. Chacune a déjà été exécutée une fois, vous voyez donc un résultat réel.

La routine conserve les corrections apportées à la tâche et exclut les éléments envoyés ou publiés. Si une tâche exécutait un script ou lisait les informations recueillies par un script, celui-ci est repris comme étape Récupérer les données. **Ajouter** en fait une routine. **Non merci** indique de ne plus jamais proposer cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt comme une proposition de tâche récurrente dans la page Tâches.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine avec **Modifier** et **Changer le moment** dans son menu ⋯. **Relancer** l’exécute tout de suite avec ses instructions actuelles pour afficher des résultats plus récents, par exemple après un week-end calme. Elle se contente de lire, s’exécute une fois par appui, et son nouveau résultat remplace l’ancien.

Trois suggestions au maximum peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne la désactive que si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches actives.

## D’après vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et vous les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle repère notamment :

- une même demande répétée au moins trois fois de suite, par exemple « récapitule les tickets de support ouverts » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- les newsletters et les e-mails de mise à jour qui arrivent chaque semaine ;
- un canal Slack actif auquel d’autres personnes écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme ceux de l’école et des activités des enfants que vous transférez à votre partenaire. Un récap hebdomadaire lui évite de les transférer ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour que vous puissiez voir un résultat réel. Pensez au récap d’équipe, au compte rendu avant un appel hebdomadaire, au récap du support ou du développement, au suivi de vos chiffres ou au récap des newsletters que vous recevez.

La routine ne propose que des tâches qui vous sont propres et clairement utiles : un récap d’actualités ne porte que sur vos newsletters, jamais sur un sujet générique. Si aucune tâche ne convient, aucune suggestion n’est affichée.

Elle vérifie au maximum une fois par jour et affiche au maximum une nouvelle suggestion par semaine, sans envoyer de notification. **Non merci** empêche définitivement cette suggestion de réapparaître. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés. Les espaces Travail et Personnel ne sont donc pas mélangés. Tout reste sur votre Machine. Une tâche que vous clôturez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles offres sont au point mort ».
