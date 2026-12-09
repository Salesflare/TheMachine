---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: fb0b3b6b5cf171be
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions de vos agendas connectés,
- les tâches à échéance ce jour-là et les tâches en attente le jour où elles reviennent,
- les suivis des tâches que vous avez transférées,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) issus des réservations et billets reçus par e-mail.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ces événements ne créent jamais de tâche. Les événements sur toute la journée et ceux qui durent plusieurs jours s’affichent comme des événements sur toute la journée, pour chacun des jours concernés. Dans Agenda, un voyage apparaît en premier chaque jour qu’il couvre. Dans les vues Semaine et Mois, une seule bande s’étend sur ces jours, par exemple « Voyage à Lisbonne ».

Un projet élaboré ensemble constitue une seule promesse, marquée « Avec » et le nom de la personne. Une promesse concernant une réunion prévue ce jour-là avec cette même personne apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Une réunion associée à une tâche encore à faire affiche son état : **Préparation prête**, **En préparation** ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a marquée comme faite, ne s’affiche pas dans **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut pour les jours précédents. Vous pouvez aussi sélectionner **Afficher les jours précédents**. L’affichage remonte jusqu’à la semaine précédant la connexion de votre agenda, avec une ligne en haut qui indique à partir de quel jour. Une fois l’[historique](history.md) chargé, l’affichage remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, elle affiche trois jours.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent, et touchez-en un pour afficher la liste de la journée.

**Aujourd’hui**, ‹ et › en haut permettent de passer d’une semaine ou d’un mois à l’autre. La vue sélectionnée est mémorisée sur cet appareil.

Dans la grille hebdomadaire, les événements qui ont lieu à la même heure s’affichent côte à côte, tout en restant lisibles. Les autres s’affichent sous la forme **+N**. Sélectionnez-les pour ouvrir cette journée dans l’agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage, l’événement ou la réunion. Une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou une réunion avec des invités, affiche ses détails : date et heure, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, renvoient vers leur page. Une personne dont l’invitation ne donne pas le nom s’affiche sous le nom que votre Graph lui attribue, ou sous son adresse si aucun nom n’est disponible.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**), dans le menu **⋮** en haut à droite, ouvre l’événement dans l’application correspondante. Le fait de le consulter ne modifie rien.

Une salle de réunion réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion indique le service utilisé, par exemple Zoom, Google Meet ou Teams, ou **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**, chacun avec un lien vers son emplacement. Votre Machine ne conserve que le titre et le lien, jamais le fichier.

## Voyages et événements

Lorsqu’une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive dans votre boîte mail, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet, quelle que soit la boîte mail concernée, sont regroupées dans un voyage : le train jusqu’à l’aéroport, les vols, la voiture, l’hébergement et le trajet de retour. Les réservations sont regroupées si leurs dates se chevauchent ou si l’une commence là où l’autre se termine.

Le voyage s’affiche sous la forme d’une bande qui couvre les jours concernés. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets de concert, de match, de festival ou de conférence créent un événement, un par événement, avec son lieu, son code de réservation, votre siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un billet réservé depuis votre boîte mail professionnelle est classé Travail, sinon il est classé Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés à ce voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation pour aller de l’aéroport à votre hôtel. Ces lignes sont en grisé et accompagnées de la mention **Aucune réservation**. Un voyage sans aucun hébergement n’indique rien concernant les nuitées.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a créé une tâche, par exemple pour payer les billets, **Ouvrir la tâche** permet de l’afficher.
- Une réservation modifiée met à jour sa ligne, et une réservation annulée disparaît. Lorsque toutes les réservations sont annulées, le voyage ou l’événement disparaît aussi.
- Une réservation pour quelqu’un d’autre, comme le vol d’un collègue qu’on vous a transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations présentent leurs détails dans un format que votre Machine peut lire sans IA. Pour celles qui ne le permettent pas, comme un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois cet historique chargé.

## Notes de réunion et transcription

Les détails d’une réunion comportent deux parties. **Notes** est le résumé : décisions et tâches à effectuer. **Transcription** reprend mot pour mot ce qui a été dit. Elle est d’abord repliée, avec sa durée. Sélectionnez **Afficher** pour l’ouvrir.

