---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 5e21b7b7c1096954
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches arrivant à échéance ce jour-là et les tâches en attente le jour où elles reviennent,
- les suivis des tâches que vous avez transférées,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) tirés des e-mails de réservation et de billets.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom ; ils ne donnent jamais lieu à une tâche. Les événements sur toute la journée ou sur plusieurs jours s’affichent comme des événements d’une journée entière, pour chacun des jours concernés. Dans l’Agenda, un voyage apparaît en premier pour chacun de ses jours. Dans les vues Semaine et Mois, il apparaît sous la forme d’une seule bande qui couvre tous ses jours, par exemple « Voyage à Lisbonne ».

Un projet préparé à plusieurs donne lieu à une seule promesse, indiquée par « Avec » et le nom de l’autre personne. Une promesse liée à une réunion prévue ce jour-là avec la même personne s’affiche sur la ligne de cette réunion.

**En retard** apparaît en premier. Une réunion avec une tâche en cours affiche son état : **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a trouvée terminée, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou sélectionnez **Afficher les jours précédents**) pour voir les jours précédents. L’affichage remonte jusqu’à une semaine avant la connexion de votre agenda, avec une ligne en haut indiquant à partir de quel jour. Une fois son [historique](history.md) intégré, il remonte jusqu’à environ un an.
- **Semaine** affiche une grille, du lundi au dimanche. Sur un téléphone, trois jours sont affichés.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent : touchez-en un pour afficher la liste du jour.

Les commandes **Aujourd’hui**, ‹ et › en haut de l’écran permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille hebdomadaire, les événements prévus à la même heure s’affichent côte à côte, tout en restant lisibles. Les autres apparaissent sous la forme **+N**. Touchez-les pour ouvrir ce jour dans l’Agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de sa tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : quand, où et avec qui. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, renvoient vers leur page. Si l’invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou son adresse si son nom n’y figure pas.

Pour une réunion avec une tâche, la ligne ouvre la réunion et son libellé (**Tâche**, **Préparation prête**) ouvre la tâche. Sur un téléphone, ouvrez la réunion et touchez la tâche sous **Tâche**.

L’option **Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) du menu **⋮** en haut à droite ouvre la réunion dans l’application correspondante. La consulter ne change rien.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion s’affiche avec le nom de son service, comme Zoom, Google Meet ou Teams, ou sous la forme **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chacun renvoie vers son emplacement. Votre Machine conserve uniquement le titre et le lien, jamais le fichier.

## Voyages et événements

Quand un e-mail de réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking d’aéroport arrive, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quelle que soit la boîte mail concernée : le train jusqu’à l’aéroport, les vols, la voiture, l’hébergement et le trajet retour. Les réservations sont regroupées si leurs dates se chevauchent ou si l’une commence là où l’autre se termine.

Le voyage s’affiche sous la forme d’une seule bande qui couvre ses différents jours. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et son siège.

Les billets pour un concert, un match, un festival ou une conférence créent un événement distinct, avec son lieu, son code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est classé dans Travail, sinon dans Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et l’hôtel. Ces lignes sont en grisé et portent la mention **Aucune réservation**. Si le voyage ne comprend aucun hébergement, aucune information sur les nuits ne s’affiche.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a donné lieu à une tâche, par exemple pour payer les billets, **Ouvrir la tâche** permet de l’afficher.
- Une réservation modifiée met à jour sa ligne, et une réservation annulée est supprimée. Si toutes les réservations sont annulées, le voyage ou l’événement est également supprimé.
- Une réservation pour quelqu’un d’autre, comme le vol d’un collègue qui vous a été transféré, n’est pas ajoutée à vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour celles qui n’en contiennent pas, comme un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques messages à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation datant de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois cet historique intégré.

## Notes et transcription de réunion

