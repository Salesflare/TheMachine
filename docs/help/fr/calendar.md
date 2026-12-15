---
title: Agenda
area: calendar
summary: La semaine à venir au même endroit : réunions, tâches arrivées à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a3896a015dc23327
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches arrivées à échéance ce jour-là et les tâches en attente, le jour où elles reviennent,
- les suivis du travail que vous avez transféré,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) provenant des réservations et billets reçus par e-mail.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’on a partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ces événements ne créent jamais de tâche. Les événements d’une journée entière et ceux qui durent plusieurs jours s’affichent comme des événements d’une journée entière, pour chaque jour concerné. Dans Agenda, un voyage apparaît en premier pour chacun de ses jours. Dans les vues Semaine et Mois, il apparaît sous la forme d’une bande couvrant ces jours, comme « Voyage à Lisbonne ».

Un projet convenu ensemble donne lieu à une seule promesse, marquée « Avec » et le nom de l’autre personne. Une promesse au sujet d’une réunion avec cette personne le même jour apparaît sur la ligne de cette réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche encore à faire affiche son état : **Préparation prête**, **En préparation** ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son traitement l’a trouvée terminée, ne s’affiche pas comme **Échéance**.

## Vue Agenda, Semaine ou Mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut, ou choisissez **Afficher les jours précédents**, pour voir les jours précédents. L’affichage remonte jusqu’à une semaine avant la connexion de votre agenda, avec une ligne en haut qui indique à partir de quel jour. Une fois votre [historique](history.md) importé, il remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, trois jours s’affichent.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent. Touchez un jour pour voir sa liste.

**Aujourd’hui**, ‹ et › en haut permettent de passer d’une semaine ou d’un mois à l’autre. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte, tout en restant lisibles. Les autres sont regroupés sous la forme **+N**. Sélectionnez-les pour ouvrir ce jour dans la vue Agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de sa tâche, la promesse, le voyage ou l’événement, ou la réunion. Une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou une réunion avec des invités, affiche ses détails : quand, où et qui. Les personnes connues de votre Graph, ainsi que les organisations et projets associés à la réunion, sont des liens vers leurs pages. Si une invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou son adresse à défaut.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite permet de l’ouvrir dans l’application correspondante. La consultation ne modifie rien.

Une salle de réunion réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion s’affiche sous le nom de son service, comme Zoom, Google Meet ou Teams, ou sous la forme **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chaque fichier est un lien vers son emplacement. Votre Machine ne conserve que son titre et le lien, jamais le fichier.

## Voyages et événements

Quand une réservation de vol, d’hôtel, de maison de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive dans votre messagerie, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, depuis n’importe laquelle de vos boîtes mail : le train jusqu’à l’aéroport, les vols, la voiture, le séjour et le retour. Les réservations sont regroupées si leurs dates se chevauchent ou si l’une commence à la fin de l’autre.

Le voyage s’affiche sous la forme d’une bande couvrant ses jours. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets de concert, de match, de festival ou de conférence créent un événement, un par manifestation, avec son lieu, le code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est marqué Travail, sinon Personnel. Les billets pour une activité pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et votre hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Si un voyage ne comprend aucun hébergement, rien n’est indiqué au sujet des nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si une tâche a été créée à partir de l’e-mail, pour payer les billets par exemple, **Ouvrir la tâche** l’affiche.
- Une réservation modifiée met à jour sa ligne, et une réservation annulée est supprimée. Lorsque toutes les réservations sont annulées, le voyage ou l’événement est également supprimé.
- Une réservation pour quelqu’un d’autre, comme le vol d’un collègue qu’on vous a transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour les autres, comme un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois l’historique importé.

## Notes et transcription de réunion

Les détails d’une réunion comprennent deux parties. **Notes** contient le résumé : décisions et actions à entreprendre. **Transcription** reprend mot pour mot ce qui a été dit. Elle est repliée au départ, avec sa durée. **Afficher** permet de l’ouvrir.

Si elles ne se chargent pas, un nouvel essai est automatiquement lancé pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Chaque partie dispose de ses propres commandes **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans celle-ci. Pour une réunion que vous pouvez modifier, la commande **Notes** sous son formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription. Elles portent la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **Depuis Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont présentes, les deux s’affichent.

