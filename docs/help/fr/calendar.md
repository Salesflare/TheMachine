---
title: Agenda
area: calendar
summary: La semaine à venir au même endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: f652112c343adb18
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches arrivées à échéance ce jour-là et les tâches en attente le jour où elles reviennent,
- les suivis des tâches que vous avez transférées,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) tirés de vos e-mails de réservation et de billets.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’on a partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ils ne donnent jamais lieu à une tâche. Les événements sur la journée entière ou sur plusieurs jours s’affichent sur toute la journée, pour chacun des jours concernés. Dans l’Agenda, un voyage s’affiche en premier pour chacun de ses jours. Dans les vues Semaine et Mois, il apparaît sous la forme d’une seule bande sur toute sa durée, par exemple « Voyage à Lisbonne ».

Un projet préparé ensemble compte comme une seule promesse, indiquée par « Avec » et le nom de l’autre personne. Une promesse liée à une réunion prévue ce jour-là avec cette même personne apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Pour une réunion avec une tâche encore ouverte, la ligne indique **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a trouvée terminée, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou sélectionnez **Afficher les jours précédents**) pour voir les jours précédents. La vue remonte à la semaine précédant la connexion de votre agenda, et une ligne en haut indique à partir de quel jour. Une fois son [historique](history.md) ajouté, elle remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, trois jours s’affichent.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent. Touchez un jour pour voir sa liste.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte, sans être tronqués. Les autres sont indiqués par **+N**. Sélectionnez-les pour ouvrir ce jour dans l’agenda.

## Ouvrir un élément

Sélectionnez une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou avec des invités, les détails s’affichent : date, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et projets associés à la réunion, renvoient vers leur page. Si l’invitation ne donne pas de nom à une personne, son nom dans votre Graph s’affiche, ou, à défaut, son adresse.

Pour une réunion avec une tâche, sélectionnez la ligne pour ouvrir la réunion et son libellé (**Tâche**, **Préparation prête**) pour ouvrir la tâche. Sur téléphone, ouvrez la réunion, puis touchez la tâche sous **Tâche**.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite ouvre la réunion dans l’application correspondante. La consultation ne modifie rien.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Le lien d’une réunion affiche le service associé, par exemple Zoom, Google Meet ou Teams, ou **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chaque fichier renvoie vers son emplacement. Votre Machine ne conserve que le titre et le lien, jamais le fichier.

## Voyages et événements

Quand un e-mail de réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking d’aéroport arrive, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quelle que soit la boîte mail concernée : le train jusqu’à l’aéroport, les vols, la voiture, l’hébergement et le retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence à la fin de l’autre.

Le voyage s’affiche sous la forme d’une seule bande sur toute sa durée. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets de concert, de match, de festival ou de conférence créent un événement, un par événement, avec son lieu, le code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est classé dans Travail, sinon dans Personnel. Les billets pour un événement pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et l’hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Si un voyage ne comprend aucun hébergement, rien n’est indiqué au sujet des nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **Depuis Example Tickets**, et ouvre l’e-mail correspondant.
- Si une tâche a été créée à partir de l’e-mail, par exemple pour payer les billets, **Ouvrir la tâche** l’affiche.
- Une réservation modifiée met à jour sa ligne. Une réservation annulée est supprimée. Lorsque toutes les réservations sont annulées, le voyage ou l’événement est également supprimé.
- Une réservation pour quelqu’un d’autre, comme le vol d’un collègue qui vous a été transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour les autres, comme un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit les e-mails en arrière-plan, quelques-uns à la fois, et attend si vous êtes proche de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois cet historique ajouté.

## Notes et transcription de réunion

Les détails d’une réunion comportent deux parties. **Notes** est le résumé : décisions et actions à effectuer. **Transcription** reprend les échanges mot pour mot. Elle est repliée au départ, avec sa durée. **Afficher** permet de l’ouvrir.

Si elles ne se chargent pas, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Chaque partie a ses propres commandes **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu reste dans la partie où vous l’ajoutez. Pour une réunion que vous pouvez modifier, **Notes** sous le formulaire permet de les ouvrir.

