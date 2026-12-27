---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 18e2b2c51bcdccd9
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches à échéance ce jour-là et les tâches en attente le jour où elles reviennent,
- les suivis du travail que vous avez transféré,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) tirés des e-mails de réservation et de billets.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ces événements ne génèrent jamais de tâche. Les événements d’une journée entière ou de plusieurs jours s’affichent comme des événements sur toute la journée, pour chaque jour concerné. Dans Agenda, un voyage apparaît en premier pour chacun de ses jours. Dans les vues Semaine et Mois, il s’affiche sous forme d’une seule bande sur toute sa durée, par exemple « Voyage à Lisbonne ».

Un projet élaboré à deux correspond à une seule promesse, indiquée par « Avec » et le nom de l’autre personne. Une promesse liée à une réunion prévue ce jour-là avec cette même personne apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Une réunion associée à une tâche encore à faire affiche son statut : **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a marquée comme faite, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche les jours les uns à la suite des autres. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut pour les jours précédents, ou sélectionnez **Afficher les jours précédents**. La vue remonte jusqu’à la semaine précédant la connexion de votre agenda et indique en haut à partir de quel jour elle commence. Une fois son [historique](history.md) chargé, elle remonte jusqu’à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, elle affiche trois jours.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent. Touchez un jour pour afficher sa liste.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de passer d’une semaine ou d’un mois à l’autre. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu au même moment s’affichent côte à côte, tout en restant lisibles. Les autres apparaissent sous la forme **+N**. Touchez cette indication pour ouvrir la journée dans l’agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Une réunion que vous ne pouvez pas modifier ici, comme celle d’une autre personne ou une réunion avec des invités, affiche ses détails : date et heure, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, sont des liens vers leurs pages. Si l’invitation ne donne pas de nom à une personne, son nom dans votre Graph s’affiche, ou, à défaut, son adresse.

Pour une réunion associée à une tâche, la ligne ouvre la réunion et son libellé (**Tâche**, **Préparation prête**) ouvre la tâche. Sur téléphone, ouvrez la réunion et touchez sa tâche sous **Tâche**.

L’option **Ouvrir dans Google Agenda** ou **Ouvrir dans Outlook**, dans le menu **⋮** en haut à droite, ouvre l’élément dans l’application correspondante. La consultation ne modifie rien.

Une salle de réunion réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Le lien d’une réunion indique le service utilisé, comme Zoom, Google Meet ou Teams, ou **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chaque fichier renvoie à son emplacement. Votre Machine ne conserve que son titre et son lien, jamais le fichier lui-même.

## Voyages et événements

Quand une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive dans votre messagerie, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un voyage, depuis n’importe laquelle de vos boîtes mail : le train jusqu’à l’aéroport, les vols, la voiture, l’hébergement et le trajet retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage s’affiche sous forme d’une bande sur toute sa durée. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre place.

Les billets pour un concert, un match, un festival ou une conférence créent un événement, un par événement, avec son lieu, le code de réservation, la place et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé avec votre boîte mail professionnelle est classé Travail, sinon il est classé Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation pour le trajet entre l’aéroport et l’hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Si aucun hébergement n’est réservé, le voyage n’indique rien sur les nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si une tâche a été créée à partir de l’e-mail, par exemple pour payer les billets, **Ouvrir la tâche** l’affiche.
- Une réservation modifiée met à jour sa ligne. Une réservation annulée disparaît. Une fois toutes les réservations annulées, le voyage ou l’événement disparaît aussi.
- Une réservation au nom d’une autre personne, comme le vol d’un collègue qu’on vous a transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour celles qui ne le permettent pas, comme un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année conservée par votre Machine dans l’[historique](history.md) sont lus en arrière-plan une fois cet historique chargé.

## Notes et transcription de réunion

Les détails d’une réunion comprennent deux parties. **Notes** est le résumé : décisions et actions à mener. **Transcription** reprend mot pour mot ce qui a été dit. Elle est d’abord repliée et indique sa durée. **Afficher** permet de l’ouvrir.

Si le chargement échoue, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Chaque partie dispose de ses propres options **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer**. Touchez deux fois pour retirer un élément. Le contenu ajouté à l’une reste dans celle-ci. Pour une réunion que vous pouvez modifier, l’option **Notes** sous le formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **De Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont présentes, elles s’affichent toutes les deux.

Des notes peuvent aussi être ajoutées à l’événement correspondant dans l’agenda, après le début de la réunion, ou envoyées par e-mail par Zoom ou Gemini. Après la réunion, The Machine ne crée des tâches à partir de ces notes que si elles décrivent clairement les prochaines étapes. Si les mêmes notes arrivent de deux façons, une seule tâche est créée et la réunion est indiquée comme source : « Source : notes de » la réunion.