Des notes peuvent aussi être ajoutées à l’événement de la réunion dans l’agenda, après le début de la réunion, ou envoyées par e-mail par Zoom ou Gemini. Après la réunion, The Machine ne crée des tâches à partir de ces notes que pour les prochaines étapes clairement définies. Si les mêmes notes arrivent de deux façons, elles ne créent qu’une seule tâche, dont la source est la réunion : « Source : notes de » la réunion.

Les promesses faites pour vous pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux types d’engagements font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais travaillé qui affirme que vous avez accepté du travail gratuit, une baisse de prix ou un paiement, et une demande d’envoyer des éléments à une adresse que vous n’avez jamais utilisée.

Lorsque les notes ou la transcription d’une réunion arrivent, The Machine rédige ses propres notes automatiquement, marquées **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un bref résumé, les décisions et les actions à entreprendre avec les personnes responsables, dans la langue de la réunion, ainsi qu’une ou deux sections adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, elle lit la transcription ou, à défaut, les notes de l’application, les personnes invitées telles qu’elles figurent dans votre Graph, les réunions précédentes avec ces personnes et les promesses en cours.

Les noms mal reconnus dans la transcription sont écrits comme ils apparaissent dans votre Graph. En cas de doute, elle le précise : « Dentrion (probablement Deltrian) ». Les personnes non identifiées ne reçoivent un nom que si leur identité est claire. Le poste ou l’organisation d’une personne mentionné pendant la réunion s’affiche sous **Personnes**, et votre Graph l’enregistre.

**Vérifié par rapport au diaporama** répertorie les chiffres, noms ou faits mentionnés pendant la réunion qui sont contredits par un fichier partagé. La vérification porte sur les fichiers envoyés par e-mail aux invités autour de la réunion et sur vos propres documents pertinents provenant de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les noms des fichiers vérifiés sont indiqués.

Cette opération est effectuée une fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, vous pouvez choisir **Réessayer**.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple : « ajoute cette transcription à la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée dans Transcription, un résumé dans Notes. Une réunion qui en contient affiche **Notes** ou **Transcription** dans Agenda.