Lorsque [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **De Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté. Si les deux versions sont présentes, elles s’affichent toutes les deux.

Des notes peuvent aussi être ajoutées à l’événement de calendrier de la réunion après son début, ou arriver par e-mail depuis Zoom ou Gemini. Après la réunion, The Machine crée des tâches à partir de ces notes uniquement si elles indiquent clairement les prochaines étapes. Si les mêmes notes arrivent par deux voies, une seule tâche est créée et la réunion en est la source : « Source : notes de » la réunion.

Les promesses faites pour vous pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux situations font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais échangé affirme que vous avez accepté du travail gratuit, un prix plus bas ou un paiement ; ou une demande vous invite à envoyer des éléments à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion arrivent, The Machine rédige ses propres notes, indiquées par **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans les remplacer.

Elles contiennent un bref résumé, les décisions et les actions à effectuer avec les personnes responsables, dans la langue de la réunion, ainsi qu’une ou deux parties adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, The Machine lit la transcription (ou les notes de l’application, si elle n’est pas disponible), les personnes invitées telles qu’elles apparaissent dans votre Graph, les réunions précédentes avec elles et les promesses en cours.

Les noms mal entendus dans la transcription sont écrits comme ils apparaissent dans votre Graph. En cas d’incertitude, The Machine le signale : « Dentrion (probablement Deltrian) ». Un nom n’est attribué aux personnes non identifiées que si leur identité est claire. Le poste ou l’organisation d’une personne mentionné pendant la réunion s’affiche sous **Personnes**, et votre Graph l’enregistre.

**Vérifié par rapport au diaporama** répertorie les nombres, noms ou faits mentionnés pendant la réunion qui diffèrent de ceux d’un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la date de la réunion et vos documents pertinents provenant de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont indiqués.

Cette vérification est effectuée une fois par réunion, avec votre modèle d’arrière-plan le moins cher, dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, **Réessayer** s’affiche.

Vous pouvez aussi demander à The Machine de les ajouter. Faites la demande dans une tâche, par exemple : « ajoute cette transcription aux notes de la réunion de l’équipe d’aujourd’hui ». Une transcription est ajoutée à Transcription et un résumé à Notes. Dans l’Agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour trouver les suivis de la réunion. Ils sont classés dans Travail ou Personnel comme la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion s’affichent quel que soit l’endroit où vous l’ouvrez : dans une chronologie, dans les résultats d’une recherche de messages ou comme source d’une tâche. **Invitation d’origine**, dans le menu **⋮** en haut à droite, affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre sur un écran dédié. **Retour** en haut à gauche, ou le bouton Retour du téléphone, vous ramène à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier ici votre propre agenda Google. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un (sur téléphone, l’option se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et un horaire. Sélectionnez un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

**Où** suggère des lieux au fil de la saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis les adresses d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez une suggestion ou gardez votre propre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2**. Google envoie les invitations lorsque vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un point de prise en charge. Les changements sont indiqués précisément. Ils ne sont appliqués que si vous sélectionnez **Ajouter**, **Enregistrer** ou **Supprimer**.

Aucune réunion pour le moment ? Si vous n’avez pas connecté d’agenda, **Connecter votre agenda** ouvre Connexions, où vous pouvez connecter [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche au sujet de l’événement le plus récent. Elle peut rédiger un court message pour demander à le déplacer, ou proposer de le décliner. Rien n’est envoyé sans votre approbation.

Un événement qui chevauche plusieurs autres ne donne lieu qu’à une seule tâche, à son sujet. Si un nouveau chevauchement survient alors qu’elle est encore ouverte, il y est ajouté. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié plus tard la fera réapparaître.

Les événements sur toute la journée, libres ou provisoires ne sont jamais pris en compte. Chaque conflit n’est signalé qu’une fois. Le lieu de travail, le temps de concentration et les périodes d’absence de Google ne sont pas pris en compte non plus. Il en va de même pour vos propres plages contenant d’autres réunions, comme une journée au bureau : seules les réunions qui s’y trouvent peuvent créer un conflit. Une plage sans autre participant et sans réunion, comme un vol, peut toutefois entrer en conflit avec un événement auquel d’autres personnes participent.

Une tâche Travail indique seulement qu’il y a un conflit, afin que votre équipe ne voie jamais l’événement personnel. Vous seul voyez ce avec quoi il entre en conflit : les deux premiers éléments, puis le nombre d’autres éléments. Une tâche sur laquelle vous n’avez rien fait se ferme automatiquement lorsque son conflit concerne une autre tâche ou n’en était pas un.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Elle contient un bref briefing :

- **Qui :** qui sont ces personnes, d’après votre Graph, avec des informations sur leur parcours si elles sont connues.
- **Organisation :** ce que fait leur entreprise, pour qui et à quel prix, si c’est pertinent pour la réunion.
- **Jusqu’ici :** ce dont vous avez discuté, ce que vous avez demandé et proposé, et où en sont les échanges. Ces messages deviennent les sources de la tâche après la réunion.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les éléments des réunions précédentes avec les mêmes personnes, chaque ligne indiquant la réunion ou le message correspondant.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées dans votre Machine.
- **Questions en suspens :** ce qui n’a pas encore reçu de réponse.
- **À décider ou à apporter :** les points à régler ou les éléments à apporter, ainsi que les sujets qui les intéresseront probablement.

Le briefing arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est là pour être consulté. Sélectionnez **Fait** après l’avoir lu. Une promesse ou une question qui demande une action a sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez ce que vous savez. The Machine vous répond ou intègre votre note au briefing, par exemple sous **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis un briefing.

**S’entraîner pour cette réunion** est une fonctionnalité en aperçu anticipé, désactivée jusqu’à ce que `meeting_practice` l’active dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Une fois la fonctionnalité activée, choisissez **S’entraîner pour cette réunion** pour un briefing Travail qui contient de l’historique et un point à régler. Vous pouvez ajouter un objectif. Saisissez votre réponse ou utilisez le micro, vérifiez les mots, puis touchez **Répondre**. Une simulation pose jusqu’à trois questions à partir du briefing et de vos réponses. Elle ne sait pas ce que les autres pensent. Si une voix locale est disponible, elle peut lire les questions à voix haute après utilisation du micro.

Une fois [Parler en direct](talk-live.md) configuré, choisissez **S’entraîner à l’oral** pour vous exercer à voix haute. La simulation prend la parole en premier et réagit à ce que vous dites, pendant 10 minutes maximum. Ses interventions sont indiquées par **Simulation**. Rien de ce qui est dit n’est conservé dans le chat de la tâche.

Choisissez **Recevoir des commentaires** après une réponse pour découvrir une occasion manquée et une réponse plus efficace, si le briefing le permet. L’entraînement utilise les paramètres de votre modèle et de saisie vocale. Il ne peut rien approuver, envoyer de messages, faire de promesses ni entraîner The Machine. Fermez-le pour supprimer la simulation. Pour conserver vos modifications, utilisez le chat habituel.

Les réunions précédentes sont prises en compte lorsqu’une personne externe a participé aux deux, quel que soit leur titre ou l’adresse utilisée. The Machine lit les notes enregistrées dans votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle utilise la transcription ou les notes de l’événement de calendrier. Les notes les plus récentes ont le plus de poids, et un point réglé par la suite n’est plus présenté comme étant en suspens.

Les notes et les messages de l’[Historique](history.md) sont également pris en compte. Le briefing peut donc inclure des réunions antérieures à votre inscription.

Un briefing Travail ne lit aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Son texte reste privé : un transfert ne l’emporte jamais, et il ne peut pas être envoyé pour vérification. En l’absence de notes, ces sections ne s’affichent pas.

Le briefing s’appuie sur les informations déjà présentes dans votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte également la page d’accueil du site de l’entreprise.

The Machine effectue aussi une brève recherche sur le Web à partir du nom de la personne et de son entreprise. Elle utilise le fournisseur de recherche configuré dans OpenClaw ou, à défaut, votre compte ChatGPT ou Claude. Cette recherche consomme une petite partie de votre forfait. Si vous utilisez une clé API OpenAI ou un autre modèle sans fournisseur de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de son entreprise et son site Web sont envoyés pour la recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais rien ne vérifie les informations. Ouvrez-le avant de vous fier à son contenu. Le chat de la tâche affiche **A cherché sur le web**.

Une première réunion que vous avez acceptée peut donc avoir un briefing avant même que vous ayez échangé un mot : activité de l’entreprise, conséquences pour vous et, si ces informations sont disponibles, identité de la personne. Si vous ne disposez que de son prénom, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Lorsque l’option **Rechercher les contacts pro** est désactivée dans Paramètres, Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente donne lieu à un briefing uniquement si quelque chose s’est passé depuis la dernière fois : un message, des notes ou une promesse. Le briefing indique les nouveautés, pas le contenu du briefing précédent. Il arrive une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe ne donne lieu à un briefing que si les notes antérieures de la même série, ou du même titre avec au moins un participant commun, laissent un point à traiter : une action qui vous revient, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les actions qui incombent uniquement à vos collègues n’en déclenchent pas. The Machine ne recherche pas d’informations sur vos collègues. Le briefing arrive le matin de la réunion, si possible.

Si aucun élément utile n’est disponible, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez déclinées n’en donnent pas lieu. Une réunion déplacée conserve sa tâche, à la nouvelle date. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un briefing, les briefings des réunions à venir sont réécrits une fois avec les nouvelles informations. Leur titre, leurs sources et leur place dans votre liste restent inchangés. Un briefing que vous avez modifié, mis en attente ou fermé reste tel quel. C’est aussi le cas de celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**, accessible en un toucher depuis son chat.
