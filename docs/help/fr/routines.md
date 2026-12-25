---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme un récap du lundi sur vos ventes en cours. Elle se contente de lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 1ae1afb4d1c6e6d0
---
## En créer une

Dans la barre latérale, ouvrez **Routines**, puis décrivez en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, résume mes ventes en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Puis appuyez sur **Ajouter**.

Sans horaire indiqué, elle s’exécute à 8 h. Elle utilise l’heure de votre Machine. Son premier résultat lui donne un nom court.

**Ajouter** lance d’abord un essai pour vous montrer le résultat avant que vous la gardiez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** l’active selon le rythme défini, **Modifier** permet d’essayer une autre formulation ou un nouveau nom et **Annuler** la supprime.

## En demander une dans un chat

Dans le chat d’une tâche, dans votre chat avec The Machine ou dans [Parler](talk-live.md), demandez simplement : « peut-on refaire ça chaque semaine ? », « surveille ça », « fais ça chaque premier lundi jusqu’au 15 juin ». Elle est activée immédiatement, sans essai, et le chat affiche son nom, son rythme et sa prochaine exécution, avec **Ouvrir** et **Modifier**.

Une routine demandée dans le chat d’une tâche s’appuie sur cette tâche : à chaque exécution, elle lit le résultat de la tâche et les personnes à qui vous avez déjà écrit, pour que personne ne reçoive deux fois le même message. La tâche affiche « Répétée chaque mercredi », même une fois terminée. Appuyez dessus pour ouvrir la routine.

Quand une exécution prépare des messages à envoyer, jusqu’à trois sont regroupés dans une tâche, prêts à être lus et **Envoyer**. Rien n’est envoyé automatiquement. Si le résultat ne contient pas de message, vous recevez une notification. Si la routine ne trouve rien de nouveau, elle ne fait rien.

Posez vos questions de la même façon : « que fais-tu pour moi chaque semaine ? », « mets ça à 9 h », « mets-la en pause », « lance-la maintenant », « arrête de répéter ». Si une réponse indique qu’une action est programmée, c’est bien le cas : The Machine vérifie la réponse par rapport à vos routines avant de vous l’afficher.

## Quand un événement se produit

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et l’action à effectuer : « chaque fois qu’un client signale un bug, vérifie si des signalements existent déjà sur GitHub et prépare une réponse ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à ma feuille de calcul ».

L’essai est un **Tester sur l’historique** : il liste les messages des 14 derniers jours qui auraient déclenché la routine, sans rien exécuter. Dans une boîte de réception très active, elle vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a pu remonter. Si vos messages ne commencent que plus tard, par exemple parce qu’une boîte mail vient d’être connectée, elle indique à partir de quand. **Tester sur l’historique** sur sa carte relance cette vérification. Sa carte affiche **Quand** et l’événement, à la place d’un rythme.

**Essayez-la sur la plus récente** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, avec ce qu’elle a lu et ce qu’elle a ignoré. Rien n’est envoyé ni enregistré. **Essayez avec le prochain** passe à un autre message.

Pour lancer une compétence de cette façon, choisissez **Exécuter quand…** sur sa page dans Apprentissage > Compétences. La carte de la routine indique le nom de la compétence.

La routine consulte les e-mails et les chats, sauf si votre formulation précise un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour limiter la surveillance à ces messages. Indiquez une entreprise, Travail ou Personnel pour rester dans cet espace.

Elle ne consulte que les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, les premiers messages récupérés lors de la connexion d’un compte, vos propres messages ou ceux créés par The Machine, comme un brouillon de routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et n’utilise que ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme ceux de n’importe quelle routine.

Les vérifications simples passent d’abord : le type de message, son expéditeur et son espace. Ce n’est que lorsque votre formulation nécessite un jugement, par exemple « signale un bug », qu’un petit modèle d’IA lit les nouveaux messages, par lots et avec une limite quotidienne, pour limiter les coûts.

