---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7f64182a89928d0b
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches à échéance ce jour-là et les tâches en attente, le jour où elles reviennent,
- les suivis du travail que vous avez transféré,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) trouvés dans les e-mails de réservation et de billets.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’on a partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ils ne donnent jamais lieu à une tâche. Les événements d’une journée entière et ceux qui durent plusieurs jours sont affichés comme des événements d’une journée entière, pour chaque jour concerné. Dans l’Agenda, un voyage apparaît en premier pour chacun de ses jours. Dans les vues Semaine et Mois, il apparaît sous forme d’une bande sur toute sa durée, par exemple « Voyage à Lisbonne ».

Un projet établi ensemble compte comme une seule promesse, indiquée par « Avec » et son nom. Une promesse concernant une réunion prévue ce jour-là avec la même personne s’affiche sur la ligne de cette réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche ouverte affiche son état : **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution a montré qu’elle était faite, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque jour. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut, ou sélectionnez **Afficher les jours précédents**, pour voir les jours précédents. L’affichage remonte jusqu’à une semaine avant la connexion de votre agenda, et une ligne en haut indique la date de début. Une fois votre [historique](history.md) chargé, il remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, trois jours s’affichent.
- **Mois** affiche tout le mois. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent : touchez un jour pour afficher sa liste.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu au même moment s’affichent côte à côte, tout en restant lisibles. Les autres apparaissent sous la forme **+N**. Sélectionnez cette indication pour ouvrir le jour dans l’Agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou avec des invités, les détails s’affichent : quand et où elle a lieu, et qui y participe. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, sont des liens vers leur page. Si l’invitation ne donne pas le nom d’une personne, elle apparaît sous le nom que votre Graph lui connaît, ou sous son adresse si aucun nom n’est connu.

Pour une réunion associée à une tâche, sélectionnez la ligne pour ouvrir la réunion et son libellé (**Tâche**, **Préparation prête**) pour ouvrir la tâche. Sur téléphone, ouvrez la réunion et touchez la tâche sous **Tâche**.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite ouvre la réunion dans l’application correspondante. La consulter ne change rien.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Le lien d’une réunion s’affiche sous le nom du service, comme Zoom, Google Meet ou Teams, ou sous **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**, chacun sous forme de lien vers son emplacement. Votre Machine ne garde que leur titre et leur lien, jamais le fichier.

## Voyages et événements

Lorsqu’une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive dans vos e-mails, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, à partir de toutes vos boîtes mail : le train jusqu’à l’aéroport, les vols, la voiture, l’hébergement et le trajet retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage s’affiche sous forme d’une bande sur toute sa durée. Ouvrez-le pour voir chaque réservation dans l’ordre, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets de concert, de match, de festival ou de conférence créent un événement, un par événement, avec le lieu, le code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un billet réservé depuis votre boîte mail professionnelle est classé dans Travail, sinon dans Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et l’hôtel. Ces lignes sont en grisé et portent la mention **Aucune réservation**. Si aucun hébergement n’est prévu pendant le voyage, seule la mention **Aucun hébergement trouvé dans vos e-mails** s’affiche sur sa page, car vous séjournez peut-être chez des amis.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si un e-mail a créé une tâche, par exemple pour payer les billets, **Ouvrir la tâche** l’affiche.
- Une réservation modifiée met à jour sa ligne. Une réservation annulée disparaît. Lorsque toutes les réservations sont annulées, le voyage ou l’événement disparaît aussi.
- Un remboursement en retard donne lieu à sa propre tâche. Si elle indique le code de réservation d’un élément du voyage, **Ouvrir la tâche** s’affiche sur cette ligne.
- Les réservations pour quelqu’un d’autre, par exemple le vol d’un collègue qui vous a été transféré, ne figurent pas dans vos voyages.

### Votre prochain voyage au-dessus de vos tâches

À partir d’une semaine avant le voyage et jusqu’à sa fin, une ligne s’affiche au-dessus de vos tâches : les dates du voyage, puis le vol, le train, le bus ou le ferry d’aujourd’hui ou de demain, avec son horaire et votre siège. Si un e-mail modifie un horaire, la ligne affiche le nouvel horaire et l’ancien pendant deux jours.

Si certaines nuits sont réservées et d’autres non, la ligne apparaît deux semaines à l’avance et indique le nombre de nuits concernées, par exemple **1 nuit sans hébergement**. La bande du voyage dans l’Agenda indique aussi ce nombre.

Touchez la ligne pour ouvrir le voyage. **×** la masque pour ce voyage sur tous vos appareils. Ce n’est pas une tâche et aucune notification n’est envoyée. Sur une Machine que vous hébergez vous-même, `trip_line` dans `config.json` active cette option.

### Lecture des réservations

La plupart des confirmations contiennent les détails dans un format que votre Machine peut lire sans IA. Pour les autres, par exemple un e-mail transféré ou provenant d’un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois cet historique chargé.

