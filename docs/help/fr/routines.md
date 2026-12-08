---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule à intervalles réguliers, comme un récapitulatif de vos affaires en cours chaque lundi. Elle fait uniquement de la lecture.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: cd4980d1ae0b0c1e
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis indiquez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, résume mes affaires en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans horaire indiqué, elle s’exécute à 8 h. L’heure est celle de votre Machine. À sa première exécution, elle reçoit un nom court.

**Ajouter** lance d’abord un test, pour que vous puissiez voir le résultat avant de la garder. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la fait fonctionner à intervalles réguliers, **Modifier** essaie d’autres mots ou un nouveau nom et **Annuler** la supprime.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute tout de suite, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Abonnements et essais une fois par mois). Sa carte affiche ses instructions comme celles de toute routine, et **Modifier** permet de les changer ou de modifier son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 ou plus en une semaine, d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique leur nombre et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon lorsque vous avez déplacé manuellement au moins 5 e-mails dans les spams en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la routine ne sera plus proposée. C’est aussi le cas d’un modèle que vous avez déjà utilisé.

**Tri des newsletters** crée une tâche par espace (travail et personnel) regroupant les newsletters reçues la veille. Chacune propose **Garder** ou **Se désabonner**. La désinscription utilise le lien de désabonnement en un clic de la liste, ou lui envoie un e-mail depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Si la page demande une connexion, un captcha ou des choix, vous devez vous en charger : la ligne indique pourquoi et propose **Ouvrir la page de désabonnement**.

Vous voulez simplement qu’une liste ne crée aucune tâche, tout en gardant ses e-mails ? Écrivez « Rien de cette liste ne nécessite une tâche » dans le chat d’un de ses e-mails.

Les reçus, commandes et avis de paiement sont exclus. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont répertoriés sous le nom de leur auteur, et la routine ne vous désabonne jamais du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace contenant les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Chacun propose **Spam** ou **Pas du spam**. Outlook déplace les spams dans Courrier indésirable et Gmail les signale comme spam. La routine vérifie les e-mails toutes les heures. Les spams sont donc généralement détectés avant que vous ne les voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer d’e-mail dans les spams. Dans ce cas, **Spam** fournit un lien pour le signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont associés à leur auteur, jamais au groupe.

Un expéditeur pour lequel vous avez choisi **Pas du spam** ne sera plus signalé dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, y envoie de nouveau un e-mail, il figurera dans la tâche suivante sous **Déjà signalé comme spam**, avec **Spam** déjà sélectionné. Un seul appui suffit pour confirmer.

**Spam** ne déplace que l’e-mail en question, jamais le reste de la conversation. Chaque e-mail reçu via un groupe ou une liste de diffusion est analysé à nouveau. Les e-mails que vous déplacez vous-même dans les spams aident aussi la routine à repérer les e-mails similaires.

Rien ne change tant que vous n’avez pas confirmé dans la tâche ou répondu oui dans [Talk](talk-live.md). Appuyez sur un expéditeur pour lire l’e-mail avant de décider : il reste non lu et rien ne change. Depuis Tri du spam, les images du web ne se chargent pas, pour que l’expéditeur ne puisse pas savoir que vous avez ouvert l’e-mail. La routine ne vous demande plus quoi faire pour les expéditeurs sur lesquels vous avez décidé. Si une journée ne contient ni newsletter ni spam, aucune tâche n’est créée, et ces tâches n’envoient jamais de notification.

Une fois que vous avez décidé pour tous les expéditeurs, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne, une fois par jour, quelques newsletters qui valent votre temps et les regroupe dans une tâche. Chaque sélection explique en une ligne pourquoi elle vous intéresse. Appuyez dessus pour lire l’e-mail, ou choisissez **Ouvrir dans votre messagerie**. La routine ne traite que les newsletters : jamais les e-mails de personnes, les reçus ou les e-mails d’expéditeurs dont vous vous êtes désabonné, ni les e-mails que vous avez déjà lus. Si rien ne sort du lot, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse en fonction des e-mails que vous ouvrez, étoilez ou archivez sans les lire, ainsi que de vos choix **Plus comme ça** et **Moins comme ça** pour chaque sélection. Les sujets qu’elle choisit figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez-en un avec ×, ou ajoutez vos propres sujets. Les sujets en pointillés ont été trouvés par la routine. Un nouveau récap remplace celui qui est ouvert, et la routine n’envoie jamais de notification.

