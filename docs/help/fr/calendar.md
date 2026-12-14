---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 7adc4b04bbed9455
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches qui arrivent à échéance ce jour-là et les tâches en attente, le jour où elles reviennent,
- les suivis des tâches que vous avez transférées,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) tirés des réservations et billets reçus par e-mail.

Une réunion qui figure dans deux agendas ne s’affiche qu’une fois. Dans un agenda qu’on a partagé avec vous, les événements de cette personne s’affichent en grisé avec son prénom. Ils ne créent jamais de tâche. Les événements sur une journée entière ou plusieurs jours s’affichent comme des événements sur une journée entière, pour chacun des jours concernés. Dans Agenda, un voyage apparaît en premier chaque jour où il a lieu. Dans les vues Semaine et Mois, il apparaît sous forme d’une seule bande qui couvre ces jours, par exemple « Voyage à Lisbonne ».

Un projet élaboré ensemble constitue une seule promesse, indiquée par « Avec » et le nom de la personne. Une promesse liée à une réunion prévue ce jour-là avec cette même personne apparaît sur la ligne de cette réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche en cours affiche son état : **Préparation prête**, **En préparation** ou **Tâche**. Une tâche qui semble terminée, parce que vous avez déjà répondu ou que son exécution a confirmé qu’elle était terminée, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche les jours les uns après les autres. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut pour les jours précédents, ou sélectionnez **Afficher les jours précédents**. L’affichage remonte jusqu’à une semaine avant la connexion de votre agenda, et une ligne en haut indique à partir de quel jour. Une fois votre [historique](history.md) importé, il remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, elle affiche trois jours.
- **Mois** affiche tout le mois. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points apparaissent. Touchez un jour pour afficher sa liste.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de passer d’une semaine ou d’un mois à l’autre. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte et restent lisibles. Les autres sont regroupés sous **+N**. Sélectionnez cette option pour ouvrir le jour dans l’agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : date et heure, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, sont des liens vers leur page. Si le nom d’une personne ne figure pas dans l’invitation, elle s’affiche sous le nom que votre Graph lui attribue, ou sous son adresse si aucun nom n’est connu.

**Ouvrir dans Google Calendar** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite permet d’ouvrir la réunion dans l’application correspondante. La consultation ne modifie rien.

Une salle réservée pour une réunion apparaît sous le lieu, jamais comme une personne ni dans votre Graph.

Le lien d’une réunion vidéo s’affiche sous le nom de son service, par exemple Zoom, Google Meet ou Teams, ou sous **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Calendar s’affichent sous **Fichiers**, avec un lien vers leur emplacement. Votre Machine conserve uniquement leur titre et le lien, jamais le fichier lui-même.

## Voyages et événements

Lorsqu’une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive dans votre messagerie, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont réunies dans un seul voyage, quelle que soit votre boîte de réception : train jusqu’à l’aéroport, vols, voiture, hébergement et trajet du retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage apparaît sous forme d’une seule bande qui couvre les jours concernés. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec les horaires, l’adresse, le code de réservation et le siège.

Les billets pour un concert, un match, un festival ou une conférence créent un événement, un par événement, avec son lieu, le code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé dans votre boîte professionnelle est marqué Travail, sinon Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et votre hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Si le voyage ne comprend aucun hébergement, rien n’est indiqué au sujet des nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre le message correspondant.
- Si la réservation a créé une tâche, par exemple pour payer les billets, **Ouvrir la tâche** permet de l’afficher.
- Une réservation modifiée met à jour sa ligne, et une réservation annulée disparaît. Quand toutes les réservations sont annulées, le voyage ou l’événement disparaît aussi.
- Une réservation pour une autre personne, comme le vol d’un collègue qui vous a été transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour les autres, comme un message transféré ou une réservation faite sur un petit site, votre [modèle](model.md) lit le message en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les messages de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois cet historique importé.

## Notes et transcription des réunions

Les détails d’une réunion comprennent deux parties. **Notes** est le résumé : décisions et actions à mener. **Transcription** reproduit mot pour mot ce qui a été dit. Elle est repliée au départ, avec sa durée. **Afficher** permet de l’ouvrir.