Les messages d’une même conversation déclenchent une seule exécution. Une conversation qui en a déjà déclenché une autre n’en déclenche pas avant 12 heures. Un message direct Slack compte comme une conversation ; pour un canal, chaque fil compte comme une conversation. La nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle lit.

Une exécution qui attend toujours prend en compte les nouveaux messages de sa conversation. Si des messages arrivent dans plusieurs conversations en même temps, chacune déclenche sa propre exécution, l’une après l’autre.

Sa carte indique le nombre d’exécutions par jour : jusqu’à 50, sauf si vous choisissez un autre nombre. **Changer le moment** permet de définir le nombre d’exécutions par jour : 20, 50, 100 ou Aucune limite. Une fois la limite quotidienne atteinte, la carte affiche « En pause pour aujourd’hui » et indique le nombre de messages ignorés. Augmenter la limite relance la routine immédiatement.

Avec l’option Aucune limite, la limite quotidienne de messages vérifiés par le petit modèle et votre budget d’utilisation restent en vigueur. Chaque routine garde aussi son propre budget d’utilisation quotidien : une fois épuisé, elle est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à une formulation du type « chaque fois que… », ou inversement. **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine reprend à partir des prochains messages reçus.

## Modèles

Dans la section **Modèles**, en bas de Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa carte affiche sa formulation, comme pour toute routine, et **Modifier** permet de la changer ou de renommer la routine.

Si GitHub ou Stripe est connecté, la liste commence par un exemple de routine déclenchée par un événement :

- « Chaque fois qu’une vérification échoue sur main dans GitHub, explique-moi ce qui a échoué et pourquoi »
- « Chaque fois qu’un paiement Stripe échoue, rédige un e-mail cordial au client »

**Ajouter** affiche d’abord l’essai sur l’historique. Appuyez sur **Ajouter** à cet endroit pour conserver la routine. Le résultat apparaît sur sa carte et dans une notification ; un brouillon vous attend dans une tâche. L’exemple disparaît dès qu’une de vos routines s’exécute sur ce service.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (au moins 25 par semaine, provenant d’au moins 5 expéditeurs), une ligne s’affiche au-dessus de vos tâches. Elle indique leur nombre et ce que la routine ferait, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même façon si au moins 5 e-mails ont été déplacés manuellement vers le spam en une semaine. **Activer** l’ajoute comme le ferait **Ajouter** ici. **Non merci** signifie que la proposition ne reviendra pas. Un modèle que vous avez déjà refusé ne vous sera jamais proposé.

**Tri des newsletters** crée une tâche par espace (Travail et Personnel) qui regroupe les newsletters reçues au cours de la dernière journée, chacune avec **Garder** ou **Se désabonner**. Le désabonnement utilise le lien de désabonnement en un clic de la liste, ou envoie un e-mail de désabonnement depuis votre adresse si l’envoi est activé. Sinon, The Machine se désabonne sur la page de la liste, dans son propre navigateur. Si cette page demande une connexion, un captcha ou des choix, vous devez vous en occuper : la ligne en indique la raison et propose **Ouvrir la page de désabonnement**.

Vous voulez seulement éviter de créer des tâches pour une liste, tout en gardant ses e-mails ? Dans le chat de l’un de ces e-mails, dites : « Cette liste ne doit jamais créer de tâche ».

Les reçus, les commandes et les notifications de paiement sont ignorés. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont classés sous le nom de leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur n’a pas de lien de désabonnement, sa ligne affiche **Se désabonner soi-même**.

**Tri du spam** crée une tâche par espace avec les e-mails d’expéditeurs inconnus qui ressemblent à du spam, chacun avec **Spam** ou **Pas du spam**. Outlook déplace le spam dans les courriers indésirables et Gmail le signale comme spam. La vérification a lieu toutes les heures, donc le spam est généralement repéré avant que vous ne le voyiez. Les nouveaux spams sont ajoutés à la même tâche tant qu’elle est ouverte.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails dans le spam. Dans ce cas, **Spam** fournit un lien pour le signaler dans Gmail, et The Machine mémorise l’expéditeur comme spam. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus via une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

