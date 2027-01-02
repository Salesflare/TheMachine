---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py, machine/app/plan_todos.py, machine/app/plan_later.py, dashboard/todos-cal-edit.js, dashboard/calendar-conversations.js, machine/meetings/conversations.py
order: 1
translated: e84b8d21f2bf83d6
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches arrivant à échéance ce jour-là et les tâches en attente le jour où elles reviennent,
- les suivis des tâches que vous avez confiées à quelqu’un,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) trouvés dans les e-mails de réservation et de billets.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ils ne donnent jamais lieu à une tâche. Les événements sur une journée entière ou plusieurs jours s’affichent comme tels pour chaque journée concernée. Dans l’Agenda, un voyage apparaît en premier chaque jour. Dans les vues Semaine et Mois, il apparaît sous forme d’une seule bande sur toute sa durée, par exemple « Voyage à Lisbonne ».

Un projet élaboré à deux donne une seule promesse, indiquée par « Avec » et son nom. Une promesse liée à une réunion avec cette personne le même jour s’affiche sur la ligne de la réunion.

**En retard** apparaît en premier. Une réunion avec une tâche ouverte l’indique : **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son traitement l’a indiquée comme faite, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche les jours les uns après les autres. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou sélectionnez **Afficher les jours précédents**) pour voir les jours précédents. L’affichage remonte jusqu’à une semaine avant la connexion de votre agenda. Une ligne en haut indique la date de début. Une fois son [historique](history.md) chargé, il remonte à environ un an. Votre agenda est lu 30 jours à l’avance. Pour les jours suivants, l’agenda est lu quand vous les ouvrez, quelle que soit la vue. Si un agenda ne peut pas être lu à ce moment-là, son nom s’affiche avec **Réessayer**.
- **Semaine** affiche une grille du lundi au dimanche. Sur un téléphone, trois jours s’affichent.
- **Mois** affiche tout le mois. Sur un ordinateur, jusqu’à trois éléments s’affichent par jour. Sur un téléphone, des points s’affichent. Touchez un jour pour afficher sa liste.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte, tout en restant lisibles. Les autres apparaissent sous la forme **+N**. Sélectionnez-les pour ouvrir la journée dans l’Agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle de quelqu’un d’autre ou avec des invités, les détails s’affichent : quand, où et avec qui. Les personnes connues de votre Graph, ainsi que les organisations et projets associés à la réunion, renvoient vers leur page. Si l’invitation ne donne pas de nom à une personne, son nom dans votre Graph s’affiche, ou son adresse si aucun nom n’est connu.

Pour une réunion avec une tâche, la ligne ouvre la réunion et son libellé (**Tâche**, **Préparation prête**) ouvre la tâche. Sur un téléphone, ouvrez la réunion et touchez sa tâche sous **Tâche**.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite ouvre la réunion dans l’application correspondante. La consultation ne modifie rien.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Le lien d’une réunion affiche le nom du service, comme Zoom, Google Meet ou Teams, ou **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Calendar s’affichent sous **Fichiers**. Chacun renvoie vers son emplacement. Votre Machine conserve uniquement le titre et le lien, jamais le fichier.

## Voyages et événements

Quand une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture, de taxi ou de parking à l’aéroport arrive dans vos e-mails, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, depuis toutes vos boîtes mail : le train jusqu’à l’aéroport, les vols, la voiture, l’hébergement et le trajet du retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage apparaît sous forme d’une bande sur toute sa durée. Ouvrez-le pour afficher chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets pour un concert, un match, un festival ou une conférence créent un événement distinct, avec son lieu, son code de réservation, votre siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est classé dans Travail, sinon dans Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et l’hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Pour un voyage sans aucun hébergement, seule la mention **Aucun hébergement trouvé dans vos e-mails** s’affiche sur sa page, car vous séjournez peut-être chez des amis.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a créé une tâche, par exemple pour payer les billets, **Ouvrir la tâche** permet de l’afficher.
- Une réservation modifiée met à jour sa ligne, et une réservation annulée disparaît. Quand toutes les réservations sont annulées, le voyage ou l’événement disparaît aussi.
- Une réservation pour quelqu’un d’autre, par exemple le vol d’un collègue transféré dans vos e-mails, n’apparaît pas dans vos voyages.

