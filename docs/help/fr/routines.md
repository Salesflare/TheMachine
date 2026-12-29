---
title: Routines
area: cards
summary: Les tâches que votre Machine effectue seule, à intervalles réguliers, comme le récap de vos ventes en cours chaque lundi. Elle ne fait que lire.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/routines/spam_auto.py, machine/app/mail_cleanup.py, machine/routines/inbox_cleanup.py, machine/app/inbox_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-inbox-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: fa6e650f133e1c9e
---
## En créer une

Dans la barre latérale, ouvrez **Routines** et dites en une ligne ce qu’elle doit faire et quand : « chaque lundi à 9 h, fais le récap de mes ventes en cours » ou « chaque matin de semaine, liste les e-mails auxquels je dois encore répondre ». Puis appuyez sur **Ajouter**.

Si vous ne précisez pas d’heure, la routine s’exécute à 8 h. L’heure est celle de votre Machine. La première exécution lui donne un nom court.

**Ajouter** commence par un essai, pour vous montrer le résultat avant que vous la gardiez. Rien n’est envoyé ni enregistré. Ensuite, **Ajouter** la maintient à son rythme, **Modifier** permet d’essayer d’autres mots ou un nouveau nom, et **Annuler** la supprime.

## En demander une dans un chat

Dans le chat d’une tâche, dans votre chat avec The Machine ou dans [Talk](talk-live.md), demandez simplement : « on peut répéter ça chaque semaine ? », « surveille ça », « fais ça tous les premiers lundis jusqu’au 15 juin ». La routine est activée immédiatement, sans essai, et le chat affiche son nom, son rythme et la prochaine exécution, avec **Ouvrir** et **Modifier**.

Une routine demandée depuis une tâche s’appuie sur celle-ci : à chaque exécution, elle lit le résultat de cette tâche et les personnes à qui vous avez déjà écrit. Ainsi, personne ne reçoit deux fois le même message. La tâche indique « Répétée chaque mercredi », même une fois terminée. Appuyez dessus pour ouvrir la routine.

Quand une exécution doit rédiger des messages, jusqu’à trois sont réunis dans une tâche, prêts à être lus et **Envoyer**. Rien n’est envoyé automatiquement. Si le résultat ne contient aucun message, vous recevez une notification. Si la routine ne trouve rien de nouveau, elle ne vous signale rien.

Posez des questions à leur sujet de la même manière : « qu’est-ce que tu fais pour moi chaque semaine ? », « mets ça à 9 h », « mets-la en pause », « lance-la maintenant », « arrête de répéter ». Si une réponse indique qu’une tâche est planifiée, c’est bien le cas : The Machine vérifie la réponse par rapport à vos routines avant que vous la voyiez.

## Quand quelque chose se produit

Une routine peut aussi se lancer à la réception d’un message. Commencez par « chaque fois que », puis indiquez ce qui se passe, une virgule et l’action à effectuer : « chaque fois qu’un client signale un bug, vérifie si des signalements existent déjà sur GitHub et prépare une réponse ». Ajoutez une condition avec « seulement si » : « chaque fois qu’une facture arrive, seulement si elle dépasse 1 000, ajoute-la à ma feuille de calcul ».

L’essai s’appelle **Tester sur l’historique** : il liste les messages des 14 derniers jours qui auraient déclenché la routine, sans rien exécuter. Dans une boîte de réception très active, la routine vérifie les quelques centaines de messages les plus récents et indique jusqu’où elle a pu remonter. Si vos messages commencent plus tard, par exemple parce qu’une boîte aux lettres vient d’être connectée, elle indique où ils commencent. **Tester sur l’historique** sur sa fiche relance cette vérification. Sa fiche affiche **Quand** et l’événement déclencheur, à la place d’un rythme.

**Essayer sur le cas le plus récent** lance ensuite la routine pour de vrai sur le message le plus récent trouvé et affiche le résultat, ainsi que ce qu’elle a lu et ce qu’elle a ignoré. Rien n’est envoyé ni enregistré. **Essayer sur le cas suivant** passe au message suivant.

Pour lancer une compétence de cette manière, choisissez **Exécuter quand…** sur sa fiche dans Apprentissage > Compétences. La fiche de la routine indique le nom de la compétence.

La routine examine les e-mails et les chats, sauf si vous nommez un service (« sur Slack », « par e-mail ») ou des réunions (« une invitation à une réunion »). Indiquez une adresse ou un domaine (« toute personne chez acme.com ») pour surveiller uniquement ces messages. Indiquez une entreprise, Work ou Personal pour rester dans cet espace.

Elle ne regarde que les messages reçus après son ajout ou sa reprise. Elle ne s’exécute jamais sur l’historique importé, les premiers messages importés lors de la connexion d’un nouveau compte, vos propres messages ni tout contenu créé par The Machine, comme le brouillon d’une routine.

Chaque exécution reste dans l’espace des messages qui l’ont déclenchée : elle ne lit que les messages de cet espace et utilise uniquement ce que The Machine y a appris. Ses brouillons vous attendent dans une tâche, comme pour toute routine.

Les vérifications simples ont lieu en premier : le type de message, son expéditeur et son espace. Un petit modèle d’IA ne lit les nouveaux messages, par lots et avec une limite quotidienne, que si vos mots nécessitent une interprétation, par exemple « signale un bug ». Cela permet de limiter les coûts.

Les messages d’une même conversation déclenchent une seule exécution, et une conversation qui en a déjà déclenché une n’en déclenche pas d’autre pendant 12 heures. Un message direct Slack compte comme une conversation, tandis que les canaux sont organisés par fils de discussion. Une nouvelle réponse d’un client dans une conversation Intercom compte comme un nouveau message, que le petit modèle lit.

Une exécution qui est toujours en attente inclut les nouveaux messages de sa conversation. Lorsque des messages arrivent dans plusieurs conversations en même temps, chacune déclenche sa propre exécution, l’une après l’autre.