Un expéditeur que vous avez indiqué comme **Pas du spam** ne vous sera plus signalé dans cette boîte mail. Si un expéditeur que vous avez signalé comme spam, depuis la tâche ou votre boîte mail, parvient à nouveau dans cette boîte, il apparaît dans la tâche suivante avec la mention **Déjà signalé comme spam** et l’option **Spam** déjà sélectionnée. Une pression suffit pour confirmer.

**Spam** ne déplace que cet e-mail, jamais le reste de la conversation. Les e-mails reçus via un groupe ou une liste de diffusion sont réévalués à chaque fois. Les messages que vous avez vous-même déplacés dans le spam aident aussi à repérer les e-mails similaires.

Rien ne change avant votre confirmation dans la tâche ou votre accord dans [Parler](talk-live.md). Appuyez sur un expéditeur pour lire d’abord son e-mail : il reste non lu et rien ne change. Vous pouvez lire une newsletter pendant le chargement de ses images. Depuis Tri du spam, ses images externes ne se chargent pas, pour que l’expéditeur ne sache pas que vous l’avez ouverte.

Les expéditeurs pour lesquels vous avez déjà fait un choix ne vous sont plus proposés. Si une journée ne contient ni newsletter ni spam, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

Une fois votre choix fait pour chaque expéditeur, la tâche indique qu’elle est terminée et propose **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour les quelques articles de newsletter qui valent votre temps et les regroupe dans une tâche. Une phrase indique pourquoi chacun est pertinent pour vous. Appuyez dessus pour lire l’e-mail ou utilisez **Ouvrir dans votre messagerie**. Seules les newsletters sont prises en compte, jamais les e-mails de personnes, les reçus, les e-mails d’expéditeurs dont vous vous êtes désabonné ni ceux que vous avez déjà lus. Si rien ne ressort, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse à partir des articles que vous ouvrez, que vous marquez d’une étoile ou que vous archivez sans les avoir lus, ainsi que des options **Plus comme ça** et **Moins comme ça** sur chaque sélection. Les sujets qu’elle sélectionne apparaissent sur la carte de la routine, sous **Plus de** et **Moins de**. Supprimez-en un avec × ou ajoutez vos propres sujets. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. Il n’envoie jamais de notification.

La routine ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter. Elle pose à votre IA une seule question rapide à leur sujet, avec une limite quotidienne, pour limiter les coûts. **Changer le moment** permet de régler l’heure. Une fois sa formulation modifiée, elle s’exécute comme n’importe quelle routine à partir de vos consignes.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts habituels. Chaque tâche contient un court message rédigé dans la langue de la personne, dans le canal que vous utilisez généralement pour lui parler, comme son chat WhatsApp ou votre fil d’e-mails. Le message n’est envoyé que lorsque vous l’envoyez. Si personne ne fête son anniversaire ce jour-là, aucune tâche n’est créée.