Si elles ne se chargent pas, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Chaque partie propose ses propres options **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** au format Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans cette partie. Pour une réunion que vous pouvez modifier, l’option **Notes** sous le formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) ou [Notion](notion.md) est connecté, ses notes apparaissent sous Notes et sa transcription sous Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont présentes, elles s’affichent toutes les deux.

Des notes peuvent aussi être ajoutées à l’événement correspondant dans l’agenda, après le début de la réunion, ou envoyées par e-mail par Zoom ou Gemini. Après la réunion, The Machine crée des tâches à partir de ces notes uniquement si elles indiquent clairement des étapes à suivre. Si les mêmes notes arrivent par deux moyens, une seule tâche est créée, avec la réunion comme source : « Source : notes de » la réunion.

Les promesses faites pour vous pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux situations font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais eu affaire affirme que vous avez accepté un travail gratuit, une remise ou un paiement ; ou une personne demande l’envoi d’éléments à une adresse que vous n’avez jamais utilisée.

Lorsque les notes ou la transcription d’une réunion sont reçues, The Machine rédige automatiquement ses propres notes, indiquées par **The Machine, avec le contexte**. Elles apparaissent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un bref résumé, les décisions et les actions à mener avec la personne qui en est responsable, dans la langue de la réunion, ainsi qu’une ou deux sections adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, The Machine lit la transcription ou, à défaut, les notes de l’application, les personnes invitées telles que votre Graph les connaît, les réunions précédentes avec elles et les promesses en cours.

Les noms mal interprétés dans la transcription sont écrits comme ils apparaissent dans votre Graph. En cas d’incertitude, The Machine le précise : « Dentrion (probablement Deltrian) ». Les personnes qui ne sont pas nommées ne reçoivent un nom que si leur identité est claire. Le poste ou l’organisation d’une personne mentionné pendant la réunion apparaît sous **Personnes**, et votre Graph l’enregistre.