### Votre prochain voyage au-dessus de vos tâches

Cette fonctionnalité est encore en test et désactivée. Sur une Machine que vous hébergez vous-même, `trip_line` dans `config.json` permet de l’activer.

À partir d’une semaine avant le début du voyage et jusqu’à sa fin, une ligne au-dessus de vos tâches l’affiche : ses dates, puis le vol, le train, le bus ou le ferry de demain ou d’aujourd’hui, avec l’horaire et le siège. Si un e-mail modifie un horaire, la ligne affiche le nouvel et l’ancien horaire pendant deux jours.

Si certaines nuits sont réservées et d’autres non, la ligne apparaît deux semaines à l’avance et indique le nombre de nuits concernées, par exemple **1 nuit sans hébergement**. La bande de l’Agenda affiche aussi ce nombre.

Quand cette ligne est activée, la page du voyage indique aussi les réservations annulées :

- Une réservation annulée reste sur la page, en grisé, avec la mention **Annulée : …**, tandis que le reste du voyage se poursuit.
- Un [remboursement](promises.md#refunds) promis pour une réservation apparaît sur sa ligne : sa date prévue, son retard ou sa réception. Un remboursement en retard donne lieu à une seule tâche, qui indique le voyage. **Ouvrir la tâche** permet de l’ouvrir.

Touchez la ligne pour ouvrir le voyage. **×** le masque pour ce voyage sur tous vos appareils. Cela ne crée pas de tâche et n’envoie jamais de notification.

### Comment les réservations sont traitées

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour celles qui n’en contiennent pas, comme un e-mail transféré ou provenant d’un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont également traités en arrière-plan une fois cet historique chargé.

## Notes et transcription de réunion

Les détails d’une réunion comportent deux parties. **Notes** contient le résumé, les décisions et les tâches à effectuer. **Transcription** reproduit mot pour mot ce qui a été dit. Elle est repliée au départ, avec sa durée. **Afficher** permet de l’ouvrir.

Si elles ne se chargent pas, l’application réessaie automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Chacune dispose de ses propres options **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans celle-ci. Pour une réunion que vous pouvez modifier, l’option **Notes** sous son formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, les notes du service apparaissent dans Notes et sa transcription dans Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **De Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté. Si les deux sont disponibles, les deux s’affichent.

Les notes peuvent aussi être ajoutées à l’événement de calendrier de la réunion, après son début, ou envoyées par e-mail depuis Zoom ou Gemini. Après la réunion, The Machine n’en crée des tâches que pour les prochaines étapes clairement définies. Si les mêmes notes arrivent par deux moyens, une seule tâche est créée, avec la réunion comme source : « Source : notes de la réunion ».

Les promesses faites pour vous pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux situations font l’objet d’une vérification : une personne avec qui vous n’avez jamais échangé affirme que vous avez accepté du travail gratuit, une baisse de prix ou un paiement ; ou quelqu’un vous demande d’envoyer des éléments à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion sont disponibles, The Machine rédige automatiquement ses propres notes, avec la mention **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un bref résumé, les décisions et les tâches à effectuer avec les responsables, dans la langue de la réunion, ainsi qu’une ou deux sections adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, The Machine lit la transcription (ou les notes de l’application, si elle n’est pas disponible), la liste des invités telle qu’elle apparaît dans votre Graph, les réunions précédentes avec ces personnes et les promesses en cours.

Les noms mal entendus dans la transcription sont écrits comme ils apparaissent dans votre Graph. En cas d’incertitude, The Machine le précise : « Dentrion (probablement Deltrian) ». Un nom n’est attribué à un intervenant non identifié que si son identité est claire. Le poste ou l’organisation d’une personne mentionné pendant la réunion s’affiche sous **Personnes**, et votre Graph en tient compte.

**Vérifié par rapport au diaporama** répertorie les nombres, noms ou faits mentionnés pendant la réunion qui contredisent un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la date de la réunion, ainsi que vos propres documents associés, dans [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont nommés.

Cette opération est effectuée une seule fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, l’option **Réessayer** apparaît.

Vous pouvez aussi demander à The Machine de les ajouter. Faites votre demande dans une tâche, par exemple « ajoute cette transcription à la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée dans Transcription, un résumé dans Notes. Dans l’Agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour repérer les suivis de la réunion. Ils sont classés dans Travail ou Personnel comme la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion sont accessibles partout où vous la trouvez : dans une chronologie, les résultats d’une recherche de messages ou comme source d’une tâche. **Invitation d’origine** dans le menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur un téléphone, elle s’ouvre dans un écran séparé. Touchez **Retour** en haut à gauche, ou le bouton Retour du téléphone, pour revenir à l’écran précédent.

### Conversations en dehors d’une réunion

Un enregistrement effectué avec votre montre, votre téléphone ou votre ordinateur qui ne correspond à aucune réunion s’affiche au jour et à l’heure où il a commencé, sous la forme d’une fine ligne grisée avec son titre. Il ne prend jamais la place d’un événement, ne vous indique jamais comme occupé et ne compte pas dans le nombre d’éléments de la journée. Rien ne s’affiche dans la grille du mois. Vous seul le voyez, même si vous partagez un agenda.

S’il y en a plus de trois dans une journée, ils sont regroupés sur une seule ligne, par exemple **12 conversations**. Sélectionnez-la pour les afficher une par une.

Sélectionnez un enregistrement pour ouvrir ses notes, avec la **Transcription** repliée en dessous. L’option **Supprimer** dans le menu **⋮** supprime les notes et la transcription, ainsi que tout ce qui les cite. Une confirmation s’affiche. Dans les résultats d’une recherche, un enregistrement s’ouvre de la même façon.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici uniquement si votre connexion autorise l’écriture. Les agendas configurés par The Machine sont en lecture seule. Vous devez alors modifier les événements dans Google Agenda. [Quelle connexion autorise l’écriture](google-calendar.md#what-it-can-do). Outlook et les autres agendas sont uniquement consultables.

Avec une connexion qui autorise l’écriture, **Nouvel événement** permet d’en créer un (sur un téléphone, touchez **+** dans la barre supérieure) : choisissez l’agenda, un titre et l’horaire. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

**Où** propose des lieux à mesure que vous saisissez du texte : ceux que vous avez déjà utilisés et vos organisations d’abord, puis des adresses provenant d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez un lieu ou gardez votre propre texte.

Avec une Machine hébergée par vos soins, vous pouvez aussi choisir votre propre service de recherche d’adresses Photon ou le désactiver : `place_search` dans `config.json`.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise leur nom ou leur nombre : **Ajouter et inviter Kim** ou **Ajouter et inviter 2**. Google envoie les invitations quand vous touchez le bouton, pas avant. Sans invités, personne n’est invité ni informé d’une modification.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’une prise en charge. Elle indique exactement ce qui va changer. Seule votre action **Ajouter**, **Enregistrer** ou **Supprimer** l’effectue. Dans votre propre agenda Google, vous pouvez aussi [inviter des personnes](google-calendar.md#invite-people-from-a-to-do) depuis une tâche.

Touchez **Modifier** pour changer d’abord le titre, le jour, l’heure, le lieu ou les notes. Pour un nouvel événement, vous pouvez aussi choisir l’agenda. Les informations affichées au moment où vous touchez le bouton sont celles qui seront ajoutées. Si vous indiquez une heure de début sans heure de fin, l’événement dure une heure. Si vous fermez sans l’ajouter, la tâche indique **Modifiée, non ajoutée**. Rouvrez-la pour retrouver vos modifications.

**Inviter** dans le même formulaire permet d’ajouter des personnes, comme sur la page Agenda : pour un nouvel événement et pour un événement que vous organisez et qui n’a pas encore d’invités. Touchez × pour retirer une personne. Si un agenda ne permet pas d’envoyer des invitations, un message vous l’indique et les personnes ne sont pas ajoutées.

Pour un événement Perso, l’option propose jusqu’à deux personnes que vous emmenez souvent, par exemple **Inviter Kim** : votre partenaire, si vous avez indiqué à votre Machine qui c’est, et la personne que vous avez le plus souvent invitée au cours de l’année écoulée. Rien n’est envoyé avant que vous touchiez **Ajouter à l’agenda** et invitiez Kim.

Vous n’avez pas encore de réunions ? Sans agenda connecté, **Connecter votre agenda** ouvre Connexions. Connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Jours d’école

Quand un e-mail de l’école, de la garderie, du club ou du camp indique qu’il n’y a pas classe, que l’établissement ferme plus tôt ou que votre enfant a une sortie, un match ou un spectacle, votre Machine peut noter la date. Elle lit aussi ce type d’e-mail lorsque votre partenaire vous le transfère. La date apparaît ici dans votre Agenda, avec un libellé comme « École fermée » ou « Sortie à la ferme Willow ». Votre récapitulatif du matin indique les dates d’aujourd’hui et de demain.

Une tâche est créée si un jour de fermeture tombe un jour où vous travaillez, ou si cette journée demande quelque chose : aller chercher votre enfant plus tôt, apporter, signer ou payer quelque chose. Elle arrive deux semaines à l’avance, une seule fois, et n’est pas créée si cet e-mail a déjà généré une autre tâche.

Une même date mentionnée dans plusieurs e-mails ne s’affiche qu’une fois. Si un e-mail ultérieur la modifie ou l’annule, votre Agenda est mis à jour et toute tâche sur laquelle vous n’avez rien fait est clôturée automatiquement. Si votre Machine connaît la classe de votre enfant, parce que vous le lui avez indiqué, elle ignore les autres classes. Sinon, le jour indique la classe mentionnée dans l’e-mail. Elle ne devine jamais de quel enfant il s’agit.

Sélectionnez un jour pour lire l’e-mail correspondant. Il est toujours classé dans Perso et n’est jamais partagé avec votre équipe. Ces jours ne sont jamais ajoutés automatiquement à votre agenda Google ou Outlook.

Cette fonctionnalité est encore en test et désactivée. Sur une Machine que vous hébergez vous-même, `school_days` dans `config.json` permet de l’activer. Au maximum cinq e-mails sont lus par jour, avec le [modèle](model.md) utilisé pour votre travail ou, avec l’IA incluse, avec son modèle plus puissant, jusqu’à 80 % de l’utilisation mensuelle. Elle ne fonctionne pas avec un petit modèle.

## Projets issus de vos chats

Cette fonctionnalité est encore en test et désactivée. Sur une Machine que vous hébergez vous-même, `chat_plans` dans `config.json` permet de l’activer.

Quand vous convenez avec quelqu’un dans un chat de faire quelque chose un jour donné, par exemple « samedi à 14 h chez nous » et « oui ! », votre Machine peut créer une tâche qui propose de l’ajouter à votre Google Agenda. Le jour est indiqué en toutes lettres, par exemple « mardi 12 janvier », à côté du message correspondant. **Ajouter à l’agenda** l’ajoute. Rien n’est ajouté avant que vous touchiez le bouton, et personne n’est invité à moins que vous l’ajoutiez sous **Inviter**.

Il faut une question de votre part ou de celle de l’autre personne, suivie d’un oui de l’autre, dans le même chat. Une réponse qui hésite, une plaisanterie ou un rendez-vous convenu entre d’autres personnes dans un groupe ne crée rien. Deux rendez-vous convenus dans un même chat créent deux tâches. Chaque rendez-vous n’est proposé qu’une fois, et ne l’est pas du tout s’il figure déjà dans un agenda. Si le rendez-vous est annulé ou déplacé, ou si vous l’ajoutez vous-même, la tâche est clôturée. Un événement que vous avez déjà ajouté reste dans votre agenda : modifiez-le directement dans celui-ci.

Si un message ultérieur indique ou modifie l’heure ou le lieu, la tâche ouverte est mise à jour. Une ligne précise alors ce qui a été dit, par exemple : « Sam : 13 h conviendrait ». Si l’autre personne l’a seulement proposé et que vous n’avez pas répondu, la ligne précise que c’était une proposition. Un refus annule la proposition.

Si vous avez modifié l’événement vous-même, votre version est conservée et un bouton vous propose celle de l’autre personne, par exemple **Le modifier à 13 h**. Si vous l’avez déjà ajouté, une nouvelle tâche vous propose de modifier ce même événement.

Certaines expressions peuvent désigner deux dates : « dans 8 jours » correspond à une semaine à partir d’aujourd’hui en allemand, en français et en néerlandais. La tâche vous demande alors quel jour vous avez convenu. Choisissez-en un pour faire apparaître **Ajouter à l’agenda**.

Si personne n’a précisé la durée, l’événement dure une heure. Sans horaire, il est prévu pour toute la journée. Un choix sur lequel personne ne s’est décidé, comme « le parc ou la piscine ? », n’est pas renseigné. Tant que GPT-6.2 Sol lit vos messages, la tâche indique que cette question reste en suspens. Une réaction emoji à un message peut signifier oui, mais ne permet jamais de choisir entre deux options.

Cette fonctionnalité fonctionne avec GPT-6.2 Sol, qui lit vos messages, ou avec [l’IA incluse](model.md), à l’aide des [modèles](model.md) qui ont obtenu d’assez bons résultats lors de nos tests. Avec l’IA incluse, un chat susceptible de contenir un rendez-vous est lu une seconde fois. Cela compte dans votre utilisation mensuelle et s’arrête lorsqu’elle atteint 80 %.

## Conflits avec votre autre agenda

Quand une réunion professionnelle chevauche un événement de votre agenda personnel, ou l’inverse, The Machine crée une tâche à propos de l’événement le plus récent. Elle peut rédiger un court message pour le déplacer ou proposer de le refuser. Rien n’est envoyé avant votre approbation.

Un événement qui chevauche plusieurs autres donne lieu à une seule tâche, à propos de cet événement. Tout nouveau chevauchement s’y ajoute tant que la tâche est ouverte. Une fois qu’elle est terminée ou écartée, seule une réunion créée ou modifiée par la suite la fait réapparaître.

Les événements sur toute la journée, libres ou provisoires ne sont jamais pris en compte. Chaque conflit n’apparaît qu’une fois, sauf s’il disparaît puis réapparaît.

Le lieu de travail, le temps de concentration et l’absence du bureau indiqués dans Google ne sont pas pris en compte non plus. Les plages horaires que vous avez créées et qui contiennent d’autres réunions, comme une journée au bureau, ne le sont pas non plus. Seules les réunions qu’elles contiennent peuvent créer un conflit. Une plage horaire sans autre personne ni réunion, comme un vol, peut tout de même entrer en conflit avec un événement auquel d’autres personnes participent.

Une tâche Travail indique seulement qu’il y a un conflit. Votre équipe ne voit donc jamais l’événement personnel. Vous seul voyez les événements concernés : les deux premiers, puis le nombre d’autres événements. Toute tâche sur laquelle vous n’avez rien fait est clôturée automatiquement si vous déplacez, annulez ou refusez l’un des deux événements, si le conflit est déjà indiqué dans une autre tâche ou s’il n’y avait finalement pas de conflit.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer la réunion**. Elle contient un bref compte rendu :

- **Qui :** qui sont ces personnes, d’après votre Graph, avec des éléments sur leur parcours si vous les connaissez.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si ces informations sont pertinentes pour la réunion.
- **Jusqu’ici :** vos échanges, questions et propositions, ainsi que l’état d’avancement. Après la réunion, ces messages deviennent les sources de la tâche.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes. Chaque ligne indique la réunion ou le message correspondant.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées dans votre Machine.
- **Questions ouvertes :** les questions qui n’ont pas encore de réponse.
- **À décider ou à apporter :** les points à régler ou les éléments à apporter, ainsi que les sujets qui les intéressent probablement.

Si de nouveaux messages concernant la réunion arrivent ensuite, leur contenu apparaît en premier sous **Modifié depuis :** et le reste du compte rendu ne change pas.

La tâche arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Elle est à consulter. Touchez **Fait** quand vous l’avez lue. Une promesse ou une question nécessitant une action donne lieu à sa propre tâche.

Posez vos questions sur la réunion dans son chat ou ajoutez les informations dont vous disposez. The Machine vous répond ou intègre votre note au compte rendu, par exemple dans **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis le compte rendu.

Les réunions précédentes sont prises en compte si au moins une personne externe était présente aux deux, quels que soient leurs titres ou les adresses e-mail utilisées. The Machine lit les notes conservées dans votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. Sinon, elle consulte la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes comptent davantage, et un point réglé depuis n’apparaît plus comme ouvert.

Les notes et messages de l’[Historique](history.md) sont également pris en compte. Le compte rendu peut ainsi tenir compte des réunions qui ont eu lieu avant que vous commenciez à utiliser The Machine.

Un compte rendu professionnel ne contient aucune note personnelle ni aucun élément provenant de la Machine de quelqu’un d’autre. Vous pouvez le consulter sur un écran partagé. Les e-mails reçus sur votre boîte professionnelle qui n’ont créé que des tâches personnelles en sont donc exclus, comme une question sur des photos pour une fête. Le texte reste privé : un transfert ne l’inclut jamais et il ne peut pas être envoyé pour examen. En l’absence de notes, ces sections ne s’affichent pas.

The Machine utilise les informations déjà présentes dans votre Machine. Pour une première réunion avec une personne travaillant dans une entreprise, elle consulte aussi la page d’accueil du site de cette entreprise.

The Machine effectue aussi une courte recherche sur le Web à partir de leur nom et de celui de leur entreprise. Elle utilise votre connexion à ChatGPT ou à Claude, ce qui consomme une petite partie de votre forfait. Si vous configurez un fournisseur de recherche dans OpenClaw, elle l’utilise. Avec l’IA incluse, une clé API OpenAI ou un autre modèle, sans fournisseur de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre connexion, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de l’entreprise et son site Web sont envoyés au service de recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle fournit le nom du lien, mais rien ne le vérifie : ouvrez-le avant de vous fier à son contenu. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut donner lieu à un compte rendu avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce qu’elle signifie pour vous et, si l’information est disponible, l’identité de la personne. Si vous ne connaissez que son prénom, les informations trouvées par la recherche ne sont conservées que si elles désignent une seule personne. Si l’option **Rechercher les contacts pro** est désactivée (dans Paramètres, Sécurité), aucune recherche ni vérification n’est effectuée.

Une réunion récurrente ne donne lieu à un compte rendu que si un élément nouveau est apparu depuis la dernière occurrence : un message, des notes ou une promesse. Le compte rendu indique les nouveautés, pas le contenu du précédent. Il est créé une fois l’horaire de la réunion précédente passé, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe donne lieu à un compte rendu uniquement si des notes antérieures de la même série (ou portant le même titre, si au moins une personne y a participé) indiquent qu’un point vous concerne : une tâche que vous devez effectuer, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les tâches que seuls vos collègues doivent effectuer ne sont pas prises en compte. The Machine ne recherche pas d’informations sur vos collègues. Le compte rendu arrive le matin même de la réunion, si possible.

Si aucune information utile n’est disponible, aucune tâche n’est créée. Les réunions Perso et les réunions refusées ne donnent lieu à aucune tâche. Si une réunion est déplacée, sa tâche est conservée à la nouvelle heure. Une tâche écartée ne réapparaît pas. Celle d’une réunion que vous refusez ou qui est annulée est clôturée automatiquement.

Quand une mise à jour modifie le contenu d’un compte rendu, les comptes rendus ouverts des réunions à venir sont rédigés à nouveau une seule fois, sous leur nouvelle forme. Leur titre, leurs sources et leur place dans votre liste restent inchangés. Un compte rendu que vous avez modifié, mis en attente ou fermé reste tel quel. C’est également le cas pour une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**, accessible en un geste depuis le chat de la réunion.