Les anniversaires proviennent de vos agendas (événements d’anniversaire Google et agenda Anniversaires, consultés chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucun anniversaire n’a encore été trouvé, le résultat affiche **Aucune information sur les anniversaires** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, fait défiler la page jusqu’au chargement de tous les mois et lit le nom et l’anniversaire de chaque ami. Elle indique combien de personnes ont été trouvées et lesquelles correspondent à des personnes de votre Graph, selon leur prénom et leur nom. Les noms partagés par plusieurs personnes sont ignorés et répertoriés.

Seul **Enregistrer** les ajoute, sur la page de chaque personne : l’anniversaire et, si la personne n’a pas encore de photo, sa photo de profil Facebook. Un anniversaire ou une photo que vous ajoutez reste en place, et une photo existante n’est jamais remplacée. Aucune information n’est écrite sur Facebook.

La routine ne relit pas la page automatiquement. Pour le faire, appuyez sur **Importer à nouveau** dans la tâche. Le navigateur doit être connecté à Facebook. Si ce n’est pas le cas, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne sont pas dans votre Graph sont comptabilisés, et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, même après l’enregistrement : chacun avec son nom et son anniversaire, jamais partagé avec une Fleet Travail. Une personne dont le nom figure déjà dans votre Graph, ou qui a été supprimée définitivement, est ignorée. Les rappels d’anniversaire ne concernent toujours que les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime à nouveau exactement ces personnes, même après **Importer à nouveau**.

**Abonnements et essais** lit chaque mois vos reçus, factures et avis de renouvellement, puis regroupe vos abonnements dans une tâche : le prix de chacun, sa prochaine date de paiement et un signalement lorsqu’un essai prend fin ou que son prix augmente. Seuls les abonnements identifiés avec certitude sont affichés. Si rien n’est trouvé, aucune tâche n’est créée.

Pour chaque abonnement, choisissez **Garder** ou **Résilier**. Un abonnement conservé ne vous est plus proposé, sauf si son prix change. **Résilier** fournit la page de résiliation ou un brouillon demandant la résiliation, qui ne sera envoyé que si vous l’envoyez. Entre deux vérifications mensuelles, la routine vérifie chaque jour et crée une tâche si un essai ou un renouvellement doit être facturé dans les 7 jours.

Pour effectuer une action sur le site, comme passer à une formule gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine l’effectue dans son navigateur. Toute action qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de prendre des nouvelles d’un proche, uniquement s’il y a une bonne raison. Sur sa carte, choisissez les personnes à inclure dans une courte liste de contacts avec lesquels vous échangez vous-même, dans les deux sens et depuis plusieurs mois. Vous pouvez aussi appuyer sur **Quelqu’un d’autre** pour chercher une autre personne de votre Graph par nom ou adresse. Entrée ajoute le meilleur résultat ; Échap ferme la liste. Les contacts professionnels et les collègues n’apparaissent pas ici. Supprimez une personne avec ×.

Un rappel n’est créé que si vous n’avez pas parlé à la personne depuis bien plus longtemps que d’habitude et qu’il y a quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse toujours en attente ou un message auquel vous n’avez jamais répondu.

Une nouvelle avec une date à venir, comme un déménagement le mois prochain, est vérifiée à nouveau juste après cette date, en tenant compte des derniers messages. Une tâche indique la raison et contient un court message rédigé dans la langue de la personne, dans le canal que vous utilisez généralement. Le message n’est envoyé que lorsque vous l’envoyez. S’il n’y a rien à dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine et un par personne par mois. Elle n’en envoie aucun à une personne avec qui vous avez parlé récemment. **Pas nécessaire** sur un rappel attend plus longtemps avant de vous reproposer cette personne, et le délai s’allonge à chaque fois.

Elle n’envoie jamais de notification et reste dans l’espace Personnel : elle n’est jamais partagée avec une Fleet Travail, ne s’appuie jamais sur des informations professionnelles (ce qui est arrivé dans vos comptes Travail, ou une promesse ou un fait lié au travail) et rédige le message dans une conversation personnelle si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche avec les filtres souhaités, copiez l’adresse des résultats et collez-la après avoir appuyé sur **Ajouter**. Si vous le souhaitez, ajoutez des filtres en langage courant, comme « moins de 300, dans un rayon de 30 km, sans “pour pièces” ». Chaque recherche correspond à sa propre routine. Pour en lancer une autre, ajoutez-la séparément.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les termes à exclure sont vérifiés d’abord, avec du code classique.

Chaque nouvelle annonce qui passe ces vérifications est ouverte. Votre IA évalue son état à partir de la photo et de la description, et le vendeur à partir de ses avis, de sa note et de l’ancienneté de son compte. Les bonnes affaires sont regroupées dans une tâche, chacune avec sa photo, son titre, son prix et une brève évaluation. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et vous recevez une nouvelle notification, car les bonnes affaires partent vite. Marquez la tâche comme faite pour que la prochaine trouvaille crée une nouvelle tâche. Si une exécution ne trouve rien de bien, rien ne change.

La routine reste mesurée et peu coûteuse : une seule lecture de la recherche par exécution, au plus 6 annonces ouvertes par exécution avec une pause entre chacune, et au plus 40 annonces vérifiées par jour pour l’ensemble de vos recherches. Chaque vérification correspond à une seule question rapide à votre IA, avec une photo. La première exécution vérifie les annonces les plus récentes et considère les autres comme déjà vues. Les exécutions suivantes ne récupèrent donc que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous en informe et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez la vérification vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais à votre place, ne résout jamais de vérification pour vous et ne contacte aucun vendeur, ne fait aucune offre et n’achète rien.

**Modifier la recherche** sur la carte de la routine permet de changer l’adresse ou les filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les articles que vous achetez régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Quand il est probable que vous deviez en racheter, la routine crée une tâche indiquant l’article, la boutique, le dernier prix et la date de votre dernier achat.

**Finaliser l’achat en magasin** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, lorsque The Machine peut confirmer qu’il s’agit du bon produit. Sinon, elle ouvre la page de l’article. Vérifiez la commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine a besoin d’au moins trois commandes du même article, passées à intervalles réguliers. Un achat isolé ou un délai inhabituel ne crée donc aucune tâche. Pour l’instant, elle lit les boutiques qui utilisent Shopify. Votre IA ne lit que les nouveaux e-mails de commande provenant de ces boutiques, avec une seule question rapide par exécution. Ces tâches n’envoient jamais de notification. Si vous commandez à nouveau l’article, la tâche ouverte est fermée.

**Relier les points** compare vos conversations récentes une fois par semaine pour repérer des éléments qui ne prennent sens qu’en reliant plusieurs fils. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date familiale entre en conflit avec une réservation.

La routine crée au plus quatre tâches par semaine. Chacune cite les messages qu’elle relie et propose un brouillon ou un plan. Travail et Personnel ne sont jamais mélangés. Un lien incertain, une date déjà passée ou un sujet déjà couvert par une tâche ne crée aucune tâche. Les fils déjà reliés ne le sont pas une deuxième fois. Si rien de clair n’est trouvé dans la semaine, la routine indique **Rien de nouveau**.

Chaque fil n’est lu qu’une fois, puis uniquement à la réception d’un nouveau message, ce qui représente quelques questions rapides à votre IA par semaine. **Lancer maintenant** lance la routine immédiatement. **Essayer** dans **Modifier** montre ce qu’elle créerait, sans créer de tâche.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens, dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres), y compris entre eux : un message WhatsApp peut modifier le sens d’un e-mail envoyé plusieurs mois plus tôt. Travail et Personnel ne sont jamais comparés. Cette routine n’est pas encore disponible pour tout le monde : elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut lever l’objection d’un acheteur, une recommandation peut répondre à un nouveau besoin, ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