The Machine lit les deux pour repérer les suivis de la réunion. Ils sont marqués Travail ou Personnel, comme la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion sont accessibles partout où vous la trouvez : sur une chronologie, dans une recherche de messages ou comme source d’une tâche. **Invitation d’origine** dans le menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre dans un écran distinct. **Retour** en haut à gauche, ou le bouton Retour de votre téléphone, vous ramène à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un (sur téléphone, il se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et une heure. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

**Lieu** suggère des endroits au fur et à mesure de votre saisie : d’abord ceux que vous avez déjà utilisés et vos organisations, puis des adresses fournies par [OpenStreetMap](https://www.openstreetmap.org), un service de cartographie gratuit. Seuls les mots que vous saisissez sont envoyés pour trouver des suggestions. Choisissez-en une ou gardez votre propre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes qui recevront une invitation sont listées au-dessus du bouton, qui indique leur nombre : **Ajouter et inviter 2 personnes**. Google envoie les invitations lorsque vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Les changements sont indiqués précisément et ne sont effectués que si vous choisissez **Ajouter**, **Enregistrer** ou **Supprimer**.

Aucune réunion pour le moment ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre Connexions. Connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche au sujet de l’événement le plus récent. Elle peut rédiger un court message pour le déplacer ou proposer de le refuser. Rien n’est envoyé avant votre approbation.

Un événement qui en chevauche plusieurs ne crée qu’une seule tâche, à son sujet. Un nouveau chevauchement s’y ajoute tant que la tâche est ouverte. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié par la suite peut la faire réapparaître.

Les événements d’une journée entière, les événements marqués comme libres et les événements provisoires ne sont jamais pris en compte. Chaque conflit n’est signalé qu’une fois. Les lieux de travail, les plages de concentration et les périodes d’absence de Google ne sont pas pris en compte non plus. Il en va de même pour un bloc que vous avez créé et qui contient d’autres réunions, comme une journée au bureau : seules les réunions qu’il contient peuvent créer un conflit. Un bloc sans autre personne ni réunion, comme un vol, peut quand même entrer en conflit avec un événement auquel d’autres personnes participent.

Une tâche Travail indique seulement qu’il y a un conflit, afin que votre équipe ne voie jamais l’événement personnel. Vous seul voyez les événements qui se chevauchent : les deux premiers, puis le nombre d’autres événements concernés. Une tâche sur laquelle vous n’avez rien fait se ferme automatiquement si son conflit est lié à une autre tâche ou s’il n’y avait finalement pas de conflit.

## Préparez vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer la réunion**. Elle contient un bref dossier préparatoire :

- **Qui :** leur identité selon votre Graph, ainsi que des informations sur leur parcours, si elles sont connues.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si c’est pertinent pour la réunion.
- **Jusqu’ici :** les sujets abordés, les demandes et les propositions, ainsi que leur état d’avancement. Après la réunion, ces messages deviennent les sources de la tâche.
- **Déjà convenu :**, **Depuis modifié :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes, chaque ligne indiquant la réunion ou le message dont elle provient.
- **Promesses en cours :** ce que vous ou les autres devez encore faire, d’après les promesses enregistrées sur votre Machine.
- **Questions en suspens :** les questions qui attendent encore une réponse.
- **À décider ou à apporter :** les décisions à prendre ou les éléments à apporter, ainsi que les sujets qui les intéresseront probablement.

La tâche apparaît le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Elle est là pour être consultée : choisissez **Fait** lorsque vous l’avez lue. Une promesse ou une question qui nécessite une action fait l’objet de sa propre tâche.

Posez vos questions sur la réunion dans son chat ou ajoutez ce que vous savez : The Machine vous répond ou intègre votre note au dossier préparatoire, par exemple sous **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis un dossier préparatoire.

Les réunions précédentes sont prises en compte dès qu’une personne extérieure y a participé, quel que soit leur titre ou l’adresse utilisée par cette personne. The Machine lit les notes enregistrées sur votre Machine : les vôtres, celles de votre application de réunion ou celles qu’elle vous a envoyées par e-mail. À défaut, elle utilise la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes comptent davantage, et un sujet réglé par la suite n’est plus indiqué comme étant en suspens.

Les notes et les messages de l’[Historique](history.md) sont aussi pris en compte. Le dossier préparatoire peut donc inclure des réunions qui ont eu lieu avant votre arrivée.

Un dossier préparatoire professionnel ne consulte aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Son contenu reste privé : un transfert ne l’emporte pas avec lui et il ne peut pas être envoyé pour vérification. En l’absence de notes, ces sections ne s’affichent pas.

Le dossier utilise les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site Web de l’entreprise.

Il effectue également une recherche rapide sur le Web concernant le nom de la personne et son entreprise. Il utilise le fournisseur de recherche configuré dans OpenClaw ou, à défaut, votre propre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous utilisez une clé API OpenAI ou un autre modèle sans fournisseur, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de l’entreprise et son site Web sont transmis au moteur de recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle fournit le lien sans qu’aucune vérification ne soit faite : ouvrez-le avant de vous fier aux informations qu’il contient. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut faire l’objet d’un dossier préparatoire avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce que cela signifie pour vous et, si l’information est connue, l’identité de la personne. Si vous n’avez que son prénom, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Si l’option **Rechercher les contacts pro** est désactivée dans Paramètres, Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente ne donne lieu à un dossier que s’il y a eu du nouveau depuis la dernière fois : un message, des notes ou une promesse. Le dossier indique les nouveautés, pas le contenu du dossier précédent. Il apparaît une fois la réunion précédente terminée, pour un maximum de deux réunions récurrentes par jour.

Une réunion avec votre seule équipe ne donne lieu à un dossier que si les notes précédentes de la même série, ou du même titre avec au moins une personne en commun, contiennent un élément qui vous concerne : une action que vous devez accomplir, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les actions qui ne concernent que des collègues ne sont pas prises en compte. The Machine ne recherche pas d’informations sur vos collègues. Si possible, le dossier arrive le matin même de la réunion.

S’il n’y a rien d’utile à signaler, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez refusées ne donnent lieu à aucune tâche. Une réunion déplacée conserve sa tâche, à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu du dossier, les dossiers des réunions à venir qui sont encore ouverts sont rédigés à nouveau, une seule fois, selon le nouveau contenu. Leur titre, leurs sources et leur place dans votre liste ne changent pas. Un dossier que vous avez modifié, mis en attente ou fermé reste inchangé. Il en va de même pour un dossier associé à une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**. Touchez-la une fois pour ouvrir son chat.
