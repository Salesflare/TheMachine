---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme un récap de vos affaires en cours le lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: 15a344985cbd3f80
---
## En créer une

Ouvrez **Routines** dans la barre latérale et indiquez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, récapitule mes affaires en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis appuyez sur **Ajouter**.

Sans horaire indiqué, elle s’exécute à 8 h. L’heure utilisée est celle de votre Machine. La première exécution lui donne un nom court.

**Ajouter** lance d’abord un test, pour que vous puissiez voir le résultat avant de la garder. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la programme au rythme choisi, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Modèles

Sous **Modèles**, en bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute tout de suite une première fois, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Abonnements et essais une fois par mois). Sa fiche affiche son texte, comme pour n’importe quelle routine, et **Modifier** permet de le changer, ainsi que son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique leur nombre et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même manière si au moins 5 e-mails ont été déplacés manuellement vers le spam en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que cette proposition ne reviendra pas. Il en va de même pour un modèle que vous avez déjà utilisé.

**Tri des newsletters** crée une tâche par espace (travail et personnel) avec les newsletters reçues la veille. Chacune propose **Garder** ou **Se désabonner**. Pour vous désabonner, la routine utilise le lien de désabonnement en un clic de la liste, ou lui envoie un e-mail depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Si vous devez vous connecter, passer un captcha ou faire des choix sur cette page, c’est à vous de le faire : la ligne en indique la raison, avec **Ouvrir la page de désabonnement**.

Vous souhaitez simplement qu’aucune tâche ne soit créée pour une liste, tout en continuant à recevoir ses e-mails ? Dans le chat de l’un de ces e-mails, dites : « Aucun e-mail de cette liste ne doit créer de tâche ».

Les reçus, commandes et notifications de paiement sont exclus. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui semblent être des spams. Pour chacun, vous pouvez choisir **Spam** ou **Pas du spam**. Outlook déplace les spams dans Courrier indésirable et Gmail les signale comme spams. La routine vérifie les e-mails toutes les heures, donc les spams sont généralement repérés avant que vous ne les voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Si Gmail est connecté en lecture seule, comme sur une Machine hébergée, la routine ne peut pas déplacer les e-mails vers les spams. Dans ce cas, **Spam** affiche un lien pour les signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur auteur, jamais au groupe.

Vous ne serez plus interrogé sur un expéditeur pour lequel vous avez choisi **Pas du spam** dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, parvient à nouveau dans cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un seul appui suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez vous-même déplacés vers les spams aident aussi la routine à repérer les e-mails similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche. Appuyez sur un expéditeur pour lire son e-mail : il reste non lu et rien ne change. Dans Tri du spam, les images provenant du Web ne se chargent pas, afin que l’expéditeur ne puisse pas voir que l’e-mail a été ouvert. Vous ne serez plus interrogé sur les expéditeurs pour lesquels vous avez fait un choix. Si vous ne recevez ni newsletter ni spam un jour donné, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez choisi pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne en une seule tâche, une fois par jour, quelques articles de newsletter qui méritent votre attention. Chacun indique en une ligne pourquoi il vous intéresse. Appuyez dessus pour lire l’e-mail, ou choisissez **Ouvrir dans votre messagerie**. La routine ne traite que les newsletters, jamais les e-mails de personnes, les reçus ou les expéditeurs dont vous vous êtes désabonné, et jamais les e-mails déjà lus. Si aucun article ne ressort, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse en fonction des éléments que vous ouvrez, ajoutez aux favoris ou archivez sans les lire, ainsi que de vos choix **Plus comme ça** et **Moins comme ça** sur chaque sélection. Les sujets utilisés pour ses choix figurent sur la fiche de la routine, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez-en un. Les sujets en pointillés ont été appris par la routine. Un nouveau récap remplace celui qui est encore ouvert et n’envoie jamais de notification.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, dans la limite d’un quota quotidien pour réduire les coûts. **Changer le moment** permet de régler l’heure. Dès que vous modifiez le texte de la routine, elle s’exécute comme n’importe quelle routine, en utilisant votre texte.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes avec qui vous échangez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche contient un court message de vœux rédigé dans l’endroit où vous échangez habituellement avec la personne, par exemple son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Le message ne part que lorsque vous l’envoyez. Si personne n’a son anniversaire, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire de Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucun anniversaire n’a encore été trouvé, le résultat indique **Aucune information sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, la fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. Elle indique le nombre de personnes trouvées et celles qui correspondent à des personnes de votre Graph par leur prénom et leur nom. Les noms correspondant à plusieurs personnes sont ignorés et signalés dans la liste.

