---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue automatiquement, à intervalles réguliers, comme un récap du lundi sur vos transactions en cours. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: daa701b14e5e2599
---
## En créer une

Ouvrez **Routines** dans la barre latérale et indiquez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, fais le point sur mes transactions en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Appuyez ensuite sur **Ajouter**.

Sans heure précisée, l’exécution a lieu à 8 h. L’heure est celle de votre Machine. La première exécution lui donne un nom court.

**Ajouter** lance d’abord un essai pour que vous puissiez voir le résultat avant de la conserver. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** l’active selon le rythme choisi, **Modifier** permet d’essayer d’autres formulations ou un nouveau nom, et **Annuler** la supprime.

## Modèles

Dans **Modèles**, au bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute tout de suite, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Abonnements et essais une fois par mois). Sa carte affiche sa formulation comme celle de n’importe quelle routine. **Modifier** permet de changer cette formulation ou son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçu et ce que la routine ferait, avec les boutons **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement vers le spam en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. **Non merci** signifie que la suggestion ne réapparaîtra pas. Un modèle que vous avez déjà utilisé ne vous est jamais proposé de nouveau.

**Tri des newsletters** crée une tâche par espace (travail et personnel) avec les newsletters reçues la veille. Chacune propose **Garder** ou **Se désabonner**. Le désabonnement utilise le lien de désabonnement en un clic de la liste, ou son adresse de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Si cette page demande une connexion, un captcha ou un choix, c’est à vous de vous en occuper. La ligne indique pourquoi, avec **Ouvrir la page de désabonnement**.

Vous voulez seulement éviter de créer des tâches à partir des e-mails d’une liste, tout en continuant à les recevoir ? Écrivez « Aucun e-mail de cette liste ne nécessite de tâche » dans le chat de l’un de ces e-mails.

Les reçus, les commandes et les avis de paiement sont exclus. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont affichés sous le nom de leur expéditeur et ne vous désabonnent jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, sa ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui semblent être du spam. Pour chacun, vous pouvez choisir **Spam** ou **Pas du spam**. Outlook déplace le spam dans les courriers indésirables et Gmail le signale comme spam. La vérification a lieu toutes les heures, donc le spam est généralement détecté avant que vous ne le voyiez. Les nouveaux e-mails indésirables sont ajoutés à la même tâche tant qu’elle est ouverte.

Une connexion Gmail en lecture seule, comme sur une Machine hébergée, ne permet pas de déplacer les e-mails vers le spam. Dans ce cas, **Spam** affiche un lien pour le signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne suffit à identifier une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur expéditeur, jamais au groupe.

La boîte de réception ne vous demande plus votre avis sur un expéditeur que vous avez indiqué comme **Pas du spam**. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, parvient de nouveau dans cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Une pression suffit à confirmer.

**Spam** ne déplace que l’e-mail concerné, jamais le reste de la conversation. Les e-mails provenant d’un groupe ou d’une liste de diffusion sont évalués de nouveau à chaque fois. Les e-mails que vous avez déplacés vous-même dans le spam aident aussi la routine à repérer des e-mails similaires.

Rien ne change avant votre confirmation dans la tâche ou votre accord dans [Parler](talk-live.md). Appuyez sur un expéditeur pour lire l’e-mail : il reste non lu et rien ne change. Depuis Tri du spam, les images provenant du Web ne se chargent pas, afin que l’expéditeur ne puisse pas savoir que l’e-mail a été ouvert. La routine ne vous demande plus votre avis sur les expéditeurs que vous avez évalués. S’il n’y a ni newsletter ni spam un jour donné, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois tous les expéditeurs évalués, la tâche est indiquée comme terminée et le bouton **Marquer comme fait** s’affiche.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, les quelques articles de newsletters qui méritent votre attention. Chaque article explique en une ligne pourquoi il vous intéresse. Appuyez dessus pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. La routine ne sélectionne que des newsletters, jamais des e-mails de personnes, des reçus, des expéditeurs dont vous vous êtes désabonné ou des e-mails que vous avez déjà lus. Si aucun article ne se démarque, aucune tâche n’est créée.