Sa fiche indique le nombre d’exécutions quotidiennes : jusqu’à 50, sauf si vous choisissez un autre nombre. **Changer le moment** permet de définir le nombre d’exécutions par jour : 20, 50, 100 ou aucune limite. Lorsque le quota quotidien est atteint, la fiche indique « En pause pour aujourd’hui » et compte les messages ignorés. Augmentez la limite pour la relancer immédiatement.

Même si vous choisissez aucune limite, le quota quotidien de messages vérifiés par le petit modèle et votre budget d’utilisation restent applicables. Le budget d’utilisation quotidien propre à chaque routine s’applique aussi : une fois épuisé, la routine est mise en pause jusqu’au lendemain.

**Changer le moment** permet de passer d’un rythme à des mots comme « chaque fois que… ». **Mettre en pause** arrête la surveillance. Après **Reprendre**, la routine repart à partir des prochains messages reçus.

## Modèles

Dans **Modèles**, en bas de la page Routines, **Ajouter** active une routine prête à l’emploi. Elle s’exécute immédiatement, puis chaque matin à 7 h 30 (Tri du spam toutes les heures, Trouvailles d’occasion toutes les 3 heures, Relier les points, Qu’est-ce qui a changé ? et Découvertes une fois par semaine, Abonnements et essais une fois par mois). Sa fiche affiche son texte, comme pour toute routine. **Modifier** permet de le changer ou de renommer la routine.

En cours de test, cette fonctionnalité n’est peut-être pas encore disponible pour vous : sur une nouvelle Machine, **Anniversaires**, **Abonnements et essais** et **Découvertes** peuvent déjà être activés. Chacun s’active automatiquement dès qu’il y a quelque chose à traiter : un anniversaire connu, des prélèvements repérés dans vos anciens e-mails, ou une information à rechercher avec une IA capable d’effectuer des recherches sur le Web.

La fiche d’une routine activée automatiquement indique **The Machine l’a activée pour vous**, et sa première tâche propose **Désactiver**. Une routine que vous avez déjà eue, mise en pause ou arrêtée ne se réactive jamais automatiquement.

Si GitHub ou Stripe est connecté, la liste commence par un exemple de routine déclenchée par un événement :

- « Chaque fois qu’une vérification échoue sur main dans GitHub, dis-moi ce qui a échoué et pourquoi »
- « Chaque fois qu’un paiement Stripe échoue, rédige un e-mail sympathique au client »

**Ajouter** affiche d’abord le résultat de l’essai sur l’historique. Appuyez sur **Ajouter** à cet endroit pour conserver la routine. Le résultat est affiché sur sa fiche et dans une notification. Un brouillon vous attend dans une tâche. L’exemple disparaît dès qu’une de vos routines s’exécute sur ce service.

Si vous recevez beaucoup de newsletters et que Tri des newsletters est désactivé (25 newsletters ou plus par semaine, provenant d’au moins 5 expéditeurs), une ligne s’affiche au-dessus de vos tâches. Elle indique combien de newsletters sont arrivées et ce que la routine ferait, avec **Activer** et **Non merci**.

Tri du spam est proposé de la même manière si au moins 5 e-mails ont été déplacés manuellement dans les spams en une semaine. **Activer** l’ajoute, comme le ferait **Ajouter** ici. **Non merci** signifie que le modèle ne sera plus proposé. Il ne l’est jamais non plus si vous l’avez déjà eu.

**Tri des newsletters** crée une tâche par espace (professionnel et personnel) avec les newsletters reçues la veille. Pour chacune, choisissez **Garder** ou **Se désabonner**. La désinscription utilise le lien de désabonnement en un clic de la liste ou, si l’envoi est activé, l’e-mail de désabonnement envoyé depuis votre adresse. Sinon, The Machine se désabonne sur la page de la liste dans son propre navigateur. Vous devez gérer vous-même la connexion, le captcha ou les choix proposés sur cette page : la ligne indique pourquoi et affiche **Ouvrir la page de désabonnement**.

Vous voulez éviter que les messages d’une liste créent des tâches, sans bloquer ses e-mails ? Dans le chat de l’un de ces messages, dites : « Aucun message de cette liste ne doit créer de tâche ».

Les reçus, commandes et avis de paiement sont ignorés. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont attribués à leur auteur et ne vous désabonnent jamais du groupe. Si l’expéditeur n’a pas de lien de désabonnement, sa ligne indique **Se désabonner soi-même**.

**Tri du spam** vérifie toutes les heures si des e-mails d’expéditeurs inconnus ont passé votre filtre anti-spam. Les messages qui ressemblent à du spam sont regroupés dans une tâche. Choisissez **Spam** ou **Pas du spam** : Outlook déplace les spams dans Courrier indésirable, et Gmail les signale comme spam. Les nouveaux messages s’ajoutent à la même tâche tant qu’elle est ouverte. Pour un expéditeur que vous avez déjà signalé comme spam, **Spam** est déjà sélectionné.

Le déplacement automatique des spams est en cours de test. Vous n’y avez donc peut-être pas encore accès. Dans ce cas, les spams évidents sont déplacés sans confirmation dans votre dossier de spam (Courrier indésirable dans Outlook) : publicités envoyées à tout le monde, arnaques, hameçonnage, fausses factures et messages d’expéditeurs que vous avez déjà signalés comme spam dans cette boîte aux lettres. Rien n’est supprimé. Les messages de personnes que vous connaissez ne sont jamais déplacés, pas plus que ceux reçus via une liste ou un groupe.

Les messages qui méritent peut-être votre attention sont regroupés dans une tâche, chacun accompagné d’une courte explication : un sujet de votre domaine, un article de presse, un événement ou un vrai message écrit pour vous.