Les détails d’une réunion comportent deux parties. **Notes** est le résumé : les décisions et les actions à entreprendre. **Transcription** reprend mot pour mot ce qui a été dit. Elle est d’abord repliée et indique sa durée. Sélectionnez **Afficher** pour l’ouvrir.

Si elles ne se chargent pas, l’application réessaie automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Vous pouvez **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** ou **Retirer** chacun de ces éléments (touchez deux fois). Le contenu reste dans la partie où vous l’avez ajouté. Pour une réunion que vous pouvez modifier, l’option **Notes** sous son formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent sous Notes et sa transcription sous Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **De Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont disponibles, les deux s’affichent.

Les notes peuvent aussi être ajoutées à l’événement de la réunion dans l’agenda, après le début de celle-ci, ou envoyées par e-mail par Zoom ou Gemini. Une fois la réunion terminée, The Machine en tire des tâches uniquement si elles indiquent clairement les prochaines étapes. Si les mêmes notes arrivent par deux moyens, elles ne créent qu’une seule tâche, dont la réunion est la source : « Source : notes de la réunion ».

Les promesses faites pour vous pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux types de situation font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais échangé affirme que vous avez accepté un travail gratuit, une baisse de prix ou un paiement ; ou quelqu’un demande l’envoi d’éléments à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion sont reçues, The Machine rédige ses propres notes automatiquement, avec la mention **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un résumé court, les décisions et les actions à entreprendre, avec leur responsable, dans la langue de la réunion. Elles incluent également une ou deux rubriques adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les personnes et leur rôle, The Machine lit la transcription, ou les notes de l’application si elle n’est pas disponible, les invités tels qu’ils figurent dans votre Graph, les réunions précédentes avec ces personnes et les promesses en cours.

Les noms mal compris dans la transcription sont remplacés par ceux de votre Graph. En cas d’incertitude, The Machine le précise : « Dentrion (probablement Deltrian) ». Un nom n’est attribué aux personnes qui n’ont pas été identifiées que si leur identité est claire. Le poste ou l’organisation d’une personne mentionnés pendant la réunion s’affichent sous **Personnes** et sont ajoutés à votre Graph.

**Vérifié par rapport au diaporama** indique les nombres, noms ou faits mentionnés pendant la réunion qui diffèrent de ceux figurant dans un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités aux alentours de la réunion, ainsi que vos propres documents pertinents provenant de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les noms des fichiers vérifiés sont indiqués.

Cette vérification est effectuée une fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, l’option **Réessayer** s’affiche.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple « ajoute cette transcription à la réunion du conseil d’administration d’aujourd’hui ». Une transcription est ajoutée à Transcription et un résumé à Notes. Dans l’Agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour repérer les suivis à effectuer après la réunion. Ils sont classés dans Travail ou Personnel comme la réunion, et ne sont partagés avec votre équipe que si la réunion l’est aussi.

