---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a4eab43b6e90404d
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches arrivant à échéance ce jour-là et les tâches en attente le jour de leur retour,
- les suivis des tâches que vous avez transférées,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) issus des réservations et billets reçus par e-mail.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ces événements ne créent jamais de tâche. Les événements sur une journée entière ou plusieurs jours s’affichent comme événements sur une journée entière, pour chaque jour concerné. Dans Agenda, un voyage apparaît en premier chaque jour. Dans les vues Semaine et Mois, il s’affiche sous la forme d’une seule bande sur les jours concernés, par exemple « Voyage à Lisbonne ».

Un projet élaboré à plusieurs constitue une seule promesse, indiquée par « Avec » et le nom de l’autre personne. Une promesse concernant une réunion prévue ce jour-là avec la même personne s’affiche sur la ligne de cette réunion.

**En retard** s’affiche en premier. Une réunion associée à une tâche en cours affiche son état : **Préparation prête**, **En préparation** ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a trouvée terminée, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou sélectionnez **Afficher les jours précédents**) pour voir les jours précédents. La vue remonte jusqu’à une semaine avant la connexion de votre agenda. Une ligne en haut indique à partir de quel jour elle commence. Une fois votre [historique](history.md) chargé, elle remonte environ un an en arrière.
- **Semaine** affiche une grille du lundi au dimanche. Sur un téléphone, elle affiche trois jours.
- **Mois** affiche le mois entier. Sur un ordinateur, jusqu’à trois éléments s’affichent par jour. Sur un téléphone, des points s’affichent. Touchez un jour pour voir sa liste.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de passer d’une semaine ou d’un mois à l’autre. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte et restent lisibles. Les autres sont regroupés sous **+N**. Sélectionnez cette indication pour ouvrir la journée dans l’agenda.

## Ouvrir un élément

Sélectionnez une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : date, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, sont des liens vers leur page. **Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) permet de l’ouvrir dans le service correspondant. La consultation ne modifie rien.

Une salle de réunion réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion affiche le nom du service, comme Zoom, Google Meet ou Teams, ou **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**, chacun avec un lien vers son emplacement. Votre Machine conserve uniquement le titre et le lien, jamais le fichier.

## Voyages et événements

Quand une réservation de vol, d’hôtel, de logement de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking d’aéroport arrive dans vos e-mails, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quelle que soit la boîte mail concernée : le train jusqu’à l’aéroport, les vols, la voiture, le logement et le trajet retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage s’affiche sous la forme d’une bande sur les jours concernés. Ouvrez-le pour consulter chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets de concert, de match, de festival ou de conférence créent un événement distinct, avec son lieu, son code de réservation, votre siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un billet réservé depuis votre boîte mail professionnelle est classé dans Travail, sinon dans Personnel. Les billets pour un événement ayant lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits** ou aucune réservation entre l’aéroport et votre hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Si le voyage ne comprend aucun hébergement, rien n’est indiqué concernant les nuits.

- Chaque ligne indique l’origine de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a généré une tâche, par exemple pour payer les billets, sélectionnez **Ouvrir la tâche** pour l’afficher.
- Une réservation modifiée met à jour sa ligne, et une réservation annulée disparaît. Quand toutes les réservations sont annulées, le voyage ou l’événement disparaît aussi.
- Une réservation au nom d’une autre personne, comme le vol d’un collègue dont l’e-mail vous a été transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour les autres, comme un e-mail transféré ou provenant d’un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend lorsque vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois l’historique chargé.

## Notes et transcription de réunion

Les détails d’une réunion comportent deux parties. **Notes** est le résumé : décisions et actions à effectuer. **Transcription** reprend les échanges mot pour mot. Elle est d’abord repliée et indique sa durée. Sélectionnez **Afficher** pour la développer.

Si elles ne se chargent pas, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, sélectionnez **Réessayer**.

