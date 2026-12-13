---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue automatiquement, à intervalles réguliers, comme le récap de vos affaires en cours chaque lundi. Elle se contente de lire.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 536b45578efd6bea
---
## En créer une

Ouvrez **Routines** dans la barre latérale et indiquez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, résume mes affaires en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Puis sélectionnez **Ajouter**.

Sans heure précisée, elle s’exécute à 8 h. L’heure est celle de votre Machine. Lors de sa première exécution, elle reçoit un nom court.

**Ajouter** commence par lancer un test pour vous montrer le résultat avant de l’enregistrer. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** l’active avec la fréquence choisie, **Modifier** essaie d’autres formulations ou un nouveau nom, et **Annuler** l’abandonne.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche sa formulation comme celle de n’importe quelle routine. **Modifier** permet de changer ses mots ou son nom.

Quand vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (au moins 25 par semaine, provenant d’au moins 5 expéditeurs), une ligne au-dessus de vos tâches indique combien vous en avez reçues et ce que la routine ferait, avec les options **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement dans les spams en une semaine. **Activer** l’ajoute comme le fait **Ajouter** ici. **Non merci** signifie que la suggestion ne réapparaîtra pas. Un modèle que vous avez déjà utilisé ne sera jamais proposé de nouveau.

**Tri des newsletters** crée une tâche par espace (travail et personnel) avec les newsletters reçues la veille. Chacune propose **Garder** ou **Se désabonner**. Le désabonnement utilise le lien de désabonnement en un clic de la liste, ou un e-mail envoyé depuis votre adresse quand l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Si vous devez vous connecter, résoudre un captcha ou faire un choix, la ligne vous explique pourquoi et propose **Ouvrir la page de désabonnement**.

Vous voulez simplement qu’une liste ne génère aucune tâche, tout en continuant à recevoir ses e-mails ? Dans le chat de l’un de ses e-mails, dites : « Rien de cette liste ne doit créer de tâche ».

Les reçus, commandes et notifications de paiement sont exclus. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont classés selon leur expéditeur. Vous ne serez jamais désabonné du groupe. Si l’expéditeur ne propose pas de désabonnement, la ligne indique **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam. Chacun propose **Spam** ou **Pas du spam**. Outlook déplace les spams dans le dossier Courrier indésirable et Gmail les signale comme spam. La vérification a lieu toutes les heures, le spam est donc généralement détecté avant que vous ne le voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Si Gmail est connecté en lecture seule, comme sur une Machine hébergée, il est impossible d’y déplacer des e-mails vers les spams. Dans ce cas, **Spam** affiche un lien pour les signaler dans Gmail, et The Machine retient que l’expéditeur envoie du spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur expéditeur, jamais au groupe.

Vous ne serez plus interrogé sur un expéditeur que vous avez marqué **Pas du spam** dans cette boîte de réception. Si un expéditeur que vous avez signalé comme spam, dans la tâche ou dans votre boîte de réception, arrive de nouveau dans cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Un seul geste suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les e-mails que vous déplacez vous-même dans les spams l’aident aussi à repérer les messages similaires.

Rien ne change avant que vous confirmiez dans la tâche ou que vous répondiez oui dans [Discussion](talk-live.md). Sélectionnez un expéditeur pour lire l’e-mail avant de décider : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant que ses images se chargent. Depuis Tri du spam, les images externes ne se chargent pas, l’expéditeur ne peut donc pas savoir que vous avez ouvert l’e-mail.

Les expéditeurs pour lesquels vous avez pris une décision ne seront plus proposés. Si une journée ne comporte aucune newsletter ou aucun spam, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois que vous avez pris une décision pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour, dans une seule tâche, quelques articles de newsletter qui valent la peine d’être lus. Chaque sélection explique brièvement pourquoi elle vous concerne. Sélectionnez-la pour lire l’e-mail, ou utilisez **Ouvrir dans votre messagerie**. La sélection porte uniquement sur les newsletters, jamais sur les e-mails de personnes, les reçus ou les expéditeurs dont vous vous êtes désabonné, et jamais sur ce que vous avez déjà lu. Si rien ne sort du lot, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse en fonction de ce que vous ouvrez, que vous ajoutez aux favoris ou que vous archivez sans lire, ainsi qu’avec les options **Plus comme ça** et **Moins comme ça** de chaque sélection. Les sujets choisis figurent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est encore ouvert. Il n’envoie jamais de notification.

