---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue toute seule, à intervalles réguliers, comme un récap de vos affaires en cours le lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: e2ba7f2d13f62b18
---
## En créer une

Ouvrez **Routines** dans la barre latérale et dites en une ligne ce qu’elle doit faire et quand : « tous les lundis à 9 h, récapitule mes affaires en cours » ou « chaque matin en semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans horaire, elle se lance à 8 h. L’heure est celle de votre Machine. Lors de son premier lancement, elle reçoit un nom court.

**Ajouter** lance d’abord un test pour vous montrer le résultat avant que vous la gardiez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la fait tourner à intervalles réguliers, **Modifier** essaie d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## Modèles

Dans **Modèles**, en bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle se lance une fois tout de suite, puis tous les matins à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Abonnements et essais une fois par mois). Sa carte affiche ses instructions comme pour toute routine. **Modifier** permet de changer ses instructions ou son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçues et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement dans le spam en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. Si vous choisissez **Non merci**, la suggestion ne réapparaît plus. Il en va de même pour un modèle que vous avez déjà utilisé.

**Tri des newsletters** crée une tâche par espace, professionnel et personnel, avec les newsletters du jour précédent. Pour chacune, choisissez **Garder** ou **Se désabonner**. La désinscription utilise le lien en un clic de la liste, ou l’e-mail de désinscription envoyé depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Si la page demande de vous connecter, de résoudre un captcha ou de choisir une option, c’est à vous de le faire. La ligne indique pourquoi et propose **Ouvrir la page de désabonnement**.

Vous voulez simplement éviter de recevoir des tâches d’une liste sans supprimer ses e-mails ? Écrivez « Rien de cette liste ne nécessite une tâche » dans le chat de l’un de ses e-mails.

Les reçus, commandes et avis de paiement sont exclus. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont répertoriés sous le nom de leur auteur. La routine ne vous désabonne jamais du groupe. Si l’expéditeur ne propose pas de désinscription, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace contenant les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Pour chacun, choisissez **Spam** ou **Pas du spam**. Outlook déplace les spams dans Courrier indésirable et Gmail les signale comme spam. La routine vérifie les e-mails toutes les heures. Les spams sont donc généralement repérés avant que vous les voyiez. Les nouveaux spams s’ajoutent à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails dans le spam. Dans ce cas, **Spam** fournit un lien pour les signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte e-mail n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, parvient à vous écrire à nouveau, son e-mail apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam**. Les e-mails que vous avez déplacés vous-même dans le spam aident aussi la routine à repérer des messages similaires.

Rien ne change avant que vous confirmiez votre choix dans la tâche. Touchez un expéditeur pour lire son e-mail au préalable. Il reste non lu et rien ne change. Dans Tri du spam, les images Web ne se chargent pas, pour que l’expéditeur ne sache pas que vous avez ouvert son e-mail. La routine ne vous demande plus de choisir pour les expéditeurs auxquels vous avez déjà répondu. Si vous n’avez reçu aucune newsletter ou aucun spam dans la journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez choisi pour chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne une fois par jour les quelques articles de newsletter qui valent la peine d’être lus et les regroupe dans une seule tâche. Chaque article indique en une ligne pourquoi il peut vous intéresser. Touchez-le pour lire l’e-mail ou sélectionnez **Ouvrir dans votre messagerie**. Seules les newsletters sont prises en compte, jamais les e-mails de personnes, les reçus ou les expéditeurs dont vous vous êtes désabonné, ni les e-mails que vous avez déjà lus. Si aucun article ne sort du lot, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse grâce aux articles que vous ouvrez, auxquels vous attribuez une étoile ou que vous archivez sans les avoir lus, ainsi qu’aux options **Plus comme ça** et **Moins comme ça** de chaque sélection. Les sujets qu’elle recherche figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez vos propres sujets. Les sujets en pointillés ont été repérés par la routine. Un nouveau récap remplace celui qui est encore ouvert. Il n’envoie jamais de notification.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter. Elle pose à votre IA une courte question à leur sujet, avec une limite quotidienne pour limiter les coûts. **Changer le moment** permet de définir l’heure. Dès que vous modifiez ses instructions, la routine fonctionne comme les autres, selon vos instructions.

**Anniversaires** crée une tâche pour chaque personne proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. La tâche propose pour chacune un petit message de vœux rédigé là où vous échangez habituellement avec elle, comme son chat WhatsApp ou votre fil d’e-mails, et dans sa langue. Le message est envoyé uniquement si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Birthdays, consultés tous les matins même s’ils ne sont pas synchronisés, ainsi que l’agenda Birthdays d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucun anniversaire n’y figure encore, le résultat indique **Aucune information sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de consulter la page des anniversaires de Facebook. Touchez **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés, puis lit le nom et la date d’anniversaire de chaque ami. La routine indique combien de personnes ont été trouvées et lesquelles correspondent à des personnes de votre Graph d’après leur prénom et leur nom. Les personnes dont le nom correspond à plusieurs contacts sont ignorées et répertoriées.