Seul **Enregistrer** les ajoute, sur la fiche de chaque personne : son anniversaire et sa photo de profil Facebook si elle n’en a pas encore. Les anniversaires et les photos que vous avez déjà enregistrés sont conservés, et une photo existante n’est jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne relit pas la page toute seule : utilisez **Importer à nouveau** dans la tâche pour la relancer. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche, puis connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptabilisés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous à la fois, même après avoir choisi Enregistrer : chacun avec son nom et son anniversaire, sans jamais les partager avec un Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou qui y figuraient avant d’être supprimées définitivement, sont ignorées. Les rappels d’anniversaire ne concernent que les personnes avec qui vous échangez.

**Annuler** dans la tâche supprime précisément ces personnes, même après **Importer à nouveau**.

**Abonnements et essais** lit une fois par mois les reçus, factures et avis de renouvellement de votre messagerie, puis regroupe vos abonnements dans une tâche : leur prix, leur prochaine date de facturation et un indicateur lorsqu’un essai se termine ou que le prix augmente. La liste ne contient que les abonnements identifiés avec certitude. Si aucun n’est trouvé, aucune tâche n’est créée.

Pour chaque abonnement, choisissez **Garder** ou **Résilier**. Un abonnement conservé ne vous sera pas proposé à nouveau, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon de demande de résiliation, qui ne sera envoyé que si vous l’envoyez. Entre deux vérifications mensuelles, la routine vérifie chaque jour et crée une tâche lorsqu’un essai ou un renouvellement est prévu dans les 7 jours.

