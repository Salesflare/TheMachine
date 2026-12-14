---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 1d7cb1717eb3c888
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches à échéance ce jour-là et les tâches en attente qui reviennent ce jour-là,
- les suivis du travail que vous avez transféré,
- les promesses assorties d’une date,
- les [voyages et événements](calendar.md#trips-and-events) de vos réservations et billets reçus par e-mail.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Dans un agenda qu’une personne a partagé avec vous, ses événements s’affichent en grisé avec son prénom. Ils ne donnent jamais lieu à une tâche. Les événements sur une journée entière ou sur plusieurs jours s’affichent comme des événements sur toute la journée, pour chaque jour concerné. Dans Agenda, un voyage apparaît en premier pour chacun de ses jours. Dans les vues Semaine et Mois, il s’affiche sous la forme d’une seule bande couvrant ses jours, par exemple « Voyage à Lisbonne ».

Un projet élaboré à deux donne lieu à une seule promesse, indiquée par « Avec » et le nom de l’autre personne. Une promesse concernant une réunion avec cette même personne le jour même apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche encore à faire affiche son état : **Préparation prête**, **En préparation** ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a marquée comme terminée, ne s’affiche pas comme **Échéance**.

## Vue Agenda, semaine ou mois

- **Agenda** affiche chaque jour. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut, ou sélectionnez **Afficher les jours précédents**, pour voir les jours précédents. La vue remonte jusqu’à une semaine avant la connexion de votre agenda, et une ligne en haut indique à partir de quel jour. Une fois votre [historique](history.md) importé, elle remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur un téléphone, elle affiche trois jours.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent, et une pression affiche la liste des événements du jour.

**Aujourd’hui**, ‹ et › en haut permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte, tout en restant lisibles. Les autres sont regroupés sous **+N**. Sélectionnez cette indication pour ouvrir la journée dans la vue Agenda.

## Ouvrir un élément

Sélectionnez une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : quand et où elle a lieu, et qui y participe. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, sont des liens vers leurs pages. Si l’invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou à défaut son adresse.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite ouvre la réunion dans l’application correspondante. La consultation ne modifie rien.

Une salle de réunion réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion s’affiche sous le nom du service, comme Zoom, Google Meet ou Teams, ou sous **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chacun est un lien vers son emplacement. Votre Machine ne conserve que le titre et le lien, jamais le fichier.

## Voyages et événements

Quand une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking d’aéroport arrive dans votre boîte mail, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quelle que soit la boîte mail concernée : le train jusqu’à l’aéroport, les vols, la voiture, le séjour et le trajet du retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage s’affiche sous la forme d’une bande couvrant ses jours. Ouvrez-le pour voir les réservations dans l’ordre chronologique, avec leurs horaires, leur adresse, leur code de réservation et le numéro de siège.

Les billets de concert, de match, de festival ou de conférence créent un événement, un par événement, avec son lieu, le code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte professionnelle est classé Travail, sinon il est classé Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et votre hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Si un voyage ne comporte aucun hébergement, aucune information sur le nombre de nuits ne s’affiche.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si une tâche a été créée à partir de l’e-mail, par exemple pour payer les billets, **Ouvrir la tâche** l’affiche.
- Une réservation modifiée met à jour sa ligne. Une réservation annulée est supprimée. Lorsque toutes les réservations sont annulées, le voyage ou l’événement est également supprimé.
- Une réservation pour quelqu’un d’autre, par exemple le vol d’un collègue dont l’e-mail vous a été transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour les autres, par exemple un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques messages à la fois, et attend si vous approchez de votre limite d’utilisation. Une fois votre [historique](history.md) importé, les e-mails de réservation de l’année conservée par votre Machine sont lus en arrière-plan.

## Notes de réunion et transcription

Les détails d’une réunion comportent deux parties. **Notes** contient le résumé : décisions et actions à suivre. **Transcription** reprend mot pour mot ce qui a été dit. Elle est repliée au départ, avec sa durée. Sélectionnez **Afficher** pour l’ouvrir.

Si le chargement échoue, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, sélectionnez **Réessayer**.

Les notes et la transcription ont chacune leurs propres commandes **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (sélectionnez deux fois). Le contenu de l’une reste dans celle-ci. Pour une réunion que vous pouvez modifier, **Notes** sous le formulaire permet de les ouvrir.

Si vous avez connecté [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) ou [Notion](notion.md), les notes de ce service s’affichent sous Notes et sa transcription sous Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont disponibles, les deux s’affichent.

Des notes peuvent aussi être ajoutées à l’événement de calendrier de la réunion elle-même, après son début, ou envoyées par e-mail par Zoom ou Gemini. Une fois la réunion terminée, The Machine crée des tâches à partir de ces notes uniquement lorsqu’elles indiquent clairement les prochaines étapes. Si les mêmes notes arrivent de deux façons, elles ne créent qu’une seule tâche, dont la réunion est la source : « Source : notes de la réunion ».

Les promesses faites en votre nom lors d’une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux situations font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais échangé qui dit que vous avez accepté du travail gratuit, une remise ou un paiement, et une demande d’envoyer des éléments à une adresse que vous n’avez jamais utilisée.

Une réunion avec transcription, mais sans notes, propose **Générer les notes**. The Machine les rédige à partir de la transcription : un court résumé, les décisions et les actions à suivre, avec le nom des personnes concernées, dans la langue de la réunion.

Le message **Rédaction des notes…** s’affiche, et la rédaction continue même si vous fermez la réunion. Pour une longue réunion, cela peut prendre quelques minutes et utilise votre propre modèle. Les notes portent la mention **Rédigé par The Machine** et ne remplacent jamais celles que vous avez ajoutées.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple : « Ajoute cette transcription à la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée sous Transcription et un résumé sous Notes. Dans l’agenda, les réunions qui en contiennent affichent la mention **Notes** ou **Transcription**.

The Machine lit les deux pour repérer les suivis de la réunion. Ils sont classés Travail ou Personnel comme la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Une réunion s’ouvre avec ces détails, quel que soit l’endroit où vous la trouvez : dans une chronologie, dans une recherche de messages ou comme source d’une tâche. **Invitation d’origine** dans le menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre sur un écran distinct. Sélectionnez **Retour** en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier ici votre propre agenda Google. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** en ajoute un (sur téléphone, sélectionnez **+** dans la barre supérieure) : choisissez l’agenda, un titre et un horaire. Sélectionnez un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (sélectionnez deux fois).

**Lieu** suggère des endroits au fil de la saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses de [OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots saisis sont envoyés pour la recherche. Sélectionnez une suggestion ou gardez votre propre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou toute adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les destinataires de l’invitation sont indiqués au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2 personnes**. Google envoie les invitations lorsque vous sélectionnez le bouton, pas avant. Sans invités, personne n’est invité ni averti d’une modification.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Les changements sont indiqués précisément et ne sont appliqués que si vous sélectionnez **Ajouter**, **Enregistrer** ou **Supprimer**.

Vous n’avez pas encore de réunions ? Si vous n’avez pas d’agenda, **Connecter votre agenda** ouvre les Connexions. Vous pouvez connecter [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Chevauchements avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche au sujet de l’événement le plus récent. Elle peut rédiger un court message pour le déplacer ou proposer de le refuser. Rien n’est envoyé avant votre approbation.

Un événement qui chevauche plusieurs autres ne donne lieu qu’à une tâche, à son sujet. Un nouveau chevauchement s’y ajoute tant que la tâche est ouverte. Une fois celle-ci terminée ou écartée, seul un événement créé ou modifié par la suite la fait réapparaître.

Les événements sur toute la journée, libres et provisoires ne sont jamais pris en compte, et chaque chevauchement n’est signalé qu’une fois. Les lieux de travail, les plages de concentration et les périodes d’absence de Google ne sont pas pris en compte non plus. Il en va de même pour vos propres plages qui regroupent d’autres réunions, comme une journée au bureau : seules les réunions qu’elles contiennent peuvent chevaucher un événement. Une plage sans autre participant ni réunion, comme un vol, chevauche tout de même un événement auquel d’autres personnes participent.

Une tâche Travail indique uniquement qu’il y a un conflit. Votre équipe ne voit donc jamais l’événement personnel. Vous seule voyez ce avec quoi il entre en conflit : les deux premiers éléments, puis le nombre d’autres éléments. Une tâche sur laquelle vous n’avez rien fait se ferme automatiquement si son chevauchement correspond à une autre tâche ou s’il n’y avait finalement aucun conflit.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche intitulée **Préparer la réunion**. Elle contient un bref dossier de préparation :

- **Qui :** leur identité, d’après votre Graph, et des éléments de leur parcours si ceux-ci sont connus.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets discutés, les demandes et les propositions, ainsi que leur état d’avancement. Après la réunion, ces messages sont les sources de la tâche.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes. Chaque ligne renvoie à la réunion ou au message correspondant.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées dans votre Machine.
- **Questions en suspens :** les questions qui n’ont pas encore de réponse.
- **À décider ou à apporter :** les points à régler ou les éléments à apporter, et ce qui devrait les intéresser.

Le dossier arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est à lire : la tâche passe à **Fait** une fois le dossier lu. Une promesse ou une question qui demande une action donne lieu à sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez les informations dont vous disposez. The Machine vous répond ou intègre votre note au dossier, par exemple dans **À décider ou à apporter**, et en tient compte par la suite. Rien n’est envoyé depuis un dossier de préparation.

Les réunions précédentes sont prises en compte si une personne extérieure y a participé et participe aussi à la réunion à venir, quel que soit le nom de la réunion ou l’adresse utilisée. The Machine lit les notes disponibles dans votre Machine : les vôtres, celles de votre application de réunion ou celles qu’elle vous a envoyées par e-mail. À défaut, elle consulte la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes comptent davantage, et un point réglé depuis n’est pas indiqué comme étant encore en suspens.

Les notes et les messages de [Historique](history.md) sont également pris en compte. Le dossier peut donc inclure des réunions qui ont eu lieu avant que vous commenciez à utiliser The Machine.

Un dossier professionnel ne consulte pas les notes personnelles ni les informations provenant de la Machine d’une autre personne. Son contenu reste privé : il n’est pas transmis lors d’un transfert et ne peut pas être envoyé pour vérification. Si aucune note n’est disponible, ces sections n’apparaissent pas.

Le dossier utilise les informations déjà présentes dans votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte également la page d’accueil du site Web de l’entreprise.

Il effectue aussi une brève recherche sur le Web à propos de leur nom et de leur entreprise. Il utilise le fournisseur de recherche configuré dans OpenClaw ou, à défaut, votre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous utilisez une clé API OpenAI ou un autre modèle et qu’aucun fournisseur n’est configuré, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls leur nom public, le nom de leur entreprise et son site Web sont transmis au moteur de recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais aucune vérification n’est effectuée : ouvrez-le avant de vous fier aux informations affichées. Le chat de la tâche indique **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut avoir son dossier de préparation avant même que vous ayez échangé un mot : l’activité de leur entreprise, ce que cela signifie pour vous et, si l’information est connue, leur identité. Si seul leur prénom est connu, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Si **Rechercher les contacts pro** est désactivé dans Paramètres, sous Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente n’a un dossier que s’il s’est passé quelque chose depuis la précédente : un message, des notes ou une promesse. Le dossier indique les nouveautés, pas le contenu du précédent. Il arrive après la fin de la réunion précédente, avec une limite de deux réunions récurrentes par jour.

Une réunion avec votre seule équipe n’a un dossier que si les notes précédentes de la même série (ou du même titre, avec au moins une personne en commun) font ressortir un point qui vous concerne : une action à faire, une question qui vous est destinée, une décision à prendre ou une promesse que vous avez faite. Les actions qui ne concernent que vos collègues ne donnent pas lieu à un dossier. The Machine ne recherche pas d’informations sur vos collègues. Dans la mesure du possible, le dossier arrive le matin de la réunion.

Si aucun élément utile n’est à signaler, aucune tâche n’est créée. Les réunions personnelles et les réunions refusées n’en donnent pas lieu non plus. Si une réunion est déplacée, sa tâche est conservée à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un dossier, les dossiers ouverts des réunions à venir sont rédigés une nouvelle fois, sous leur forme actualisée. Leur titre, leurs sources et leur place dans votre liste ne changent pas. Un dossier que vous avez modifié, mis en attente ou fermé reste tel quel, tout comme celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**, accessible en une sélection depuis son chat.