## Notes et transcription de réunion

Les détails d’une réunion comportent deux parties. **Notes** contient le résumé, les décisions et les actions à suivre. **Transcription** reprend mot pour mot ce qui a été dit. Elle est d’abord repliée et indique sa durée. Sélectionnez **Afficher** pour l’ouvrir.

Si leur chargement échoue, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Chaque partie dispose de ses propres options **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans cette partie. Pour une réunion que vous pouvez modifier, l’option **Notes** sous son formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, les notes du service s’affichent dans Notes et sa transcription dans Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **De Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont disponibles, les deux s’affichent.

Des notes peuvent aussi être ajoutées à l’événement de calendrier de la réunion après son début, ou envoyées par e-mail par Zoom ou Gemini. Après la réunion, The Machine n’en crée des tâches que pour les prochaines étapes clairement définies. Si les mêmes notes arrivent par deux moyens, une seule tâche est créée et la réunion en est la source : « Source : notes de » la réunion.

Les promesses faites en votre nom pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux situations font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais échangé affirme que vous avez accepté du travail gratuit, une baisse de prix ou un paiement, ou demande d’envoyer des éléments à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion arrivent, The Machine rédige ses propres notes automatiquement, sous la mention **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles contiennent un bref résumé, les décisions et les actions à suivre avec la personne chargée de chacune, dans la langue de la réunion, ainsi qu’une ou deux sections adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, The Machine lit la transcription, ou à défaut les notes de l’application, les personnes invitées telles que votre Graph les connaît, les réunions précédentes avec elles et les promesses en cours.

Les noms mal compris dans la transcription sont écrits comme votre Graph les connaît. En cas d’incertitude, cela est indiqué : « Dentrion (probablement Deltrian) ». Les personnes dont le nom n’est pas connu ne reçoivent un nom que si leur identité est claire. Le poste ou l’organisation d’une personne mentionnés pendant la réunion s’affichent sous **Personnes**, et votre Graph les mémorise.

