---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme le récap de vos ventes en cours chaque lundi. Elle ne fait que lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities
translated: 87fe1cee596fb9c3
---
## En créer une

Ouvrez **Routines** dans la barre latérale et indiquez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, récapitule mes ventes en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans heure indiquée, elle se lance à 8:00, selon l’horloge de votre Machine. Lors de son premier lancement, elle reçoit un nom court.

**Ajouter** commence par un lancement test, pour vous montrer le résultat avant que vous le gardiez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la lance au rythme prévu, **Modifier** essaie d’autres mots ou un nouveau nom, et **Annuler** l’abandonne.

## Modèles

Dans **Modèles**, en bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle se lance tout de suite, puis chaque matin à 7:30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche son texte, comme pour toute routine. **Modifier** permet de changer son texte ou son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçues et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement vers les spams en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la suggestion ne réapparaîtra pas. Les modèles déjà utilisés ne sont jamais proposés à nouveau.

**Tri des newsletters** crée une tâche par espace, travail et personnel, qui regroupe les newsletters de la veille. Pour chacune, vous pouvez choisir **Garder** ou **Se désabonner**. Le désabonnement utilise le lien en un clic de la liste, ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Si vous devez vous connecter, passer un captcha ou faire un choix, c’est à vous de le faire. La ligne indique pourquoi, avec l’option **Ouvrir la page de désabonnement**.

Vous voulez simplement ne plus recevoir de tâches concernant une liste, tout en gardant ses e-mails ? Dans le chat d’un de ses e-mails, dites « Aucun e-mail de cette liste ne nécessite de tâche ».

Les reçus, commandes et avis de paiement sont ignorés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont listés sous le nom de leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur n’a pas de lien de désabonnement, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Pour chaque e-mail, choisissez **Spam** ou **Pas du spam**. Outlook déplace les spams dans Courrier indésirable et Gmail les signale comme spam. La vérification a lieu toutes les heures, donc les spams sont généralement détectés avant que vous ne les voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Si Gmail est connecté en lecture seule, comme sur une Machine hébergée, il est impossible d’y déplacer des e-mails vers les spams. Dans ce cas, **Spam** affiche un lien pour le signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Une réponse commençant par « Re: » n’est considérée comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur auteur, jamais au groupe.

Vous ne serez plus interrogé sur un expéditeur que vous avez marqué **Pas du spam** dans cette boîte de réception. Si un expéditeur que vous avez marqué comme spam, dans la tâche ou dans votre boîte de réception, parvient à nouveau dans cette boîte, il apparaît dans la tâche suivante comme **Déjà signalé comme spam**, avec **Spam** déjà sélectionné. Un seul appui suffit pour confirmer.

**Spam** ne déplace que l’e-mail concerné, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous avez déplacés vous-même vers les spams l’aident aussi à repérer les e-mails similaires.

Rien ne change tant que vous ne confirmez pas dans la tâche ou ne répondez pas oui dans [Talk](talk-live.md). Appuyez sur un expéditeur pour lire son e-mail avant de choisir : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, les images provenant du Web ne se chargent pas, afin que l’expéditeur ne puisse pas voir que vous l’avez ouverte.