Les promesses faites en votre nom pendant une réunion sont prises en compte, y compris celles dans les notes qu’un collègue vous transfère. Deux situations font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais échangé affirme que vous avez accepté du travail gratuit, un prix plus bas ou un paiement ; ou quelqu’un demande l’envoi d’éléments à une adresse que vous n’avez jamais utilisée.

À l’arrivée des notes ou de la transcription d’une réunion, The Machine rédige automatiquement ses propres notes, avec la mention **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un bref résumé, les décisions et les actions à mener avec les personnes responsables, dans la langue de la réunion, ainsi qu’une ou deux sections adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, The Machine lit la transcription, ou les notes de l’application si aucune transcription n’est disponible, les personnes invitées telles que votre Graph les connaît, les réunions précédentes avec elles et les promesses en attente.

Les noms mal compris dans la transcription sont écrits comme ils apparaissent dans votre Graph. En cas d’incertitude, The Machine le précise : « Dentrion (probablement Deltrian) ». Les personnes dont le nom n’est pas indiqué ne reçoivent un nom que si leur identité est évidente. Le poste ou l’organisation d’une personne, lorsqu’ils sont mentionnés pendant la réunion, s’affichent sous **Personnes** et sont ajoutés à votre Graph.

**Vérifié par rapport au diaporama** répertorie les nombres, les noms ou les faits mentionnés pendant la réunion et contredits par un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la date de la réunion, ainsi que vos propres documents pertinents provenant de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers consultés sont indiqués.

Cette opération est effectuée une fois par réunion avec votre modèle d’arrière-plan le moins coûteux, dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si l’opération échoue, l’option **Réessayer** s’affiche.

Vous pouvez aussi demander à The Machine de les ajouter. Faites votre demande dans une tâche, par exemple : « ajoute cette transcription à la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée à Transcription et un résumé à Notes. Dans Agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour trouver les suivis à effectuer après la réunion. Ils sont classés Travail ou Personnel comme la réunion et ne sont transmis à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion s’affichent partout où vous la trouvez : dans une chronologie, une recherche de messages ou comme source d’une tâche. **Invitation d’origine**, dans le menu **⋮** en haut à droite, affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre dans un écran distinct. Touchez **Retour** en haut à gauche ou le bouton Retour de votre téléphone pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google depuis cette page. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un. Sur téléphone, cette option se trouve sous **+** dans la barre supérieure. Choisissez l’agenda, un titre et un horaire. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer**. Touchez deux fois pour le supprimer.

**Lieu** suggère des endroits au fur et à mesure que vous saisissez du texte : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses provenant d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez une suggestion ou conservez votre propre texte.