Les messages déplacés sont affichés sur la fiche de la routine, sous **Déplacé dans les spams**, du plus récent au plus ancien, pendant 30 jours. Vous y trouverez l’expéditeur, l’objet et la raison. **Pas du spam** remet le message dans votre boîte de réception et empêche tout déplacement ultérieur de cet expéditeur. Le retirer des spams dans votre boîte aux lettres fait la même chose. Après avoir choisi **Pas du spam**, la routine vous interroge à nouveau sur ce type de message pendant une semaine.

La routine déplace au maximum 25 e-mails par jour et ajoute les autres à la tâche. Elle n’envoie pas de notification : le récap du matin indique en une ligne combien de messages ont été déplacés.

Un compte Gmail connecté en lecture seule, comme sur une Machine hébergée, ne peut pas déplacer les e-mails dans les spams. Dans ce cas, les messages suspects sont affichés dans la tâche : **Spam** propose un lien pour les signaler dans Gmail, et The Machine ne vous interroge plus sur cet expéditeur. Si aucun compte de messagerie n’est connecté, le modèle affiche **Connecter vos e-mails** à la place de **Ajouter**.

Un expéditeur est considéré comme inconnu si vous ne lui avez jamais écrit. Un « Re: » ne compte comme une conversation que dans un fil auquel vous avez participé. Les e-mails reçus par une adresse de groupe, comme un Google Group, sont attribués à leur auteur, jamais au groupe.

La routine ne vous interroge plus sur un expéditeur pour lequel vous avez choisi **Pas du spam** et ne le déplace plus dans cette boîte aux lettres. Les messages que vous avez vous-même déplacés dans les spams l’aident aussi à repérer les messages similaires.

**Spam** ne déplace que l’e-mail sélectionné, jamais le reste de la conversation. Les e-mails reçus par un groupe ou une liste de diffusion sont réévalués à chaque fois.

Aucun message d’une tâche de nettoyage n’est modifié avant que vous le confirmiez dans la tâche ou que vous répondiez oui dans [Talk](talk-live.md). Appuyez sur un expéditeur pour lire son e-mail : il reste non lu et rien ne change. L’ouverture d’une newsletter charge ses images. Depuis Tri du spam, les images Web restent désactivées, pour que l’expéditeur ne puisse pas savoir que vous l’avez ouverte.

La routine ne vous interroge plus sur les expéditeurs pour lesquels vous avez pris une décision. S’il n’y a aucune newsletter ou aucun spam pendant une journée, aucune tâche n’est créée. Ces tâches n’envoient jamais de notification.

### Nettoyage de la boîte de réception

Cette fonctionnalité est en cours de test. Vous ne la voyez peut-être pas encore. Elle remplace Tri des newsletters et Tri du spam : une seule routine et une seule tâche pour toutes vos boîtes de réception. Cette tâche se trouve dans Perso, et chaque ligne indique **Travail** ou **Perso**.

Sa fiche comporte quatre options : **Marquer comme spam**, **Se désabonner des newsletters**, **Archiver ce qui ne demande pas d’attention** et **Lire, résumer, puis archiver**. Quand vous l’ajoutez, toutes sont activées, sauf la dernière. Pour une boîte aux lettres en lecture seule, l’option l’indique : vous devez signaler les spams vous-même, et rien n’est archivé.

Chaque ligne est incluse dans le nettoyage, sauf si vous appuyez sur **Garder**. Elle indique pourquoi elle est là, par exemple : « Jamais ouvert, 12 ce mois-ci ». **Garder** est déjà sélectionné pour les newsletters que vous ouvrez souvent. Appuyez sur une ligne pour lire l’e-mail correspondant. Les images Web restent désactivées pour les spams.

Si **Marquer comme spam** est activé, les spams évidents peuvent être déplacés automatiquement dans votre dossier de spam, comme avec Tri du spam. La fiche les liste pendant 30 jours, avec l’option **Pas du spam** pour les remettre dans votre boîte de réception. Seuls les spams incertains apparaissent dans la tâche.

Le reste attend que vous appuyiez sur **Nettoyer**. **Annuler** restaure tout pendant une journée, sauf les désinscriptions, qui sont définitives. Les nouvelles trouvailles s’ajoutent à la même tâche tant qu’elle est ouverte. Elle affiche jusqu’à 25 lignes, puis les autres apparaissent à la suite.

**Archiver ce qui ne demande pas d’attention** suggère les newsletters et les e-mails automatiques que vous n’avez pas lus depuis 3 jours et que vous ouvrez rarement. Les messages d’une personne que vous connaissez ou marqués d’une étoile ne sont jamais concernés. Les messages qui ressemblent à une facture, une alerte de sécurité, une réservation ou une question sont également exclus.

**Lire, résumer, puis archiver** concerne les newsletters que vous lisez, mais que vous n’avez pas eu le temps de consulter : jusqu’à 8 par jour, chacune résumée en deux lignes dans la tâche.

Une conversation contenant un élément en attente reste dans votre boîte de réception : une autre tâche, une promesse, une réponse à envoyer ou un nouveau message que vous n’avez pas encore vu. Juste avant l’archivage, la routine vérifie à nouveau. La ligne indique alors que le message a été laissé dans votre boîte de réception.

Avec **Garder** pour un spam ou une newsletter, cet expéditeur ne vous sera plus proposé. Pour l’archivage, cela arrive après trois fois.

Si vous utilisiez Tri des newsletters ou Tri du spam, ces routines sont transférées automatiquement, avec uniquement leurs propres options activées. Vos décisions concernant les expéditeurs sont conservées, et une routine en pause le reste. Si vous en aviez modifié le texte, elle reste inchangée et sa fiche affiche **Déplacer**.

Une fois votre décision prise pour chaque expéditeur, la tâche indique qu’elle est terminée et affiche **Marquer comme fait**.

