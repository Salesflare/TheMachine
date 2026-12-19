---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 75a3160ccefb6b3e
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches à échéance ce jour-là et les tâches en attente qui reviennent ce jour-là,
- les suivis du travail que vous avez transféré,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) tirés des e-mails de réservation et de billetterie.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’on a partagé avec vous affiche les événements de cette personne en grisé, avec son prénom. Ces événements ne génèrent jamais de tâche. Les événements d’une journée entière ou de plusieurs jours sont indiqués comme durant toute la journée, pour chaque jour concerné. Dans Agenda, un voyage apparaît en premier pour chacun de ses jours. Dans les vues Semaine et Mois, il s’affiche sous forme d’une seule bande sur les jours concernés, par exemple « Voyage à Lisbonne ».

Un plan établi ensemble compte comme une seule promesse, indiquée par « Avec » et le nom de l’autre personne. Une promesse liée à une réunion ce jour-là avec cette même personne apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche encore à faire affiche son état : **Préparation prête**, **En préparation** ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a marquée comme terminée, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou choisissez **Afficher les jours précédents**) pour voir les jours précédents. La vue remonte à la semaine précédant la connexion de votre agenda. Une ligne en haut indique à partir de quel jour. Une fois votre [historique](history.md) ajouté, elle remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, trois jours s’affichent.
- **Mois** affiche tout le mois. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent, et un appui affiche la liste de la journée.

**Aujourd’hui**, ‹ et › en haut permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte, tout en restant lisibles. Les autres sont indiqués par **+N**. Appuyez dessus pour ouvrir cette journée dans l’agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, comme celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : quand, où et qui. Les personnes connues de votre Graph, ainsi que les organisations et les projets liés à la réunion, renvoient vers leur page. Si l’invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou, à défaut, son adresse.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite ouvre l’événement dans l’application correspondante. Le fait de le consulter ne le modifie pas.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion s’affiche sous le nom de son service, comme Zoom, Google Meet ou Teams, ou sous **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chacun renvoie vers son emplacement. Votre Machine ne conserve que le titre et le lien, jamais le fichier.

## Voyages et événements

Quand un e-mail de réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking d’aéroport arrive, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quelle que soit la boîte mail concernée : le train jusqu’à l’aéroport, les vols, la voiture, le séjour et le retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage s’affiche sous forme d’une seule bande sur les jours concernés. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets de concert, de match, de festival ou de conférence créent un événement par événement, avec son lieu, son code de réservation, votre siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est marqué Travail, sinon il est marqué Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et l’hôtel. Ces lignes sont grisées et marquées **Aucune réservation**. Un voyage sans aucun hébergement n’affiche aucune information sur les nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **Depuis Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a créé une tâche, par exemple pour payer les billets, **Ouvrir la tâche** l’affiche.
- Une réservation modifiée met à jour la ligne correspondante. Une réservation annulée disparaît. Si toutes les réservations sont annulées, le voyage ou l’événement disparaît aussi.
- Une réservation au nom d’une autre personne, par exemple le vol d’un collègue qui vous a été transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs informations dans un format que votre Machine peut lire sans IA. Pour celles qui ne le permettent pas, par exemple un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit les e-mails en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année d’[historique](history.md) conservée par votre Machine sont lus en arrière-plan une fois l’historique ajouté.

## Notes et transcription de réunion

Les détails d’une réunion comportent deux parties. **Notes** contient le résumé : les décisions et les tâches à faire. **Transcription** reprend mot pour mot ce qui a été dit. Elle est repliée au départ et indique sa durée. **Afficher** permet de l’ouvrir.

Si le contenu ne se charge pas, un nouvel essai est lancé automatiquement pendant environ une demi-minute. Après cela, appuyez sur **Réessayer**.

Chaque partie a ses propres options **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (appuyez deux fois). Le contenu ajouté à l’une reste dans cette partie. Pour une réunion que vous pouvez modifier, **Notes** sous son formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, les notes du service s’affichent dans Notes et sa transcription dans Transcription. Elles portent la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **Depuis Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté. Si les deux sont présentes, les deux s’affichent.

Des notes peuvent aussi être ajoutées à l’événement de l’agenda de la réunion après son début, ou envoyées par e-mail depuis Zoom ou Gemini. Après la réunion, The Machine ne crée des tâches à partir de ces notes que si les prochaines étapes sont claires. Si les mêmes notes arrivent par deux moyens, elles ne génèrent qu’une seule tâche, dont la source est la réunion : « Source : notes de » la réunion.