Elle lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose une courte question à votre IA à leur sujet, dans la limite d’un quota quotidien pour limiter les coûts. **Changer le moment** permet de régler l’heure. Dès que vous modifiez ses instructions, elle fonctionne comme n’importe quelle routine, selon vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche comprend un court message de vœux, rédigé dans la langue de la personne et dans l’endroit où vous échangez habituellement, par exemple son chat WhatsApp ou votre fil d’e-mails. Le message n’est envoyé que si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires sont récupérés dans vos agendas (les événements d’anniversaire et l’agenda Anniversaires de Google, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), dans vos contacts Google sur une Machine auto-hébergée et dans un champ de date nommé Birthday sur une personne du Graph. Si aucune de ces sources ne contient encore d’anniversaire, le résultat affiche **Aucune information sur les anniversaires** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Appuyez sur **Importer** et The Machine ouvre la page dans son navigateur, fait défiler celle-ci jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. Elle indique combien elle en a trouvé et lesquels correspondent à des personnes de votre Graph, selon leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seule l’option **Enregistrer** les ajoute, sur la page de chaque personne : l’anniversaire et la photo de profil Facebook, si la personne n’a pas encore de photo. Un anniversaire ou une photo que vous définissez sur cette page est conservé, et une photo déjà présente n’est jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne lit plus la page automatiquement. Choisissez **Importer à nouveau** dans la tâche pour le faire. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous sur la page. Une fois connecté, la routine lit la page automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent pas dans votre Graph sont comptabilisés, avec quelques noms. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après avoir choisi Enregistrer : chacun avec son nom et son anniversaire, jamais partagé avec une Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou que vous avez supprimées définitivement, sont ignorées. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

L’option **Annuler** de la tâche supprime exactement les personnes ajoutées, même après avoir choisi **Importer à nouveau**.

**Abonnements et essais** analyse une fois par mois vos reçus, factures et avis de renouvellement, puis regroupe vos abonnements dans une seule tâche : leur coût, la date du prochain prélèvement et un indicateur si un essai se termine ou si le prix augmente. Seuls les abonnements dont la détection est fiable sont affichés. Si rien n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. La routine ne vous demande plus quoi faire pour un abonnement conservé, sauf si son prix change. **Résilier** fournit la page de résiliation ou un brouillon demandant la résiliation, qui ne sera envoyé que si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement est prévu dans les 7 jours.

Pour effectuer la résiliation sur le site, par exemple pour passer à une offre gratuite, faites-en la demande dans le chat de la tâche. Cette demande vaut votre accord : The Machine s’en charge dans son navigateur, et toute action qui dépasse votre demande attend votre confirmation (voir [Effectuer une action](do-it.md)).

**Garder le contact** vous rappelle de temps à autre de prendre des nouvelles d’un proche, uniquement s’il y a une vraie raison. Sur sa carte, choisissez les personnes concernées dans une courte liste de contacts avec qui vous échangez vous-même, dans les deux sens, depuis plusieurs mois. Supprimez une personne avec ×.

Une relance n’est envoyée que si vous n’avez pas parlé à la personne depuis beaucoup plus longtemps que d’habitude et que vous avez quelque chose de précis à lui dire : des nouvelles qu’elle a partagées, y compris dans le récapitulatif de sa page, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Si les nouvelles concernent une date à venir, comme un déménagement le mois prochain, la routine les vérifie à nouveau juste après cette date, en tenant compte des derniers messages. Elle crée une seule tâche avec la raison de la relance et un court message rédigé dans la langue de la personne, dans l’endroit où vous échangez habituellement. Le message n’est envoyé que si vous l’envoyez. Si vous n’avez rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux relances par semaine, une par personne et par mois, et aucune aux personnes avec qui vous avez échangé récemment. **Pas nécessaire** sur une relance repousse la prochaine pour cette personne, et chaque choix la repousse davantage.

Elle n’envoie jamais de notification et reste personnelle : elle n’est jamais partagée avec une Fleet Travail, ne s’appuie jamais sur votre travail (ce qui est arrivé sur vos comptes professionnels, ou une promesse ou un fait lié au travail) et, si vous en avez une, le message est rédigé dans une conversation en dehors du travail.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Faites une recherche avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir choisi **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, sans “pour pièces” ». Chaque recherche est une routine distincte. Ajoutez donc une routine pour chaque nouvelle recherche.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots que vous avez exclus sont vérifiés en premier, avec du code simple.

Chaque nouvelle annonce retenue est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les bonnes annonces sont regroupées dans une tâche, chacune avec sa photo, son titre, son prix et une évaluation en une ligne. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’y ajoutent en haut, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille en crée une nouvelle. Une exécution sans bonne annonce ne change rien.

