---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 77b3a5bd165b1311
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches arrivant à échéance ce jour-là, et les tâches en attente le jour où elles réapparaissent,
- les suivis des tâches que vous avez transférées,
- les promesses datées,
- les [voyages et événements](calendar.md#trips-and-events) tirés des e-mails de réservation et de billets.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’une personne a partagé avec vous affiche ses événements en grisé, avec son prénom. Ces événements ne génèrent jamais de tâche. Les événements sur une journée entière ou plusieurs jours sont affichés comme durant toute la journée, pour chaque jour concerné. Dans Agenda, un voyage apparaît en premier chaque jour. Dans les vues Semaine et Mois, il s’affiche sous forme d’une seule bande sur les jours concernés, par exemple « Voyage à Lisbonne ».

Un projet élaboré à plusieurs constitue une seule promesse, marquée « Avec » et accompagnée du nom de l’autre personne. Une promesse concernant une réunion prévue ce jour-là avec la même personne apparaît sur la ligne de cette réunion.

**En retard** apparaît en premier. Une réunion avec une tâche ouverte affiche son état : **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée (vous y avez déjà répondu ou son exécution l’a trouvée terminée) ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche les journées une par une. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou sélectionnez **Afficher les jours précédents**) pour voir les jours précédents. La vue remonte jusqu’à une semaine avant la connexion de votre agenda, avec une ligne en haut qui indique le premier jour affiché. Une fois votre [historique](history.md) chargé, elle remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur un téléphone, trois jours s’affichent.
- **Mois** affiche le mois entier. Sur un ordinateur, jusqu’à trois éléments s’affichent par jour. Sur un téléphone, des points s’affichent. Touchez un jour pour afficher sa liste.

Les boutons **Aujourd’hui**, ‹ et › en haut de l’écran permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte et restent lisibles. Les autres sont regroupés sous **+N**. Sélectionnez ce bouton pour afficher la journée dans l’agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, comme celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : quand et où elle a lieu, et qui y participe. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, sont des liens vers leurs pages. Si l’invitation ne donne pas de nom à une personne, son nom dans votre Graph s’affiche, ou son adresse si aucun nom n’est disponible.

Pour une réunion avec une tâche, la ligne ouvre la réunion et son libellé (**Tâche**, **Préparation prête**) ouvre la tâche. Sur un téléphone, ouvrez la réunion et touchez sa tâche sous **Tâche**.

Dans le menu **⋮** en haut à droite, **Ouvrir dans Google Calendar** (ou **Ouvrir dans Outlook**) ouvre l’événement dans le service correspondant. Le fait de le consulter ne le modifie pas.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion affiche le nom du service, comme Zoom, Google Meet ou Teams, ou le libellé **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Calendar s’affichent sous **Fichiers**. Chaque fichier renvoie vers son emplacement. Votre Machine conserve uniquement le titre et le lien, jamais le fichier.

## Voyages et événements

Quand un e-mail de réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking d’aéroport arrive, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, depuis toutes vos boîtes mail : le train jusqu’à l’aéroport, les vols, la voiture, le séjour et le trajet du retour. Les réservations sont regroupées si leurs dates se chevauchent ou si l’une commence là où l’autre se termine.

Le voyage s’affiche sous forme d’une seule bande sur les jours concernés. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et le siège.

Les billets de concert, de match, de festival ou de conférence créent un événement, un par événement, avec son lieu, le code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est marqué Travail, sinon il est marqué Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et l’hôtel. Ces lignes sont grisées et portent le libellé **Aucune réservation**. Si aucun hébergement n’est réservé pour le voyage, rien n’est indiqué pour les nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si une tâche a été créée à partir de l’e-mail, par exemple pour payer les billets, **Ouvrir la tâche** permet de l’afficher.
- Une réservation modifiée met à jour sa ligne, et une réservation annulée est supprimée. Quand toutes les réservations sont annulées, le voyage ou l’événement est également supprimé.
- Une réservation pour une autre personne, comme le vol d’un collègue qui vous a été transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour celles qui n’en contiennent pas, comme un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques e-mails à la fois, et attend si vous approchez de votre limite d’utilisation. Une fois votre [historique](history.md) chargé, les e-mails de réservation de l’année conservée par votre Machine sont lus en arrière-plan.

## Notes et transcription de réunion

Les détails d’une réunion se composent de deux parties. **Notes** est le résumé : décisions et tâches à effectuer. **Transcription** reprend mot pour mot ce qui a été dit. Elle est repliée au départ et indique sa durée. **Afficher** permet de l’ouvrir.

Si elles ne se chargent pas, un nouvel essai est lancé automatiquement pendant environ une demi-minute. Après cela, touchez **Réessayer**.

Chaque partie dispose de ses propres commandes **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans celle-ci. Pour une réunion que vous pouvez modifier, ouvrez les notes avec **Notes** sous le formulaire.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription, avec le libellé **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **Depuis Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont présentes, elles s’affichent toutes les deux.