Une tâche indique clairement ce qui a changé et par rapport à quoi, par exemple « Acme indique maintenant que l’exportation est disponible ; dans son e-mail de mars, elle était signalée comme manquante » ou « votre message WhatsApp de mars », avec les deux messages et un brouillon ou une comparaison.

Rien n’est envoyé automatiquement. Les nouvelles sans changement, les vœux d’anniversaire, les newsletters et les vérifications de routine ne créent aucune tâche. **Pas nécessaire** exclut le fil précédent, même si une nouvelle mise à jour arrive. La routine vérifie un échantillon et crée au plus quatre tâches par semaine. Elle peut donc manquer une correspondance. **Arrêter** met fin aux vérifications.

**Découvertes** cherche chaque semaine sur le Web ce qui pourrait changer votre façon de travailler : une subvention ou une échéance liée à votre activité, une règle qui concerne un projet, un meilleur outil pour résoudre un problème signalé dans vos tâches. La routine s’appuie sur vos projets, les tâches restées ouvertes plusieurs jours, ce qu’elle a appris à votre sujet et les sujets qui vous intéressent dans vos récapitulatifs. Il est courant de ne rien trouver ; dans ce cas, aucune tâche n’est créée.

Les espaces Travail et Personnel sont examinés séparément. Chaque découverte crée une tâche discrète dans l’espace concerné, avec une courte explication et des liens vers les sources. La routine ne recherche jamais deux fois la même chose dans une semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, l’aide à mieux cibler ses recherches. Deux tâches sur un même sujet suffisent à l’arrêter. **Faire** sur une découverte permet uniquement de la lire et de préparer un brouillon. Toute inscription ou tout envoi attend votre accord.