**Récap du jour** sélectionne chaque jour les quelques articles de newsletter qui valent la peine d’être lus et les rassemble dans une seule tâche. Chacun explique en une ligne pourquoi il vous intéresse. Appuyez dessus pour lire l’e-mail ou choisissez **Ouvrir dans votre messagerie**. Seules les newsletters sont prises en compte : jamais les e-mails de personnes, les reçus, les expéditeurs dont vous vous êtes désabonné ni les messages que vous avez déjà lus. Si rien ne se démarque, aucune tâche n’est créée.

La routine apprend ce qui vous intéresse en fonction des messages que vous ouvrez, auxquels vous ajoutez une étoile ou que vous archivez sans les avoir lus, ainsi qu’avec **Plus comme ça** et **Moins comme ça** sur chaque sélection. Les sujets qu’elle recherche sont affichés sur sa fiche, sous **Plus de** et **Moins de**. Supprimez un sujet avec × ou ajoutez-en un. Les sujets en pointillés ont été appris automatiquement. Un nouveau récap remplace celui qui est ouvert. La routine n’envoie jamais de notification.

Elle ne lit que l’expéditeur, l’objet et le début de chaque nouvelle newsletter, puis pose à votre IA une seule question courte à leur sujet, dans la limite quotidienne prévue, pour réduire les coûts. **Changer le moment** permet de définir l’heure. Si vous modifiez son texte, elle fonctionne comme toute routine et suit vos instructions.

**Anniversaires** crée une tâche pour chaque proche dont c’est l’anniversaire aujourd’hui : les personnes à qui vous écrivez vous-même, comme vos amis, votre famille et vos contacts habituels. Chaque tâche contient un court message de vœux rédigé dans le canal que vous utilisez habituellement avec cette personne, par exemple son chat WhatsApp ou votre fil d’e-mails, dans sa langue. Le message est envoyé uniquement si vous l’envoyez. Aucune tâche n’est créée pour une personne à qui vous avez déjà souhaité son anniversaire ce jour-là.

Les anniversaires proviennent de vos agendas (les événements d’anniversaire Google et l’agenda Anniversaires, consultés chaque matin même s’ils ne sont pas synchronisés, ainsi que l’agenda Anniversaires d’Outlook), de vos contacts Google sur une Machine auto-hébergée et d’un champ de date nommé Birthday sur une personne du Graph. Si aucune de ces sources ne contient encore d’anniversaire, le résultat indique **Aucune information sur les anniversaires pour le moment** et explique comment en ajouter.

**Importer les anniversaires depuis Facebook** : une fois Anniversaires activé, une tâche vous propose de lire la page des anniversaires de Facebook. Appuyez sur **Importer**. The Machine ouvre la page dans son navigateur, la fait défiler jusqu’à ce que tous les mois soient chargés, puis lit le nom et l’anniversaire de chaque ami. Elle indique combien d’anniversaires ont été trouvés et lesquels correspondent à des personnes de votre Graph, selon leur prénom et leur nom. Les personnes dont le nom correspond à plusieurs profils sont ignorées et listées.

Seul **Enregistrer** les ajoute, sur la page de chaque personne : la date d’anniversaire et, pour une personne qui n’a pas encore de photo, sa photo de profil Facebook. Une date d’anniversaire ou une photo que vous avez ajoutée reste en place, et une photo existante n’est jamais remplacée. Rien n’est écrit sur Facebook.

La routine ne relit pas la page automatiquement : appuyez sur **Importer à nouveau** dans la tâche pour recommencer. Le navigateur doit être connecté à Facebook. Sinon, appuyez sur **Se connecter à Facebook** dans la tâche et connectez-vous. Une fois la session ouverte, la page est lue automatiquement. The Machine ne se connecte jamais à votre place.

Les amis qui ne figurent dans le Graph de personne sont comptés et quelques noms sont affichés. **Ajouter … comme contacts personnels** les ajoute tous en une fois, y compris après avoir appuyé sur Enregistrer : chacun est ajouté avec son nom et son anniversaire, sans jamais être partagé avec un Fleet Travail. Les personnes dont le nom figure déjà dans votre Graph, ou qui ont déjà été supprimées définitivement, sont ignorées. Les rappels d’anniversaire ne concernent que les personnes à qui vous écrivez.

**Annuler** dans la tâche supprime exactement ces personnes, y compris après **Importer à nouveau**.

**Abonnements et essais** analyse une fois par mois vos reçus, factures et avis de renouvellement, puis regroupe vos abonnements dans une tâche : leur prix, la date du prochain prélèvement et un indicateur si un essai se termine ou si le prix augmente. Seuls les abonnements qu’elle identifie avec certitude sont affichés. Si elle n’en trouve aucun, aucune tâche n’est créée. Si [Administratif](admin.md) est activé, tous les abonnements y figurent aussi.

Choisissez **Garder** ou **Résilier** pour chaque abonnement. Un abonnement conservé ne sera pas proposé de nouveau, sauf si son prix change. **Résilier** affiche la page de résiliation ou un brouillon demandant la résiliation. Le message est envoyé uniquement si vous l’envoyez. Entre deux exécutions, la routine vérifie chaque jour les abonnements dont l’essai ou le renouvellement est prévu dans les 7 jours et crée une tâche dans ce cas.

Pour effectuer la résiliation sur le site de l’entreprise, par exemple pour passer à une offre gratuite, demandez-le dans le chat de la tâche. Votre demande vaut accord : The Machine s’en charge dans son navigateur, et tout ce qui dépasse votre demande attend votre confirmation (voir [Faire](do-it.md)).

**Garder le contact** vous rappelle de temps en temps de reprendre contact avec une personne proche, uniquement s’il y a une bonne raison de le faire. Sur sa fiche, choisissez les personnes à inclure dans une courte liste de personnes avec lesquelles vous échangez vous-même dans les deux sens depuis plusieurs mois, ou appuyez sur **Quelqu’un d’autre** pour rechercher une autre personne dans votre Graph, par nom ou adresse. Entrée ajoute le premier résultat et Échap ferme la liste. Les contacts professionnels et collègues ne sont pas affichés. Supprimez une personne avec ×.

