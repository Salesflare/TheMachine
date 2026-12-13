---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue automatiquement à intervalles réguliers, comme le récap de vos affaires en cours chaque lundi. Elle ne fait que lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a1715788e2c97eb0
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis décrivez en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, récapitule mes affaires en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Appuyez ensuite sur **Ajouter**.

Si vous ne précisez pas d’heure, la routine se lance à 8 h. Elle utilise l’heure de votre Machine. Lors de sa première exécution, elle reçoit un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant que vous décidiez de garder la routine. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la programme, **Modifier** vous permet d’essayer d’autres mots ou de choisir un nouveau nom, et **Annuler** la supprime.

## Modèles

Sous **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle se lance une première fois tout de suite, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche ses instructions, comme pour n’importe quelle routine. **Modifier** vous permet de les changer ou de modifier son nom.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (au moins 25 en une semaine, de la part d’au moins 5 expéditeurs), une ligne apparaît au-dessus de vos tâches. Elle indique combien vous en avez reçues et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement dans les spams en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la proposition ne réapparaîtra pas. Les modèles que vous avez déjà eus ne sont jamais proposés à nouveau.

**Tri des newsletters** crée une tâche par espace (Travail et Personnel), avec les newsletters reçues la veille. Pour chacune, vous pouvez choisir **Garder** ou **Se désabonner**. Le désabonnement utilise le lien en un clic de la liste, ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. À vous de gérer toute connexion, vérification captcha ou option sur cette page. La ligne explique pourquoi et propose **Ouvrir la page de désabonnement**.

Vous voulez simplement ne plus recevoir de tâches concernant une liste tout en gardant ses e-mails ? Dans le chat d’un de ses e-mails, dites : « Rien de cette liste ne nécessite une tâche ».

Les reçus, commandes et avis de paiement sont exclus. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont associés à leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, sa ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Pour chacun, vous pouvez choisir **Spam** ou **Pas du spam**. Outlook déplace les spams dans les courriers indésirables et Gmail les signale comme spam. La vérification a lieu toutes les heures, donc les spams sont généralement repérés avant que vous les voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Si Gmail est connecté en lecture seule, comme sur une Machine hébergée, il est impossible d’y déplacer les e-mails dans les spams. Dans ce cas, **Spam** affiche un lien pour signaler le message dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle propose **Connecter vos e-mails** au lieu de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont associés à leur auteur, jamais au groupe.

Un expéditeur que vous avez marqué **Pas du spam** ne vous sera plus signalé dans cette boîte de réception. Si un expéditeur que vous avez marqué comme spam, dans la tâche ou dans votre boîte de réception, vous écrit à nouveau, son message apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un seul appui suffit pour confirmer.

**Spam** ne déplace que l’e-mail concerné, jamais le reste de la conversation. Les e-mails envoyés par un groupe ou une liste de diffusion sont réexaminés à chaque fois. Les messages que vous avez vous-même déplacés dans les spams l’aident aussi à repérer des e-mails similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Talk](talk-live.md). Appuyez sur un expéditeur pour lire l’e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant que ses images chargent. Depuis Tri du spam, les images provenant du Web ne se chargent pas. L’expéditeur ne peut donc pas savoir que vous l’avez ouverte.