Si le contenu ne se charge pas, un nouvel essai est lancé automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Vous pouvez utiliser **Ajouter des notes** ou **Ajouter une transcription** séparément pour chacune des deux parties, ainsi que **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans cette partie. Pour une réunion que vous pouvez modifier, sélectionnez **Notes** sous le formulaire pour les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) ou [Notion](notion.md) est connecté, ses notes s’affichent sous Notes et sa transcription sous Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont disponibles, les deux s’affichent.

Des notes peuvent aussi être ajoutées à l’événement de la réunion dans l’agenda, une fois la réunion commencée, ou vous être envoyées par e-mail par Zoom ou Gemini. Une fois la réunion terminée, The Machine n’en tire des tâches que si les prochaines étapes sont claires. Si les mêmes notes arrivent par deux moyens, une seule tâche est créée, avec la réunion comme source : « Source : notes de » la réunion.

Une réunion avec une transcription mais sans notes affiche **Générer les notes**. The Machine rédige les notes à partir de la transcription : un résumé court, les décisions et les tâches à effectuer, dans la langue de la réunion.

Le message **Rédaction des notes…** s’affiche et la rédaction continue même si vous fermez la réunion. Le traitement d’une longue transcription prend quelques minutes et utilise votre propre modèle. Les notes portent la mention **Rédigé par The Machine** et ne remplacent jamais les notes que vous avez ajoutées.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple « ajoute cette transcription aux notes de la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée sous Transcription et un résumé sous Notes. Dans l’agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine consulte les deux pour trouver les suivis de la réunion. Ils sont classés Travail ou Personnel comme la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Une réunion s’ouvre avec ces détails, où que vous la trouviez : sur une chronologie, dans les résultats d’une recherche de messages ou comme source d’une tâche. **Invitation d’origine**, dans le menu **⋮** en haut à droite, affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre dans un écran séparé. Touchez **Retour** en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre agenda Google personnel ici. Outlook et les autres agendas s’affichent en lecture seule. **Nouvel événement** en ajoute un (sur téléphone, l’option se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et un horaire. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

**Lieu** suggère des endroits au fur et à mesure de votre saisie : d’abord ceux que vous avez utilisés et ceux de vos organisations, puis des adresses d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez un lieu ou gardez votre propre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option n’est disponible que dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2 personnes**. Google envoie les invitations quand vous touchez le bouton, pas avant. Sans invités, personne n’est invité ni ne reçoit de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Elle indique précisément ce qui va changer. Seule votre action sur **Ajouter**, **Enregistrer** ou **Supprimer** applique la modification.

Vous n’avez pas encore de réunions ? Sans agenda connecté, **Connecter votre agenda** ouvre les Connexions, où vous pouvez connecter [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Chevauchements avec votre autre agenda

Quand une réunion professionnelle chevauche un événement de votre agenda personnel, ou l’inverse, The Machine crée une tâche concernant le plus récent des deux. Elle peut rédiger une courte note pour proposer de le déplacer ou vous proposer de le refuser. Rien n’est envoyé avant votre approbation.

Un événement qui chevauche plusieurs autres événements crée une seule tâche, qui le concerne. Tout nouveau chevauchement s’y ajoute tant que la tâche est ouverte. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié par la suite la fait réapparaître.

Les événements sur toute la journée, libres ou provisoires ne sont jamais pris en compte, et chaque conflit ne remonte qu’une fois. Les lieux de travail, les périodes de concentration et les absences de Google ne sont pas pris en compte non plus. Les blocs que vous avez créés et qui regroupent d’autres réunions, comme une journée au bureau, ne le sont pas non plus : seules les réunions qu’ils contiennent peuvent créer un conflit. Un bloc sans autres participants et sans réunion, comme un vol, peut tout de même créer un conflit avec un événement qui a d’autres participants.

Une tâche professionnelle indique seulement qu’il y a un conflit, pour que votre équipe ne voie jamais l’événement personnel. Vous seul voyez les événements concernés : les deux premiers, puis le nombre d’autres événements. Une tâche à laquelle vous n’avez pas donné suite se ferme automatiquement si son conflit concerne une autre tâche ou s’il n’y avait finalement aucun conflit.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer la réunion**. Elle contient un bref compte rendu :

- **Qui :** qui sont ces personnes, d’après votre Graph, avec des informations sur leur parcours si elles sont disponibles.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les demandes et les propositions, ainsi que leur état d’avancement. Ces messages deviennent les sources de la tâche après la réunion.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les éléments des réunions précédentes avec les mêmes personnes. Chaque ligne indique la réunion ou le message concerné.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses sur votre Machine.
- **Questions en suspens :** ce qui n’a pas encore reçu de réponse.
- **À décider ou à apporter :** ce qu’il faut trancher ou apporter, ainsi que les sujets qui les intéressent probablement.

Le compte rendu arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est destiné à être lu. Il passe à l’état **Fait** une fois que vous l’avez lu. Les promesses et les questions qui nécessitent une action ont leur propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez les informations dont vous disposez. The Machine vous répond ou intègre votre note au compte rendu, par exemple sous **À décider ou à apporter**, et en tient compte par la suite. Aucun message n’est envoyé depuis un compte rendu.

Les réunions précédentes sont prises en compte si elles incluent une personne extérieure, quel que soit leur nom ou l’adresse utilisée par cette personne. The Machine consulte les notes disponibles sur votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. Si aucune n’est disponible, elle consulte la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont plus de poids, et un point réglé depuis n’est plus indiqué comme étant en suspens.

Les notes et les messages de l’[Historique](history.md) sont également pris en compte. Le compte rendu peut ainsi s’appuyer sur les réunions qui ont eu lieu avant que vous commenciez à utiliser le service.

Un compte rendu professionnel ne consulte pas les notes personnelles ni le contenu d’une autre Machine. Son texte reste privé : un transfert ne l’emporte jamais, et il ne peut pas être envoyé pour validation. Sans notes, ces sections ne s’affichent pas.

Le compte rendu utilise les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site Web de l’entreprise.

Il effectue également une brève recherche sur le Web au sujet de la personne et de son entreprise. Il utilise le fournisseur de recherche configuré dans OpenClaw ou, à défaut, votre compte ChatGPT ou Claude. Cette dernière option utilise une petite partie de votre forfait. Si vous avez une clé API OpenAI ou un autre modèle, mais aucun fournisseur de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de son entreprise et le site Web sont transmis au moteur de recherche, jamais vos messages. Les résultats s’accompagnent d’un lien et sont réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien sans en vérifier le contenu : ouvrez-le avant de vous fier aux informations affichées. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut faire l’objet d’un compte rendu avant même que vous ayez échangé un mot : l’activité de leur entreprise, ce que cela signifie pour vous et, si l’information est disponible, qui sont ces personnes. Si seul un prénom est indiqué, les résultats de recherche ne sont conservés que s’ils renvoient à une seule personne. Si **Rechercher les contacts pro** est désactivé (Paramètres, Sécurité), aucune recherche ni consultation n’est effectuée.

Une réunion récurrente ne fait l’objet d’un compte rendu que s’il y a du nouveau depuis la dernière fois : un message, des notes ou une promesse. Le compte rendu indique ce qui a changé, pas ce que disait le précédent. Il arrive une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe fait l’objet d’un compte rendu uniquement si les notes précédentes de la même série, ou du même titre avec au moins une personne en commun, vous concernent encore : une tâche personnelle à faire, une question qui vous est destinée, une décision à prendre ou une promesse que vous avez faite. Les tâches qui ne concernent que vos collègues ne donnent pas lieu à un compte rendu. The Machine ne recherche pas d’informations sur vos collègues. Le compte rendu arrive si possible le matin même de la réunion.

Si aucun élément utile n’est disponible, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez refusées ne donnent pas lieu à un compte rendu. Une réunion déplacée conserve sa tâche, à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un compte rendu, les comptes rendus ouverts des réunions à venir sont réécrits une seule fois avec les nouvelles informations. Leur titre, leurs sources et leur position dans votre liste restent inchangés. Un compte rendu que vous avez modifié, mis en attente ou fermé reste tel quel. C’est aussi le cas de celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**. Touchez-la une fois pour ouvrir son chat.