Un rappel est envoyé uniquement si cela fait beaucoup plus longtemps que d’habitude que vous n’avez pas discuté avec la personne et que vous avez quelque chose de précis à lui dire : une nouvelle qu’elle a partagée, y compris dans le récap de sa page, une promesse en attente ou un message auquel vous n’avez jamais répondu.

Si une nouvelle concerne une date future, comme un déménagement le mois prochain, la routine la vérifie à nouveau juste après cette date, en tenant compte des messages les plus récents. La tâche explique la raison et contient un court message rédigé dans le canal que vous utilisez habituellement avec la personne, dans sa langue. Le message est envoyé uniquement si vous l’envoyez. Si vous n’avez rien à lui dire, aucune tâche n’est créée.

La routine envoie au maximum deux rappels par semaine et un par personne par mois. Elle n’en envoie pas aux personnes avec qui vous avez discuté récemment. **Pas nécessaire** sur un rappel retarde le prochain rappel pour cette personne, et le délai s’allonge à chaque fois.

Elle n’envoie jamais de notification et reste dans l’espace Personnel : elle n’est jamais partagée avec un Fleet Travail, ne s’appuie jamais sur des informations professionnelles (ce qui est arrivé dans vos comptes professionnels, ou une promesse ou un fait lié au travail) et rédige le message dans une conversation hors travail, si vous en avez une.

**Trouvailles d’occasion** surveille une recherche sur un site de seconde main, comme Marktplaats, Vinted, eBay ou Facebook Marketplace. Lancez une recherche sur le site avec les filtres voulus, copiez l’adresse des résultats, puis collez-la après avoir appuyé sur **Ajouter**. Vous pouvez ajouter des filtres avec vos propres mots, par exemple « moins de 300, à moins de 30 km, pas de “pour pièces” ». Chaque recherche correspond à une routine. Pour en créer une autre, ajoutez une autre routine.

Toutes les 3 heures, la routine ouvre la recherche dans le navigateur de The Machine et repère les annonces qu’elle n’a pas encore vues. Le prix, la distance et les mots que vous avez exclus sont d’abord vérifiés par un code simple.

Chaque nouvelle annonce qui passe ces critères est ouverte. Votre IA évalue son état à partir de la photo et de la description, ainsi que le vendeur en fonction de ses avis, de sa note et de l’ancienneté de son compte. Les annonces intéressantes sont réunies dans une tâche, chacune accompagnée de sa photo, de son titre, de son prix et d’une brève évaluation. Appuyez sur une annonce pour l’ouvrir dans le navigateur de The Machine.

Tant que la tâche est ouverte, les nouvelles trouvailles s’ajoutent en haut de la liste, le nombre augmente et une nouvelle notification vous est envoyée, car les bonnes affaires partent vite. Marquez la tâche comme terminée pour que la prochaine trouvaille crée une nouvelle tâche. Une exécution qui ne trouve rien d’intéressant ne change rien.

La routine reste simple et peu coûteuse : elle lit les résultats de recherche une seule fois par exécution, ouvre au maximum 6 annonces par exécution en marquant une pause entre chacune et vérifie au maximum 40 annonces par jour, toutes recherches confondues. Chaque vérification consiste en une courte question à votre IA, accompagnée d’une photo. La première exécution vérifie les annonces les plus récentes et considère le reste comme déjà vu, pour que les exécutions suivantes ne rapportent que les nouveautés.

Si le site vous demande de vous connecter, affiche une vérification anti-robot ou bloque la lecture, une tâche vous l’indique et propose **Ouvrir** pour afficher la page dans le navigateur de The Machine. Connectez-vous ou passez la vérification vous-même. La prochaine exécution relira la page. The Machine ne se connecte jamais et ne passe jamais de vérification à votre place. Elle ne contacte jamais de vendeur, ne fait pas d’offre et n’achète rien.

**Modifier la recherche** sur la fiche de la routine permet de saisir une nouvelle adresse ou de modifier les filtres. **Changer le moment** permet de choisir un autre rythme, comme « toutes les 6 heures ».

**Réachats** lit les confirmations de commande des boutiques en ligne dans vos e-mails et repère les achats que vous faites régulièrement, comme du café, de la nourriture pour animaux ou des vitamines. Lorsqu’un réachat semble bientôt nécessaire, la routine crée une tâche indiquant l’article, la boutique, le dernier prix payé et la date du dernier achat.

**Payer sur le site** ouvre [la page de paiement de la boutique](shop.md) avec le même article et la même quantité, si The Machine peut vérifier qu’il s’agit bien du même produit. Sinon, elle ouvre la page de l’article. Vérifiez votre commande et payez sur le site de la boutique. The Machine n’achète jamais rien à votre place.

La routine nécessite au moins trois commandes du même article à intervalles réguliers. Un achat unique ou un délai inhabituel ne crée donc aucune tâche. Pour l’instant, elle lit les boutiques qui utilisent Shopify. À chaque exécution, votre IA lit les nouveaux e-mails de commande provenant de ces boutiques et leur pose une courte question. Ces tâches n’envoient jamais de notification. Une nouvelle commande du même article clôt la tâche en cours.

**Relier les points** examine côte à côte vos fils de discussion récents une fois par semaine, pour repérer les tâches qui ne se révèlent qu’en rapprochant plusieurs conversations. Par exemple, trois clients signalent le même bug et un autre fil contient la solution, ou une date en famille entre en conflit avec une réservation.

La routine crée au maximum quatre tâches par semaine, chacune citant les messages mis en relation et proposant un brouillon ou un plan. Les espaces professionnel et personnel ne sont jamais mélangés. Si le lien est trop faible, que la date est passée ou qu’une tâche couvre déjà le sujet, aucune tâche n’est créée. Les fils déjà reliés ne sont pas analysés à nouveau. Si rien de clair n’est trouvé dans la semaine, le résultat indique **Rien de nouveau**.