Les décisions prises pour un expéditeur ne vous sont pas redemandées. Si vous ne recevez aucune newsletter ou aucun spam pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez décidé pour chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour les quelques articles de newsletter qui valent votre temps, dans une seule tâche. Chaque article explique en une ligne pourquoi il vous concerne. Appuyez dessus pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. Seules les newsletters sont prises en compte, jamais les e-mails de personnes, les reçus ou les expéditeurs dont vous vous êtes désabonné, ni les contenus que vous avez déjà lus. Si aucun article ne sort du lot, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse en fonction des e-mails que vous ouvrez, marquez d’une étoile ou archivez sans les avoir lus, et de vos choix **Plus comme ça** et **Moins comme ça** pour chaque sélection. Les sujets choisis apparaissent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez-en un. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est encore ouvert, sans jamais envoyer de notification.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, avec une limite quotidienne pour réduire les coûts. **Changer le moment** permet de définir l’heure. Dès que vous modifiez le texte de la routine, elle s’exécute comme les autres routines, selon vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts habituels. Chaque tâche comprend un court message de vœux rédigé dans le service où vous échangez habituellement avec cette personne, comme son chat WhatsApp ou votre fil d’e-mails, et dans sa langue. Le message n’est envoyé que si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (événements d’anniversaire et agenda Anniversaires de Google, lus chaque matin même s’ils ne sont pas synchronisés, et agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucune source ne contient encore d’anniversaire, le résultat affiche **Aucune info sur les anniversaires pour l’instant** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Appuyez sur **Importer** : The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. Elle indique combien d’anniversaires ont été trouvés et qui correspond à des personnes de votre Graph, d’après leur prénom et leur nom. Les noms partagés par plusieurs personnes sont ignorés et répertoriés.

Seul **Enregistrer** les ajoute, sur la page de chaque personne : la date d’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Les dates d’anniversaire et les photos que vous avez déjà ajoutées restent inchangées, et une photo existante n’est jamais remplacée. Aucune donnée n’est écrite sur Facebook.

La lecture ne se relance pas automatiquement : il faut choisir **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois connecté, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans le Graph de personne sont comptabilisés, avec quelques noms. **Ajouter … comme contacts personnels** les ajoute tous en une fois, y compris après avoir sélectionné **Enregistrer** : chacun avec son nom et son anniversaire, sans jamais les partager avec une Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou que quelqu’un a supprimées définitivement, sont ignorées. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

L’option **Annuler** dans la tâche supprime exactement ces personnes, y compris après avoir choisi **Importer à nouveau**.

**Abonnements et essais** lit une fois par mois vos reçus, factures et avis de renouvellement, puis regroupe vos abonnements dans une seule tâche. Pour chacun, la tâche indique son coût, la date du prochain paiement et un signalement si un essai se termine ou si le prix augmente. Seuls les abonnements dont la détection est fiable sont affichés. Si aucun n’est trouvé, aucune tâche n’est créée.

Pour chacun, choisissez **Garder** ou **Résilier**. Un abonnement que vous gardez ne vous est plus présenté, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon de demande de résiliation, qui ne sera envoyé que si vous l’envoyez. Entre deux vérifications mensuelles, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement doit être facturé dans les 7 jours.

Pour que la résiliation soit effectuée sur le site, par exemple pour passer à une formule gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine effectue l’action dans son navigateur, mais toute action dépassant votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de reprendre contact avec un proche, uniquement s’il y a une vraie raison. Sur sa carte, choisissez les personnes à inclure parmi une courte liste de personnes avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Supprimez une personne avec ×.

Un rappel est envoyé uniquement si vous n’avez pas parlé à la personne depuis beaucoup plus longtemps que d’habitude et s’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, elle est réexaminée juste après cette date, en tenant compte des derniers messages. La routine crée une tâche avec la raison du rappel et un court message rédigé dans le service où vous échangez habituellement avec cette personne, dans sa langue. Le message n’est envoyé que si vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne par mois, et aucun à une personne avec qui vous avez échangé récemment. **Pas nécessaire** sur un rappel retarde le prochain pour cette personne, et le retarde davantage à chaque fois.

La routine n’envoie jamais de notification et reste personnelle : elle n’est jamais partagée avec une Fleet Travail, ne s’appuie jamais sur le travail (ce qui est arrivé sur vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige les messages dans une conversation personnelle si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche avec les filtres voulus, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, dans un rayon de 30 km, pas de “pour pièces” ». Chaque recherche est une routine distincte. Ajoutez-en donc une autre pour lancer une nouvelle recherche.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots que vous avez exclus sont d’abord vérifiés par du code simple.

Chaque nouvelle annonce correspondante est ouverte. Votre IA évalue son état à partir de la photo et de la description, ainsi que le vendeur d’après ses avis, sa note et l’ancienneté de son compte. Les bonnes annonces sont regroupées dans une tâche, chacune avec sa photo, son titre, son prix et un avis en une ligne. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille en crée une nouvelle. Une recherche qui ne donne rien de bon ne change rien.

La routine reste mesurée et peu coûteuse : une seule lecture de la recherche par lancement, au maximum 6 annonces ouvertes par lancement avec une pause entre elles, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification consiste en une courte question à votre IA avec une photo. Lors du premier lancement, elle vérifie les annonces les plus récentes et considère les autres comme déjà vues. Les lancements suivants ne concernent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous le signale avec **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez la vérification vous-même. La routine relira la page au prochain lancement. The Machine ne se connecte jamais à votre place, ne résout jamais de vérification et ne contacte jamais de vendeur, ne fait jamais d’offre et n’achète jamais rien.

**Modifier la recherche** sur la carte de la routine permet de remplacer l’adresse ou les filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande de boutiques en ligne dans votre messagerie et repère les articles que vous achetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Quand un nouvel achat est probablement nécessaire, la routine crée une tâche avec l’article, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine a besoin d’au moins trois commandes du même article, passées à intervalles réguliers. Un achat ponctuel ou un intervalle inhabituel ne crée donc aucune tâche. Pour l’instant, elle lit les boutiques qui fonctionnent avec Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, en posant une courte question par lancement. Ces tâches n’envoient jamais de notification. Une nouvelle commande du même article clôt la tâche ouverte.

**Relier les points** lit chaque semaine vos fils de discussion récents côte à côte, pour repérer des informations qui n’apparaissent que lorsqu’on rapproche plusieurs fils. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine. Chacune cite les messages mis en relation et propose un brouillon ou un plan. Les espaces Travail et Personnel ne sont jamais mélangés. Aucun rapprochement n’est fait si le lien est trop faible, si la date est passée ou si une tâche couvre déjà le sujet. Les fils déjà rapprochés ne le sont pas une deuxième fois. Si rien de clair n’est trouvé pendant une semaine, le résultat affiche **Rien de nouveau**.

Chaque fil est lu une fois, puis seulement à l’arrivée d’un nouveau message. Votre IA traite donc quelques courtes questions par semaine. **Lancer maintenant** lance la routine tout de suite. **Essayer** dans **Modifier** montre ce qu’elle créerait, sans créer de tâches.

Tant que la routine d’un modèle conserve le texte du modèle, elle fonctionne avec son propre code, sans utiliser votre forfait IA (Tri du spam commence par lister en code les nouveaux e-mails d’expéditeurs inconnus, puis pose une courte question à votre IA uniquement s’il y en a. Garder le contact pose des questions uniquement sur une ou deux personnes sélectionnées). Renommer le modèle ne change rien. Dès que vous modifiez son texte, la routine fonctionne comme les autres, selon vos instructions.

Tri des newsletters et Tri du spam créent toujours une seule tâche avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et, au maximum, un brouillon, plutôt qu’une tâche par personne. Dans **Modifier**, **Revenir au modèle** restaure le texte d’origine.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit les données dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** avec une explication, ou **N’a pas marché** avec une explication. Un lancement qui se termine sans résultat est considéré comme un échec, jamais comme une réussite.

Les routines ne font que lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent des pages trouvées dans ce qu’elles lisent ou dans une recherche, des adresses de pages simples et des sites connus. Elles n’ouvrent jamais une adresse inventée pour transmettre ce qu’elles ont lu. Seul un modèle modifie les e-mails, et uniquement après votre confirmation dans sa tâche.

Quand une routine doit publier un message ou envoyer un e-mail, elle effectue toutes les étapes précédant l’envoi et affiche un brouillon, comme **Publier sur X :**. Après un véritable lancement, le brouillon apparaît dans une tâche à approuver. Un lancement test l’affiche simplement.

Son nom indique son sujet et sa destination. L’option **Depuis votre routine** en dessous ouvre la routine. Le bouton décrit l’étape, par exemple **Préparer une publication** : il prépare le contenu, mais ne le publie pas. Vous pouvez le publier depuis le résultat. Si The Machine ne peut pas le publier à votre place, le bouton ouvre la page où vous pourrez le faire.

La tâche est créée dans l’espace du compte depuis lequel le contenu sera envoyé, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Un lancement peut suivre vos [compétences](skills.md) activées, selon la tâche de la routine. Seules les compétences adaptées sont lues en entier. Le résultat les indique sous **Utilisées :**. Une compétence ne fait jamais envoyer ou modifier quoi que ce soit par une routine.

Vos routines apparaissent sous **Vos routines**, après les suggestions. Les résultats longs sont réduits à un aperçu. **Afficher plus**, ou un appui sur le résultat, permet de l’ouvrir.

Chaque lancement connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après un lancement réussi, votre Machine peut créer une recette pour automatiser la lecture répétitive, par exemple les e-mails ou modifications GitHub à vérifier. Lors des prochains lancements, ces éléments sont d’abord lus par du code simple. L’IA sélectionne ensuite ce qui compte et le rédige, avec moins de tokens. Une recette ne fait que lire. Si elle ne fonctionne plus, le lancement se fait automatiquement et la corrige. Elle apparaît sous **Avancé : étapes de script**, dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les lancements manqués ne s’accumulent pas : seul le plus récent est exécuté, une seule fois. Chaque date n’est traitée qu’une fois, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent si votre forfait IA est peu utilisé, comme pour toutes les tâches en arrière-plan. **Lancer maintenant** démarre la routine immédiatement. Son résultat apparaît sur la carte quand il est prêt.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** change son nom et son contenu. Son horaire et ses résultats restent inchangés. **Changer le moment** permet d’indiquer un nouveau rythme avec vos propres mots, comme « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur ordinateur, la touche Échap ou un clic à l’extérieur annule aussi les changements.

Dans **Modifier**, **Essayer** lance une fois la routine avec le nouveau texte et en affiche le résultat. La routine reste inchangée tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** interrompt les lancements jusqu’à ce que vous choisissiez **Reprendre** sur sa carte. Les routines en pause apparaissent sous **En pause**, en dessous de vos routines. Les lancements manqués pendant la pause ne sont pas exécutés ensuite. **Arrêter** met fin à une routine définitivement.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Quand vous choisissez **Demander des modifications** dans la tâche d’une routine, ou écrivez dans son chat, et que votre remarque concerne tous les lancements, par exemple « ne jamais utiliser d’émoji », la tâche propose **Modifier aussi la routine**, dans la tâche et dans le chat sous la réponse. Le texte de la routine indique les changements prévus. La routine n’est modifiée que si vous sélectionnez **Modifier**. **Laisser ainsi** la laisse inchangée. Une correction qui concerne uniquement le brouillon ne propose pas cette option.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez avec vos propres mots ce que la routine doit faire, et votre Machine s’occupe du reste.

Les utilisateurs avancés peuvent aussi exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** ne s’affiche que si la routine comporte déjà des étapes. **Récupérer les données** lance d’abord une commande, dans son dossier (votre dossier personnel si aucun dossier n’est indiqué), pendant un nombre de secondes maximal. Le texte produit est transmis au lancement. Sans texte, le résultat est celui de la commande.

**Vérification** reçoit le résultat en entrée après le lancement. Si elle renvoie une erreur, le lancement affiche **N’a pas marché** avec le message de la vérification. Une commande Récupérer les données qui échoue affiche le même résultat.

Chaque commande tient sur une ligne et s’exécute sans shell : pas de pipes ni de variables. Les étapes de script sont personnelles et définies uniquement sur votre tableau de bord. Un lancement test et **Essayer** exécutent aussi Récupérer les données et l’indiquent. Ils n’envoient et ne conservent toujours rien. Une routine n’envoie jamais rien, donc une étape de script ne doit faire que lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier et propose celles qui conviennent comme routines, sous **Suggérée**. Chacune a déjà été exécutée une fois, vous voyez donc un vrai résultat.

La routine conserve vos corrections et exclut ce qu’elle a envoyé ou publié. Si une tâche exécutait un script ou lisait les données recueillies par un script, celui-ci est ajouté à Récupérer les données. **Ajouter** crée une routine. **Non merci** empêche toute nouvelle suggestion concernant cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt dans To-dos, sous forme de proposition de tâche récurrente.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine avec **Modifier** et **Changer le moment** dans son menu ⋯. **Relancer** l’exécute maintenant avec son texte actuel pour afficher de nouveaux résultats, par exemple après un week-end calme. Elle ne fait que lire, s’exécute une fois par appui et son nouveau résultat remplace l’ancien.

Au maximum trois suggestions peuvent être en attente à la fois. Après une semaine de lancements réussis, la routine demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle n’est désactivée que si vous sélectionnez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches en cours.

## En fonction de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle recherche :

- la même demande faite au moins trois fois d’affilée, comme « récapitule les tickets d’assistance en cours » tous les lundis ;
- un e-mail envoyé régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualités reçus chaque semaine ;
- un canal Slack actif dans lequel d’autres personnes écrivent chaque semaine ;
- des e-mails transférés un par un à la même personne, comme les e-mails de l’école ou du club envoyés à votre partenaire. Un récap hebdomadaire lui évite de les transférer ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour une même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois d’affilée » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a déjà été exécutée une fois, vous voyez donc un vrai résultat. Essayez-la pour obtenir un récap d’équipe, un résumé avant une réunion hebdomadaire, un récap de l’assistance ou du développement, un aperçu de vos chiffres ou un récap des newsletters que vous recevez.

La routine ne propose que des éléments qui vous sont propres et clairement utiles : un récap d’actualités ne concerne que vos newsletters, jamais un récap générique. Si rien ne convient, aucune suggestion n’est proposée.

Elle vérifie vos habitudes au maximum une fois par jour et ajoute au plus une nouvelle suggestion par semaine, sans notification. **Non merci** empêche cette suggestion de réapparaître. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, pour ne pas mélanger Travail et Personnel. Toutes ces données restent sur votre Machine. Une tâche que vous clôturez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue seule et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles ventes sont au point mort ».