Avec une Machine hébergée par vos soins, vous pouvez aussi choisir votre propre service de recherche d’adresses Photon ou le désactiver : `place_search` dans `config.json`.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les invités sont indiqués au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2**. Google envoie les invitations lorsque vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Les changements sont indiqués précisément et ne sont appliqués que si vous choisissez **Ajouter**, **Enregistrer** ou **Supprimer**. Dans votre propre agenda Google, vous pouvez aussi [inviter des personnes](google-calendar.md#invite-people-from-a-to-do) depuis une tâche.

Pas encore de réunions ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre Connexions. Vous pouvez alors connecter [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Chevauchements avec votre autre agenda

Quand une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche au sujet de l’événement le plus récent. Elle peut rédiger un bref message pour le déplacer ou proposer de le refuser. Rien n’est envoyé avant votre approbation.

Un événement qui en chevauche plusieurs génère une seule tâche à son sujet. Tout nouveau chevauchement s’y ajoute tant qu’elle est ouverte. Une fois la tâche terminée ou écartée, elle ne réapparaît que si une réunion est créée ou modifiée par la suite.

Les événements sur toute la journée, les événements où votre disponibilité est indiquée comme libre et les événements provisoires ne sont jamais pris en compte. Chaque conflit n’est signalé qu’une fois. Les lieux de travail, plages de concentration et absences du bureau configurés dans Google ne sont pas pris en compte non plus. Il en va de même pour vos propres plages qui contiennent d’autres réunions, comme une journée au bureau : seules les réunions qu’elles contiennent peuvent créer un conflit. En revanche, une plage sans autre participant ni réunion, comme un vol, peut entrer en conflit avec un événement auquel d’autres personnes participent.

Une tâche Travail signale uniquement l’existence d’un conflit, pour que votre équipe ne voie jamais l’événement personnel. Vous seule pouvez voir avec quel événement il entre en conflit : les deux premiers, puis le nombre d’autres événements concernés. Une tâche à laquelle vous n’avez pas donné suite se ferme automatiquement si son conflit concerne une autre tâche ou s’il s’avère qu’il n’y en avait pas.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Il s’agit d’un bref dossier :

- **Qui :** qui sont ces personnes, d’après votre Graph, avec des informations sur leur parcours si elles sont disponibles.
- **Organisation :** les activités de leur entreprise, ses clients et ses tarifs, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** ce que vous avez discuté, demandé et proposé, ainsi que la situation actuelle. Après la réunion, ces messages sont indiqués comme sources de la tâche.
- **Déjà convenu :**, **Modifications depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes, chaque ligne indiquant la réunion ou le message d’origine.
- **Promesses en attente :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées sur votre Machine.
- **Questions en suspens :** les questions qui n’ont pas encore de réponse.
- **À décider ou à apporter :** les points à trancher ou les éléments à apporter, ainsi que les sujets susceptibles de les intéresser.

Si de nouveaux messages concernant la réunion arrivent ensuite, leur contenu est ajouté en haut sous **Modifications depuis :** et le reste du dossier est conservé.

Le dossier arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est destiné à être lu. Marquez-le comme **Fait** une fois que vous l’avez lu. Une promesse ou une question qui nécessite une action dispose de sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez les informations dont vous disposez. The Machine vous répond ou intègre votre note au dossier, par exemple sous **À décider ou à apporter**, et en tient compte. Aucun message n’est envoyé depuis un dossier.

Les réunions précédentes sont prises en compte dès qu’une même personne extérieure y a participé, quel qu’ait été leur titre ou l’adresse utilisée. The Machine lit les notes conservées sur votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle consulte la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont plus de poids et un point réglé depuis n’est pas indiqué comme étant en suspens.

Les notes et messages de l’[Historique](history.md) sont aussi pris en compte. Le dossier peut ainsi tenir compte des réunions antérieures à votre inscription.

Un dossier professionnel ne contient aucune note personnelle ni aucune information provenant de la Machine d’une autre personne. Vous pouvez le consulter sur un écran partagé. Les e-mails de votre boîte professionnelle qui ont uniquement créé des tâches personnelles n’y figurent donc pas non plus, par exemple une question sur les photos d’une fête. Le contenu reste sur votre Machine : un transfert ne l’emporte jamais et il ne peut pas être envoyé pour vérification. S’il n’y a pas de notes, ces sections ne s’affichent pas.

Le dossier utilise les informations déjà enregistrées sur votre Machine. Pour une première réunion avec une personne d’une entreprise, The Machine consulte aussi la page d’accueil du site de cette entreprise.

The Machine effectue également une brève recherche sur le Web à partir du nom de la personne et de celui de son entreprise. Elle utilise votre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous avez configuré un fournisseur de recherche dans OpenClaw, elle l’utilise. Sans fournisseur configuré, aucune recherche n’est effectuée si vous utilisez une clé API OpenAI ou un autre modèle. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de son entreprise et le site Web de celle-ci sont envoyés pour la recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle choisit le lien et aucune vérification n’est effectuée. Ouvrez-le avant de vous fier aux informations qu’il contient. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut donner lieu à un dossier avant même que vous ayez échangé un mot : les activités de l’entreprise, ce que cela implique pour vous et, si l’information est disponible, l’identité des personnes. Si vous ne connaissez que le prénom d’une personne, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Si l’option **Rechercher les contacts pro** est désactivée dans Paramètres, Sécurité, aucune recherche ni vérification n’est effectuée.

Une réunion récurrente ne génère un dossier que si quelque chose a changé depuis la dernière fois : un message, des notes ou une promesse. Le dossier présente les nouveautés, pas le contenu du dossier précédent. Il arrive après la fin de la réunion précédente, pour un maximum de deux réunions récurrentes par jour.

Une réunion avec uniquement votre équipe dispose d’un dossier seulement si les notes d’une réunion précédente de la même série, ou d’une réunion portant le même titre à laquelle l’un des participants a assisté, font ressortir un point qui vous concerne : une action que vous devez effectuer, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les actions que seuls des collègues doivent effectuer ne donnent pas lieu à un dossier. The Machine ne recherche pas d’informations sur vos collègues. Le dossier arrive le matin même de la réunion, si possible.

Si rien d’utile ne peut être indiqué, aucune tâche n’est créée. Les réunions personnelles et refusées ne donnent pas lieu à un dossier. Si une réunion est déplacée, sa tâche est conservée et son horaire est mis à jour. Une tâche écartée ne réapparaît pas. Celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un dossier, les dossiers ouverts des réunions à venir sont réécrits une fois avec les nouvelles informations. Leur titre, leurs sources et leur place dans votre liste restent les mêmes. Un dossier que vous avez modifié, mis en attente ou fermé reste inchangé. Il en va de même pour celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**, accessible d’une simple pression depuis son chat.