Pour effectuer une démarche sur le site, comme passer à une formule gratuite, demandez-le dans le chat de la tâche. Votre demande vaut autorisation : The Machine effectue la démarche dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation (voir [Effectuer une action](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de prendre des nouvelles d’un proche, uniquement s’il y a une bonne raison de le faire. Sur sa fiche, choisissez les personnes à inclure dans une courte liste de personnes avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Supprimez une personne avec ×.

Un rappel n’apparaît que si cela fait bien plus longtemps que d’habitude que vous n’avez pas échangé avec la personne et qu’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa fiche, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, la routine la réévalue juste après cette date en tenant compte des derniers messages. Une seule tâche indique la raison et contient un court message rédigé dans l’endroit où vous échangez habituellement, dans la langue de la personne. Le message ne part que lorsque vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine et un par personne par mois. Elle n’en envoie aucun à une personne avec qui vous avez échangé récemment. **Pas nécessaire** sur un rappel retarde le prochain pour cette personne, et chaque nouveau choix le retarde davantage.

La routine n’envoie jamais de notification et reste personnelle : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur le travail (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige ses messages dans une conversation personnelle lorsqu’il y en a une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez la recherche sur le site avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche constitue une routine distincte : ajoutez-en une autre pour la recherche suivante.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots à exclure sont d’abord vérifiés avec du code simple.

Chaque nouvelle annonce qui passe ces premiers filtres est ouverte. Votre IA évalue l’état de l’objet à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche, chacune avec sa photo, son titre, son prix et une conclusion en une ligne. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, son nombre augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille crée une nouvelle tâche. Une exécution sans résultat intéressant ne change rien.

La routine reste raisonnable et peu coûteuse : une seule lecture de la recherche par exécution, au plus 6 annonces ouvertes par exécution avec une pause entre chacune, et au plus 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question à votre IA avec une seule photo. La première exécution vérifie les annonces les plus récentes et considère le reste comme déjà vu, afin que les exécutions suivantes ne montrent que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous en informe avec le bouton **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou effectuez la vérification vous-même, puis la routine relira la page lors de sa prochaine exécution. The Machine ne se connecte jamais et ne résout jamais de vérification à votre place. Elle ne contacte jamais les vendeurs, ne fait pas d’offre et n’achète rien.

**Modifier la recherche** sur la fiche de la routine permet de changer l’adresse ou les filtres, et **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans votre messagerie et repère les articles que vous achetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Lorsqu’un nouvel achat semble bientôt nécessaire, la routine crée une tâche indiquant l’article, la boutique, son dernier prix et la date de votre dernier achat. **Ouvrir dans la boutique** vous mène à sa page pour que vous puissiez l’acheter vous-même. Rien n’est acheté à votre place.

Il faut au moins trois commandes du même article à un rythme régulier. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour l’instant, la routine lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques et ne pose qu’une courte question par exécution. Ces tâches n’envoient jamais de notification. Une nouvelle commande de l’article clôt la tâche ouverte.

Tant qu’une routine de modèle conserve le texte du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait IA (Tri du spam liste d’abord en code les nouveaux e-mails d’expéditeurs inconnus et ne pose une courte question à votre IA que s’il y en a ; Garder le contact ne pose une question qu’à propos de la ou des deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Dès que vous modifiez le texte de la routine, elle s’exécute comme n’importe quelle routine, en utilisant votre texte.

Tri des newsletters et Tri du spam créent toujours la même tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au plus un brouillon, plutôt qu’une tâche par personne. **Revenir au modèle** dans **Modifier** restaure le texte du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit les éléments nécessaires, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient pas et ne modifient rien. Elles ouvrent les pages trouvées dans les éléments lus ou dans une recherche, les adresses de page simples et les sites connus, jamais une adresse inventée pour transmettre ce qu’elles ont lu. Seul un modèle modifie les e-mails, et uniquement ce que vous confirmez dans sa tâche.

Quand une routine doit publier ou envoyer un message, elle effectue toutes les étapes préalables et affiche le brouillon, par exemple **Publication à venir sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche pour approbation. Un test affiche seulement le brouillon.

Son nom indique le sujet et l’endroit où le résultat est publié. **Depuis votre routine**, en dessous, ouvre la routine. Le bouton indique l’étape à effectuer, comme **Préparer une publication** : le contenu est préparé, mais rien n’est publié. Publiez-le depuis le résultat. Si The Machine ne peut pas le publier à votre place, le bouton ouvre la page où vous pourrez le faire.

La tâche apparaît d’abord dans l’espace du compte utilisé pour l’envoi, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, sélectionnées selon la tâche de la routine. Seules celles qui sont pertinentes sont lues intégralement. Le résultat les indique sous **Utilisées :**. Une compétence ne peut jamais faire envoyer ou modifier quoi que ce soit par une routine.

Vos routines figurent sous **Vos routines**, après les suggestions éventuelles. Les longs résultats sont réduits à un aperçu : appuyez sur **Afficher plus** ou sur l’aperçu pour l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer elle-même une recette pour les éléments à lire qui restent les mêmes à chaque fois, comme les e-mails ou les changements GitHub à vérifier. Les exécutions suivantes les lisent d’abord avec du code simple. L’IA sélectionne ensuite les éléments pertinents et rédige le résultat, en utilisant moins de tokens. Une recette se contente de lire. Si elle ne fonctionne plus, l’exécution lit les éléments directement et corrige la recette. Elle apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Les routines s’exécutent une par une et attendent si votre forfait IA est presque épuisé, comme toutes les tâches en arrière-plan. **Lancer maintenant** démarre la routine immédiatement. Son résultat apparaît sur sa fiche lorsqu’il est prêt.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** change son nom et son fonctionnement, sans modifier son horaire ni ses résultats précédents. **Changer le moment** permet de choisir un nouveau rythme avec vos propres mots, comme « tous les jours de la semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi appuyer sur Échap ou cliquer à l’extérieur pour annuler.

Dans **Modifier**, **Essayer** exécute une fois la nouvelle version et en affiche le résultat. La routine reste inchangée tant que vous n’appuyez pas sur **Enregistrer**.

**Mettre en pause** arrête les exécutions jusqu’à ce que vous appuyiez sur **Reprendre** sur sa fiche. Les routines en pause figurent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées par la suite. **Arrêter** met fin définitivement à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous appuyez sur **Demander des modifications** dans la tâche d’une routine, ou si vous écrivez dans son chat, et que votre demande concerne toutes les exécutions, par exemple « ne jamais utiliser d’émoji », la tâche vous propose **Modifier aussi la routine**, dans la tâche et dans son chat, sous la réponse. Elle indique les changements apportés au texte de la routine. Celle-ci n’est modifiée que si vous appuyez sur **Modifier**. **Laisser ainsi** conserve la version actuelle. Une demande de modification limitée au brouillon n’affiche pas cette option.

## Avancé : étapes de script

Aucun script n’est nécessaire : indiquez avec vos propres mots ce que la routine doit faire et votre Machine s’occupe du reste.

Les utilisateurs avancés peuvent aussi exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** n’affiche les étapes que si la routine en contient. **Récupérer les données** exécute d’abord une commande dans son dossier (votre dossier personnel s’il n’est pas indiqué), pendant un maximum de la durée spécifiée en secondes. Le résultat de la commande est transmis à l’exécution. Sans texte de consigne, ce résultat devient le résultat de la routine.

**Vérification** reçoit le résultat de l’exécution en entrée. Si la commande se termine avec une erreur, la routine affiche **N’a pas marché** avec le message de la vérification. Une commande Récupérer les données qui échoue affiche le même résultat.

Une commande tient sur une ligne et s’exécute sans shell : pas de tube ni de variable. Les étapes de script vous appartiennent et ne sont définies que sur votre tableau de bord. Un test ou une exécution **Essayer** lance aussi Récupérer les données et l’indique. Rien n’est envoyé ni conservé. Une routine n’envoie jamais rien : une étape de script doit donc se contenter de lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit (sans jamais les modifier) et propose celles qui peuvent devenir des routines sous **Suggérée**. Chacune a déjà été exécutée une fois, vous pouvez donc consulter un résultat réel.

La routine conserve les corrections apportées à la tâche et ignore ce qu’elle a envoyé ou publié. Si une tâche exécutait un script ou lisait les résultats d’un script, celui-ci est repris dans Récupérer les données. **Ajouter** la transforme en routine. **Non merci** empêche toute nouvelle proposition de cette tâche. Si une tâche vous rappelait de faire quelque chose, elle apparaît plutôt comme une proposition de tâche récurrente dans Tâches.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine avec **Modifier** et **Changer le moment** dans son menu ⋯. **Relancer** l’exécute immédiatement avec son texte actuel pour afficher des résultats plus récents, après un week-end calme par exemple. Elle se contente de lire, s’exécute une fois par appui et son nouveau résultat remplace l’ancien.

Trois suggestions au maximum peuvent être en attente. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle n’est désactivée que si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches actives.

## D’après vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle recherche :

- la même demande au moins trois fois de suite, comme « récapitule les tickets d’assistance ouverts » tous les lundis ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualité reçus chaque semaine ;
- un canal Slack actif auquel d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un à un à la même personne, comme les messages de l’école ou du club à votre partenaire : un récap hebdomadaire lui évite ces transferts ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion précise ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a été exécutée une fois pour que vous puissiez consulter un vrai résultat. Pensez à un récap d’équipe, à un résumé avant un appel hebdomadaire, à un récap de l’assistance ou du développement, à un aperçu de vos chiffres ou à un récap des newsletters reçues.

La routine ne propose que des tâches qui vous sont propres et clairement utiles : un récap d’actualités ne porte que sur vos newsletters, jamais sur des actualités générales. Si aucune tâche ne convient, aucune suggestion n’est faite.

La routine vérifie les habitudes une fois par jour au maximum et propose une nouvelle suggestion par semaine au maximum, sans notification. **Non merci** empêche cette suggestion de revenir. Les transferts et les réponses restent associés au compte utilisé pour les envoyer : Travail et Personnel ne sont pas mélangés. Tout reste sur votre Machine. Une tâche que vous terminez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est un travail que votre Machine effectue seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « indique-moi chaque vendredi quelles affaires sont au point mort ».