La routine reste modérée et peu coûteuse : une lecture de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre elles, et au maximum 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification correspond à une courte question posée à votre IA avec une photo. La première exécution vérifie les annonces les plus récentes et considère le reste comme déjà vu. Les exécutions suivantes ne traitent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un test anti-robot ou bloque la lecture, une tâche vous l’indique et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez le test vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne résout jamais les tests à votre place. Elle ne contacte jamais les vendeurs, ne fait pas d’offres et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet de saisir une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de définir un autre rythme, par exemple « toutes les 6 heures ».

**Réachats** analyse les confirmations de commande de boutiques en ligne dans votre messagerie et repère les articles que vous achetez régulièrement, comme le café, la nourriture pour animaux ou les vitamines. Lorsqu’un article devrait bientôt être racheté, la routine crée une tâche indiquant l’article, la boutique, le dernier prix et la date du dernier achat. **Ouvrir dans la boutique** affiche sa page pour que vous puissiez l’acheter vous-même. Rien n’est acheté à votre place.

Il faut au moins trois commandes du même article à intervalles réguliers. Un achat unique ou un intervalle inhabituel ne crée donc aucune tâche. Pour le moment, la routine analyse les boutiques qui utilisent Shopify. À chaque exécution, votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, en une courte question. Ces tâches n’envoient jamais de notification. Commander à nouveau l’article clôt la tâche en cours.

Tant que la routine d’un modèle conserve les instructions du modèle, elle s’exécute avec son propre code, sans utiliser votre forfait d’IA (Tri du spam liste d’abord en code les nouveaux e-mails d’expéditeurs inconnus et ne pose qu’une courte question à votre IA s’il y en a ; Garder le contact ne pose de questions qu’au sujet des une ou deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Dès que vous modifiez les instructions, la routine fonctionne comme n’importe quelle autre, en suivant vos instructions.

Tri des newsletters et Tri du spam continuent à créer la même tâche, avec un choix pour chaque e-mail. Une routine Anniversaires modifiée affiche son résultat et au maximum un brouillon, et non une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit les instructions du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, par exemple vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat compte comme un échec, jamais comme une réussite.

Les routines font uniquement de la lecture : vos messages, des pages web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans ce qu’elles lisent ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse inventée pour transmettre ce qu’elles ont lu. Seul un modèle peut modifier les e-mails, et uniquement ce que vous confirmez dans sa tâche.

Quand une routine doit terminer son travail par une publication ou un message, elle effectue les étapes précédentes, puis affiche le brouillon, par exemple **Publication à publier sur X :**. Après une véritable exécution, le brouillon vous est proposé dans une tâche à approuver. Un test affiche uniquement le brouillon.

Son nom indique le sujet et l’endroit où le résultat sera publié. **Depuis votre routine**, juste en dessous, ouvre la routine. Son bouton décrit l’étape, par exemple **Préparer une publication** : il prépare le contenu, mais ne publie rien. Vous pouvez le publier depuis le résultat. Si The Machine ne peut pas le publier à votre place, le bouton ouvre la page où vous pourrez le faire.

La tâche est créée dans l’espace du compte depuis lequel le contenu sera envoyé, par exemple Travail pour le compte X de votre entreprise. Vous n’aurez donc jamais besoin de demander son déplacement.

Une routine peut suivre vos [compétences](skills.md) activées, en fonction de son travail : seules celles qui sont pertinentes sont lues en entier. Le résultat les indique sous **Utilisées :**. Une compétence ne permet jamais à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines figurent sous **Vos routines**, après les suggestions. Un résultat long est réduit à un aperçu. **Afficher plus**, ou un appui sur le résultat, permet de l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer les changements depuis la dernière fois.

Après une exécution réussie, votre Machine peut créer une recette pour les étapes de lecture qui restent les mêmes, comme les e-mails ou les changements GitHub à consulter. Les exécutions suivantes commencent par ces étapes, avec du code simple. L’IA sélectionne ensuite les informations importantes et rédige le résultat, avec moins de jetons. Une recette se limite à la lecture. Si elle cesse de fonctionner, la routine reprend la lecture elle-même et corrige la recette. Celle-ci figure sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente a lieu, une fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Les routines s’exécutent l’une après l’autre et attendent lorsque l’utilisation de votre forfait d’IA est faible, comme tous les travaux en arrière-plan. **Lancer maintenant** démarre la routine sans attendre. Le résultat apparaît sur sa carte une fois prêt.

## Modifier ou arrêter une routine

Ces options figurent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et ce qu’elle fait. Son horaire et ses résultats précédents sont conservés. **Changer le moment** permet de définir un nouveau rythme avec vos propres mots, par exemple « tous les jours de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi appuyer sur Échap ou cliquer en dehors pour annuler.

Dans **Modifier**, **Essayer** exécute une fois les nouvelles instructions et en affiche le résultat. La routine reste inchangée tant que vous n’avez pas choisi **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous choisissiez **Reprendre** sur sa carte. Les routines en pause figurent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si, depuis la tâche d’une routine, vous choisissez **Demander des modifications** ou écrivez dans son chat, et que votre remarque s’applique à toutes les exécutions, comme « ne jamais utiliser d’émoji », la tâche vous propose **Modifier aussi la routine**, dans la tâche et dans son chat, sous la réponse. La proposition indique les changements apportés aux instructions de la routine. Celle-ci ne change que si vous appuyez sur **Modifier**. **Laisser ainsi** conserve la routine telle quelle. Une correction qui concerne uniquement le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez avec vos propres mots ce que la routine doit faire et votre Machine s’occupe du reste.

Les utilisateurs avancés peuvent aussi faire exécuter leurs propres commandes sur leur Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** n’affiche les étapes que si la routine en contient. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si aucun n’est indiqué), pendant la durée maximale définie en secondes. Le résultat de la commande est transmis à la routine. Si aucune instruction n’est fournie, ce résultat est affiché directement.