Chaque fil n’est lu qu’une fois, puis de nouveau uniquement à l’arrivée d’un nouveau message. Une semaine d’utilisation représente donc quelques courtes questions à votre IA. **Lancer maintenant** lance la routine immédiatement. **Essayer** dans **Modifier** affiche les tâches qu’elle créerait, sans en créer.

**Qu’est-ce qui a changé ?** compare chaque semaine les nouveaux messages aux anciens, dans vos e-mails et vos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom et d’autres), y compris d’un service à l’autre : un message WhatsApp peut changer le sens d’un e-mail reçu plusieurs mois auparavant. Les espaces professionnel et personnel ne sont jamais comparés. La fonctionnalité n’est pas encore disponible pour tout le monde : elle apparaît dans Modèles uniquement sur les Machines où elle a été activée.

Une fonctionnalité que vous avez lancée peut répondre à l’objection d’un acheteur, une recommandation peut correspondre à un nouveau besoin, ou une décision que vous avez expliquée peut reposer sur une hypothèse qui n’est plus valable.

Une tâche explique clairement ce qui a changé et par rapport à quoi, par exemple : « Acme indique maintenant que l’exportation est disponible. Dans son e-mail de mars, elle ne l’était pas » ou « votre message WhatsApp de mars ». Elle inclut les deux messages et un brouillon ou une comparaison.