**Vérifié par rapport au diaporama** répertorie les nombres, les noms ou les faits mentionnés pendant la réunion qui diffèrent d’un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la réunion ainsi que vos documents pertinents, dans [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont indiqués.

Cette opération est exécutée une fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans les limites de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, l’option **Réessayer** s’affiche.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple « ajoute cette transcription à la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée dans Transcription, un résumé dans Notes. Dans l’Agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour trouver les suivis de la réunion. Ils sont classés dans Travail ou Personnel comme la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion sont accessibles partout où elle apparaît : sur une chronologie, dans une recherche de messages ou comme source d’une tâche. **Invitation d’origine** dans le menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre dans un écran dédié : touchez **Retour** en haut à gauche ou le bouton Retour de votre téléphone pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un (sur téléphone, cette option se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et un horaire. Cliquez sur un événement sans invités dans cet agenda pour le modifier, ou sélectionnez **Supprimer** pour le supprimer (touchez deux fois).

**Lieu** suggère des endroits au fur et à mesure de la saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez un lieu ou gardez votre propre texte.

Avec une Machine hébergée par vos soins, vous pouvez aussi choisir votre propre service de recherche d’adresses Photon ou le désactiver : `place_search` dans `config.json`.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2**. Google envoie les invitations lorsque vous appuyez sur le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Les changements sont détaillés et ne sont appliqués que si vous sélectionnez **Ajouter**, **Enregistrer** ou **Supprimer**. Dans votre propre agenda Google, vous pouvez aussi [inviter des personnes](google-calendar.md#invite-people-from-a-to-do) depuis une tâche.

Vous n’avez encore aucune réunion ? Sans agenda connecté, **Connecter votre agenda** ouvre les Connexions : connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec un autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou l’inverse, The Machine crée une tâche pour le plus récent des deux. Elle peut rédiger un court message pour le déplacer ou proposer de le décliner. Rien n’est envoyé avant votre approbation.

Un événement qui en chevauche plusieurs donne lieu à une seule tâche, à son sujet. Un nouveau chevauchement y est ajouté tant que la tâche est ouverte. Une fois terminée ou écartée, seule une réunion créée ou modifiée plus tard la fait réapparaître.

Les événements d’une journée entière, marqués comme libres ou provisoires ne sont jamais pris en compte, et chaque conflit n’est signalé qu’une fois. Les lieux de travail, périodes de concentration et absences du bureau définis dans Google ne sont pas pris en compte non plus. Les blocs que vous avez créés et qui contiennent d’autres réunions, comme une journée au bureau, ne le sont pas non plus : seules les réunions qu’ils contiennent peuvent créer un conflit. Un bloc sans autre participant ni réunion, comme un vol, peut toutefois entrer en conflit avec un événement auquel d’autres personnes participent.

Une tâche professionnelle signale seulement la présence d’un conflit, pour que votre équipe ne voie jamais l’événement personnel. Vous seule voyez les événements concernés : les deux premiers, puis le nombre d’autres événements. Une tâche à laquelle vous n’avez pas donné suite se ferme automatiquement si le conflit correspond à une autre tâche ou n’en était finalement pas un.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Il s’agit d’un bref dossier :

- **Qui :** qui sont ces personnes, d’après votre Graph, avec des informations sur leur parcours si elles sont connues.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si ces renseignements sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les questions et les offres, ainsi que leur état d’avancement. Après la réunion, ces messages deviennent les sources de la tâche.
- **Déjà convenu :**, **Depuis, les changements :** et **Encore à faire :** les suites des réunions précédentes avec les mêmes personnes, chaque ligne indiquant la réunion ou le message d’origine.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées sur votre Machine.
- **Questions en suspens :** les questions qui n’ont pas encore de réponse.
- **À décider ou à apporter :** les points à régler ou les éléments à apporter, et ce qui devrait les intéresser.

Si de nouveaux messages concernant la réunion arrivent ensuite, leur contenu s’affiche en premier sous **Depuis, les changements :** et le reste du dossier est conservé.

Le dossier arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est là pour être consulté : marquez-le **Fait** après l’avoir lu. Une promesse ou une question qui nécessite une action donne lieu à sa propre tâche.

Posez vos questions sur la réunion dans son chat, ou ajoutez ce que vous savez. The Machine répond ou intègre votre note au dossier, par exemple dans **À décider ou à apporter**, et en tient compte. Aucun message n’est envoyé depuis un dossier.

Les réunions précédentes sont prises en compte si elles ont au moins une personne extérieure en commun, quel que soit leur intitulé ou l’adresse utilisée. The Machine lit les notes conservées par votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle lit la transcription ou les notes de l’événement de calendrier. Les plus récentes ont davantage de poids, et un point réglé depuis n’est pas indiqué comme étant encore en suspens.

Les notes et les messages de l’[Historique](history.md) sont aussi pris en compte. Le dossier peut donc inclure des réunions antérieures à votre arrivée.

Un dossier professionnel ne lit aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Vous pouvez le consulter sur un écran partagé. Les e-mails de votre boîte professionnelle qui n’ont donné lieu qu’à des tâches personnelles en sont donc exclus, par exemple une question sur les photos d’une fête. Le dossier reste privé : un transfert ne l’emporte jamais, et il ne peut pas être envoyé pour examen. Sans notes, ces lignes n’apparaissent pas.

Le dossier utilise les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site de l’entreprise.

The Machine effectue aussi une recherche rapide sur le nom de la personne et celui de l’entreprise. Elle utilise votre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous avez configuré un fournisseur de recherche dans OpenClaw, elle l’utilise. Si vous utilisez une clé API OpenAI ou un autre modèle sans fournisseur de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de l’entreprise et son site web sont transmis à la recherche, jamais vos messages. Les résultats incluent un lien et sont réutilisés pendant 30 jours. Avec ChatGPT, le modèle choisit le lien et rien ne le vérifie : ouvrez-le avant de vous fier à son contenu. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut avoir un dossier avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce que cela signifie pour vous et, si l’information est disponible, l’identité des personnes. Si seul un prénom est connu, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Si l’option **Rechercher les contacts pro** est désactivée (Paramètres, Sécurité), aucune recherche de contacts ou sur le web n’est effectuée.

Une réunion récurrente ne donne lieu à un dossier que s’il y a du nouveau depuis la fois précédente : un message, des notes ou une promesse. Le dossier présente les nouveautés, pas le contenu du précédent. Il arrive une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe ne donne lieu à un dossier que si les notes précédentes de la même série, ou du même intitulé avec au moins une personne en commun, contiennent un point qui vous concerne : une action que vous devez effectuer, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les actions dont seuls vos collègues sont responsables ne donnent pas lieu à un dossier. The Machine ne recherche pas d’informations sur vos collègues. Quand c’est possible, le dossier arrive le matin de la réunion.

S’il n’y a rien d’utile à indiquer, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez déclinées n’en donnent pas lieu. Si l’horaire d’une réunion change, sa tâche est conservée à la nouvelle heure. Une tâche écartée ne réapparaît pas et celle d’une réunion annulée se ferme automatiquement.

Lorsqu’une mise à jour change le contenu d’un dossier, les dossiers ouverts des réunions à venir sont réécrits une fois, avec les nouvelles informations. Leur titre, leurs sources et leur place dans votre liste restent inchangés. Un dossier que vous avez modifié, mis en attente ou fermé reste tel quel. C’est aussi le cas d’un dossier associé à une réunion qui commence dans les prochaines minutes.

Dans les détails de la réunion, sa tâche s’affiche sous **Tâche**. Touchez-la une fois pour ouvrir son chat.
