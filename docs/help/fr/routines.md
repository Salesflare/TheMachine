---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme un récap de vos ventes en cours le lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: 0b6363b7a7bc21a5
---
## En créer une

Ouvrez **Routines** dans la barre latérale et indiquez en une phrase ce qu’elle doit faire et quand : « tous les lundis à 9 h, récapitule mes ventes en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans heure précisée, la routine s’exécute à 8 h. L’heure est celle de votre Machine. La première exécution lui donne un nom court.

**Ajouter** lance d’abord un test, pour que vous puissiez voir le résultat avant de la conserver. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la programme selon le rythme choisi, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Modèles

Dans **Modèles**, au bas de la page Routines, sélectionnez **Ajouter** pour activer une routine prédéfinie. Elle s’exécute tout de suite, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Abonnements et essais une fois par mois). Sa carte affiche son texte, comme pour n’importe quelle routine. **Modifier** permet de changer son texte ou son nom.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçues et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement dans le spam en une semaine. **Activer** l’ajoute, comme **Ajouter** le fait ici. **Non merci** signifie que la suggestion ne sera plus affichée. Les modèles que vous avez déjà eus ne le sont jamais.

**Tri des newsletters** crée une tâche par catégorie (travail et personnel) avec les newsletters reçues la veille. Pour chacune, vous pouvez choisir **Garder** ou **Se désabonner**. Le désabonnement utilise le lien en un clic de la liste, ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Si cette page demande une connexion, un captcha ou un choix, c’est à vous de vous en occuper : la ligne indique pourquoi, avec **Ouvrir la page de désabonnement**.

Vous voulez seulement éviter de recevoir des tâches à propos d’une liste, tout en gardant ses e-mails ? Dans le chat de l’un de ses messages, dites : « Rien de cette liste ne nécessite une tâche ».

Les reçus, commandes et avis de paiement sont ignorés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont répertoriés sous le nom de leur auteur. Vous ne serez jamais désabonné du groupe. Si l’expéditeur ne propose pas lui-même de désabonnement, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par catégorie avec les e-mails d’expéditeurs inconnus qui semblent être du spam. Pour chacun, choisissez **Spam** ou **Pas du spam**. Outlook déplace le spam dans les courriers indésirables et Gmail le signale comme spam. La vérification a lieu toutes les heures, le spam est donc généralement repéré avant que vous ne le voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails dans le spam. Dans ce cas, **Spam** affiche un lien pour le signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez vous-même participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

Un expéditeur que vous avez marqué **Pas du spam** ne vous sera plus signalé dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, parvient à nouveau dans cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un seul clic suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails provenant d’un groupe ou d’une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez déplacés vous-même dans le spam l’aident aussi à repérer les messages similaires.

Rien ne change avant que vous confirmiez dans la tâche ou que vous répondiez oui dans [la discussion](talk-live.md). Touchez un expéditeur pour lire son e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant que ses images se chargent. Depuis Tri du spam, ses images provenant du Web ne se chargent pas. L’expéditeur ne peut donc pas voir que vous avez ouvert le message.

Les expéditeurs pour lesquels vous avez fait un choix ne vous sont plus signalés. S’il n’y a ni newsletter ni spam un jour donné, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Quand vous avez fait un choix pour chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, les quelques newsletters qui méritent votre attention. Pour chacune, une phrase explique pourquoi elle vous concerne. Touchez-la pour lire l’e-mail ou sélectionnez **Ouvrir dans votre messagerie**. Seules les newsletters sont prises en compte, jamais les e-mails de personnes, les reçus ou les expéditeurs dont vous vous êtes désabonné. Les messages que vous avez déjà lus sont aussi exclus. Si rien ne ressort, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse en observant les messages que vous ouvrez, auxquels vous attribuez une étoile ou que vous archivez sans les lire, ainsi que vos choix **Plus comme ça** et **Moins comme ça** pour chaque sélection. Les sujets qu’elle recherche figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez-en un. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. Il n’envoie jamais de notification.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, dans la limite d’un quota quotidien, pour réduire les coûts. **Changer le moment** permet de définir l’heure. Si vous modifiez son texte, elle fonctionne ensuite comme n’importe quelle routine, selon vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche comprend un court message de vœux préparé là où vous avez l’habitude de leur parler, par exemple dans leur chat WhatsApp ou votre fil d’e-mails, dans leur langue. Le message est envoyé uniquement si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire et l’agenda Anniversaires de Google, consultés chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine hébergée par vos soins et d’un champ de date nommé Birthday dans la fiche d’une personne du Graph. Si aucun anniversaire n’est encore enregistré, le résultat indique **Aucune information sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés et lit le nom et la date d’anniversaire de chaque ami. Elle indique le nombre de personnes trouvées et celles qui correspondent à des personnes de votre Graph, selon leur prénom et leur nom. Les noms partagés par plusieurs personnes sont ignorés et répertoriés.