La routine lit uniquement l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose à votre IA une courte question à leur sujet, dans la limite d’un quota quotidien, pour limiter les coûts. **Changer le moment** permet de définir l’heure. Une fois les mots modifiés, la routine s’exécute comme n’importe quelle routine en suivant vos instructions.

**Anniversaires** crée une tâche pour chaque personne proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts réguliers. Chaque tâche contient un court message de vœux préparé là où vous échangez habituellement avec la personne, par exemple dans son chat WhatsApp ou dans votre fil d’e-mails, dans sa langue. Le message n’est envoyé que si vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire de Google et l’agenda Anniversaires, lus chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucun anniversaire n’est encore renseigné, le résultat indique **Aucune info sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Sélectionnez **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. La tâche indique combien de personnes ont été trouvées et lesquelles correspondent à des personnes de votre Graph, selon leur prénom et leur nom. Les noms associés à plusieurs personnes sont ignorés et répertoriés.

Seule l’option **Enregistrer** ajoute les informations sur la page de chaque personne : son anniversaire et, si elle n’a pas encore de photo, sa photo de profil Facebook. Un anniversaire ou une photo que vous avez ajoutés restent inchangés, et une photo déjà présente n’est jamais remplacée. Aucune information n’est ajoutée sur Facebook.

La lecture ne se relance jamais automatiquement : sélectionnez **Importer à nouveau** dans la tâche pour le faire. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, sélectionnez **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois connecté, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans aucun Graph sont comptabilisés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, y compris après **Enregistrer** : chacun avec son nom et son anniversaire, jamais partagé avec un Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou qui ont été supprimées définitivement, sont ignorées. Les rappels d’anniversaire concernent toujours uniquement les personnes à qui vous écrivez.

L’option **Annuler** dans la tâche supprime exactement ces personnes, même après avoir utilisé **Importer à nouveau**.

**Abonnements et essais** analyse une fois par mois vos reçus, factures et notifications de renouvellement et regroupe vos abonnements dans une tâche. Pour chacun, la tâche indique le prix, la date du prochain paiement et signale la fin d’un essai ou une hausse de prix. Seuls les abonnements identifiés avec certitude sont affichés. Si aucun n’est trouvé, aucune tâche n’est créée.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. La question ne sera plus posée pour un abonnement conservé, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon de message pour demander la résiliation. Le message n’est envoyé que si vous l’envoyez. Entre deux analyses, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement arrive à échéance dans les 7 jours.

