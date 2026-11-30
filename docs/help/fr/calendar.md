---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 907fe573ce632e69
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches à échéance ce jour-là, et les tâches en attente le jour où elles reviennent,
- les points de suivi sur le travail que vous avez transféré,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) issus des réservations et billets reçus par e-mail.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’on a partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ces événements ne génèrent jamais de tâche. Les événements d’une journée entière ou de plusieurs jours s’affichent comme des événements d’une journée entière, pour chacun des jours concernés. Dans Agenda, un voyage apparaît en premier pour chacun de ses jours. Dans Semaine et Mois, il s’affiche sous forme de bande sur toute sa durée, par exemple « Voyage à Lisbonne ».

Un projet élaboré à plusieurs correspond à une seule promesse, indiquée par « Avec » et le nom de l’autre personne. Une promesse liée à une réunion du jour avec cette même personne apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche en cours affiche son état : **Préparation prête**, **En préparation** ou **Tâche**. Une tâche qui semble terminée (vous y avez déjà répondu ou son exécution l’a trouvée terminée) ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou touchez **Afficher les jours précédents**) pour voir les jours précédents. Il remonte jusqu’à une semaine avant la connexion de votre agenda, avec une ligne en haut indiquant le premier jour affiché. Une fois son [historique](history.md) importé, il remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur un téléphone, elle affiche trois jours.
- **Mois** affiche le mois entier. Sur un ordinateur, jusqu’à trois événements s’affichent par jour. Sur un téléphone, des points apparaissent. Touchez un jour pour afficher sa liste d’événements.

**Aujourd’hui**, ‹ et › en haut vous permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille hebdomadaire, les événements qui ont lieu en même temps s’affichent côte à côte, tout en restant lisibles. Les autres sont regroupés sous **+N**. Touchez ce bouton pour ouvrir la journée dans l’agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle de quelqu’un d’autre ou celle avec des invités, les détails s’affichent : date et heure, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, sont des liens vers leur page. **Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) permet de l’ouvrir dans l’application correspondante. La consultation n’entraîne aucune modification.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Le lien d’une réunion s’affiche avec le nom de son service, comme Zoom, Google Meet ou Teams, ou sous la forme **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chacun renvoie vers son emplacement. Votre Machine conserve uniquement le titre et le lien, jamais le fichier.

## Voyages et événements

Lorsqu’une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive dans vos e-mails, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quelle que soit la boîte mail concernée : le train jusqu’à l’aéroport, les vols, la voiture, l’hébergement et le trajet du retour. Les réservations sont regroupées si leurs dates se chevauchent ou si l’une commence là où l’autre se termine.

Le voyage s’affiche sous forme de bande sur toute sa durée. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et le numéro de siège.

Les billets de concert, de match, de festival ou de conférence créent un événement, un par événement, avec son lieu, son code de réservation, le numéro de siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est classé Travail, sinon il est classé Personnel. Les billets pour un événement pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine signale ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et votre hôtel. Ces lignes sont en grisé et portent la mention **Aucune réservation**. Un voyage sans aucun hébergement ne signale rien à propos des nuitées.

- Chaque ligne indique l’origine de la réservation, par exemple **Depuis Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a généré une tâche, par exemple pour payer les billets, **Ouvrir la tâche** permet de l’afficher.
- Une réservation modifiée met à jour sa ligne. Une réservation annulée disparaît. Lorsque toutes les réservations sont annulées, le voyage ou l’événement disparaît également.
- Une réservation pour quelqu’un d’autre, comme le vol d’un collègue qui vous a été transféré, ne figure pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour celles qui n’en contiennent pas, par exemple un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit les e-mails en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois cet historique importé.

## Notes de réunion et transcription

Les détails d’une réunion se composent de deux parties. **Notes** est le résumé : décisions et tâches à effectuer. **Transcription** reprend mot pour mot les échanges. Elle est d’abord repliée et sa durée est indiquée. **Afficher** permet de l’ouvrir.