Seule l’option **Enregistrer** ajoute les informations à la fiche de chaque personne : son anniversaire et sa photo de profil Facebook si elle n’a pas encore de photo. Les anniversaires et les photos que vous définissez ici sont conservés, et une photo existante n’est jamais remplacée. Rien n’est écrit sur Facebook.

La page n’est jamais relue automatiquement : c’est la tâche qui le fait si vous sélectionnez **Importer à nouveau**. Vous devez être connecté à Facebook dans le navigateur. Si ce n’est pas le cas, touchez **Se connecter à Facebook** dans la tâche et connectez-vous sur cette page. Une fois connecté, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans le Graph de personne sont comptabilisés, avec quelques noms affichés. **Ajouter … aux contacts personnels** les ajoute tous en une fois, y compris après avoir sélectionné Enregistrer : chacun avec son nom et son anniversaire, sans jamais être partagé avec une Fleet Travail. Les noms déjà présents dans le Graph, ou ceux d’une personne que vous avez définitivement supprimée, sont ignorés. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

L’option **Annuler** dans la tâche supprime exactement ces personnes, y compris après **Importer à nouveau**.

**Abonnements et essais** consulte vos reçus, factures et avis de renouvellement une fois par mois, puis regroupe vos abonnements dans une seule tâche : le coût de chacun, sa prochaine date de facturation et un indicateur si un essai se termine ou si le prix augmente. Seuls les abonnements identifiés avec certitude sont affichés. Si aucun n’est trouvé, aucune tâche n’est créée.

Pour chaque abonnement, choisissez **Garder** ou **Résilier**. Un abonnement conservé ne sera plus signalé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon de message demandant la résiliation. Le message est envoyé uniquement si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour si un essai ou un renouvellement sera facturé dans les 7 jours et crée alors une tâche.

