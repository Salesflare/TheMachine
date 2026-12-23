---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: 1c012dc82573c0b0
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches à échéance ce jour-là et celles en attente qui reviennent ce jour-là,
- les points de suivi sur le travail que vous avez transféré,
- les promesses datées,
- les [voyages et événements](calendar.md#trips-and-events) repérés dans les e-mails de réservation et de billets.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ces événements ne génèrent jamais de tâche. Les événements d’une journée entière ou de plusieurs jours s’affichent comme tels pour chaque journée concernée. Dans l’Agenda, un voyage apparaît en premier pour chacune de ses journées. Dans les vues Semaine et Mois, une seule bande couvre toutes les journées, par exemple « Voyage à Lisbonne ».

Un projet élaboré ensemble compte comme une seule promesse, indiquée par « Avec » suivi du nom de la personne. Une promesse concernant une réunion prévue ce jour-là avec cette même personne apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche ouverte l’indique : **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son traitement l’a marquée comme terminée, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou touchez **Afficher les jours précédents**) pour voir les jours précédents. L’affichage remonte jusqu’à une semaine avant la connexion de votre agenda, et une ligne en haut indique la date de début. Une fois votre [historique](history.md) importé, il remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, trois journées s’affichent.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent. Touchez un jour pour afficher sa liste.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de passer d’une semaine ou d’un mois à l’autre. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu au même moment s’affichent côte à côte, tout en restant lisibles. Les autres apparaissent sous la forme **+N**. Touchez-les pour ouvrir cette journée dans l’Agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : date, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, renvoient à leur page. Si l’invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou à défaut son adresse.

Pour une réunion avec une tâche, cliquez sur la ligne pour ouvrir la réunion et sur son libellé (**Tâche**, **Préparation prête**) pour ouvrir la tâche. Sur téléphone, ouvrez la réunion et touchez la tâche sous **Tâche**.

Dans le menu **⋮** en haut à droite, **Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) ouvre l’événement dans le service correspondant. Le consulter ne modifie rien.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Le lien d’une réunion affiche le nom du service, par exemple Zoom, Google Meet ou Teams, ou **Appel vidéo**. Ouvrez la réunion pour y participer.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**, chacun avec un lien vers son emplacement. Votre Machine ne conserve que le titre et le lien, jamais le fichier.

## Voyages et événements

Lorsqu’une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive dans vos e-mails, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quelle que soit la boîte de réception : le train jusqu’à l’aéroport, les vols, la voiture, l’hébergement et le trajet retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage s’affiche sous forme d’une bande qui couvre toutes ses journées. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets de concert, de match, de festival ou de conférence créent un événement distinct, avec le lieu, le code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée à celui-ci. Un événement réservé avec votre boîte de réception professionnelle est classé Travail, sinon il est Personnel. Les billets pour un événement pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine signale ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et l’hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Un voyage sans aucun hébergement ne signale pas de nuits manquantes.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **Depuis Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a généré une tâche, par exemple pour payer les billets, **Ouvrir la tâche** l’affiche.
- Une réservation modifiée met à jour la ligne correspondante. Une réservation annulée est supprimée. Lorsque toutes les réservations sont annulées, le voyage ou l’événement est aussi supprimé.
- Les réservations pour une autre personne, comme le vol d’un collègue qui vous a été transféré, n’apparaissent pas dans vos voyages.

La plupart des confirmations présentent leurs détails dans un format que votre Machine peut lire sans IA. Pour celles qui ne le permettent pas, par exemple un e-mail transféré ou provenant d’un petit site de réservation, votre [modèle](model.md) lit les e-mails en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Une fois l’[historique](history.md) importé, les e-mails de réservation de l’année qu’il couvre sont lus en arrière-plan.

## Notes et transcription des réunions

Les détails d’une réunion comportent deux parties. **Notes** est le résumé : décisions et actions à effectuer. **Transcription** restitue les paroles mot pour mot. Elle est repliée au départ et indique sa durée. **Afficher** permet de l’ouvrir.

Si le chargement échoue, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Les notes et la transcription ont chacune leurs commandes **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu de l’une reste distinct de celui de l’autre. Pour une réunion que vous pouvez modifier, **Notes** sous son formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent sous Notes et sa transcription sous Transcription. Elles portent la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **De Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont présentes, elles s’affichent toutes les deux.

Des notes peuvent aussi être ajoutées après le début de la réunion à l’événement de son agenda, ou envoyées par e-mail depuis Zoom ou Gemini. À la fin de la réunion, The Machine n’en crée des tâches que pour les prochaines étapes clairement définies. Des notes reçues de deux façons différentes ne créent qu’une seule tâche, dont la source est la réunion : « Source : notes de » suivi de la réunion.

Les promesses faites pour vous pendant une réunion comptent aussi lorsqu’elles figurent dans les notes transférées par un collègue. Deux situations sont d’abord vérifiées : une personne avec qui vous n’avez jamais eu affaire affirme que vous avez accepté du travail gratuit, une baisse de prix ou un paiement ; ou quelqu’un demande l’envoi d’éléments à une adresse que vous n’avez jamais utilisée.