**Vérification** reçoit le résultat de la routine en entrée. Si la commande se termine avec une erreur, le résultat indique **N’a pas marché** et affiche le message de la vérification. Une commande Récupérer les données qui échoue affiche le même résultat.

Une commande doit tenir sur une ligne et s’exécute sans interpréteur de commandes : pas de tube ni de variable. Les étapes de script vous appartiennent et ne sont configurées que sur votre tableau de bord. Un test ou une exécution avec **Essayer** lance aussi Récupérer les données et le précise. Rien n’est envoyé ni conservé. Une routine n’envoie jamais rien, donc une étape de script doit uniquement lire des données.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit sans jamais les modifier et propose celles qui peuvent servir de routines sous **Suggérée**. Elles ont toutes été exécutées une fois, pour vous permettre d’en voir le résultat réel.

La routine conserve vos corrections et exclut ce qu’elle a envoyé ou publié. Si une tâche exécutait un script, ou lisait les données recueillies par une tâche de script, elle les reprend dans Récupérer les données. **Ajouter** en fait une routine, tandis que **Non merci** empêche toute nouvelle proposition pour cette tâche. Une tâche qui vous rappelait de faire quelque chose est proposée comme tâche récurrente dans la section Tâches.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine avec **Modifier** et **Changer le moment** dans son menu ⋯. **Relancer** l’exécute avec ses instructions actuelles pour afficher des résultats plus récents, par exemple après un week-end calme. Elle se limite à la lecture, s’exécute une fois par appui et son nouveau résultat remplace l’ancien.

Vous pouvez avoir au maximum trois suggestions en attente. Après une semaine d’exécutions réussies, la routine demande **Désactiver l’ancienne tâche OpenClaw ?** Elle n’est désactivée que si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## Selon votre activité

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même si vous n’utilisez pas OpenClaw. Elle recherche notamment :

- la même demande formulée au moins trois fois de suite, comme « résume les tickets d’assistance ouverts » chaque lundi ;
- un e-mail envoyé régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualités reçus chaque semaine ;
- un canal Slack actif où d’autres personnes écrivent chaque semaine ;
- des e-mails transférés un par un à la même personne, comme les e-mails de l’école et des activités des enfants envoyés à votre partenaire : un récap hebdomadaire lui évite de les transférer ;
- une même demande à laquelle vous répondez régulièrement, comme l’approbation mensuelle d’une demande pour la même personne.

Chaque suggestion indique ce que la routine a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a déjà été exécutée une fois pour que vous puissiez voir un résultat réel. Pensez à un récap d’équipe, à un résumé avant un appel hebdomadaire, à un bilan de l’assistance ou du développement, à un aperçu de vos chiffres ou à un récap des newsletters que vous recevez.

La routine ne propose que des tâches qui vous sont propres et clairement utiles : un récap d’actualités porte uniquement sur vos newsletters, jamais sur des actualités génériques. Si aucune tâche ne convient, aucune suggestion n’est créée.

La routine vérifie les possibilités au maximum une fois par jour et propose au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche de revoir la même suggestion. Les transferts et les réponses restent associés au compte utilisé pour les envoyer, afin que Travail et Personnel ne soient pas mélangés. Tout reste sur votre Machine. Une tâche que vous terminez régulièrement est proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle de faire quelque chose. Une routine est un travail que votre Machine effectue seule et vous présente ensuite. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « me dire chaque vendredi quelles affaires sont au point mort ».