Les expéditeurs pour lesquels vous avez fait un choix ne vous sont plus signalés. S’il n’y a aucune newsletter ou aucun spam un jour donné, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez décidé quoi faire pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, les quelques articles de newsletters qui méritent votre attention. Une ligne explique l’intérêt de chacun pour vous. Appuyez dessus pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. Seules les newsletters sont incluses, jamais les e-mails de personnes, les reçus ou les expéditeurs dont vous vous êtes désabonné. Les messages déjà lus sont également exclus. Si aucun article ne se démarque, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse selon les e-mails que vous ouvrez, marquez d’une étoile ou archivez sans les lire, ainsi que vos choix **Plus comme ça** et **Moins comme ça** pour chaque sélection. Les sujets qu’elle prend en compte figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez-en un. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. Aucune notification n’est envoyée.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet. Une limite quotidienne est appliquée pour réduire les coûts. **Changer le moment** permet de définir l’heure. Dès que vous modifiez ses instructions, la routine fonctionne comme n’importe quelle autre et suit vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche comprend un court message de vœux rédigé dans le canal où vous échangez habituellement, comme leur chat WhatsApp ou votre fil d’e-mails, dans leur langue. Le message n’est envoyé que si vous l’envoyez vous-même. Si personne ne fête son anniversaire, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (événements d’anniversaire Google et agenda Anniversaires, consultés chaque matin même s’ils ne sont pas synchronisés, et agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine hébergée par vos soins et d’un champ de date nommé Birthday sur une personne dans le Graph. Si aucune de ces sources ne contient encore d’anniversaire, le résultat indique **Aucune information sur les anniversaires** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de consulter la page des anniversaires de Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés et lit le nom et la date d’anniversaire de chaque ami. Elle indique combien d’anniversaires ont été trouvés et quels amis correspondent à des personnes de votre Graph, selon leur prénom et leur nom. Si plusieurs personnes ont le même nom, elles sont ignorées et répertoriées.

Seul **Enregistrer** les ajoute, sur la page de chaque personne : l’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Un anniversaire ou une photo que vous avez renseignés ne sont pas modifiés, et une photo déjà présente n’est jamais remplacée. Aucune donnée n’est écrite sur Facebook.

La page n’est pas relue automatiquement. Pour la relire, appuyez sur **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche, puis connectez-vous. Une fois connecté, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans le Graph d’aucune personne sont comptabilisés, avec quelques noms. **Ajouter … comme contacts personnels** les ajoute tous en une seule fois, même après avoir appuyé sur Enregistrer. Chaque contact est ajouté avec son nom et sa date d’anniversaire, sans jamais être partagé avec un Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou qui ont été supprimées définitivement par quelqu’un, sont ignorées. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

L’option **Annuler** de la tâche supprime exactement ces personnes, même si vous avez appuyé sur **Importer à nouveau**.

**Abonnements et essais** consulte vos reçus, factures et avis de renouvellement une fois par mois, puis regroupe vos abonnements dans une seule tâche. Pour chacun, la tâche indique le prix, la prochaine date de prélèvement et signale les fins d’essai ou les hausses de prix. Seuls les abonnements identifiés avec certitude sont listés. Si aucun n’est trouvé, aucune tâche n’est créée.

Pour chaque abonnement, choisissez **Garder** ou **Résilier**. Un abonnement que vous gardez ne vous sera plus signalé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon de message demandant la résiliation. Le message n’est envoyé que si vous l’envoyez vous-même. Entre deux vérifications, la routine contrôle chaque jour si un essai ou un renouvellement sera facturé dans les 7 jours et crée une tâche le cas échéant.

Pour effectuer une action sur le site, comme passer à une formule gratuite, demandez-la dans le chat de la tâche. Votre demande vaut autorisation : The Machine effectue l’action dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation. Consultez [Faire](do-it.md).

**Garder le contact** vous rappelle de temps à autre de reprendre contact avec un proche, uniquement s’il y a une vraie raison. Sur sa carte, choisissez les personnes à inclure dans une courte liste de personnes avec qui vous échangez vous-même dans les deux sens, sur plusieurs mois. Supprimez une personne avec ×.

Un rappel apparaît uniquement si vous n’avez pas échangé depuis bien plus longtemps que d’habitude et que vous avez quelque chose de précis à lui dire : une nouvelle qu’elle vous a annoncée, y compris dans le récap de sa page, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, elle est vérifiée de nouveau juste après cette date, avec les derniers messages. La tâche indique la raison et contient un court message rédigé dans le canal où vous échangez habituellement, dans sa langue. Le message n’est envoyé que si vous l’envoyez vous-même. Si vous n’avez rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un seul par personne et par mois, et aucun aux personnes avec qui vous avez échangé récemment. **Pas nécessaire** sur un rappel retarde le prochain rappel pour cette personne, et le délai s’allonge à chaque fois.

Aucune notification n’est envoyée. La routine reste personnelle : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des informations professionnelles (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige les messages dans une conversation personnelle si vous en avez une.

**Trouvailles d’occasion** suit une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez la recherche sur le site avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche constitue une routine distincte. Ajoutez donc une routine pour chaque recherche.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots que vous avez exclus sont d’abord vérifiés avec du code simple.

Chaque nouvelle annonce qui passe ces filtres est ouverte. Votre IA évalue l’état de l’objet à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche, avec leur photo, leur titre, leur prix et une courte évaluation. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles y sont ajoutées en haut, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Une fois la tâche marquée comme faite, la prochaine trouvaille crée une nouvelle tâche. Une vérification sans bonne trouvaille ne change rien.

La routine reste raisonnable et peu coûteuse : une seule lecture de la recherche par vérification, au maximum 6 annonces ouvertes par vérification avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question à votre IA avec une photo. Lors de la première vérification, les quelques annonces les plus récentes sont examinées et les autres sont marquées comme déjà vues. Les suivantes ne remontent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous l’indique avec l’option **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou effectuez vous-même la vérification. La prochaine vérification relira la page. The Machine ne se connecte jamais à votre place, ne résout jamais de vérification et ne contacte jamais de vendeur, ne mise jamais et n’achète jamais.

**Modifier la recherche** sur la carte de la routine permet d’entrer une nouvelle adresse ou de changer les filtres. **Changer le moment** permet de choisir une autre fréquence, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les articles que vous rachetez régulièrement, comme le café, la nourriture pour animaux ou les vitamines. Quand un achat est probablement à renouveler, une tâche indique l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, lorsque The Machine peut confirmer qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même article, à intervalles réguliers. Un achat unique ou un écart inhabituel ne crée donc aucune tâche. Pour l’instant, la routine lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, en posant une courte question par vérification. Ces tâches n’envoient jamais de notification. Une nouvelle commande du même article clôt la tâche ouverte.

**Relier les points** examine côte à côte vos conversations récentes une fois par semaine, à la recherche de tâches qui n’apparaissent que lorsque plusieurs conversations sont mises en relation. Par exemple, trois clients signalent le même bug et une autre conversation contient la solution, ou une date en famille tombe le même jour qu’une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages mis en relation et contient un brouillon ou un plan prêt à l’emploi. Les espaces Travail et Personnel ne sont jamais mélangés. Un lien ténu, une date déjà passée ou un sujet déjà couvert par une tâche ne donnent lieu à aucune tâche. Les conversations déjà mises en relation ne le sont pas une deuxième fois. Si rien ne ressort clairement pendant une semaine, la routine indique **Rien de nouveau**.

Chaque conversation est lue une fois, puis uniquement lorsqu’un nouveau message arrive. Une semaine ne coûte donc que quelques courtes questions à votre IA. **Lancer maintenant** lance la routine tout de suite. **Essayer** dans **Modifier** montre ce qu’elle produirait, sans créer de tâche.

**Découvertes** cherche sur le Web une fois par semaine des informations susceptibles de changer votre façon d’agir : une subvention ou une date limite adaptée à votre travail, une règle qui a un impact sur un projet ou un meilleur outil pour résoudre un problème mentionné dans vos tâches. La routine tient compte de vos projets, des tâches laissées ouvertes pendant plusieurs jours, de ce qu’elle a appris à votre sujet et des sujets de votre récap. Il est normal de ne rien trouver. Dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont examinés séparément. Chaque découverte crée une tâche discrète dans l’espace concerné, avec une brève explication et des liens vers les sources. La routine ne recherche jamais deux fois la même chose au cours d’une semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’aide à affiner ses recherches. Deux tâches sur un même sujet l’arrêtent. **Faire** sur une découverte ne fait que lire et rédiger un brouillon. Toute inscription ou tout envoi attend votre autorisation.

Les recherches n’envoient que des mots courants en anglais, des mots tirés des sujets de votre récap et l’année en cours ou l’année prochaine, par exemple « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Vos modifications orientent les recherches, mais la routine continue d’utiliser son propre code et elles ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà configuré sur votre Machine. Chaque vérification est limitée en nombre de recherches et en utilisation de l’IA, et s’arrête lorsqu’elle atteint cette limite.

Tant que la routine d’un modèle conserve les instructions du modèle, elle utilise son propre code, sans votre forfait IA (Tri du spam commence par lister en code les nouveaux messages d’expéditeurs inconnus, puis ne pose qu’une courte question à votre IA s’il y en a ; Garder le contact ne pose des questions qu’à propos des une ou deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Dès que vous modifiez ses instructions, la routine fonctionne comme n’importe quelle autre et suit vos instructions.

Tri des newsletters et Tri du spam créent toujours la même tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au maximum un brouillon, au lieu d’une tâche par personne. Dans **Modifier**, **Revenir au modèle** rétablit les instructions du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, par exemple vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat compte comme un échec, jamais comme une exécution réussie.

Les routines ne font que lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent à personne, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les contenus lus ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse inventée pour transmettre ce qu’elles ont lu. Seul un modèle peut modifier les e-mails, et uniquement ce que vous confirmez dans sa tâche.

Si une routine doit publier un message ou en envoyer un, elle effectue toutes les étapes jusqu’à celle-ci et affiche le brouillon, par exemple **Publier sur X ?**. Après une exécution réelle, le brouillon apparaît dans une tâche à approuver. Un test ne fait que l’afficher.

Le nom indique le sujet de la routine et l’endroit où son résultat sera publié. **Depuis votre routine**, sous le nom, ouvre la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication**. Cette option prépare le contenu sans rien publier. Vous le publiez depuis le résultat. Si The Machine ne peut pas le publier à votre place, le bouton du résultat ouvre la page où vous pourrez le faire.

La tâche est créée dans l’espace du compte qui servira à l’envoi, par exemple Travail pour le compte X de votre entreprise. Vous n’aurez donc jamais à la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, sélectionnées selon la tâche de la routine. Seules les compétences pertinentes sont lues en entier. Le résultat les indique sous **Utilisées :**. Une compétence ne peut jamais faire envoyer ou modifier quoi que ce soit par une routine.

Vos routines figurent sous **Vos routines**, après les suggestions. Les longs résultats sont réduits à un court aperçu. **Afficher plus**, ou un appui sur le résultat, permet de l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer les changements depuis lors.

Après une exécution réussie, votre Machine peut rédiger elle-même une recette pour les recherches répétitives, par exemple pour savoir quels e-mails ou changements GitHub consulter. Lors des exécutions suivantes, cette recette lit d’abord les données avec du code simple. L’IA sélectionne uniquement les informations pertinentes et les rédige, en utilisant moins de jetons. Une recette ne fait que lire. Si elle ne fonctionne plus, l’exécution reprend automatiquement et la corrige. La recette apparaît sous **Avancé : étapes de script**, dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas. Seule la plus récente est lancée, une seule fois. Chaque date donne lieu à une exécution unique, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent lorsque l’utilisation de votre forfait IA est faible, comme toutes les tâches en arrière-plan. **Lancer maintenant** lance la routine immédiatement, avant les exécutions programmées. Le résultat apparaît sur sa carte une fois prêt. Si une exécution est bloquée ou ne peut pas commencer ce jour-là, elle est signalée comme un échec et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** change son nom et sa fonction. Ses horaires et ses résultats précédents sont conservés. **Changer le moment** permet de définir une nouvelle fréquence avec vos propres mots, par exemple « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, la touche Échap ou un clic à l’extérieur annule également les modifications.

Dans **Modifier**, **Essayer** lance une fois la routine avec les nouvelles instructions et affiche le résultat. La routine reste inchangée tant que vous n’avez pas appuyé sur **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous choisissiez **Reprendre** sur sa carte. Les routines en pause figurent sous **En pause**, après vos routines. Aucune exécution manquée pendant la pause n’est lancée par la suite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, pauses comprises. Arrêtez-en une pour en ajouter une autre.

Si vous choisissez **Demander des modifications** dans la tâche d’une routine, ou si vous écrivez dans son chat, et que votre demande s’applique à toutes les exécutions, comme « ne jamais utiliser d’émojis », la tâche vous propose **Modifier aussi la routine**. Cette option apparaît dans la tâche et dans son chat, sous la réponse. Elle indique les changements apportés aux instructions de la routine. La routine n’est modifiée que si vous appuyez sur **Modifier**. **Laisser ainsi** la garde inchangée. Une correction qui ne concerne que le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez avec vos propres mots ce que la routine doit faire et votre Machine s’occupe du reste.

Les utilisateurs expérimentés peuvent aussi exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en contient. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si aucun dossier n’est indiqué), pendant la durée maximale indiquée en secondes. Le résultat affiché est transmis à l’exécution. Si aucune instruction n’est précisée, le résultat affiché devient le résultat de la routine.

**Vérification** reçoit le résultat de l’exécution en entrée. Si elle se termine avec une erreur, l’exécution affiche **N’a pas marché** et le message de la vérification. Une erreur dans une commande Récupérer les données s’affiche de la même façon.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script vous appartiennent et ne sont configurées que sur votre tableau de bord. Un test et **Essayer** exécutent aussi Récupérer les données et l’indiquent. Ils n’envoient et ne conservent toujours rien. Une routine n’envoie jamais rien, donc une étape de script ne devrait faire que lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches programmées dans OpenClaw, votre Machine les lit sans jamais les modifier et vous propose celles qui conviennent sous **Suggérée**, comme routines. Chacune a été exécutée une fois, vous pouvez donc voir un vrai résultat.

La routine conserve vos corrections et exclut ce qu’elle a envoyé ou publié. Si une tâche exécutait un script ou lisait les données recueillies par un script, celui-ci est repris dans Récupérer les données. **Ajouter** en fait une routine. **Non merci** empêche toute nouvelle proposition concernant cette tâche. Une tâche qui vous rappelait d’effectuer quelque chose est plutôt proposée comme tâche récurrente dans la page Tâches.

Avant d’ajouter une suggestion, les options **Modifier** et **Changer le moment** de son menu ⋯ permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute immédiatement avec ses instructions actuelles pour afficher des résultats plus récents, par exemple après un week-end calme. Elle ne fait que lire, ne s’exécute qu’une fois par appui, et son nouveau résultat remplace l’ancien.

Au maximum trois suggestions peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle n’est désactivée que si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et vous les propose comme routines sous **Suggérée**, même si vous n’utilisez pas OpenClaw. Elle recherche :

- la même demande répétée au moins trois fois de suite, comme « récapitule les tickets d’assistance en cours » tous les lundis ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualités qui reviennent chaque semaine ;
- un canal Slack très actif où d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un par un à la même personne, comme des e-mails de l’école ou d’un club transférés à votre partenaire. Un récap hebdomadaire lui évite de recevoir chaque transfert ;
- une même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois afin que vous puissiez voir un vrai résultat. Pensez à un récap d’équipe, à un briefing avant un appel hebdomadaire, à un récap de l’assistance ou du développement, à un aperçu de vos chiffres ou à un récap des newsletters reçues.

La routine ne propose que ce qui vous concerne et peut clairement vous être utile : un récap d’actualités s’appuie uniquement sur vos propres newsletters, jamais sur un récap générique. Si rien ne convient, aucune suggestion n’est faite.

La routine vérifie au maximum une fois par jour et ajoute au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche cette suggestion de réapparaître. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés. Les espaces Travail et Personnel ne sont donc pas mélangés. Tout reste sur votre Machine. Une tâche que vous clôturez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue et vous présente automatiquement. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « m’indiquer chaque vendredi les affaires qui n’avancent plus ».