Les notes et la transcription ont chacune leurs commandes **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** au format Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu de l’une reste séparé de celui de l’autre. Pour une réunion que vous pouvez modifier, sélectionnez **Notes** sous le formulaire pour les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) ou [Notion](notion.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont présentes, elles s’affichent toutes les deux.

Des notes peuvent aussi être ajoutées à l’événement de calendrier de la réunion, après son début, ou envoyées par e-mail depuis Zoom ou Gemini. Une fois la réunion terminée, The Machine crée des tâches à partir de ces notes uniquement si elles indiquent clairement des actions à effectuer. Si les mêmes notes sont reçues de deux façons, une seule tâche est créée, associée à la réunion comme source : « Source : notes de » la réunion.

Une réunion avec une transcription mais sans notes propose **Générer les notes**. The Machine rédige les notes à partir de la transcription : un bref résumé, les décisions et les actions à effectuer, dans la langue de la réunion.

Le message **Rédaction des notes…** s’affiche. La rédaction continue même si vous fermez la réunion. Pour une longue réunion, cela peut prendre quelques minutes et utilise votre propre modèle. Les notes portent la mention **Rédigé par The Machine** et ne remplacent jamais celles que vous avez ajoutées.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple « ajoute cette transcription à la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée dans Transcription, un résumé dans Notes. Dans l’agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour préparer le suivi de la réunion. Celui-ci est classé dans Travail ou Personnel, comme la réunion, et n’est transmis à votre équipe que si la réunion l’est aussi.

Une réunion s’ouvre avec ces détails, quel que soit l’endroit où vous la trouvez : sur une chronologie, dans une recherche de messages ou comme source d’une tâche. **Invitation d’origine**, en bas, affiche l’invitation telle qu’elle a été reçue.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un (sur un téléphone, l’option se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et une heure. Sélectionnez un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

**Lieu** suggère des endroits au fil de votre saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses provenant d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez une suggestion ou conservez votre propre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise aussi leur nombre : **Ajouter et inviter 2 personnes**. Google envoie les invitations lorsque vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Elle indique exactement ce qui va changer. Seule votre sélection de **Ajouter**, **Enregistrer** ou **Supprimer** applique la modification.

Vous n’avez pas encore de réunions ? Sans agenda connecté, **Connecter votre agenda** ouvre les Connexions. Connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche concernant celui des deux événements qui a été ajouté le plus récemment. Elle peut rédiger un bref message pour proposer de le déplacer ou suggérer de le refuser. Rien n’est envoyé tant que vous ne l’avez pas approuvé.

Un événement qui en chevauche plusieurs ne crée qu’une seule tâche, à son sujet. Un nouveau conflit s’ajoute à cette tâche tant qu’elle est ouverte. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié par la suite la fait réapparaître.

Les événements sur une journée entière, libres ou provisoires ne sont jamais pris en compte, et chaque conflit ne s’affiche qu’une fois. Les lieux de travail, les périodes de concentration et les absences du bureau de Google ne sont pas pris en compte non plus. Il en va de même pour vos propres blocs contenant d’autres réunions, comme une journée au bureau : seules les réunions qui s’y trouvent peuvent créer un conflit. Un bloc sans autre participant ni réunion, comme un vol, crée tout de même un conflit avec un événement auquel d’autres personnes participent.

Une tâche Travail indique seulement qu’il y a un conflit. Votre équipe ne voit donc jamais l’événement personnel. Vous seule voyez ce avec quoi il entre en conflit : les deux premiers événements, puis le nombre d’autres événements concernés. Une tâche à laquelle vous n’avez pas donné suite se ferme automatiquement si son conflit est lié à une autre tâche ou s’il n’y a finalement pas eu de conflit.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Il s’agit d’un bref compte rendu préparatoire :

- **Qui :** qui sont ces personnes, d’après votre Graph, avec des informations sur leur parcours lorsqu’elles sont disponibles.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, lorsque ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les demandes et les propositions, ainsi que l’état d’avancement. Après la réunion, ces messages deviennent les sources de la tâche.
- **Déjà convenu :**, **Changements depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes, chaque ligne indiquant la réunion ou le message dont elle provient.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées sur votre Machine.
- **Questions en suspens :** les questions qui n’ont pas encore reçu de réponse.
- **À décider ou à apporter :** les sujets à régler ou les éléments à apporter, ainsi que les points qui les intéresseront probablement.

La tâche est créée le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Elle est destinée à être consultée : elle passe à **Fait** une fois lue. Les promesses ou questions qui nécessitent une action ont leur propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez les informations dont vous disposez. The Machine vous répond ou intègre votre note au compte rendu préparatoire, par exemple dans **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis un compte rendu préparatoire.

Les réunions précédentes sont prises en compte si une personne extérieure y participait également, quels que soient leur titre et l’adresse utilisée. The Machine lit les notes disponibles sur votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle lit la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont le plus de poids, et un point réglé depuis n’est plus indiqué comme étant en suspens.

Les notes et les messages de l’[Historique](history.md) sont aussi pris en compte. Le compte rendu préparatoire peut ainsi tenir compte des réunions qui ont eu lieu avant que vous commenciez à utiliser The Machine.

Un compte rendu préparatoire professionnel ne lit aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Il reste privé : un transfert ne l’emporte jamais avec lui et il ne peut pas être envoyé pour relecture. Sans notes, ces lignes ne s’affichent pas.

Il utilise les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne travaillant dans une entreprise, il consulte aussi la page d’accueil du site de cette entreprise.

Il effectue également une brève recherche sur le Web à partir du nom de la personne et de son entreprise. Il utilise le fournisseur de recherche configuré dans OpenClaw ou, à défaut, votre propre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous utilisez une clé d’API OpenAI ou un autre modèle sans fournisseur de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de son entreprise et le site Web sont transmis au moteur de recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle choisit le lien et rien ne le vérifie : ouvrez-le avant de vous fier aux informations affichées. Le chat de la tâche indique **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut faire l’objet d’un compte rendu préparatoire avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce que cela signifie pour vous et, si l’information est disponible, l’identité de la personne. Si vous ne disposez que de son prénom, les résultats de recherche ne sont conservés que s’ils correspondent à une seule personne. Lorsque **Rechercher les contacts pro** est désactivé dans Paramètres, Sécurité, aucune recherche de contact ni recherche Web n’est effectuée.

Une réunion récurrente ne génère un compte rendu préparatoire que si quelque chose s’est passé depuis la dernière fois : un message, des notes ou une promesse. Il indique les nouveautés, pas le contenu du compte rendu précédent. Il est créé une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe fait l’objet d’un compte rendu préparatoire uniquement si les notes de réunions précédentes de la même série (ou portant le même titre, avec au moins une personne en commun) indiquent qu’un point vous concerne : une action qui vous revient, une question qui vous est posée, une décision à prendre ou une promesse que vous avez faite. Les actions dues uniquement par des collègues ne génèrent rien. The Machine ne recherche pas d’informations sur vos collègues. Le compte rendu arrive le matin de la réunion, si possible.

S’il n’y a rien d’utile à indiquer, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez refusées n’en génèrent pas. Si une réunion est déplacée, sa tâche est conservée à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un compte rendu préparatoire, les comptes rendus des réunions encore à venir sont réécrits une fois pour intégrer les nouvelles informations. Leur titre, leurs sources et leur place dans votre liste restent inchangés. Un compte rendu que vous avez modifié, mis en attente ou fermé reste tel quel, tout comme celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**. Vous pouvez accéder à son chat en un seul toucher.