Un changement de poste peut aussi être pris en compte, si LinkedIn indique que la personne a rejoint une autre entreprise et que ses propres messages précédents donnent une bonne raison de lui écrire maintenant, par exemple « mon responsable n’a pas approuvé le budget ». La routine en propose au maximum un par semaine, avec un court message prêt à envoyer. Un changement de poste seul ne crée pas de tâche. Cette fonctionnalité n’est disponible que là où Prendre des nouvelles de [LinkedIn](linkedin.md#job-changes-and-birthdays) est activé.

Rien n’est envoyé automatiquement. Les prises de nouvelles, anniversaires, newsletters et actualités sans changement ne créent aucune tâche. **Pas nécessaire** exclut le fil précédent, même si une nouvelle mise à jour arrive. La routine n’examine qu’un échantillon et crée au maximum quatre tâches par semaine. Elle peut donc manquer une correspondance. **Arrêter** met fin aux vérifications.

**Découvertes** recherche chaque semaine sur le Web des informations susceptibles de changer ce que vous faites : une subvention ou une échéance liée à votre travail, une règle qui a une incidence sur un projet, un meilleur outil pour résoudre un problème dans vos tâches. La routine s’appuie sur vos projets, les tâches restées ouvertes plusieurs jours, ce qu’elle a appris à votre sujet et les sujets de votre récap. Il est courant qu’elle ne trouve rien. Dans ce cas, aucune tâche n’est créée.

Les espaces professionnel et personnel sont examinés séparément. Chaque trouvaille crée une tâche discrète dans l’espace correspondant, avec une courte explication et des liens vers ses sources. La routine ne recherche jamais deux fois la même chose en une semaine et ne vous montre jamais deux fois la même page. **Pas nécessaire**, accompagné d’une raison, lui permet d’affiner ses recherches. Deux éléments sur un même sujet suffisent à les arrêter. **Faire** sur une trouvaille permet uniquement de lire et de rédiger. Une inscription ou un envoi attend votre accord.

Les recherches n’envoient que des mots simples en anglais, des mots tirés des sujets de votre récap et l’année en cours ou la suivante, par exemple « small software firm innovation grant ». Tous les autres mots sont exclus : noms de personnes, d’entreprises, de projets et de lieux, domaines d’e-mail, nombres et adresses. Les mots modifiés orientent les recherches, mais la routine continue de fonctionner avec son propre code. Ils ne changent jamais ce qu’une recherche peut envoyer.

Si elle ne peut pas effectuer de recherche, sa fiche l’indique et précise quoi activer : une IA capable d’effectuer des recherches sur le Web, ou **Rechercher les contacts pro** dans **Paramètres**, sous Sécurité. Cette option est désactivée avec [Prudent](security-levels.md).

Les recherches utilisent le moteur de recherche Web déjà configuré sur votre Machine : votre propre compte ChatGPT ou Claude, ou un fournisseur de recherche que vous avez configuré dans OpenClaw, si vous en avez un. Chaque exécution est limitée en nombre de recherches et en utilisation de l’IA, et s’arrête dès que cette limite est atteinte.

L’IA incluse et une clé d’API ne permettent pas de faire des recherches. Dans ce cas, rien n’est recherché, aucune IA n’est utilisée et le résultat indique comment activer cette fonctionnalité.

Tant que le texte du modèle reste inchangé, sa routine utilise le code du modèle sans recourir à votre forfait d’IA (Tri du spam commence par lister les nouveaux messages d’expéditeurs inconnus en utilisant du code, puis ne pose une courte question à votre IA que si nécessaire. Garder le contact ne pose de questions que sur les une ou deux personnes sélectionnées). Renommer la routine ne change rien à cela. Si vous modifiez son texte, elle fonctionne comme toute routine et suit vos instructions.

Tri des newsletters et Tri du spam continuent de créer une seule tâche avec un choix pour chaque e-mail. Une version modifiée de Tri du spam ne déplace aucun message automatiquement. Une version modifiée d’Anniversaires affiche son résultat et au maximum un brouillon, sans créer une tâche par personne. **Revenir au modèle** dans **Modifier** rétablit le texte d’origine.

## Fonctionnement des routines

À l’heure prévue, votre Machine lit les données nécessaires, comme vos messages, vos réunions et le Graph, puis affiche le résultat sur la page Routines. Chaque résultat indique **Prête**, **Rien de nouveau** (avec une explication) ou **N’a pas marché** (avec une explication). Une exécution qui s’arrête sans résultat est considérée comme un échec, jamais comme une réussite.

Les routines ne font que lire : vos messages, des pages Web, GitHub et des sites comme X dans le navigateur. Elles n’envoient rien, ne répondent pas, ne publient rien et ne modifient rien. Elles ouvrent les pages trouvées dans ce qu’elles lisent ou lors d’une recherche, les adresses de pages simples et les sites connus, jamais une adresse fabriquée pour transmettre ce qu’elles ont lu. Seul un modèle peut modifier les e-mails : ceux que vous confirmez dans sa tâche et, si le déplacement automatique est activé, les spams évidents.

Si une routine doit publier un message ou en envoyer un, elle effectue toutes les étapes jusqu’à cette action et affiche le brouillon, par exemple **Publication à venir sur X :**. Après une exécution réelle, le brouillon apparaît dans une tâche pour que vous l’approuviez. Un essai l’affiche uniquement à l’écran.

Son nom indique le sujet et l’endroit où le résultat sera publié. **Depuis votre routine** ouvre la routine. Le bouton indique l’action à effectuer, par exemple **Préparer une publication** : il prépare le contenu sans rien publier. Publiez depuis le résultat. Si The Machine ne peut pas publier à votre place, le bouton ouvre la page où vous pourrez le faire.

La tâche est créée dans l’espace du compte depuis lequel le contenu sera envoyé, par exemple Professionnel pour le compte X de votre entreprise. Elle ne vous demande donc jamais de la déplacer.

Une routine peut suivre vos [compétences](skills.md) activées, choisies en fonction de son action : seules celles qui correspondent sont lues en entier. Le résultat les indique sous **Utilisation :**. Une compétence ne permet jamais à une routine d’envoyer ou de modifier quoi que ce soit.

Vos routines se trouvent sous **Vos routines**, après les suggestions éventuelles. Un long résultat est replié sous forme d’aperçu. **Afficher plus** ou un appui sur le résultat permet de l’ouvrir.

Chaque exécution connaît le résultat précédent. Elle peut donc vous dire ce qui a changé depuis.

Après une exécution réussie, votre Machine peut créer une recette pour les étapes de lecture identiques à chaque fois, par exemple les e-mails ou les changements GitHub à examiner. Lors des exécutions suivantes, ces étapes sont d’abord exécutées avec du code simple. L’IA sélectionne uniquement les éléments importants et les rédige en utilisant moins de jetons. Une recette ne fait que lire. Si elle ne fonctionne plus, la routine se lance toute seule et la corrige. La recette apparaît sous **Avancé : étapes de script** dans le menu ⋯.

## Jours manqués

Si votre Machine était éteinte ou occupée, les exécutions manquées ne s’accumulent pas : seule la plus récente est lancée, une seule fois. Chaque date donne lieu à une seule exécution, même après un redémarrage.

Une routine démarre environ une minute après l’heure prévue. Si deux routines sont prévues en même temps, elles s’exécutent l’une après l’autre. Comme toutes les tâches en arrière-plan, elles attendent quand votre forfait d’IA approche de sa limite d’utilisation.

Sur un petit ordinateur utilisant OpenClaw, une routine peut attendre jusqu’à une demi-heure la fin de la vérification de vos messages.

**Lancer maintenant** lance la routine immédiatement, avant les exécutions planifiées. Le résultat s’affiche sur la fiche dès qu’il est prêt. Si une routine est bloquée ou ne peut pas démarrer ce jour-là, l’échec est indiqué et la prochaine exécution réessaie.

Si une exécution est interrompue par un redémarrage, une perte de connexion ou un service d’IA trop occupé, votre Machine réessaie le même jour : après 1, 10, 30 et 120 minutes, puis dès que votre forfait d’IA dispose d’assez de marge. La fiche indique l’heure de la prochaine tentative. Il s’agit toujours de l’unique exécution de cette date, vous ne recevrez donc jamais deux résultats. Vous ne voulez pas attendre ? Appuyez sur **Lancer maintenant**.

Si la nouvelle tentative échoue ou que la journée est terminée, la fiche indique pourquoi. **Lancer maintenant** lance la routine une nouvelle fois. Pour une routine déclenchée par un événement, le bouton s’appelle **Relancer**.

## Modifier ou arrêter une routine

Ces options se trouvent dans le menu ⋯ de la routine. **Modifier** permet de changer son nom et son contenu, sans modifier son rythme ni ses résultats précédents. **Changer le moment** permet de définir un nouveau rythme avec vos propres mots, comme « chaque jour de semaine à 8 h ». Les deux options proposent **Enregistrer** et **Annuler**. Sur un ordinateur, vous pouvez aussi appuyer sur Échap ou cliquer en dehors de la fenêtre pour annuler.

Dans **Modifier**, **Essayer** lance une fois la routine avec le nouveau texte et affiche son résultat. La routine reste inchangée tant que vous n’avez pas appuyé sur **Enregistrer**.

**Mettre en pause** interrompt les exécutions jusqu’à ce que vous choisissiez **Reprendre** sur sa fiche. Les routines en pause se trouvent sous **En pause**, en dessous de vos routines. Les exécutions manquées pendant la pause ne sont pas relancées après coup. **Arrêter** met définitivement fin à une routine.

Vous pouvez avoir jusqu’à 20 routines, y compris celles en pause. Arrêtez une routine pour en ajouter une autre.

Si vous choisissez **Demander des modifications** sur la tâche d’une routine ou écrivez dans son chat et que votre remarque s’applique à toutes les exécutions, par exemple « n’utilise jamais d’émoji », la tâche vous propose **Modifier aussi la routine**, dans la tâche et dans le chat, sous la réponse. La proposition montre les changements à apporter au texte de la routine. Celle-ci ne change que si vous appuyez sur **Modifier**. **Laisser ainsi** ne change rien. Une correction qui concerne uniquement ce brouillon ne donne lieu à aucune proposition.

## Avancé : étapes de script

Vous n’avez pas besoin d’écrire un script : décrivez la routine avec vos propres mots et votre Machine s’occupe du reste.

Les utilisateurs expérimentés peuvent aussi exécuter leurs propres commandes sur leur Machine : dans le menu ⋯, choisissez **Avancé : étapes de script**. **Modifier** affiche les étapes uniquement si la routine en contient déjà. **Récupérer les données** exécute d’abord une commande, dans son dossier (votre dossier personnel si le champ est vide), pendant le nombre de secondes indiqué au maximum. Le résultat affiché par la commande est transmis à la routine. Si aucune instruction n’est ajoutée, ce résultat est affiché tel quel.

Après deux échecs identiques, votre Machine vérifie si une compétence est désactivée, si une commande ou un dossier est absent ou inaccessible, ou si une page de recherche est introuvable. Si c’est le cas, elle vous le signale une seule fois et se met en attente. Ouvrez la routine pour corriger le problème. Les exécutions automatiques reprendront lorsque la configuration fonctionnera à nouveau. Une routine mise en pause reste en pause.

Les pannes temporaires, les limites d’utilisation, les délais d’attente du navigateur et le résultat **Rien de nouveau** ne mettent pas une routine en attente. **Essayer** ne compte pas parmi les deux échecs.

**Vérification** reçoit le résultat en entrée après l’exécution. Si elle se termine avec une erreur, le résultat indique **N’a pas marché** et affiche le message de la vérification. Une commande **Récupérer les données** qui échoue produit le même résultat.

Une commande tient sur une ligne et est exécutée sans interpréteur de commandes : pas de redirections ni de variables. Les étapes de script sont propres à votre Machine et ne sont configurées que dans votre tableau de bord. Un essai et **Essayer** exécutent également **Récupérer les données** et vous l’indiquent. Ils n’envoient ni n’enregistrent rien. Une routine n’envoie jamais rien : une étape de script doit uniquement lire.

## Depuis vos tâches OpenClaw

Si vous aviez créé des tâches planifiées dans OpenClaw, votre Machine les lit (sans jamais les modifier) et propose celles qui conviennent sous **Suggérée**. Chacune a déjà été exécutée une fois, vous voyez donc un résultat réel.

La routine conserve vos corrections apportées à la tâche, mais ignore ce qu’elle a envoyé ou publié. Si une tâche a exécuté un script, ou lu des données collectées par une tâche exécutant un script, elle les importe sous forme de données à récupérer. **Ajouter** crée une routine. **Non merci** empêche toute nouvelle proposition de cette tâche. Une tâche qui vous rappelait de faire quelque chose est plutôt proposée comme tâche récurrente dans la section Tâches.

Avant d’ajouter une suggestion, vous pouvez la modifier comme n’importe quelle routine avec **Modifier** et **Changer le moment** dans son menu ⋯. **Relancer** l’exécute immédiatement avec son texte actuel pour obtenir des résultats plus récents, par exemple après un week-end calme. La routine ne fait que lire et ne s’exécute qu’une fois par appui. Le nouveau résultat remplace l’ancien.

Si le chat d’une tâche a créé ce type de tâche OpenClaw pour vous, elle est également proposée sous **Suggérée**, avec un lien vers cette tâche. **Ajouter** désactive alors l’ancienne tâche dans la même action, pour éviter les doublons.

Jusqu’à trois autres suggestions peuvent être proposées à la fois. Après une semaine d’exécutions réussies, la routine vous demande **Désactiver l’ancienne tâche OpenClaw ?** Elle est désactivée uniquement si vous appuyez sur **Désactiver**. Vous pouvez la réactiver dans OpenClaw. **Garder** laisse les deux routines actives.

## D’après votre activité

Votre Machine repère aussi les tâches que vous effectuez régulièrement et les propose comme routines sous **Suggérée**, même sans OpenClaw. Elle recherche :

- la même demande formulée au moins trois fois de suite, comme « fais le récap des demandes d’assistance en cours » chaque lundi ;
- un e-mail que vous envoyez régulièrement, comme un rapport hebdomadaire à votre équipe ;
- des newsletters et des e-mails d’actualité qui arrivent chaque semaine ;
- un canal Slack actif dans lequel d’autres personnes écrivent chaque semaine ;
- des e-mails que vous transférez un à un à la même personne, comme les e-mails de l’école ou d’un club à votre partenaire : un récap hebdomadaire lui évite de les transférer ;
- une même demande à laquelle vous répondez régulièrement, comme une approbation mensuelle destinée à la même personne.

Chaque suggestion indique ce qu’elle a repéré, comme « Demandée 4 fois de suite » ou « 6 e-mails transférés à Sam en 3 semaines ». Elle a déjà été exécutée une fois, vous voyez donc un résultat réel. Pensez au récap d’équipe, au résumé avant un appel hebdomadaire, au bilan de l’assistance ou du développement, au suivi de vos chiffres ou au récap des newsletters que vous recevez.

La routine ne propose que des tâches qui vous sont propres et clairement utiles : un récap d’actualités ne peut porter que sur vos propres newsletters, jamais sur un sujet général. Si aucune tâche ne convient, aucune suggestion n’est créée.

Elle effectue une vérification au maximum par jour et propose au plus une nouvelle suggestion par semaine, sans notification. **Non merci** empêche le retour de cette suggestion. Les transferts et les réponses restent associés au compte utilisé pour les envoyer, pour ne pas mélanger les espaces professionnel et personnel. Tout reste sur votre Machine. Une tâche que vous fermez régulièrement est plutôt proposée comme tâche récurrente.

## Routines et tâches récurrentes

Tout dépend de qui effectue le travail à chaque fois. Si c’est vous, une [tâche récurrente](recurring.md) revient automatiquement. Si c’est votre Machine, créez une routine, même si vous devez encore approuver son brouillon. Si vous le demandez dans un chat, la routine choisit la bonne option. Utilisez une tâche récurrente pour « payer le loyer le premier du mois » et une routine pour « chaque vendredi, indique-moi les ventes qui n’ont pas bougé ».