Seule l’option **Enregistrer** ajoute les informations sur la page de chaque personne : son anniversaire et, si elle n’a pas encore de photo, sa photo de profil Facebook. Les anniversaires et photos que vous avez déjà ajoutés restent en place. Une photo existante n’est jamais remplacée. Rien n’est publié sur Facebook.

La routine ne consulte pas à nouveau la page toute seule. Pour cela, sélectionnez **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, touchez **Se connecter à Facebook** dans la tâche, puis connectez-vous. Une fois la session ouverte, la routine consulte la page automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptabilisés et quelques noms sont affichés. **Ajouter … comme contacts personnels** permet de les ajouter tous en une fois, même après avoir sélectionné **Enregistrer** : chacun avec son nom et son anniversaire, sans jamais les partager avec un Fleet Travail. Les personnes dont le nom correspond à celui d’un contact de votre Graph ou d’une personne que vous avez supprimée définitivement sont ignorées. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

L’option **Annuler** de la tâche supprime exactement les personnes ajoutées, même après avoir sélectionné **Importer à nouveau**.

**Abonnements et essais** consulte vos reçus, factures et avis de renouvellement une fois par mois, puis regroupe vos abonnements dans une seule tâche. Pour chacun, elle indique son prix, sa prochaine date de facturation et signale la fin d’un essai ou une hausse de prix. Seuls les abonnements dont la détection est certaine sont affichés. Si aucun n’est trouvé, aucune tâche n’est créée.

Pour chaque abonnement, choisissez **Garder** ou **Résilier**. La routine ne vous demandera plus votre avis pour un abonnement conservé, sauf si son prix change. **Résilier** fournit le lien vers la page de résiliation ou un brouillon de message demandant la résiliation. Le message est envoyé uniquement si vous l’envoyez. Entre deux vérifications mensuelles, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement est prévu dans les 7 jours.