Pour que la résiliation soit effectuée sur le site, par exemple pour passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine s’en charge dans son navigateur et vous demande confirmation pour toute action qui dépasse votre demande (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de prendre des nouvelles d’un proche, uniquement quand il y a une bonne raison de le faire. Sur sa carte, choisissez les personnes à inclure dans une courte liste de contacts avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Supprimez une personne avec ×.

Un rappel est créé uniquement si vous n’avez pas parlé à cette personne depuis bien plus longtemps que d’habitude et s’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa fiche, une promesse toujours en suspens ou un message auquel vous n’avez jamais répondu.

Les nouvelles liées à une date encore à venir, comme un déménagement le mois prochain, sont réexaminées juste après cette date, à partir de ses messages les plus récents. Une seule tâche est créée, avec la raison et un court message préparé là où vous avez l’habitude de parler, dans sa langue. Il est envoyé uniquement si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne et par mois, et aucun à une personne avec qui vous avez récemment parlé. L’option **Pas nécessaire** sur un rappel attend plus longtemps avant de vous le proposer de nouveau pour cette personne. Le délai s’allonge à chaque fois.

Elle n’envoie jamais de notification et reste personnelle : elle n’est jamais partagée avec une Fleet Travail, ne s’appuie jamais sur des informations professionnelles (ce qui est arrivé sur vos comptes professionnels, ou une promesse ou un fait concernant le travail) et rédige le message dans une conversation personnelle, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Effectuez une recherche sur le site avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Si vous le souhaitez, ajoutez des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche est une routine distincte : ajoutez-en une autre pour la suivante.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots que vous avez exclus sont d’abord vérifiés par un code simple.

Chaque nouvelle annonce qui répond aux critères est ouverte. Votre IA évalue l’état de l’article à partir de la photo et de la description, ainsi que le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche, avec pour chacune une photo, un titre, un prix et une brève évaluation. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Une fois la tâche marquée comme terminée, la trouvaille suivante crée une nouvelle tâche. Si une exécution ne trouve rien d’intéressant, rien ne change.

La routine reste raisonnable et peu coûteuse : une seule lecture de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour toutes vos recherches. Chaque vérification consiste en une courte question à votre IA et une photo. La première exécution vérifie les quelques annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes n’affichent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous l’indique avec **Ouvrir** pour voir la page dans le navigateur de The Machine. Connectez-vous ou effectuez vous-même la vérification. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne résout jamais de vérification à votre place. Elle ne contacte aucun vendeur, ne fait aucune offre et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet d’indiquer une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de choisir un autre rythme, par exemple « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les articles que vous achetez régulièrement, comme le café, la nourriture pour animaux ou les vitamines. Quand un nouvel achat est probablement nécessaire, une tâche indique l’article, la boutique, le dernier prix et la date de votre dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, lorsque The Machine peut vérifier qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez les informations et payez sur la page de la boutique. The Machine n’effectue jamais d’achat à votre place.

La routine a besoin d’au moins trois commandes du même article à intervalles réguliers. Un achat unique ou une période inhabituelle ne crée donc pas de tâche. Pour l’instant, elle lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande provenant de ces boutiques, avec une seule courte question par exécution. Ces tâches n’envoient jamais de notification. Une nouvelle commande de l’article clôt la tâche ouverte.

Tant que la routine d’un modèle conserve le texte du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait IA (Tri du spam répertorie d’abord par code les nouveaux messages d’expéditeurs inconnus et ne pose une seule courte question à votre IA que s’il y en a ; Garder le contact ne pose des questions qu’à propos des une ou deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Si vous modifiez le texte, la routine fonctionne ensuite comme n’importe quelle routine, selon vos instructions.

Tri des newsletters et Tri du spam créent toujours une seule tâche avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au maximum un brouillon, pas une tâche par personne. Dans **Modifier**, **Revenir au modèle** rétablit le texte du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans les éléments lus ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse créée pour transporter le contenu lu. Seul un modèle peut modifier des e-mails, et uniquement ce que vous confirmez dans sa tâche.

Quand une routine doit publier un message ou envoyer un e-mail, elle effectue toutes les étapes précédentes et affiche le brouillon, par exemple **Publier sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche à approuver. Un test affiche seulement le brouillon.

Le nom de la tâche indique son sujet et sa destination. L’option **Depuis votre routine** en dessous ouvre la routine. Le bouton indique l’étape, comme **Préparer une publication** : il prépare le contenu sans rien publier. Vous le publiez depuis le résultat. Si The Machine ne peut pas le faire à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche est créée dans la catégorie du compte utilisé pour l’envoi, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une routine peut suivre vos [compétences](skills.md) activées, en fonction de son objectif : seules les compétences pertinentes sont lues intégralement. Le résultat les indique sous **Utilisées :**. Une compétence ne permet jamais à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines figurent dans **Vos routines**, sous les suggestions éventuelles. Un résultat long est réduit à un aperçu. **Afficher plus**, ou un simple toucher, permet de l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut écrire automatiquement une recette pour les éléments à consulter de la même manière à chaque fois, comme les e-mails ou les modifications GitHub à examiner. Les exécutions suivantes les lisent d’abord à l’aide d’un code simple. L’IA sélectionne ensuite les éléments pertinents et rédige le résultat en utilisant moins de tokens. Une recette se contente de lire. Si elle cesse de fonctionner, la routine effectue elle-même la lecture et la corrige. La recette apparaît dans **Avancé : étapes de script**, dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent si votre forfait IA est peu utilisé, comme toutes les tâches en arrière-plan. **Lancer maintenant** démarre la routine tout de suite. Le résultat apparaît sur sa carte lorsqu’il est prêt.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** change son nom et son fonctionnement, sans toucher à son horaire ni aux résultats déjà obtenus. **Changer le moment** permet de définir un nouveau rythme avec vos propres mots, par exemple « tous les jours de la semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi appuyer sur Échap ou cliquer en dehors pour annuler.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles instructions et affiche le résultat. La routine ne change pas tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur la carte. Les routines en pause apparaissent sous **En pause**, en dessous de vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous sélectionnez **Demander des modifications** dans la tâche d’une routine, ou écrivez dans son chat, et que votre remarque concerne toutes les exécutions, par exemple « ne jamais utiliser d’émoji », la tâche vous propose **Modifier aussi la routine**, dans la tâche et dans son chat, sous la réponse. Elle indique les changements apportés au texte de la routine. Celle-ci ne change que si vous sélectionnez **Modifier**. **Laisser ainsi** conserve la routine telle quelle. Une correction portant uniquement sur le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez ce que la routine doit faire avec vos propres mots et votre Machine s’occupe du reste.

Les utilisateurs avancés peuvent aussi faire exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en contient. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si aucun n’est indiqué), pendant au plus le nombre de secondes défini. Le résultat de la commande est transmis à la routine. Si vous n’ajoutez aucune instruction, ce résultat est affiché tel quel.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine par une erreur, la routine affiche **N’a pas marché** avec le message de vérification. Une commande Récupérer les données qui échoue affiche le même type de message.

Une commande tient sur une ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script sont les vôtres et ne sont définies que dans votre tableau de bord. Un test et l’option **Essayer** exécutent aussi Récupérer les données et vous l’indiquent. Ils n’envoient et ne conservent toujours rien. Une routine n’envoie jamais rien, une étape de script doit donc se contenter de lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier et vous propose celles qui peuvent devenir des routines sous **Suggérée**. Chacune a été exécutée une fois, vous pouvez donc voir un résultat réel.

La routine conserve vos corrections à la tâche et exclut ce qu’elle a envoyé ou publié. Si une tâche exécutait un script ou lisait des données recueillies par une autre tâche scriptée, elle les reprend dans Récupérer les données. **Ajouter** en fait une routine. **Non merci** empêche toute nouvelle proposition de cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt comme une proposition de tâche récurrente dans To-do.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine avec **Modifier** et **Changer le moment**, dans son menu ⋯. **Relancer** l’exécute avec ses instructions actuelles pour obtenir de nouveaux résultats, par exemple après un week-end calme. Elle se contente de lire, s’exécute une fois par sélection et son nouveau résultat remplace l’ancien.

Trois suggestions au maximum peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle est désactivée uniquement si vous sélectionnez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## À partir de vos activités

Votre Machine repère aussi les activités que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle cherche notamment :

- la même demande au moins trois fois de suite, par exemple « récapitule les tickets d’assistance en cours » tous les lundis ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualité reçus chaque semaine ;
- un canal Slack actif auquel d’autres personnes écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme les messages de l’école ou du club à votre partenaire : un récap hebdomadaire lui évite de les transférer ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a été exécutée une fois pour que vous puissiez voir un résultat réel. Vous pouvez créer, par exemple, un récap d’équipe, un résumé avant un appel hebdomadaire, un résumé de l’assistance ou du développement, un suivi de vos chiffres ou un récap des newsletters que vous recevez.

Les suggestions sont réservées aux contenus qui vous concernent et sont clairement utiles : un récap d’actualités porte uniquement sur vos newsletters, jamais sur des actualités générales. Si rien ne correspond, aucune suggestion n’est créée.

La routine vérifie les activités au maximum une fois par jour et propose au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche le retour de cette suggestion. Les transferts et les réponses restent associés au compte d’où ils ont été envoyés, Travail et Personnel ne sont donc pas mélangés. Toutes les données restent sur votre Machine. Une tâche que vous terminez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles ventes sont au point mort ».