Des notes peuvent également être ajoutées à l’événement de la réunion dans l’agenda, après son début, ou envoyées par e-mail depuis Zoom ou Gemini. À la fin de la réunion, The Machine crée des tâches à partir de ces notes uniquement si les prochaines étapes sont claires. Si les mêmes notes arrivent de deux façons, une seule tâche est créée et la réunion est indiquée comme source : « Source : notes de » la réunion.

Les promesses prises en votre nom pendant une réunion sont prises en compte, y compris celles figurant dans les notes transférées par un collègue. Deux situations font d’abord l’objet d’une vérification : une personne avec laquelle vous n’avez jamais échangé affirme que vous avez accepté du travail gratuit, une baisse de prix ou un paiement, ou vous demande d’envoyer des éléments à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion sont disponibles, The Machine rédige automatiquement ses propres notes, marquées **The Machine, avec le contexte**. Elles apparaissent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles contiennent un bref résumé, les décisions et les tâches à effectuer, avec la personne qui en est responsable, dans la langue de la réunion. Elles peuvent aussi inclure une ou deux rubriques adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, The Machine lit la transcription (ou les notes de l’application si aucune transcription n’est disponible), consulte les personnes invitées telles qu’elles figurent dans votre Graph, ainsi que les réunions précédentes avec elles et les promesses en cours.

Les noms mal entendus dans la transcription sont écrits comme ils apparaissent dans votre Graph. En cas d’incertitude, The Machine le précise : « Dentrion (probablement Deltrian) ». Les personnes qui ne sont pas nommées ne reçoivent un nom que si leur identité est claire. La fonction ou l’organisation d’une personne mentionnée pendant la réunion s’affiche sous **Personnes**, et votre Graph en tient compte.

**Vérifié par rapport au diaporama** répertorie les nombres, les noms ou les faits mentionnés pendant la réunion et contredits par un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la réunion, ainsi que vos propres documents pertinents provenant de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont indiqués.