**Vérifié par rapport au diaporama** répertorie les chiffres, les noms ou les faits mentionnés pendant la réunion qui diffèrent de ceux d’un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la date de la réunion, ainsi que vos documents correspondants dans [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont indiqués.

Cette vérification a lieu une fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, l’option **Réessayer** s’affiche.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple : « ajoute cette transcription à la réunion d’aujourd’hui sur le tableau ». Une transcription est ajoutée sous Transcription, un résumé sous Notes. Dans l’agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour retrouver les suivis de la réunion. Ils sont marqués Travail ou Personnel comme la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Une réunion s’ouvre avec ces détails où que vous la trouviez : sur une chronologie, dans les résultats d’une recherche de messages ou comme source d’une tâche. **Invitation d’origine** dans le menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre sur un écran distinct. **Retour** en haut à gauche, ou le bouton Retour du téléphone, vous ramène à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un (sur téléphone, l’option se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et une heure. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

**Lieu** suggère des endroits à mesure que vous saisissez du texte : d’abord ceux que vous avez utilisés et ceux de vos organisations, puis des adresses issues d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez une suggestion ou gardez votre propre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option n’est disponible que dans votre propre agenda. Les personnes invitées sont listées au-dessus du bouton, qui indique leur nombre : **Ajouter et inviter 2**. Google envoie les invitations lorsque vous touchez le bouton, pas avant. Sans invités, personne n’est invité ni averti des changements.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Les changements proposés sont indiqués précisément et ne sont appliqués que si vous choisissez **Ajouter**, **Enregistrer** ou **Supprimer**.

Vous n’avez pas encore de réunion ? Sans agenda connecté, **Connecter votre agenda** ouvre les Connexions : connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche concernant l’événement le plus récent. Elle peut rédiger un court message pour le déplacer ou proposer de le décliner. Rien n’est envoyé avant votre approbation.

Un événement qui chevauche plusieurs autres événements ne crée qu’une seule tâche, qui porte sur cet événement. Tout nouveau chevauchement s’y ajoute tant que la tâche est en cours. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié ultérieurement peut la faire réapparaître.

Les événements sur une journée entière, marqués comme libres ou provisoires ne sont jamais pris en compte, et chaque conflit n’est signalé qu’une fois. Les lieux de travail, périodes de concentration et absences du bureau définis dans Google ne sont pas pris en compte non plus. Il en va de même pour vos propres plages qui contiennent d’autres réunions, comme une journée au bureau : seules les réunions qu’elles contiennent peuvent entrer en conflit. En revanche, une plage sans autre participant ni réunion, comme un vol, peut entrer en conflit avec un événement auquel d’autres personnes participent.

Une tâche professionnelle indique uniquement qu’il y a un conflit, pour que votre équipe ne voie jamais l’événement personnel. Vous seul voyez les événements concernés : les deux premiers, puis le nombre d’autres événements. Une tâche sur laquelle vous n’avez rien fait se ferme automatiquement si le conflit est déjà couvert par une autre tâche ou s’il n’existait pas réellement.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Elle contient un bref compte rendu :

- **Qui :** qui sont ces personnes, d’après votre Graph, avec des informations sur leur parcours quand elles sont connues.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, quand ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les questions posées et les offres faites, ainsi que l’état d’avancement. Ces messages deviennent les sources de la tâche après la réunion.
- **Déjà convenu :**, **Changements depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes. Chaque ligne indique la réunion ou le message dont elle provient.
- **Promesses en attente :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées dans votre Machine.
- **Questions en suspens :** les questions qui restent sans réponse.
- **À décider ou à apporter :** les points à régler ou les éléments à apporter, ainsi que les sujets qui les intéresseront probablement.

Le compte rendu arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est simplement à consulter : marquez-le **Fait** une fois lu. Une promesse ou une question qui nécessite une action a sa propre tâche.

Posez vos questions sur la réunion dans son chat ou ajoutez ce que vous savez. The Machine vous répond ou intègre votre note au compte rendu, par exemple sous **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis le compte rendu.

Les réunions précédentes sont prises en compte dès qu’une personne extérieure y a participé avec vous, quel que soit leur titre et l’adresse utilisée. The Machine lit les notes présentes dans votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle lit la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont plus de poids, et un point réglé par la suite n’apparaît plus comme étant en suspens.

Les notes et les messages de l’[Historique](history.md) sont aussi pris en compte, pour que le compte rendu puisse inclure les réunions antérieures à votre inscription.

Un compte rendu professionnel ne consulte aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Son contenu reste privé : il ne suit jamais un transfert et ne peut pas être envoyé pour vérification. En l’absence de notes, ces sections n’apparaissent pas.

Le compte rendu s’appuie sur les informations déjà présentes dans votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site de cette entreprise.

The Machine effectue également une courte recherche sur le Web à partir du nom de la personne et de son entreprise. Elle utilise le moteur de recherche configuré dans OpenClaw ou, à défaut, votre connexion à ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous utilisez une clé API OpenAI ou un autre modèle sans moteur de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement les recherches avec votre compte connecté, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de l’entreprise et son site Web sont transmis au moteur de recherche, jamais vos messages. Les résultats comprennent un lien et sont réutilisés pendant 30 jours. Avec ChatGPT, le modèle choisit le lien et aucune vérification n’est effectuée : ouvrez-le avant de vous fier aux informations qu’il contient. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut avoir son compte rendu avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce que cela signifie pour vous et, si l’information est disponible, l’identité de la personne. Si seul son prénom est connu, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Lorsque **Rechercher les contacts pro** est désactivé dans Paramètres, Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente ne génère un compte rendu que si quelque chose a changé depuis la dernière réunion : un message, des notes ou une promesse. Il indique les nouveautés, pas le contenu du dernier compte rendu. Il arrive une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe n’a un compte rendu que si les notes précédentes de la même série, ou d’une réunion portant le même titre avec au moins un participant commun, indiquent un point qui vous concerne : une action que vous devez mener, une question qui vous est destinée, une décision à prendre ou une promesse que vous avez faite. Les actions dues uniquement par des collègues ne sont pas prises en compte. The Machine ne recherche pas d’informations sur vos collègues. Le compte rendu arrive le matin même de la réunion si possible.

S’il n’y a rien d’utile à indiquer, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez déclinées n’en génèrent pas. Une réunion déplacée conserve sa tâche, à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un compte rendu, les comptes rendus des réunions à venir sont rédigés une nouvelle fois, avec le contenu actualisé. Leur titre, leurs sources et leur position dans votre liste ne changent pas. Un compte rendu que vous avez modifié, mis en attente ou fermé reste tel quel. Il en va de même pour celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**. Touchez-la pour ouvrir son chat.