Les promesses faites pour vous pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux situations sont d’abord vérifiées : une personne avec qui vous n’avez jamais échangé affirme que vous avez accepté du travail gratuit, une baisse de prix ou un paiement, ou vous demande d’envoyer des éléments à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion arrivent, The Machine rédige automatiquement ses propres notes, marquées **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un bref résumé, les décisions et les tâches à faire avec leurs responsables, dans la langue de la réunion, ainsi qu’une ou deux sections adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, elle lit la transcription (ou les notes de l’application, à défaut), les personnes invitées telles qu’elles figurent dans votre Graph, les réunions précédentes avec elles et les promesses en attente.

Les noms mal retranscrits sont corrigés selon ceux de votre Graph. En cas d’incertitude, la note le précise : « Dentrion (probablement Deltrian) ». Un nom n’est attribué aux personnes qui n’ont pas été nommées que si leur identité est claire. Le poste ou l’organisation d’une personne mentionnés pendant la réunion s’affichent sous **Personnes**, et votre Graph les mémorise.

**Vérifié par rapport au diaporama** répertorie les chiffres, noms ou faits mentionnés pendant la réunion qui diffèrent d’un fichier partagé. La vérification porte sur les fichiers envoyés par e-mail aux invités aux alentours de la réunion et sur vos propres documents pertinents, dans [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont indiqués.

Cette vérification a lieu une fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, l’option **Réessayer** s’affiche.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple : « ajoute cette transcription à la réunion du conseil d’aujourd’hui ». Une transcription est ajoutée dans Transcription et un résumé dans Notes. Dans l’agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour préparer le suivi de la réunion. Les éléments sont classés Travail ou Personnel, comme la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion s’affichent partout où vous l’ouvrez : depuis une chronologie, une recherche de messages ou la source d’une tâche. **Invitation d’origine** dans le menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre dans un écran dédié. Appuyez sur **Retour** en haut à gauche ou sur le bouton Retour du téléphone pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** en ajoute un (sur téléphone, l’option se trouve sous **+** dans la barre supérieure). Choisissez l’agenda, un titre et une heure. Cliquez sur un événement sans invités dans cet agenda pour le modifier, ou choisissez **Supprimer** (appuyez deux fois).

**Lieu** suggère des endroits au fur et à mesure de la saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses tirées d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez une suggestion ou gardez votre propre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2**. Google envoie les invitations quand vous appuyez sur le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, comme l’ajout d’un ramassage. Les changements proposés sont indiqués clairement. Seule l’option **Ajouter**, **Enregistrer** ou **Supprimer** permet de les appliquer.

Aucune réunion pour l’instant ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre Connexions. Vous pourrez connecter [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Quand une réunion professionnelle chevauche un événement de votre agenda personnel, ou l’inverse, The Machine crée une tâche pour le plus récent des deux événements. Elle peut rédiger un bref message pour le déplacer ou proposer de le refuser. Rien n’est envoyé avant votre approbation.

Un événement qui en chevauche plusieurs ne génère qu’une seule tâche, consacrée à cet événement. Tout nouveau chevauchement est ajouté à la tâche tant qu’elle est en cours. Une fois terminée ou écartée, elle ne réapparaît que si une réunion est créée ou modifiée par la suite.

Les événements d’une journée entière, les événements indiqués comme libres et ceux à confirmer ne sont jamais pris en compte. Chaque conflit n’est signalé qu’une fois. Les lieux de travail, plages de concentration et absences du bureau définis dans Google ne sont pas pris en compte non plus. Il en va de même pour un bloc que vous avez créé et qui contient d’autres réunions, comme une journée au bureau : seules les réunions qu’il contient peuvent entrer en conflit. Un bloc sans autre participant ni réunion, comme un vol, entre tout de même en conflit avec un événement auquel d’autres personnes participent.

Une tâche Travail indique seulement qu’il y a un conflit, afin que votre équipe ne voie jamais l’événement personnel. Vous seul voyez les événements concernés : les deux premiers, puis le nombre d’autres événements. Une tâche à laquelle vous n’avez pas donné suite se ferme automatiquement si le conflit concerne un autre événement déjà indiqué dans une tâche ou s’il n’existe finalement pas.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Il s’agit d’un bref dossier :

- **Qui :** leur identité, d’après votre Graph, avec des informations sur leur parcours si elles sont connues.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les questions posées et les propositions faites, ainsi que leur état d’avancement. Après la réunion, ces messages deviennent les sources de la tâche.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les éléments issus de réunions précédentes avec les mêmes personnes. Chaque ligne indique la réunion ou le message dont elle provient.
- **Promesses en attente :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées dans votre Machine.
- **Questions en suspens :** les questions encore sans réponse.
- **À décider ou à apporter :** les points à trancher ou les éléments à apporter, ainsi que ce qui les intéressera probablement.

Le dossier est créé le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est à consulter : choisissez **Fait** une fois que vous l’avez lu. Une promesse ou une question qui nécessite une action fait l’objet de sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez des informations : The Machine vous répond ou intègre votre note au dossier, par exemple dans **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis un dossier.

**S’entraîner pour cette réunion** est une version préliminaire désactivée par défaut. Pour l’activer, modifiez `meeting_practice` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Une fois la fonctionnalité activée, si un dossier Travail contient un historique et un point à régler, choisissez **S’entraîner pour cette réunion**. Vous pouvez ajouter un objectif. Saisissez votre réponse ou utilisez le micro, vérifiez le texte, puis appuyez sur **Répondre**. Une simulation pose jusqu’à trois questions en fonction du dossier et de vos réponses. Elle ne sait pas ce que pensent les participants. Si une voix locale est disponible, elle peut lire les questions à voix haute après l’utilisation du micro.

Si [Parler en direct](talk-live.md) est configuré, choisissez **S’entraîner à l’oral** pour vous exercer à voix haute. La simulation commence à parler et réagit à vos réponses, pendant un maximum de 10 minutes. Ses répliques sont marquées **Simulation**. Rien de ce qui est dit n’est conservé dans le chat de la tâche.

Après une réponse, choisissez **Recevoir des commentaires** pour obtenir une occasion manquée et une réponse plus convaincante, si le dossier contient assez d’informations. L’entraînement utilise les paramètres de votre modèle et de la saisie vocale. Il ne peut rien approuver, envoyer de messages, faire de promesses ni apprendre quoi que ce soit à The Machine. Fermez-le pour l’abandonner. Pour conserver des modifications, utilisez le chat habituel.

Les réunions précédentes sont prises en compte dès qu’une personne extérieure est présente aux deux réunions, quels que soient le nom de la réunion et l’adresse utilisée. The Machine lit les notes conservées dans votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle lit la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont plus de poids. Un point réglé par la suite n’est pas indiqué comme étant encore en suspens.

Les notes et messages de l’[Historique](history.md) sont également pris en compte, pour que le dossier contienne des informations sur les réunions antérieures à votre inscription.

Un dossier Travail ne consulte pas les notes personnelles ni le contenu de la Machine d’une autre personne. Son texte reste privé : un transfert ne l’inclut jamais et il ne peut pas être envoyé pour révision. En l’absence de notes, ces lignes n’apparaissent pas.

Le dossier utilise les informations déjà présentes dans votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte également la page d’accueil du site Web de l’entreprise.

Il effectue aussi une brève recherche sur le Web à propos de son nom et de son entreprise. Il utilise le fournisseur de recherche configuré dans OpenClaw ou, à défaut, votre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Sans clé API OpenAI ni autre modèle ou fournisseur, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

La recherche ne reçoit que le nom public de la personne, le nom de son entreprise et le site Web, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais rien ne le vérifie : ouvrez-le avant de vous fier à son contenu. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut avoir son dossier avant même que vous ayez échangé un mot avec la personne : l’activité de son entreprise, ce que cela implique pour vous et, si l’information est connue, l’identité de la personne. Si vous ne disposez que d’un prénom, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Si l’option **Rechercher les contacts pro** est désactivée (Paramètres, Sécurité), aucune information n’est recherchée ni consultée.

Une réunion récurrente ne donne lieu à un dossier que s’il y a du nouveau depuis la dernière fois : un message, des notes ou une promesse. Le dossier indique les nouveautés, pas le contenu du dossier précédent. Il est créé après la fin de la réunion précédente, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe ne donne lieu à un dossier que si les notes de réunions précédentes de la même série (ou du même titre, avec au moins une personne en commun) contiennent un point vous concernant : une tâche que vous devez faire, une question qui vous est posée, une décision à prendre ou une promesse que vous avez faite. Les tâches qui incombent uniquement à des collègues ne génèrent pas de dossier. The Machine ne recherche pas d’informations sur vos collègues et, dans la mesure du possible, le dossier arrive le matin même de la réunion.

S’il n’y a rien d’utile à indiquer, aucune tâche n’est créée. Les réunions personnelles et refusées n’en génèrent pas. Si l’horaire d’une réunion change, sa tâche est conservée à la nouvelle heure. Une tâche écartée ne réapparaît pas. Celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un dossier, les dossiers des réunions à venir encore ouverts sont rédigés une nouvelle fois, avec les informations actualisées. Leur titre, leurs sources et leur position dans votre liste restent les mêmes. Un dossier que vous avez modifié, mis en attente ou fermé reste inchangé. C’est également le cas d’un dossier concernant une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**, à un appui de son chat.