Pour effectuer une action sur le site, comme passer à une formule gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine effectue l’action dans son navigateur, mais toute action qui dépasse votre demande attend votre confirmation (voir [Effectuer une action](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de prendre des nouvelles d’une personne proche, uniquement s’il y a une bonne raison de le faire. Sur la carte de la routine, choisissez qui en fait partie dans une courte liste de personnes avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Supprimez quelqu’un avec ×.

La routine vous relance seulement si vous n’avez pas parlé à une personne depuis bien plus longtemps que d’habitude et qu’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, également dans le récap de sa page, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date à venir, comme un déménagement le mois prochain, la routine la vérifie à nouveau juste après cette date, en tenant compte des messages les plus récents. Une seule tâche est créée, avec la raison et un court message rédigé là où vous échangez habituellement avec la personne, dans sa langue. Le message est envoyé uniquement si vous l’envoyez. Si vous n’avez rien à lui dire, aucune tâche n’est créée.

La routine envoie au maximum deux relances par semaine, une par personne et par mois, et aucune à une personne avec qui vous avez parlé récemment. Si vous sélectionnez **Pas nécessaire** pour une relance, la routine attend plus longtemps avant de vous relancer au sujet de cette personne, et attend encore plus longtemps à chaque fois.

La routine n’envoie jamais de notification et reste personnelle : elle n’est jamais partagée avec un Fleet Travail, ne se base jamais sur le travail (ce qui arrive dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige ses messages dans une conversation personnelle si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Faites une recherche avec les filtres voulus, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas “pour pièces” ». Chaque recherche est une routine distincte. Ajoutez-en une autre pour chaque nouvelle recherche.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Les prix, la distance et les mots que vous avez exclus sont d’abord vérifiés par un code simple.

Chaque nouvelle annonce qui répond aux critères est ouverte. Votre IA évalue l’état de l’objet à partir de sa photo et de sa description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les bonnes annonces sont regroupées dans une seule tâche, avec pour chacune une photo, un titre, un prix et une brève évaluation. Touchez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste. Le nombre d’annonces augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille démarre une nouvelle tâche. Si une vérification ne trouve rien d’intéressant, rien ne change.

La routine reste modérée et peu coûteuse : une seule consultation de la recherche par vérification, au maximum 6 annonces ouvertes par vérification avec une pause entre chacune, et au maximum 40 annonces vérifiées par jour pour toutes vos recherches. Chaque vérification consiste en une courte question posée à votre IA, avec une photo. Lors du premier lancement, la routine vérifie les quelques annonces les plus récentes et considère les autres comme déjà vues. Les vérifications suivantes ne rapportent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un test anti-robot ou empêche la consultation, une tâche vous le signale avec **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le test vous-même. La routine relancera la consultation à sa prochaine vérification. The Machine ne se connecte jamais à votre place et ne résout jamais de test pour vous. Elle ne contacte pas les vendeurs, ne fait pas d’offres et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet de saisir une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de choisir un autre rythme, par exemple « toutes les 6 heures ».

**Réachats** consulte les confirmations de commande de boutiques en ligne dans vos e-mails et repère les articles que vous achetez régulièrement, comme du café, des croquettes ou des vitamines. Quand vous êtes susceptible d’en avoir bientôt besoin, la routine crée une tâche avec l’article, la boutique, le dernier prix payé et la date de votre dernier achat. **Ouvrir dans la boutique** ouvre la page de l’article pour que vous puissiez l’acheter vous-même. Rien n’est acheté à votre place.

La routine a besoin d’au moins trois commandes du même article, passées à intervalles réguliers. Un achat ponctuel ou un intervalle inhabituel ne crée donc pas de tâche. Pour l’instant, elle consulte les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, en posant une courte question par vérification. Ces tâches n’envoient jamais de notification. Une nouvelle commande du même article clôt la tâche ouverte.

Tant que la routine d’un modèle conserve ses instructions d’origine, elle s’exécute avec son propre code, sans utiliser votre forfait IA (Tri du spam répertorie d’abord dans le code les nouveaux e-mails d’expéditeurs inconnus et ne pose une courte question à votre IA que s’il y en a. Garder le contact pose des questions uniquement au sujet des une ou deux personnes sélectionnées). Si vous changez son nom, cela ne change rien. Dès que vous modifiez ses instructions, la routine fonctionne comme les autres, selon vos instructions.

Tri des newsletters et Tri du spam continuent de créer une seule tâche avec un choix pour chaque e-mail. Une routine Anniversaires modifiée fournit son résultat et au maximum un brouillon, au lieu de créer une tâche par personne. **Revenir au modèle**, dans **Modifier**, restaure les instructions d’origine.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Un lancement qui se termine sans résultat compte comme un échec, jamais comme une réussite.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans ce qu’elles lisent ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse créée pour transmettre ce qu’elles ont lu. Seul un modèle peut modifier des e-mails, et uniquement après votre confirmation dans sa tâche.

Quand une routine doit publier un message ou envoyer un e-mail, elle effectue toutes les étapes jusqu’à la publication ou à l’envoi, puis affiche le brouillon, par exemple **Publication prévue sur X :**. Après un lancement normal, le brouillon apparaît dans une tâche que vous pouvez approuver. Un lancement de test affiche seulement le brouillon.

Le nom de la tâche indique le sujet et l’endroit où le message sera publié. **Depuis votre routine**, juste en dessous, ouvre la routine. Le nom du bouton indique l’étape, comme **Préparer une publication** : il prépare le contenu sans rien publier. Publiez-le à partir du résultat. Si The Machine ne peut pas le publier à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche apparaît d’abord dans l’espace du compte depuis lequel le message sera envoyé, par exemple Travail pour le compte X de votre entreprise. Il n’est donc jamais nécessaire de la déplacer.

Un lancement peut utiliser vos [compétences](skills.md) activées, en fonction du travail de la routine. Seules les compétences pertinentes sont consultées intégralement. Le résultat les répertorie sous **Utilisées :**. Une compétence ne peut jamais faire envoyer ou modifier quoi que ce soit par une routine.

Vos routines figurent sous **Vos routines**, après les suggestions. Les longs résultats sont réduits à un aperçu. **Afficher plus**, ou un toucher sur le résultat, permet de l’ouvrir.

Chaque lancement connaît le résultat précédent et peut donc indiquer les changements depuis la dernière fois.

Après un lancement réussi, votre Machine peut créer elle-même une recette pour les vérifications qui se répètent à l’identique, comme les e-mails ou les changements GitHub à consulter. Aux lancements suivants, elle commence par les vérifier au moyen d’un code simple. L’IA choisit ensuite les éléments importants et les rédige, en utilisant moins de jetons. Une recette se contente de lire. Si elle cesse de fonctionner, la routine lit les données directement et corrige la recette. Celle-ci apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, elle ne cumule pas les lancements manqués : seul le plus récent est exécuté, une seule fois. Chaque date ne donne lieu qu’à un lancement, même après un redémarrage.

Les routines s’exécutent une à la fois et attendent lorsque le quota de votre forfait IA est bas, comme pour toutes les tâches en arrière-plan. **Lancer maintenant** démarre la routine immédiatement. Le résultat apparaît sur sa carte une fois prêt.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et ce qu’elle fait. Son horaire et ses résultats précédents sont conservés. **Changer le moment** permet de choisir un autre rythme avec vos propres mots, par exemple « tous les jours de la semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi appuyer sur Échap ou cliquer à l’extérieur pour annuler.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles instructions et affiche le résultat. La routine reste inchangée tant que vous ne sélectionnez pas **Enregistrer**.

**Mettre en pause** suspend les lancements jusqu’à ce que vous sélectionniez **Reprendre** sur la carte de la routine. Les routines en pause apparaissent sous **En pause**, après vos routines. Les lancements manqués pendant la pause ne sont pas exécutés ensuite. **Arrêter** supprime définitivement une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez une routine pour en ajouter une autre.

Si vous choisissez **Demander des modifications** dans la tâche d’une routine, ou écrivez dans son chat, et que votre commentaire s’applique à tous les lancements, par exemple « ne jamais utiliser d’émoji », la tâche propose **Modifier aussi la routine**. Cette option apparaît dans la tâche et dans son chat, sous la réponse. La routine indique les changements apportés à ses instructions et ne les applique que si vous touchez **Modifier**. **Laisser ainsi** conserve la routine en l’état. Une correction qui ne concerne que le brouillon n’entraîne aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez ce que la routine doit faire avec vos propres mots, et votre Machine s’occupe du reste.

Les utilisateurs avancés peuvent aussi exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, sélectionnez **Avancé : étapes de script**. **Modifier** n’affiche les étapes que si la routine en contient. **Récupérer les données** exécute d’abord une commande dans son dossier, ou dans votre dossier personnel si aucun dossier n’est indiqué, pendant le nombre de secondes précisé au maximum. Le résultat de la commande est transmis au lancement pour être traité. Sans instructions, le résultat de la commande devient le résultat de la routine.

**Vérification** reçoit le résultat du lancement en entrée. Si la commande se termine avec une erreur, le lancement affiche **N’a pas marché**, suivi du message de la vérification. Si une commande Récupérer les données échoue, le lancement affiche le même message.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de tube ni de variable. Les étapes de script sont personnelles et ne sont configurées que sur votre tableau de bord. Les lancements de test et **Essayer** exécutent aussi Récupérer les données et vous l’indiquent. Ils n’envoient ni ne conservent quoi que ce soit. Une routine n’envoie rien. Ses étapes de script doivent donc uniquement lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier et propose celles qui conviennent sous forme de routines, dans **Suggérée**. Chaque tâche a été exécutée une fois pour vous montrer un résultat réel.

La routine conserve les corrections que vous avez apportées à la tâche, mais ignore les éléments qu’elle a envoyés ou publiés. Si une tâche exécutait un script ou lisait le résultat d’un script, celui-ci est inclus dans Récupérer les données. **Ajouter** crée une routine. **Non merci** empêche toute nouvelle proposition pour cette tâche. Une tâche qui vous rappelait de faire quelque chose apparaît plutôt dans À faire, sous forme de rappel récurrent.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine avec **Modifier** et **Changer le moment** dans son menu ⋯. **Relancer** l’exécute immédiatement avec ses instructions actuelles, pour voir les résultats récents, par exemple après un week-end calme. La routine se contente de lire, s’exécute une fois par sélection et remplace l’ancien résultat par le nouveau.

Trois suggestions au maximum peuvent être en attente à la fois. Après une semaine de bons résultats, la routine demande **Désactiver l’ancienne tâche OpenClaw ?**. La tâche est désactivée uniquement si vous touchez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches actives.

## D’après votre activité

Votre Machine repère aussi les activités que vous effectuez à intervalles réguliers et les propose sous forme de routines dans **Suggérée**, même si vous n’utilisez pas OpenClaw. Elle recherche les cas suivants :

- la même demande trois fois de suite ou plus, comme « récapitule les tickets d’assistance en cours » tous les lundis ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails de mise à jour reçus chaque semaine ;
- un canal Slack très actif auquel d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un par un à la même personne, comme les e-mails de l’école et du club que vous transférez à votre partenaire : un récap hebdomadaire lui éviterait de les recevoir séparément ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a été exécutée une fois pour vous montrer un résultat réel. Imaginez un récap d’équipe, un briefing avant un appel hebdomadaire, un résumé de l’assistance ou du développement, un suivi de vos chiffres ou un récap des newsletters que vous recevez.

La routine propose uniquement des suggestions qui vous concernent personnellement et sont clairement utiles. Un récap d’actualité, par exemple, porte uniquement sur vos propres newsletters, jamais sur des actualités générales. Si aucune activité ne convient, aucune suggestion n’est créée.

La routine vérifie votre activité au maximum une fois par jour et propose au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche la suggestion de réapparaître. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, pour éviter de mélanger Travail et Personnel. Toutes les données restent sur votre Machine. Une tâche que vous fermez régulièrement donne plutôt lieu à une proposition de tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est une tâche que votre Machine effectue toute seule et dont elle vous affiche le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « indique-moi chaque vendredi quelles affaires sont au point mort ».