Les recherches n’envoient que des mots en anglais courant, des mots tirés des sujets de vos récapitulatifs et l’année en cours ou la suivante, comme « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, numéros et adresses. Les modifications de formulation orientent les recherches, mais la routine continue d’utiliser son propre code. Ces modifications ne changent jamais les informations qu’une recherche peut envoyer.

Les recherches passent par le moteur de recherche Web déjà utilisé par votre Machine. Chaque exécution comporte une limite de recherches et d’utilisation de l’IA. Elle s’arrête lorsqu’elle l’atteint.

Tant que la routine d’un modèle conserve la formulation du modèle, elle utilise son propre code, sans consommer votre forfait d’IA (Tri du spam liste d’abord avec du code les nouveaux e-mails d’expéditeurs inconnus, puis ne pose qu’une seule question rapide à votre IA s’il y en a ; Garder le contact pose des questions uniquement sur les une ou deux personnes sélectionnées). Un nouveau nom ne change rien à cela. Une fois la formulation modifiée, la routine s’exécute comme les autres à partir de vos consignes.

Tri des newsletters et Tri du spam créent toujours la même tâche, avec un choix pour chaque e-mail. Si vous modifiez Anniversaires, la routine affiche son résultat et au plus un brouillon, au lieu de créer une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit sa formulation d’origine.

## Fonctionnement d’une routine

À l’heure prévue, votre Machine lit les informations dont elle a besoin, comme vos messages, vos réunions et le Graph, puis ajoute le résultat à la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui s’arrête sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines ne font que lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages repérées dans les informations lues ou dans une recherche, les adresses de pages simples et les sites connus, jamais une adresse inventée pour transmettre ce qu’elles ont lu. Seul un modèle modifie des e-mails, et uniquement ce que vous confirmez dans sa tâche.

Quand une routine doit publier ou envoyer un message, elle effectue toutes les étapes précédentes et affiche le brouillon, par exemple **Publication qui serait publiée sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche pour que vous puissiez l’approuver. Un essai ne fait que l’afficher.

Son nom indique le sujet et l’endroit où le résultat sera publié. **De votre routine**, juste en dessous, ouvre la routine. Le bouton indique l’étape à effectuer, par exemple **Préparer une publication** : le brouillon est préparé, mais rien n’est publié. Vous pouvez publier depuis le résultat. Si The Machine ne peut pas publier à votre place, le bouton ouvre la page où vous pouvez le faire.

La tâche est créée dans l’espace du compte depuis lequel le message sera envoyé, par exemple Travail pour le compte X de votre entreprise. Elle ne vous demandera donc jamais de la déplacer.

Une exécution peut suivre vos [compétences](skills.md) activées, sélectionnées selon la tâche de la routine. Seules celles qui sont pertinentes sont lues en entier. Le résultat les répertorie sous **Utilisées :**. Une compétence ne peut jamais faire envoyer de message ni modifier quoi que ce soit par une routine.

Vos routines apparaissent sous **Vos routines**, après les suggestions éventuelles. Un long résultat est réduit à un aperçu. **Afficher plus**, ou un appui sur le résultat, permet de l’ouvrir.