Si le chargement échoue, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Les notes et la transcription ont chacune leurs propres options **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu de l’une reste séparé de celui de l’autre. Pour une réunion modifiable, ouvrez les notes avec **Notes**, sous son formulaire.

Si [Zoom](zoom.md), [Google Meet](google-meet.md) ou [Granola](granola.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription, avec la mention **De Zoom**, **De Google Meet** ou **Depuis Granola**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux versions sont disponibles, elles s’affichent toutes les deux.

Des notes peuvent aussi être ajoutées à l’événement de calendrier de la réunion, après son début, ou envoyées par e-mail par Zoom ou Gemini. Après la réunion, The Machine n’en tire des tâches que pour les prochaines étapes clairement définies. Si les mêmes notes arrivent par deux canaux, elles ne créent qu’une tâche, dont la source est la réunion : « Source : notes de » la réunion.

Une réunion avec une transcription, mais sans notes, propose l’option **Générer les notes**. The Machine rédige les notes à partir de la transcription : un bref résumé, les décisions et les tâches à effectuer avec les personnes responsables, dans la langue de la réunion.

Le message **Rédaction des notes…** s’affiche et la rédaction continue même si vous fermez la réunion. Une longue transcription peut prendre quelques minutes et utilise votre propre modèle. Les notes portent la mention **Rédigé par The Machine** et ne remplacent jamais celles que vous avez ajoutées.

The Machine peut aussi ajouter des notes. Demandez-le dans une tâche, par exemple : « Ajoute cette transcription à la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée à Transcription, un résumé à Notes. Dans Agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour trouver les actions de suivi de la réunion. Elles sont classées Travail ou Personnel, comme la réunion, et ne sont transmises à votre équipe que si la réunion l’est aussi.

Les détails de la réunion sont accessibles partout où vous la trouvez : sur une chronologie, dans les résultats d’une recherche de messages ou comme source d’une tâche. **Invitation d’origine**, en bas, affiche l’invitation telle qu’elle a été reçue.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un (sur un téléphone, l’option se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et une heure. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

**Lieu** suggère des adresses au fil de votre saisie : d’abord celles que vous avez déjà utilisées et celles de vos organisations, puis celles d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez une suggestion ou conservez votre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2**. Google envoie les invitations lorsque vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un ramassage. Le détail des changements s’affiche. Seule votre action **Ajouter**, **Enregistrer** ou **Supprimer** les applique.

Aucune réunion pour le moment ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre Connexions. Connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou l’inverse, The Machine crée une tâche concernant celui des deux événements qui a été ajouté le plus récemment. Elle peut rédiger un court message pour proposer de le déplacer, ou suggérer de le décliner. Rien n’est envoyé avant votre approbation.

Un événement qui en chevauche plusieurs ne crée qu’une tâche, à son sujet. Tout nouveau conflit s’y ajoute tant que la tâche est en cours. Une fois la tâche terminée ou écartée, seul un événement ajouté ou modifié par la suite peut en créer une nouvelle.

Les événements d’une journée entière, indiqués comme disponibles ou provisoires ne sont jamais pris en compte, et chaque conflit n’est signalé qu’une fois. Les lieux de travail, les plages de concentration et les absences du bureau indiqués dans Google ne sont pas pris en compte non plus. Il en va de même pour une plage réservée par vos soins à d’autres réunions, comme une journée au bureau : seules les réunions qu’elle contient peuvent entrer en conflit. Une plage sans autre participant ni réunion, comme un vol, entre tout de même en conflit avec un événement auquel d’autres personnes participent.

Une tâche professionnelle signale seulement qu’il y a un conflit, afin que votre équipe ne voie jamais l’événement personnel. Vous seul voyez ce qui entre en conflit : les deux premiers événements, puis le nombre d’événements supplémentaires. Une tâche à laquelle vous n’avez rien fait se ferme automatiquement si son conflit concerne une autre tâche ou n’en était finalement pas un.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Elle contient un bref dossier :

- **Qui :** qui sont ces personnes, d’après votre Graph, avec des informations sur leur parcours lorsqu’elles sont disponibles.
- **Organisation :** ce que fait leur entreprise, pour qui et à quel prix, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les questions posées et les offres faites, ainsi que leur état d’avancement. Ces messages deviennent les sources de la tâche après la réunion.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes, chaque ligne renvoyant à la réunion ou au message correspondant.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées sur votre Machine.
- **Questions en suspens :** les questions qui attendent encore une réponse.
- **À décider ou à apporter :** les points à trancher ou les éléments à apporter, ainsi que les sujets qui leur importent probablement.

La tâche arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Elle sert à être consultée : elle passe à **Fait** lorsque vous l’avez lue. Les promesses ou les questions qu’elle contient et qui nécessitent une action font l’objet de leur propre tâche.

Posez vos questions sur la réunion dans son chat, ou ajoutez les informations dont vous disposez : The Machine vous répond ou les intègre au dossier, par exemple dans **À décider ou à apporter**, et en tient compte pour la suite. Rien n’est envoyé depuis un dossier de préparation.

Les réunions précédentes sont prises en compte dès qu’une personne extérieure y a participé, quel que soit leur intitulé et l’adresse e-mail utilisée. The Machine lit les notes conservées sur votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle consulte la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont plus de poids, et un point réglé depuis n’est pas signalé comme étant encore en suspens.

Les notes et les messages de l’[Historique](history.md) sont aussi pris en compte. Le dossier peut ainsi inclure des réunions antérieures à votre prise en main de The Machine.

Un dossier professionnel ne consulte pas les notes personnelles ni aucun contenu provenant de la Machine d’une autre personne. Son contenu reste avec vous : un transfert ne l’emporte jamais, et il ne peut pas être envoyé pour vérification. En l’absence de notes, les sections correspondantes ne s’affichent pas.

The Machine utilise les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne d’une entreprise, elle consulte aussi la page d’accueil du site de cette entreprise.

Elle effectue également une recherche rapide sur le Web concernant le nom de cette personne et son entreprise. Elle utilise le service de recherche configuré dans OpenClaw ou, à défaut, votre compte ChatGPT ou Claude, ce qui consomme un peu de votre forfait. Sans clé d’API OpenAI ou autre modèle, et sans service de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche via votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de son entreprise et le site Web de celle-ci sont envoyés au service de recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais rien ne le vérifie : ouvrez-le avant de vous fier aux informations qu’il contient. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut avoir son dossier avant même que vous ayez échangé un mot : ce que fait l’entreprise, ce que cela signifie pour vous et, si l’information est disponible, qui est la personne. Si vous ne connaissez que son prénom, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Si l’option **Rechercher les contacts pro** est désactivée dans Paramètres, sous Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente ne génère un dossier que s’il y a du nouveau depuis la dernière fois : un message, des notes ou une promesse. Le dossier indique les nouveautés, pas le contenu du dossier précédent. Il arrive une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe ne génère un dossier que si les notes précédentes de la même série (ou du même intitulé, avec au moins une personne en commun) contiennent un point qui vous concerne : une action que vous devez faire, une question qui vous est adressée, une décision qu’il reste à prendre ou une promesse que vous avez faite. Les actions qui incombent uniquement à des collègues ne génèrent pas de dossier. The Machine ne recherche pas d’informations sur vos collègues. Le dossier arrive le matin de la réunion, lorsque c’est possible.

S’il n’y a rien d’utile à signaler, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez déclinées n’en génèrent pas. Si une réunion est déplacée, sa tâche est conservée et mise à jour avec le nouvel horaire. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un dossier, les dossiers ouverts des réunions à venir sont rédigés à nouveau une seule fois, avec les nouvelles informations. Leur titre, leurs sources et leur emplacement dans votre liste restent inchangés. Un dossier que vous avez modifié, mis en attente ou fermé reste tel quel. Il en va de même pour celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**. Touchez-la pour ouvrir son chat.