Elle apprend ce qui vous intéresse en fonction des e-mails que vous ouvrez, que vous marquez d’une étoile ou que vous archivez sans les avoir lus, ainsi que de vos choix **Plus comme ça** et **Moins comme ça** pour chaque article. Les sujets qu’elle sélectionne sont affichés sur la carte de la routine, dans les sections **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez-en un vous-même. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. La routine n’envoie jamais de notification.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, dans la limite d’un quota quotidien pour réduire les coûts. **Changer le moment** permet de choisir l’heure. Dès que vous modifiez sa formulation, elle fonctionne comme n’importe quelle routine à partir de vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche comprend un court message de vœux rédigé dans l’endroit où vous échangez habituellement avec la personne, comme son chat WhatsApp ou votre fil d’e-mails, et dans sa langue. Le message n’est envoyé que si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (événements d’anniversaire Google et agenda Anniversaires, consultés chaque matin même s’ils ne sont pas synchronisés, et agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucune source ne contient encore d’anniversaire, le résultat indique **Aucune information sur les anniversaires** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de consulter la page des anniversaires de Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, la fait défiler jusqu’à ce que tous les mois soient chargés, puis relève le nom et la date d’anniversaire de chaque ami. Elle indique combien d’anniversaires elle a trouvés et quelles personnes correspondent à des membres de votre Graph selon leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seul **Enregistrer** les conserve, sur la page de chaque personne : son anniversaire et, si elle n’a pas encore de photo, sa photo de profil Facebook. Les anniversaires et photos que vous ajoutez de cette façon sont conservés, et une photo déjà présente n’est jamais remplacée. Aucune information n’est écrite sur Facebook.

La routine ne consulte pas de nouveau Facebook toute seule. Pour le faire, appuyez sur **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est consultée automatiquement. The Machine ne se connecte jamais à votre place.

Les amis absents de votre Graph sont comptabilisés, et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous à la fois, même après avoir appuyé sur Enregistrer : chacun avec son nom et sa date d’anniversaire, sans jamais les partager avec un Fleet Travail. Les personnes déjà présentes dans votre Graph, ou que vous avez supprimées définitivement, sont ignorées. Les rappels d’anniversaire restent réservés aux personnes à qui vous écrivez.

**Annuler** dans la tâche supprime exactement ces personnes, même après avoir appuyé sur **Importer à nouveau**.

**Abonnements et essais** consulte une fois par mois vos reçus, factures et avis de renouvellement, puis regroupe vos abonnements dans une seule tâche. Pour chacun, vous voyez son prix, la date du prochain prélèvement et un indicateur lorsqu’un essai se termine ou que le prix augmente. Seuls les abonnements identifiés avec certitude sont affichés. Si aucun n’est trouvé, aucune tâche n’est créée.

Pour chacun, choisissez **Garder** ou **Résilier**. Un abonnement conservé ne vous est plus présenté, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon de demande de résiliation, qui ne sera envoyé que si vous l’envoyez. Entre deux exécutions, la routine effectue une vérification quotidienne et crée une tâche si un essai ou un renouvellement entraîne un prélèvement dans les 7 jours.

Pour effectuer une action sur le site, comme passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine effectue l’action dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation (voir [Effectuer une action](do-it.md)).

**Garder le contact** vous invite de temps à autre à reprendre contact avec un proche, uniquement s’il y a une vraie raison de le faire. Sur sa carte, choisissez les personnes à inclure dans une courte liste de contacts avec qui vous échangez vous-même dans les deux sens depuis plusieurs mois. Supprimez une personne avec ×.

Un rappel n’apparaît que si vous n’avez pas échangé depuis bien plus longtemps que d’habitude et qu’il y a une raison précise de le faire : une nouvelle qu’elle a partagée, y compris dans le résumé de sa page, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Une nouvelle dont la date est encore à venir, comme un déménagement le mois prochain, est réexaminée juste après cette date, en tenant compte des derniers messages échangés. Une seule tâche indique la raison et propose un court message rédigé dans l’endroit où vous échangez habituellement, dans la langue de la personne. Le message n’est envoyé que si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine et un par personne par mois. Elle n’en envoie pas aux personnes avec qui vous avez récemment échangé. **Pas nécessaire** sur un rappel fait attendre plus longtemps avant le prochain rappel pour cette personne, et ce délai augmente à chaque fois.

La routine n’envoie jamais de notification et reste personnelle : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des informations professionnelles (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige un message dans une conversation personnelle si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Effectuez votre recherche avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Si vous le souhaitez, ajoutez des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas de “pour pièces” ». Chaque recherche est une routine distincte : ajoutez-en une autre pour surveiller une nouvelle recherche.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots à exclure sont d’abord vérifiés avec du code simple.

Chaque nouvelle annonce qui passe ces filtres est ouverte. Votre IA évalue l’état de l’article à partir de la photo et de la description, ainsi que le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche, chacune avec une photo, un titre, un prix et une évaluation en une ligne. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles annonces s’ajoutent en haut de la liste, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme terminée pour que la prochaine trouvaille crée une nouvelle tâche. Une exécution sans annonce intéressante ne change rien.

La routine reste respectueuse des sites et peu coûteuse : une seule consultation de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question posée à votre IA, avec une photo. La première exécution vérifie les annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes ne présentent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un test anti-robot ou bloque la consultation, une tâche vous l’indique avec le bouton **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou effectuez le test vous-même. La prochaine exécution relancera la consultation. The Machine ne se connecte jamais à votre place, ne résout jamais de test et ne contacte jamais un vendeur, ne fait jamais d’offre et n’achète jamais rien.

**Modifier la recherche** sur la carte de la routine permet de saisir une nouvelle adresse ou de changer les filtres. **Changer le moment** permet de choisir un autre rythme, par exemple « toutes les 6 heures ».

**Réachats** repère les confirmations de commande de boutiques en ligne dans vos e-mails et détecte les achats que vous répétez, comme le café, la nourriture pour animaux ou les vitamines. Quand un nouvel achat est probablement nécessaire, la routine crée une tâche indiquant l’article, la boutique, le dernier prix payé et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez la commande et payez sur le site de la boutique. The Machine n’achète jamais rien pour vous.

Il faut au moins trois commandes du même article à un rythme régulier. Un achat ponctuel ou un intervalle inhabituel ne crée donc aucune tâche. Pour le moment, la routine consulte les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, au moyen d’une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez à nouveau l’article, la tâche en cours est clôturée.

Tant que la routine d’un modèle conserve sa formulation, elle s’exécute avec son propre code, sans utiliser votre forfait d’IA (Tri du spam repère d’abord dans le code les nouveaux e-mails d’expéditeurs inconnus, et ne pose une courte question à votre IA que s’il y en a. Garder le contact ne pose de questions que sur les une ou deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Dès que vous modifiez sa formulation, la routine fonctionne comme les autres, à partir de vos instructions.

Tri des newsletters et Tri du spam créent toujours la même tâche, avec un choix pour chaque e-mail. Si vous modifiez Anniversaires, la routine donne son résultat et propose au maximum un brouillon, au lieu de créer une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit sa formulation d’origine.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine consulte les informations dont elle a besoin, comme vos messages, vos rendez-vous et le Graph, puis affiche le résultat dans la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent des pages trouvées dans les éléments consultés ou dans une recherche, des adresses de page simples et des sites connus, jamais une adresse fabriquée pour transmettre les informations qu’elles ont lues. Seul un modèle peut modifier des e-mails, et uniquement ce que vous confirmez dans sa tâche.

Quand une routine doit publier un message ou envoyer un e-mail, elle effectue tout ce qui précède cette étape et affiche le brouillon, par exemple **Publication sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche à approuver. Une exécution d’essai l’affiche simplement.

Son nom indique son sujet et sa destination. Le bouton **De votre routine** qui se trouve dessous ouvre la routine. Un autre bouton indique l’étape à effectuer, par exemple **Préparer une publication** : il prépare le contenu sans rien publier. Vous pouvez le publier depuis le résultat. Si The Machine ne peut pas le publier à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche apparaît d’abord dans l’espace du compte depuis lequel le contenu sera envoyé, comme Travail pour le compte X de votre entreprise. Vous n’avez donc jamais à la déplacer.

Une routine peut utiliser vos [compétences](skills.md) activées, selon ce qu’elle fait : seules les compétences pertinentes sont lues en entier. Le résultat les indique sous **Utilisées :**. Une compétence ne permet jamais à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines apparaissent sous **Vos routines**, après les suggestions éventuelles. Les résultats longs sont réduits à un aperçu. Appuyez sur **Afficher plus** ou sur le résultat pour l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut rédiger elle-même une recette pour automatiser les opérations de lecture répétitives, comme les e-mails ou les changements GitHub à consulter. Les exécutions suivantes commencent par ces vérifications, effectuées avec du code simple. L’IA sélectionne ensuite les éléments pertinents et rédige le résultat en utilisant moins de jetons. Une recette se contente de lire. Si elle cesse de fonctionner, la routine reprend automatiquement la lecture et corrige le problème. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une seule fois. Chaque date ne donne lieu qu’à une exécution, même après un redémarrage.

Les routines s’exécutent une à la fois et attendent si votre forfait d’IA est presque épuisé, comme pour les autres tâches en arrière-plan. **Lancer maintenant** démarre une exécution immédiatement. Son résultat apparaît sur la carte dès qu’il est prêt.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son fonctionnement. Son heure d’exécution et ses résultats précédents sont conservés. **Changer le moment** permet de choisir un nouveau rythme avec vos propres mots, par exemple « chaque jour de la semaine à 8 h ». Les deux options affichent **Enregistrer** et **Annuler**. Sur un ordinateur, la touche Échap ou un clic à l’extérieur annule également les modifications.

Dans **Modifier**, **Essayer** exécute une fois la nouvelle formulation et affiche le résultat. La routine ne change pas tant que vous n’appuyez pas sur **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous appuyiez sur **Reprendre** sur la carte. Les routines en pause apparaissent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas relancées. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Quand vous choisissez **Demander des modifications** sur une tâche de routine ou que vous écrivez dans son chat, et que votre remarque concerne toutes les exécutions, par exemple « ne jamais utiliser d’émoji », la tâche vous propose **Modifier aussi la routine**, dans la tâche et dans son chat sous la réponse. L’option indique ce qui va changer dans la formulation de la routine. Celle-ci n’est modifiée que si vous appuyez sur **Modifier**. **Laisser ainsi** conserve la routine telle quelle. Une correction portant uniquement sur le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez ce que la routine doit faire avec vos propres mots et votre Machine s’occupe du reste.

Pour les utilisateurs avancés, une routine peut aussi exécuter vos propres commandes sur votre Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** n’affiche les étapes que si la routine en contient déjà. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si celui-ci est vide) et pendant la durée maximale indiquée en secondes. Le résultat de la commande est transmis à l’exécution pour qu’elle le traite. Si aucune instruction n’est fournie, le résultat de la commande devient le résultat de la routine.

**Vérification** reçoit le résultat de l’exécution en entrée. Si la commande se termine sur une erreur, l’exécution affiche **N’a pas marché** avec le message de vérification. Une erreur dans une commande Récupérer les données s’affiche de la même façon.

Une commande doit tenir sur une seule ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script vous appartiennent et ne sont configurées que sur votre tableau de bord. Les essais et **Essayer** exécutent aussi Récupérer les données et l’indiquent. Ils n’envoient et ne conservent toujours rien. Une routine n’envoie jamais rien, donc une étape de script ne doit effectuer que des opérations de lecture.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit (sans jamais les modifier) et propose celles qui conviennent comme routines, sous **Suggérée**. Chacune a été exécutée une fois : vous pouvez donc voir un vrai résultat.

La routine conserve les corrections apportées à la tâche et retire les éléments envoyés ou publiés. Si une tâche exécutait un script ou lisait des données recueillies par un script, celui-ci est repris comme étape Récupérer les données. **Ajouter** en fait une routine. **Non merci** empêche toute nouvelle suggestion pour cette tâche. Une tâche qui vous rappelait quelque chose apparaît plutôt dans la page Tâches sous forme de suggestion de tâche récurrente.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment** dans son menu ⋯ permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute immédiatement avec sa formulation actuelle pour afficher des résultats plus récents, par exemple après un week-end calme. Elle se contente de lire, ne s’exécute qu’une fois par pression et son nouveau résultat remplace l’ancien.

Trois suggestions au maximum peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne la désactive que si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches actives.

## À partir de vos habitudes

Votre Machine remarque aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle repère notamment :

- la même demande effectuée au moins trois fois de suite, comme « fais le point sur les tickets de support en cours » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- les newsletters et les e-mails d’actualités reçus chaque semaine ;
- un canal Slack actif où d’autres personnes écrivent chaque semaine ;
- les e-mails que vous transférez un par un à la même personne, comme les e-mails de l’école et des activités extrascolaires que vous transférez à votre partenaire. Un récap hebdomadaire lui évite de les transférer ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour que vous puissiez voir un vrai résultat. Pensez à un récap d’équipe, à un résumé avant un appel hebdomadaire, à un résumé sur le support ou le développement, à un suivi de vos chiffres ou à un récap des newsletters que vous recevez.

La routine ne propose que des suggestions qui vous sont propres et clairement utiles : un récap d’actualités ne porte que sur vos propres newsletters, jamais sur l’actualité en général. Si rien ne convient, aucune suggestion n’est faite.

La routine effectue au maximum une vérification par jour et ajoute au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche une suggestion de réapparaître. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés. Les espaces Travail et Personnel ne sont donc pas mélangés. Tout reste sur votre Machine. Une tâche que vous clôturez régulièrement apparaît plutôt comme une suggestion de tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue toute seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles transactions sont au point mort ».