Chaque exécution connaît le résultat précédent et peut donc indiquer ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour automatiser les étapes de lecture identiques à chaque fois, comme les e-mails ou les modifications GitHub à consulter. Les exécutions suivantes commencent par ces étapes, avec du code classique. L’IA sélectionne ensuite les éléments pertinents et rédige le résultat en utilisant moins de jetons. Une recette ne fait que lire. Si elle cesse de fonctionner, la routine se lance sans elle et la corrige. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une seule fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Une routine démarre environ une minute après l’heure prévue. Si deux routines sont prévues en même temps, elles s’exécutent l’une après l’autre. Comme tout travail en arrière-plan, elles attendent lorsque votre forfait d’IA est presque épuisé.

Sur un petit ordinateur avec OpenClaw, une routine peut attendre jusqu’à une demi-heure que la vérification de vos messages soit terminée.

**Lancer maintenant** exécute la routine immédiatement, avant les prochaines exécutions programmées. Le résultat apparaît sur sa carte dès qu’il est prêt. Si une exécution se bloque ou ne peut pas démarrer ce jour-là, elle est signalée comme un échec et la prochaine exécution fera une nouvelle tentative.

Si une exécution est interrompue par un redémarrage, une perte de connexion ou un service d’IA trop occupé, votre Machine réessaie le même jour : après 1, 10, 30 et 120 minutes, puis dès que votre forfait d’IA le permet. La carte indique la prochaine tentative. Cela reste l’unique exécution de la journée, vous ne recevrez donc jamais deux résultats. Vous ne voulez pas attendre ? Appuyez sur **Lancer maintenant**.

Si la routine ne fonctionne toujours pas ou que la journée est terminée, la carte en indique la raison. **Lancer maintenant** la relance une fois. Pour une routine déclenchée par un événement, le bouton **Relancer** permet de la relancer.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** change son nom et son fonctionnement. Son horaire et ses résultats précédents sont conservés. **Changer le moment** permet de définir un nouveau rythme en langage courant, comme « chaque jour de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur ordinateur, vous pouvez aussi annuler avec Échap ou en cliquant en dehors.

Dans **Modifier**, **Essayer** lance une fois la routine avec la nouvelle formulation et affiche le résultat. La routine ne change pas avant d’appuyer sur **Enregistrer**.

**Mettre en pause** suspend les exécutions jusqu’à ce que vous appuyiez sur **Reprendre** sur sa carte. Les routines en pause apparaissent sous **En pause**, après vos routines. Les exécutions manquées pendant la pause ne sont pas lancées ensuite. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez-en une pour en ajouter une autre.

Si vous utilisez **Demander des modifications** dans la tâche d’une routine, ou écrivez dans son chat, et que votre remarque concerne toutes ses exécutions, par exemple « n’utilise jamais d’émojis », la tâche propose **Modifier aussi la routine**, dans la tâche et dans son chat, sous la réponse. Elle indique ce qui sera modifié dans la formulation de la routine. Celle-ci ne change que si vous appuyez sur **Modifier**. **Laisser ainsi** conserve la routine en l’état. Une correction qui ne concerne que le brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Aucun script n’est nécessaire : décrivez la tâche de la routine avec vos propres mots, et votre Machine s’occupe du reste.

Les utilisateurs expérimentés peuvent aussi exécuter leurs propres commandes sur leur Machine : dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en comporte déjà. **Récupérer les données** exécute d’abord une commande dans son dossier (votre dossier personnel si le champ est vide), pendant la durée maximale indiquée en secondes. Le résultat de la commande est transmis à l’exécution. Si aucune consigne n’est donnée, ce résultat est affiché directement.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est manquant ou inaccessible, ou si une page de recherche a disparu. Si c’est le cas, elle vous en informe une fois et attend. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprennent dès que la configuration fonctionne à nouveau. Une routine mise en pause reste en pause.