Lorsque les notes ou la transcription d’une réunion arrivent, The Machine rédige automatiquement ses propres notes, marquées **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans les remplacer.

Elles comprennent un bref résumé, les décisions et les actions à effectuer, avec les personnes responsables, dans la langue de la réunion. Elles peuvent aussi inclure une ou deux sections propres au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, elle lit la transcription, ou les notes de l’application si aucune transcription n’est disponible, les invités tels qu’ils figurent dans votre Graph, les réunions précédentes avec ces personnes et les promesses ouvertes.

Les noms mal retranscrits sont remplacés par ceux que votre Graph connaît. En cas d’incertitude, elle le signale : « Dentrion (probablement Deltrian) ». Les personnes non identifiées ne reçoivent un nom que si leur identité est claire. Le poste ou l’organisation d’une personne mentionnés pendant la réunion s’affichent sous **Personnes**, et votre Graph les mémorise.

**Vérifié par rapport au diaporama** répertorie les chiffres, noms ou faits mentionnés pendant la réunion qui sont contredits par un fichier partagé. La vérification porte sur les fichiers envoyés par e-mail aux invités autour de la date de la réunion et sur vos propres documents pertinents, dans [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont indiqués.

La vérification est effectuée une seule fois par réunion, avec votre modèle d’arrière-plan le moins coûteux et dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, **Réessayer** s’affiche.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple « ajoute cette transcription au point d’équipe d’aujourd’hui ». Une transcription est ajoutée à Transcription et un résumé à Notes. Une réunion qui en contient affiche **Notes** ou **Transcription** dans l’Agenda.

The Machine consulte les deux pour préparer les suivis de la réunion. Ceux-ci sont classés Travail ou Personnel, comme la réunion, et ne sont envoyés à votre équipe que si la réunion l’est aussi.

Vous pouvez ouvrir les détails d’une réunion partout où elle apparaît : sur une chronologie, dans les résultats d’une recherche de messages ou comme source d’une tâche. **Invitation d’origine**, dans le menu **⋮** en haut à droite, affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre sur un écran distinct. Touchez **Retour** en haut à gauche ou utilisez le bouton de retour du téléphone pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Les événements des agendas Outlook et autres sont en lecture seule. **Nouvel événement** en ajoute un (sur téléphone, il se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et l’horaire. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

Le champ **Lieu** suggère des adresses à mesure que vous saisissez du texte : d’abord les lieux déjà utilisés et ceux de vos organisations, puis des adresses d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Sélectionnez une suggestion ou conservez votre propre texte.

Avec une Machine auto-hébergée, vous pouvez aussi choisir votre propre service de recherche d’adresses Photon ou le désactiver : `place_search` dans `config.json`.

**Inviter** ajoute des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement pour votre propre agenda. Les personnes invitées sont listées au-dessus du bouton, qui indique leur nombre : **Ajouter et inviter 2**. Google envoie les invitations lorsque vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un enlèvement. Les changements sont indiqués précisément. Ils ne sont appliqués que si vous touchez **Ajouter**, **Enregistrer** ou **Supprimer**.

Vous n’avez pas encore de réunions ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre Connexions. Connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Chevauchements avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche concernant le plus récent des deux. Elle peut rédiger un court message pour demander un changement d’horaire ou proposer de décliner l’invitation. Rien n’est envoyé avant votre approbation.

Un événement qui chevauche plusieurs autres événements ne génère qu’une tâche, concernant cet événement. Tout nouveau chevauchement s’ajoute à cette tâche tant qu’elle est ouverte. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié ultérieurement la fera réapparaître.

Les événements d’une journée entière, libres ou provisoires ne sont jamais pris en compte. Chaque conflit n’est signalé qu’une fois. Les lieux de travail, plages de concentration et périodes d’absence définis dans Google ne sont pas pris en compte non plus. Les plages que vous avez créées vous-même et qui contiennent d’autres réunions, comme une journée au bureau, sont aussi ignorées. Seules les réunions qu’elles contiennent peuvent créer un conflit. En revanche, une plage sans autre participant ni réunion, comme un vol, peut entrer en conflit avec un événement auquel d’autres personnes participent.

Une tâche professionnelle signale seulement un conflit, sans révéler l’événement personnel à votre équipe. Vous seul voyez les événements concernés : les deux premiers, puis le nombre des autres. Une tâche sur laquelle vous n’avez rien fait se ferme automatiquement si son conflit concerne une autre tâche ou n’en était pas un.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Elle contient un bref briefing :

- **Qui :** leur identité, d’après votre Graph, et des éléments sur leur parcours lorsqu’ils sont connus.
- **Organisation :** l’activité de leur entreprise, ses clients et ses prix, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les demandes et les offres, ainsi que l’état d’avancement. Après la réunion, ces messages figurent parmi les sources de la tâche.
- **Convenu auparavant :**, **Modifié depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes. Chaque ligne indique la réunion ou le message dont elle provient.
- **Promesses en cours :** ce que vous ou les autres devez encore faire, d’après les promesses enregistrées sur votre Machine.
- **Questions ouvertes :** les questions qui restent sans réponse.
- **À décider ou à apporter :** les points à trancher ou les éléments à apporter, ainsi que les sujets susceptibles de les intéresser.

Le briefing est créé le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est à consulter : touchez **Fait** une fois que vous l’avez lu. Une promesse ou une question qui nécessite une action dispose de sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez vos informations. The Machine vous répond ou intègre votre note au briefing, par exemple dans **À décider ou à apporter**, et en tient compte. Aucun message n’est envoyé depuis un briefing.

**S’entraîner pour cette réunion** est une version préliminaire, désactivée par défaut. Pour l’activer, modifiez `meeting_practice` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Une fois l’option activée, si un briefing professionnel contient des informations sur la réunion et un point à régler, sélectionnez **S’entraîner pour cette réunion**. Vous pouvez ajouter un objectif. Saisissez votre réponse ou utilisez le micro, vérifiez le texte, puis touchez **Répondre**. Une simulation pose jusqu’à trois questions, en s’appuyant sur le briefing et vos réponses. Elle ne sait pas ce que les participants pensent. Si une voix locale est disponible, elle peut lire les questions à voix haute après que vous avez utilisé le micro.

Lorsque [Parler en direct](talk-live.md) est configuré, choisissez **S’entraîner à l’oral** pour vous exercer à voix haute. La personne simulée parle en premier et réagit à vos propos pendant 10 minutes au maximum. Ses interventions sont marquées **Simulation**. Rien de ce qui est dit n’est conservé dans le chat de la tâche.

Après une réponse, sélectionnez **Recevoir des commentaires** pour obtenir une occasion manquée et une réponse plus convaincante, si le briefing contient suffisamment d’informations. L’entraînement utilise les paramètres de votre modèle et de saisie vocale. Il ne peut rien approuver, envoyer de messages, faire de promesses ni entraîner The Machine. Fermez la fenêtre pour abandonner la simulation. Utilisez le chat habituel pour conserver les modifications.

Les réunions précédentes sont prises en compte si une personne extérieure y participait, quel que soit le titre de la réunion et l’adresse utilisée. The Machine consulte les notes disponibles sur votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle consulte la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont le plus de poids. Un point réglé depuis n’est pas indiqué comme étant toujours à faire.

Les notes et les messages de [Historique](history.md) sont également pris en compte. Le briefing peut donc tenir compte de réunions antérieures à votre inscription.

Un briefing professionnel ne consulte aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Son contenu reste privé : un transfert ne l’inclut jamais et il ne peut pas être envoyé pour vérification. Sans notes, ces rubriques ne s’affichent pas.

Le briefing utilise les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte également la page d’accueil du site de l’entreprise.

The Machine effectue aussi une recherche rapide sur le Web à partir de son nom et de celui de son entreprise. Elle utilise le moteur configuré dans OpenClaw, ou votre compte ChatGPT ou Claude si vous en avez un. Cette dernière option utilise une petite partie de votre forfait. Sans clé API OpenAI ni autre modèle et sans moteur configuré, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de l’entreprise et son site Web sont envoyés au moteur de recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais rien ne le vérifie. Consultez-le avant de vous fier aux informations. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut faire l’objet d’un briefing avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce que cela signifie pour vous et, si l’information est connue, l’identité de la personne. Si vous ne disposez que d’un prénom, les résultats de recherche ne sont retenus que s’ils désignent une seule personne. Lorsque **Rechercher les contacts pro** est désactivé dans Paramètres, Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente ne génère un briefing que si quelque chose a changé depuis la dernière : un message, des notes ou une promesse. Le briefing indique les nouveautés et non le contenu du précédent. Il est créé une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Pour une réunion à laquelle participe uniquement votre équipe, un briefing est créé seulement si des notes antérieures de la même série (ou du même titre, si au moins l’une de ces réunions y figure) contiennent un point qui vous concerne : une action que vous devez faire, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les actions à la charge de vos collègues ne suffisent pas. The Machine ne recherche pas d’informations sur vos collègues. Le briefing arrive le matin de la réunion, si possible.

S’il n’y a rien d’utile à signaler, aucune tâche n’est créée. Les réunions personnelles ou déclinées ne génèrent pas de tâche. Si une réunion est déplacée, sa tâche est conservée à la nouvelle date. Une tâche écartée ne réapparaît pas. Celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un briefing, les briefings ouverts des réunions à venir sont rédigés à nouveau une fois, avec les nouvelles informations. Leur titre, leurs sources et leur place dans votre liste restent inchangés. Un briefing que vous avez modifié, mis en attente ou fermé reste tel quel. Il en va de même pour celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**, accessible en un seul toucher depuis son chat.