Pour que la résiliation soit effectuée sur le site, par exemple pour passer à une offre gratuite, faites-en la demande dans le chat de la tâche. Cette demande vaut votre accord : The Machine effectue la démarche dans son navigateur et attend votre confirmation pour toute action qui dépasse votre demande (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de reprendre contact avec une personne proche, uniquement s’il y a une raison valable. Sur la carte de la routine, choisissez les personnes à inclure dans une courte liste de contacts avec lesquels vous échangez régulièrement depuis des mois, dans les deux sens. Vous pouvez aussi sélectionner **Quelqu’un d’autre** pour rechercher dans votre Graph une autre personne par son nom ou son adresse. Appuyez sur Entrée pour ajouter le premier résultat et sur Échap pour fermer la liste. Les contacts et collègues professionnels n’y apparaissent pas. Supprimez une personne avec ×.

Vous ne recevrez un rappel que si cela fait bien plus longtemps que d’habitude que vous n’avez pas échangé avec la personne et s’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Les nouvelles qui concernent une date encore à venir, comme un déménagement le mois prochain, sont réexaminées juste après cette date, en tenant compte de ses derniers messages. La tâche indique le motif et contient un court message préparé là où vous échangez habituellement avec la personne, dans sa langue. Il n’est envoyé que si vous l’envoyez. Si vous n’avez rien à lui dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine, un par personne et par mois, et aucun à quelqu’un avec qui vous avez échangé récemment. L’option **Pas nécessaire** sur un rappel retarde le prochain pour cette personne, et le délai s’allonge à chaque fois.

La routine n’envoie jamais de notification et reste dans l’espace Personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur du contenu professionnel (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et, si possible, prépare les messages dans une conversation personnelle.

**Trouvailles d’occasion** surveille une recherche sur un site de vente d’occasion, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche avec les filtres de votre choix, copiez l’adresse des résultats et collez-la après avoir sélectionné **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas de “pour pièces” ». Chaque recherche correspond à sa propre routine : ajoutez-en une nouvelle pour lancer une autre recherche.

Toutes les 3 heures, The Machine ouvre la recherche dans son propre navigateur et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots à exclure sont d’abord vérifiés par du code simple.

Chaque nouvelle annonce qui passe ces filtres est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur en fonction de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont regroupées dans une tâche, avec pour chacune sa photo, son titre, son prix et une brève évaluation. Sélectionnez une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille crée une nouvelle tâche. Une recherche sans résultat intéressant ne change rien.

La routine reste modérée et peu coûteuse : une seule lecture de la recherche par exécution, au maximum 6 annonces ouvertes par exécution avec une pause entre elles, et au maximum 40 annonces vérifiées par jour pour toutes vos recherches. Chaque vérification consiste en une courte question à votre IA avec une photo. La première exécution vérifie les annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes n’affichent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche un test anti-robot ou bloque la lecture, une tâche vous le signale et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou résolvez le test vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne résout jamais de test à votre place. Elle ne contacte pas les vendeurs, ne fait pas d’offres et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet de saisir une nouvelle adresse ou de nouveaux filtres. **Changer le moment** permet de choisir une autre fréquence, par exemple « toutes les 6 heures ».

**Réachats** analyse les confirmations de commande de boutiques en ligne reçues par e-mail pour repérer les produits que vous achetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Quand un nouvel achat semble bientôt nécessaire, une tâche indique le produit, la boutique, le dernier prix et la date du dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut confirmer qu’il s’agit du bon produit. Sinon, elle ouvre la page du produit. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

Il faut au moins trois commandes du même produit à intervalles réguliers. Un achat isolé ou un intervalle inhabituel ne crée donc aucune tâche. Pour le moment, la routine analyse les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande de ces boutiques, avec une courte question par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez à nouveau le produit, la tâche ouverte est fermée.

**Relier les points** analyse une fois par semaine vos conversations récentes en parallèle, pour repérer des éléments qui n’apparaissent qu’en rapprochant des conversations distinctes. Par exemple, trois clients signalent le même bug et une autre conversation contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine, chacune citant les messages mis en relation et proposant un brouillon ou un plan prêt à l’emploi. Le contenu professionnel et personnel n’est jamais mélangé. Si le lien est faible, si la date est passée ou si une tâche couvre déjà le sujet, aucune nouvelle tâche n’est créée. Une conversation déjà prise en compte n’est pas réutilisée. Si rien de pertinent n’est trouvé dans la semaine, le résultat indique **Rien de nouveau**.

Chaque conversation est lue une seule fois, puis uniquement lorsqu’un nouveau message arrive. Une semaine ne coûte donc que quelques courtes questions à votre IA. **Lancer maintenant** lance la routine immédiatement. **Essayer** dans **Modifier** montre ce qu’elle créerait, sans créer de tâche.

**Découvertes** effectue une recherche en ligne une fois par semaine pour repérer ce qui pourrait changer votre façon de faire : une subvention ou une échéance en lien avec votre travail, une règle qui affecte un projet ou un meilleur outil pour un problème lié à vos tâches. La recherche s’appuie sur vos projets, vos tâches restées ouvertes plusieurs jours, les informations apprises à votre sujet et les sujets de votre récap. Il est courant de ne rien trouver. Dans ce cas, aucune tâche n’est créée.

Les espaces professionnel et personnel sont examinés séparément. Chaque découverte est ajoutée à l’espace concerné sous forme de tâche discrète, avec une courte explication et des liens vers les sources. La routine ne recherche jamais deux fois la même chose dans la semaine et ne vous montre jamais deux fois la même page. L’option **Pas nécessaire**, accompagnée d’une raison, l’aide à mieux choisir. Deux résultats sur un même sujet suffisent à l’arrêter. **Faire** sur une découverte sert uniquement à lire et à préparer un brouillon. Toute inscription ou tout envoi attend votre accord.

Les seules informations envoyées lors d’une recherche sont des mots simples en anglais, des mots tirés des sujets de votre récap, et l’année en cours ou la suivante, par exemple « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, chiffres et adresses. Modifier les mots oriente les recherches, mais la routine continue de fonctionner avec son propre code. Ces modifications ne changent jamais les informations qu’une recherche peut transmettre.

Les recherches passent par le moteur de recherche Web déjà configuré sur votre Machine. Chaque exécution est limitée en nombre de recherches et d’utilisations de l’IA, et s’arrête une fois cette limite atteinte.

Tant que la routine d’un modèle conserve sa formulation, elle s’exécute avec son propre code, sans utiliser votre forfait IA (Tri du spam liste d’abord par code les nouveaux e-mails d’expéditeurs inconnus et ne pose une courte question à votre IA que s’il y en a ; Garder le contact ne pose de question que sur la ou les deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Une fois sa formulation modifiée, la routine fonctionne comme n’importe quelle routine en suivant vos instructions.

Tri des newsletters et Tri du spam créent toujours une seule tâche, avec un choix pour chaque e-mail. Si vous modifiez Anniversaires, la routine affiche son résultat et au maximum un brouillon, et non une tâche par personne. Dans **Modifier**, l’option **Revenir au modèle** rétablit la formulation du modèle.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit ce dont elle a besoin, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui se termine sans résultat est considérée comme un échec, jamais comme terminée.

Les routines se contentent de lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient pas de messages, n’y répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans le contenu lu ou dans une recherche, avec des adresses Web simples et des sites connus. Elles n’ouvrent jamais une adresse inventée pour transmettre ce qu’elles ont lu. Seul un modèle peut modifier des e-mails, et uniquement après votre confirmation dans sa tâche.

Si la dernière étape d’une routine consiste à publier ou à envoyer un message, elle effectue tout ce qui précède et affiche le brouillon, par exemple **Publication prévue sur X :**. Après une exécution réelle, le brouillon vous est présenté sous forme de tâche à approuver. Une exécution de test affiche seulement le brouillon.

Le nom de la routine indique le sujet et l’endroit où le résultat sera utilisé. **Depuis votre routine**, sous le nom, ouvre la routine. Le bouton décrit l’étape, par exemple **Préparer une publication** : il prépare le contenu sans rien publier. Publiez-le depuis le résultat. Si The Machine ne peut pas le publier à votre place, le bouton du résultat ouvre la page où vous pouvez le faire.

La tâche est créée dans l’espace associé au compte depuis lequel le contenu sera envoyé, par exemple l’espace Travail pour le compte X de votre entreprise. Il n’est donc jamais nécessaire de la déplacer.

Une routine peut utiliser vos [compétences](skills.md) activées, choisies selon la tâche. Seules celles qui sont pertinentes sont lues intégralement. Le résultat les indique sous **Compétences utilisées :**. Une compétence ne permet jamais à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines figurent sous **Vos routines**, après les suggestions. Les longs résultats sont réduits à un court aperçu. Sélectionnez **Afficher plus**, ou le résultat lui-même, pour l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour automatiser les étapes de lecture identiques d’une fois à l’autre, par exemple les e-mails ou les modifications GitHub à vérifier. Les prochaines exécutions commencent par les lire avec du code simple. L’IA se contente de sélectionner les informations pertinentes et de les rédiger, avec moins de jetons. Une recette ne fait que lire. Si elle cesse de fonctionner, la routine reprend la lecture automatiquement et la corrige. La recette apparaît sous **Avancé : étapes de script**, dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une fois. Chaque date n’est traitée qu’une fois, même après un redémarrage.

Les routines s’exécutent une à la fois et attendent quand l’utilisation de votre forfait IA est faible, comme toutes les tâches d’arrière-plan. **Lancer maintenant** exécute la routine immédiatement, avant les exécutions planifiées. Le résultat apparaît sur la carte une fois prêt. Si une exécution se bloque ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la prochaine exécution réessaie.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et ce qu’elle fait. La fréquence et les résultats obtenus restent inchangés. **Changer le moment** permet de définir une nouvelle fréquence avec vos propres mots, par exemple « chaque jour de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi annuler avec Échap ou en cliquant à l’extérieur.

Dans **Modifier**, **Essayer** lance une fois la routine avec la nouvelle formulation et affiche le résultat. La routine reste inchangée tant que vous n’avez pas sélectionné **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous sélectionniez **Reprendre** sur sa carte. Les routines en pause apparaissent sous **En pause**, après vos routines. Aucune des exécutions manquées pendant la pause ne sera lancée par la suite. **Arrêter** met fin définitivement à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous sélectionnez **Demander des modifications** dans la tâche d’une routine ou écrivez dans son chat, et que votre demande concerne toutes les exécutions, par exemple « ne jamais utiliser d’émoji », la tâche vous propose **Modifier aussi la routine**. Cette option apparaît dans la tâche et dans son chat, sous la réponse. Elle indique les changements apportés à la formulation de la routine. La routine n’est modifiée que si vous sélectionnez **Modifier**. **Laisser ainsi** la conserve telle quelle. Une correction qui concerne uniquement le brouillon n’entraîne aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez ce que la routine doit faire avec vos propres mots et votre Machine s’occupe du reste.

Pour les utilisateurs expérimentés, une routine peut aussi exécuter vos propres commandes sur votre Machine. Dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en contient déjà. **Récupérer les données** exécute d’abord une commande dans son dossier (votre dossier personnel si aucun dossier n’est indiqué), pendant au maximum le nombre de secondes défini. Le résultat de la commande est transmis à la routine pour qu’elle le traite. Si aucune instruction n’est fournie, ce résultat est celui de la routine.

**Vérification** reçoit le résultat de la routine en entrée. Si elle se termine avec une erreur, le résultat de la routine indique **N’a pas marché** et affiche le message de la vérification. Une erreur de la commande Récupérer les données est également signalée de cette façon.

Une commande tient sur une seule ligne et s’exécute sans shell : pas de tubes ni de variables. Vous seul pouvez définir les étapes de script, depuis votre tableau de bord. Une exécution de test et **Essayer** lancent aussi Récupérer les données et vous l’indiquent. Elles n’envoient et n’enregistrent toujours rien. Une routine n’envoie jamais rien, donc une étape de script doit uniquement lire.

## Depuis vos tâches OpenClaw

Si vous avez déjà créé des tâches planifiées dans OpenClaw, votre Machine les lit (sans jamais les modifier) et propose celles qui conviennent sous forme de routines, dans **Suggérée**. Chacune a été exécutée une fois, vous pouvez donc consulter un vrai résultat.

La routine conserve les modifications que vous avez apportées à la tâche et exclut ce qu’elle a envoyé ou publié. Si la tâche exécutait un script ou lisait des données recueillies par un script, celui-ci est ajouté à Récupérer les données. **Ajouter** transforme la tâche en routine. **Non merci** signifie que la tâche ne sera plus proposée. Une tâche qui vous rappelait de faire quelque chose est plutôt proposée comme tâche récurrente dans la section Tâches.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment**, dans son menu ⋯, permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute immédiatement avec sa formulation actuelle pour afficher des résultats plus récents, par exemple après un week-end calme. La routine ne fait que lire, s’exécute une fois par sélection et remplace l’ancien résultat par le nouveau.

Au maximum trois suggestions peuvent être en attente à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle n’est désactivée que si vous sélectionnez **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux tâches actives.

## D’après votre activité

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même si vous n’utilisez pas OpenClaw. Elle recherche notamment :

- la même demande faite au moins trois fois de suite, par exemple « résume les tickets d’assistance ouverts » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualité reçus chaque semaine ;
- un canal Slack très actif auquel d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un par un à la même personne, par exemple les e-mails de l’école et du club à votre partenaire. Un récap hebdomadaire lui évite de les transférer ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour la même personne.

Chaque suggestion explique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a été exécutée une fois pour vous permettre de consulter un vrai résultat. Pensez au récap d’une équipe, à un briefing avant une réunion hebdomadaire, à un résumé de l’assistance ou du développement, à un suivi de vos chiffres ou à un récap des newsletters que vous recevez.

La routine ne suggère que ce qui vous est propre et peut vraiment vous être utile : un récap d’actualités ne porte que sur vos newsletters, jamais sur un sujet générique. Si rien ne convient, aucune suggestion n’est faite.

La routine vérifie au maximum une fois par jour et ajoute au maximum une nouvelle suggestion par semaine, sans notification. **Non merci** empêche une suggestion de réapparaître. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, le contenu professionnel et personnel n’est donc pas mélangé. Tout reste sur votre Machine. Une tâche que vous terminez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Une [tâche récurrente](recurring.md) vous rappelle quelque chose à faire. Une routine est une tâche que votre Machine effectue automatiquement et dont elle vous montre le résultat. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles affaires sont au point mort ».