Les pannes temporaires, les limites d’utilisation, les délais d’attente du navigateur et le résultat **Rien de nouveau** ne suspendent pas une routine. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine avec une erreur, l’exécution affiche **N’a pas marché** avec le message de la vérification. Une commande **Récupérer les données** qui échoue affiche le même message.

Une commande tient sur une ligne et s’exécute sans shell : pas de tubes ni de variables. Les étapes de script sont définies par vous, uniquement sur votre tableau de bord. Un essai et **Essayer** exécutent aussi **Récupérer les données** et l’indiquent. Rien n’est envoyé ni conservé. Une routine n’envoie jamais rien, les étapes de script doivent donc se limiter à la lecture.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches programmées dans OpenClaw, votre Machine les lit (sans jamais les modifier) et propose celles qui conviennent comme routines, sous **Suggérée**. Chacune a été exécutée une fois, pour que vous puissiez voir un résultat réel.

Elle conserve vos corrections et exclut le contenu envoyé ou publié par la tâche. Une tâche qui exécutait un script, ou lisait les résultats d’un script, les importe comme **Récupérer les données**. **Ajouter** en fait une routine. **Non merci** empêche toute nouvelle proposition pour cette tâche. Une tâche qui vous rappelait de faire quelque chose est plutôt proposée comme tâche récurrente dans Tâches.

Avant d’ajouter une suggestion, **Modifier** et **Changer le moment** dans son menu ⋯ permettent de la modifier comme n’importe quelle routine. **Relancer** l’exécute avec sa formulation actuelle pour afficher des résultats plus récents, par exemple après un week-end tranquille. Elle ne fait que lire, s’exécute une fois par appui et remplace l’ancien résultat par le nouveau.

Si le chat d’une tâche a créé une telle tâche OpenClaw pour vous, elle est également proposée sous **Suggérée**, avec un lien vers la tâche d’origine. En appuyant sur **Ajouter**, l’ancienne tâche est désactivée au même moment, pour éviter les doublons.

Jusqu’à trois autres suggestions peuvent être proposées en même temps. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?**. Elle ne sera désactivée que si vous appuyez sur **Désactiver**. Vous pourrez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## À partir de vos habitudes

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle cherche notamment :

- la même demande au moins trois fois de suite, comme « résume les tickets d’assistance ouverts » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualité reçus chaque semaine ;
- un canal Slack très actif où d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un par un à la même personne, comme les e-mails de l’école et des activités extrascolaires transférés à votre partenaire. Un récap hebdomadaire peut remplacer ces transferts ;
- la même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle pour une même personne.

Chaque suggestion indique ce qu’elle a repéré, par exemple « Demandé 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines », et a déjà été exécutée une fois pour vous montrer un résultat réel. Pensez à un récap d’équipe, à un briefing avant un appel hebdomadaire, à un résumé de l’assistance ou du développement, à un aperçu de vos chiffres ou à un récap des newsletters que vous recevez.

La routine ne suggère que des tâches qui vous sont propres et clairement utiles : un récap d’actualités ne porte que sur vos propres newsletters, jamais sur des actualités générales. Si rien ne correspond, aucune suggestion n’est faite.

Elle vérifie vos habitudes au plus une fois par jour et propose au plus une nouvelle suggestion par semaine, sans notification. **Non merci** empêche le retour de cette suggestion. Les transferts et les réponses restent associés au compte depuis lequel ils ont été envoyés, pour ne pas mélanger Travail et Personnel. Tout reste sur votre Machine. Une tâche que vous fermez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Tout dépend de la personne qui effectue le travail. Si c’est vous, une [tâche récurrente](recurring.md) revient à intervalles réguliers. Si c’est votre Machine, créez une routine, même si vous devez encore approuver son brouillon. Si vous en faites la demande dans un chat, la routine choisit l’option adaptée. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi quelles ventes sont au point mort ».