Cette vérification est effectuée une seule fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, la commande **Réessayer** s’affiche.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple « ajoute cette transcription à la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée dans Transcription, un résumé dans Notes. Dans Agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour repérer les suivis de la réunion. Ils sont marqués Travail ou Personnel selon la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Une réunion s’ouvre avec ces détails où que vous la trouviez : dans une chronologie, dans une recherche de messages ou comme source d’une tâche. **Invitation d’origine**, dans le menu **⋮** en haut à droite, affiche l’invitation telle qu’elle a été reçue. Sur un téléphone, elle s’ouvre dans un écran distinct. Touchez **Retour** en haut à gauche, ou le bouton Retour du téléphone, pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Les événements des agendas Outlook et autres sont en lecture seule. **Nouvel événement** permet d’ajouter un événement (sur un téléphone, la commande se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et une heure. Cliquez sur un événement sans invité dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

Le champ **Lieu** suggère des endroits au fur et à mesure de la saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses provenant d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez une suggestion ou gardez votre propre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2 personnes**. Google envoie les invitations quand vous touchez le bouton, pas avant. Sans invité, personne n’est invité ni informé d’une modification.

Une tâche peut également proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Les changements sont détaillés et ne sont appliqués que si vous touchez **Ajouter**, **Enregistrer** ou **Supprimer**.

Aucune réunion pour le moment ? Sans agenda connecté, **Connecter votre agenda** ouvre Connexions. Connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Quand une réunion professionnelle chevauche un événement de votre agenda personnel, ou l’inverse, The Machine crée une tâche à propos de l’événement le plus récent. Elle peut rédiger un bref message pour le déplacer ou proposer de le décliner. Rien n’est envoyé avant votre approbation.

Un événement qui en chevauche plusieurs ne génère qu’une tâche, à son sujet. Tout nouveau chevauchement s’y ajoute tant que la tâche est ouverte. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié par la suite la fait réapparaître.

Les événements sur une journée entière, les événements où vous êtes indiqué comme libre et les événements provisoires ne sont jamais pris en compte. Chaque conflit n’est signalé qu’une fois. Les lieux de travail, les périodes de concentration et les absences du bureau définis dans Google ne sont pas pris en compte non plus. Il en va de même pour un bloc que vous avez créé et qui contient d’autres réunions, comme une journée au bureau : seules les réunions qu’il contient peuvent créer un conflit. En revanche, un bloc sans autre participant ni réunion, comme un vol, peut créer un conflit avec un événement auquel d’autres personnes participent.

Une tâche Travail indique uniquement qu’il y a un conflit, afin que votre équipe ne voie jamais l’événement personnel. Vous seul voyez ce qui chevauche l’événement : les deux premiers éléments, puis le nombre d’autres éléments. Une tâche à laquelle vous n’avez pas donné suite se ferme automatiquement si son conflit concerne une autre tâche ou n’existe finalement pas.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Il s’agit d’un bref dossier de préparation :

- **Qui :** qui sont ces personnes, d’après votre Graph, et quelques informations sur leur parcours lorsqu’elles sont disponibles.
- **Organisation :** ce que fait leur entreprise, pour qui et à quel prix, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** ce dont vous avez discuté, ce que vous avez demandé et proposé, et où en sont les échanges. Après la réunion, ces messages deviennent les sources de la tâche.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les éléments issus de réunions précédentes avec les mêmes personnes, chaque ligne indiquant la réunion ou le message correspondant.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées dans votre Machine.
- **Questions ouvertes :** les questions qui restent sans réponse.
- **À décider ou à apporter :** les points à régler ou les éléments à apporter, ainsi que les sujets qui les intéresseront probablement.

Le dossier est disponible le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est à consulter : il passe à l’état **Fait** quand vous l’avez lu. Une promesse ou une question qui nécessite une action génère sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez ce que vous savez : The Machine vous répond ou intègre votre note au dossier, par exemple dans **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis un dossier de préparation.

**S’entraîner pour cette réunion** est une fonctionnalité en aperçu anticipé, désactivée tant que `meeting_practice` n’est pas activé dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Une fois activée, si un dossier Travail contient de l’historique et un point à régler, sélectionnez **S’entraîner pour cette réunion**. Vous pouvez ajouter un objectif. Saisissez votre réponse ou utilisez le micro, vérifiez le texte, puis touchez **Répondre**. Une simulation pose jusqu’à trois questions à partir du dossier et de vos réponses. Elle ne sait pas ce que les personnes pensent. Si une voix locale est disponible, elle peut lire les questions à voix haute après que vous utilisez le micro.

Une fois [Parler en direct](talk-live.md) configuré, sélectionnez **S’entraîner à l’oral** pour vous exercer à voix haute. Le personnage simulé commence à parler et réagit à ce que vous dites, pendant 10 minutes au maximum. Ses répliques sont marquées **Simulation**. Rien de ce qui est dit n’est conservé dans le chat de la tâche.

Sélectionnez **Recevoir des commentaires** après une réponse pour obtenir une occasion manquée et une réponse plus convaincante, si le dossier le permet. L’entraînement utilise les paramètres de votre modèle et de saisie vocale. Il ne peut rien approuver, envoyer de messages, faire de promesses ni apprendre quoi que ce soit à The Machine. Fermez-le pour abandonner la simulation. Utilisez le chat habituel pour les modifications que vous souhaitez conserver.

Les réunions précédentes sont prises en compte si au moins une personne extérieure y a participé, quel que soit leur titre et l’adresse utilisée. The Machine lit les notes conservées dans votre Machine : les vôtres, celles de votre application de réunion ou celles qu’elle vous a envoyées par e-mail. Si aucune n’est disponible, elle lit la transcription ou les notes de l’événement dans l’agenda. Les plus récentes ont davantage de poids, et un point réglé depuis n’est plus indiqué comme étant en suspens.

Les notes et les messages de l’[Historique](history.md) sont également pris en compte. Le dossier peut ainsi inclure des réunions antérieures à votre première utilisation.

Un dossier de préparation Travail ne consulte aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Son texte reste privé : un transfert ne l’emporte pas avec lui et il ne peut pas être envoyé pour vérification. Les rubriques correspondantes ne s’affichent pas s’il n’y a pas de notes.

Le dossier utilise les informations déjà présentes dans votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site Web de l’entreprise.

Il effectue également une recherche Web rapide sur le nom de la personne et celui de son entreprise. Il utilise le fournisseur de recherche configuré dans OpenClaw ou, à défaut, votre propre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Sans clé d’API OpenAI ni autre modèle et sans fournisseur, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche via la connexion à votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de l’entreprise et son site Web sont transmis à la recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais rien ne vérifie les informations : ouvrez-le avant de vous fier à son contenu. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut donner lieu à un dossier avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce que cela signifie pour vous et, si l’information est disponible, l’identité de la personne. Si vous ne disposez que d’un prénom, les informations trouvées ne sont conservées que si elles désignent une seule personne. Si **Rechercher les contacts pro** est désactivé dans Paramètres, Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente ne génère un dossier que si quelque chose a changé depuis la dernière fois : un message, des notes ou une promesse. Le dossier indique les nouveautés, pas le contenu du dernier dossier. Il est créé une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion qui ne comprend que votre équipe reçoit un dossier uniquement si des notes antérieures de la même série (ou portant le même titre, avec au moins une personne en commun) contiennent un point qui vous concerne : une action qui vous revient, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les actions qui incombent uniquement à vos collègues ne génèrent pas de dossier. The Machine ne recherche pas d’informations sur vos collègues. Si possible, le dossier est disponible le matin même de la réunion.

S’il n’y a rien d’utile à dire, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez déclinées ne génèrent pas de dossier. Une réunion déplacée conserve sa tâche, à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un dossier, les dossiers des réunions à venir sont réécrits une seule fois avec les nouvelles informations. Leur titre, leurs sources et leur position dans la liste restent inchangés. Un dossier que vous avez modifié, mis en attente ou fermé reste tel quel, tout comme celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**. Touchez-la pour ouvrir son chat.