Les détails d’une réunion s’affichent partout où vous l’ouvrez : dans une chronologie, dans les résultats d’une recherche de messages ou comme source d’une tâche. L’option **Invitation d’origine** du menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur un téléphone, elle s’ouvre dans un écran séparé. Touchez **Retour** en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google depuis cette page. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** en ajoute un (sur téléphone, l’option se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et un horaire. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

Le champ **Lieu** suggère des endroits au fil de la saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses de [OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour rechercher les adresses. Choisissez une suggestion ou gardez votre propre texte.

Avec une Machine hébergée par vos soins, vous pouvez également choisir votre propre service de recherche d’adresses Photon, ou le désactiver : `place_search` dans `config.json`.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les invités sont indiqués au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2**. Google envoie les invitations quand vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut également proposer une modification, par exemple l’ajout d’une prise en charge. Les changements sont présentés en détail et ne sont effectués que si vous sélectionnez **Ajouter**, **Enregistrer** ou **Supprimer**.

Vous n’avez pas encore de réunions ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre Connexions, où vous pouvez connecter [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec un autre agenda

Quand une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche à propos du plus récent des deux événements. Elle peut rédiger un court message pour le déplacer ou proposer de le décliner. Rien n’est envoyé avant votre approbation.

Un événement qui chevauche plusieurs autres événements ne donne lieu qu’à une seule tâche, qui porte sur cet événement. Tout nouveau chevauchement est ajouté à la tâche tant qu’elle est en cours. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié par la suite peut la faire réapparaître.

Les événements sur toute la journée, marqués comme disponibles ou provisoires ne sont jamais pris en compte, et chaque conflit n’est signalé qu’une fois. Les lieux de travail, les périodes de concentration et les absences indiqués dans Google ne sont pas non plus pris en compte. Les plages réservées par vos soins qui contiennent d’autres réunions, comme une journée au bureau, ne le sont pas non plus : seules les réunions qu’elles contiennent peuvent créer un conflit. En revanche, une plage sans autre participant ni réunion, comme un vol, peut entrer en conflit avec un événement auquel d’autres personnes participent.

Une tâche professionnelle indique uniquement qu’il y a un conflit. Votre équipe ne voit donc jamais l’événement personnel. Vous seul voyez avec quel événement il entre en conflit : les deux premiers, puis le nombre d’autres événements concernés. Une tâche à laquelle vous n’avez pas donné suite se ferme automatiquement si le conflit concerne une autre tâche ou s’il n’y avait finalement pas de conflit.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Il s’agit d’un bref récapitulatif :

- **Qui :** leur identité, d’après votre Graph, avec des informations sur leur parcours si elles sont disponibles.
- **Organisation :** les activités de leur entreprise, sa clientèle et ses tarifs, si ces éléments sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les questions posées et les propositions faites, ainsi que leur état d’avancement. Après la réunion, ces messages sont ajoutés aux sources de la tâche.
- **Déjà convenu :**, **Changements depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes, chaque ligne indiquant la réunion ou le message dont ils proviennent.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées sur votre Machine.
- **Questions en suspens :** ce qui n’a pas encore de réponse.
- **À décider ou à apporter :** les points à trancher ou les éléments à apporter, ainsi que les sujets susceptibles de les intéresser.

Si de nouveaux messages concernant la réunion arrivent ensuite, leur contenu est ajouté en haut sous **Changements depuis :** et le reste du récapitulatif est conservé.

Le récapitulatif est créé le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est là pour être lu : sélectionnez **Fait** une fois que vous l’avez lu. Une promesse ou une question qui demande une action donne lieu à sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez les informations que vous connaissez. The Machine vous répond ou intègre votre note au récapitulatif, par exemple dans **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis un récapitulatif.

**S’entraîner pour cette réunion** est un aperçu préliminaire, désactivé jusqu’à ce que `meeting_practice` l’active dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Une fois cette option activée, si un récapitulatif professionnel contient un historique et des points à régler, sélectionnez **S’entraîner pour cette réunion**. Vous pouvez ajouter un objectif. Saisissez votre réponse ou utilisez le micro, vérifiez le texte, puis touchez **Répondre**. Une simulation pose jusqu’à trois questions en fonction du récapitulatif et de vos réponses. Elle ne sait pas ce que les autres pensent. Si une voix locale est disponible, elle peut lire les questions à voix haute après que vous utilisez le micro.

Une réunion à propos de laquelle vous venez d’envoyer un e-mail a souvent déjà une tâche et n’a alors pas de récapitulatif. L’option **S’entraîner pour cette réunion** se trouve sur cette tâche jusqu’au début de la réunion, et s’appuie sur le contenu de la tâche et des messages associés.

Une fois [Parler en direct](talk-live.md) configuré, sélectionnez **S’entraîner à l’oral** pour vous exercer à voix haute. L’interlocuteur simulé parle en premier et réagit à vos réponses, pendant 10 minutes maximum. Ses répliques portent la mention **Simulation**. S’il ne répond pas, The Machine vous le signale en quelques secondes. Sélectionnez **Réessayer**. Rien de ce qui est dit n’est conservé dans le chat de la tâche.

Après une réponse, sélectionnez **Recevoir des commentaires** pour obtenir une occasion manquée et une réponse plus convaincante, si le récapitulatif le permet. L’entraînement utilise votre modèle et vos paramètres de saisie vocale. Il ne peut rien approuver, envoyer de messages, faire de promesses ni apprendre quoi que ce soit à The Machine. Sélectionnez **S’entraîner à nouveau** pour faire un autre essai, ou fermez la fenêtre pour l’abandonner. Utilisez le chat habituel pour les modifications que vous souhaitez conserver.

Les réunions précédentes sont prises en compte si une personne extérieure y a participé, quel que soit leur titre ou l’adresse utilisée. The Machine lit les notes conservées sur votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle utilise la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont plus de poids, et un point réglé depuis n’est plus présenté comme étant en suspens.

Les notes et messages de l’[Historique](history.md) sont également pris en compte. Le récapitulatif peut ainsi tenir compte des réunions qui ont eu lieu avant que vous commenciez à utiliser The Machine.

Un récapitulatif professionnel ne lit aucune note personnelle ni aucun contenu provenant de la Machine de quelqu’un d’autre. Il peut être consulté sur un écran partagé. Les e-mails de votre boîte professionnelle qui n’ont donné lieu qu’à des tâches personnelles sont donc aussi exclus, par exemple une question sur les photos d’une fête. Son contenu reste privé : un transfert ne l’emporte jamais avec lui et il ne peut pas être envoyé pour être vérifié. Si aucune note n’est disponible, ces lignes n’apparaissent pas.

Le récapitulatif s’appuie sur les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site de l’entreprise.

The Machine effectue également une recherche rapide sur le Web à partir de son nom et de celui de son entreprise. Elle utilise votre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous avez configuré un fournisseur de recherche dans OpenClaw, elle l’utilise. Si vous avez une clé API OpenAI ou utilisez un autre modèle sans fournisseur de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls son nom public, le nom de son entreprise et le site Web de celle-ci sont envoyés au moteur de recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais rien ne vérifie les informations : ouvrez-le avant de vous fier aux résultats. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, même pour une première réunion que vous avez acceptée avant tout échange, le récapitulatif peut indiquer les activités de l’entreprise, ce qu’elles impliquent pour vous et, si l’information est disponible, l’identité de la personne. Si vous ne disposez que de son prénom, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Si **Rechercher les contacts pro** est désactivé dans Paramètres, Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente donne lieu à un récapitulatif uniquement s’il s’est passé quelque chose depuis la dernière réunion : un message, des notes ou une promesse. Le récapitulatif indique les nouveautés, pas le contenu du précédent. Il est créé une fois la réunion précédente terminée, dans la limite de deux réunions récurrentes par jour.

Une réunion qui ne rassemble que votre équipe ne donne lieu à un récapitulatif que si des notes précédentes de la même série, ou du même titre dont l’une des réunions faisait partie, font ressortir un élément qui vous concerne : une action en attente de votre part, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les actions que seuls vos collègues doivent effectuer ne suffisent pas. The Machine ne recherche pas d’informations sur vos collègues. Le récapitulatif est envoyé le matin de la réunion, si possible.

S’il n’y a rien d’utile à signaler, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez déclinées n’en donnent jamais lieu. Si une réunion est déplacée, sa tâche est conservée à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un récapitulatif, les récapitulatifs déjà ouverts des réunions à venir sont rédigés à nouveau une fois, dans leur nouvelle version. Leur titre, leurs sources et leur place dans votre liste ne changent pas. Un récapitulatif que vous avez modifié, mis en attente ou fermé reste inchangé. Il en va de même pour celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**. Touchez-la une fois pour l’ouvrir depuis le chat de la réunion.
