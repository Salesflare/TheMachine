---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7157c7ccb8e64e7f
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches à échéance ce jour-là et les tâches en attente le jour où elles reviennent,
- les suivis du travail que vous avez transféré,
- les promesses avec une date,
- [les voyages et les événements](calendar.md#trips-and-events) tirés des réservations et billets reçus par e-mail.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ces événements ne créent jamais de tâche. Les événements sur une journée entière ou plusieurs jours sont indiqués comme tels pour chaque jour concerné. Dans l’Agenda, un voyage apparaît en premier chaque jour. Dans les vues Semaine et Mois, il s’affiche sous forme d’une seule bande sur tous les jours concernés, par exemple « Voyage à Lisbonne ».

Un projet mené à plusieurs compte comme une seule promesse, indiquée par « Avec » et le nom de l’autre personne. Une promesse concernant une réunion prévue ce jour-là avec cette même personne apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Si une réunion a une tâche en cours, son état apparaît : **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son traitement l’a marquée comme terminée, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou utilisez **Afficher les jours précédents**) pour voir les jours précédents. L’affichage remonte jusqu’à la semaine précédant la connexion de votre agenda. Une ligne en haut indique à partir de quel jour. Une fois son [historique](history.md) chargé, il remonte environ un an en arrière.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, trois jours s’affichent.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments par jour s’affichent. Sur téléphone, des points indiquent les jours concernés. Touchez un jour pour afficher sa liste.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte, tout en restant lisibles. Les autres apparaissent sous la forme **+N**. Touchez-les pour ouvrir ce jour dans l’agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Si vous ne pouvez pas modifier une réunion ici, par exemple parce qu’elle appartient à quelqu’un d’autre ou qu’elle a des invités, ses détails s’affichent : date, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et projets associés à la réunion, sont des liens vers leur page. Si l’invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou, à défaut, son adresse.

Pour une réunion avec une tâche, cliquez sur la ligne pour ouvrir la réunion. Cliquez sur son libellé (**Tâche**, **Préparation prête**) pour ouvrir la tâche. Sur téléphone, ouvrez la réunion et touchez la tâche sous **Tâche**.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite ouvre la réunion dans le service correspondant. La consultation ne modifie rien.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion affiche le nom de son service, comme Zoom, Google Meet ou Teams, ou **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chaque fichier renvoie vers son emplacement. Votre Machine ne conserve que son titre et son lien, jamais le fichier lui-même.

## Voyages et événements

Quand une réservation de vol, d’hôtel, de maison de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive dans vos e-mails, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quelle que soit la boîte de réception concernée : train jusqu’à l’aéroport, vols, voiture, hébergement et trajet retour. Les réservations sont regroupées si leurs dates se chevauchent ou si l’une commence là où l’autre se termine.

Le voyage apparaît sous forme d’une seule bande sur les jours concernés. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets pour un concert, un match, un festival ou une conférence créent un événement distinct, avec son lieu, son code de réservation, votre siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte de réception professionnelle est de type Travail, sinon il est de type Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et votre hôtel. Ces lignes sont en grisé et portent le libellé **Aucune réservation**. Si un voyage ne comprend aucun hébergement, rien n’est indiqué au sujet des nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **Depuis Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a créé une tâche, par exemple pour payer les billets, **Ouvrir la tâche** permet de l’afficher.
- Une réservation modifiée met sa ligne à jour. Une réservation annulée disparaît. Si toutes les réservations sont annulées, le voyage ou l’événement disparaît aussi.
- Une réservation pour quelqu’un d’autre, comme le vol d’un collègue transféré à votre adresse, ne figure pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour les autres, comme un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Une fois l’[historique](history.md) chargé, les e-mails de réservation de l’année qu’il couvre sont aussi traités en arrière-plan.

## Notes et transcription des réunions

Les détails d’une réunion comportent deux parties. **Notes** est le résumé : décisions et actions à mener. **Transcription** restitue mot pour mot ce qui a été dit. Elle est repliée au départ, avec sa durée. **Afficher** permet de l’ouvrir.

Si elles ne se chargent pas, une nouvelle tentative se lance automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Les notes et la transcription ont chacune leurs options **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans celle-ci. Pour une réunion que vous pouvez modifier, **Notes** sous son formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription, avec le libellé **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **De Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont présentes, les deux s’affichent.

Des notes peuvent aussi être ajoutées à l’événement de calendrier de la réunion, après son début, ou envoyées par e-mail depuis Zoom ou Gemini. Après la réunion, The Machine n’en tire des tâches que pour les prochaines étapes clairement définies. Si les mêmes notes arrivent par deux voies, elles ne créent qu’une seule tâche, dont la source est la réunion : « Source : notes de » la réunion.

Les promesses faites pour vous pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux situations font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais eu affaire affirme que vous avez accepté du travail gratuit, un prix inférieur ou un paiement ; ou elle demande l’envoi de documents à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion arrivent, The Machine rédige automatiquement ses propres notes, marquées **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un bref résumé, les décisions et les actions à mener avec la personne qui en est responsable, dans la langue de la réunion, ainsi qu’une ou deux rubriques propres à son type, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, The Machine lit la transcription (ou, à défaut, les notes de l’application), consulte les personnes invitées telles qu’elles figurent dans votre Graph, les réunions précédentes avec elles et les promesses en attente.

Les noms mal reconnus dans la transcription sont écrits comme dans votre Graph. En cas d’incertitude, The Machine le précise : « Dentrion (probablement Deltrian) ». Un nom n’est attribué à un intervenant non identifié que si son identité est claire. Le poste ou l’organisation d’une personne mentionné pendant la réunion apparaît sous **Personnes** et est ajouté à votre Graph.

**Vérifié par rapport au diaporama** répertorie les nombres, noms ou faits mentionnés pendant la réunion qui ne correspondent pas à un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la date de la réunion, ainsi que vos documents pertinents dans [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont indiqués.

Cette opération a lieu une fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans les limites de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si l’opération échoue, **Réessayer** est proposé.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple « ajoute cette transcription à la réunion du comité d’aujourd’hui ». Une transcription est ajoutée dans Transcription, un résumé dans Notes. Une réunion qui en contient affiche **Notes** ou **Transcription** dans l’Agenda.

The Machine lit les deux pour repérer les suivis à effectuer après la réunion. Ils sont de type Travail ou Personnel, comme la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion sont accessibles partout où vous la trouvez : sur une chronologie, dans une recherche de messages ou comme source d’une tâche. **Invitation d’origine**, dans le menu **⋮** en haut à droite, affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre sur son propre écran. Touchez **Retour** en haut à gauche, ou le bouton de retour du téléphone, pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier ici votre propre agenda Google. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un (sur téléphone, cette option se trouve sous **+** dans la barre du haut) : choisissez l’agenda, un titre et un horaire. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

Le champ **Lieu** propose des endroits au fur et à mesure de la saisie : d’abord ceux que vous avez déjà utilisés et vos organisations, puis des adresses issues d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots saisis sont envoyés pour la recherche. Choisissez une suggestion ou gardez votre propre texte.

Avec une Machine auto-hébergée, vous pouvez aussi choisir votre propre service Photon de recherche d’adresses ou le désactiver : `place_search` dans `config.json`.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2**. Google envoie les invitations quand vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de rendez-vous. Les changements sont indiqués précisément. Ils ne sont appliqués que si vous choisissez **Ajouter**, **Enregistrer** ou **Supprimer**.

Aucune réunion pour le moment ? Si vous n’avez pas connecté d’agenda, **Connecter votre agenda** ouvre les Connexions. Connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Chevauchements avec votre autre agenda

Quand une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche à propos de l’événement le plus récent. Elle peut rédiger un bref message pour le déplacer ou proposer de le décliner. Rien n’est envoyé tant que vous ne l’avez pas approuvé.

Un événement qui chevauche plusieurs autres n’entraîne qu’une seule tâche, à propos de cet événement. Un nouveau chevauchement s’y ajoute tant que la tâche est en cours. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié ultérieurement la fait réapparaître.

Les événements sur une journée entière, indiqués comme libres ou provisoires ne sont jamais pris en compte. Chaque chevauchement n’est signalé qu’une fois. Les lieux de travail, périodes de concentration et absences du bureau définis dans Google ne sont pas pris en compte non plus. C’est aussi le cas d’un événement que vous avez créé pour regrouper d’autres réunions, comme une journée au bureau : seules les réunions qu’il contient peuvent entraîner un chevauchement. En revanche, un événement sans autre participant et sans réunion, comme un vol, peut chevaucher un événement avec d’autres participants.

Une tâche de type Travail indique seulement qu’il y a un conflit, afin que votre équipe ne voie jamais l’événement personnel. Vous êtes la seule personne à voir avec quoi il entre en conflit : les deux premiers événements, puis le nombre d’autres. Une tâche sur laquelle vous n’avez rien fait se ferme automatiquement si son chevauchement concerne une autre tâche ou s’il s’avère qu’il n’y avait pas de chevauchement.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Elle contient un bref résumé :

- **Qui :** leur identité, d’après votre Graph, et des éléments sur leur parcours si ces informations sont connues.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les questions posées et les propositions faites, ainsi que leur état d’avancement. Après la réunion, ces messages deviennent les sources de la tâche.
- **Déjà convenu :**, **Modifications depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec ces mêmes personnes, chaque ligne indiquant la réunion ou le message dont elle provient.
- **Promesses en attente :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées dans votre Machine.
- **Questions en suspens :** les questions qui attendent encore une réponse.
- **À décider ou à apporter :** les points à trancher ou les éléments à apporter, ainsi que les sujets qui les intéresseront probablement.

La tâche arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Elle est à consulter : elle passe à **Fait** une fois lue. Une promesse ou une question qui nécessite une action fait l’objet de sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez les informations que vous connaissez. The Machine vous répond ou intègre votre note au résumé, par exemple sous **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis un résumé.

**S’entraîner pour cette réunion** est une fonctionnalité en avant-première, désactivée par défaut. Activez-la avec `meeting_practice` dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Une fois activée, si un résumé de type Travail contient des informations sur l’historique et des points à régler, choisissez **S’entraîner pour cette réunion**. Vous pouvez ajouter un objectif. Saisissez votre réponse ou utilisez le micro, vérifiez le texte, puis touchez **Répondre**. La simulation pose jusqu’à trois questions à partir du résumé et de vos réponses. Elle ne sait pas ce que les participants pensent. Si une voix locale est disponible, elle peut lire les questions à voix haute après que vous avez utilisé le micro.

Une réunion au sujet de laquelle vous venez d’envoyer un e-mail a souvent déjà une tâche, auquel cas elle n’a pas de résumé. **S’entraîner pour cette réunion** apparaît alors sur cette tâche jusqu’au début de la réunion et s’appuie sur le contenu de la tâche et de ses messages.

Si [Parler en direct](talk-live.md) est configuré, choisissez **S’entraîner à l’oral** pour répéter à voix haute. Le participant simulé parle en premier et réagit à vos réponses, pendant 10 minutes au maximum. Ses répliques sont indiquées comme **Simulation**. Rien de ce qui est dit n’est conservé dans le chat de la tâche.

Choisissez **Recevoir des commentaires** après une réponse pour connaître une occasion manquée et obtenir une réponse plus convaincante, si le résumé contient assez d’informations. L’entraînement utilise votre modèle et vos paramètres de saisie vocale. Il ne peut ni approuver quoi que ce soit, ni envoyer de messages, ni prendre d’engagement, ni apprendre à The Machine. Fermez-le pour abandonner. Utilisez le chat habituel pour conserver les modifications que vous souhaitez garder.

Les réunions précédentes sont prises en compte dès qu’une même personne extérieure y a participé, quel que soit leur titre ou l’adresse utilisée. The Machine lit les notes disponibles dans votre Machine : les vôtres, celles de l’application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle consulte la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont plus de poids. Un point réglé depuis n’est plus indiqué comme étant en suspens.

Les notes et les messages issus de l’[Historique](history.md) sont aussi pris en compte. Le résumé peut donc intégrer les réunions qui ont eu lieu avant votre inscription.

Un résumé de type Travail ne tient compte d’aucune note personnelle ni du contenu d’une autre Machine. Il reste privé : un transfert ne l’emporte pas avec lui et il ne peut pas être envoyé pour révision. Les rubriques qui ne contiennent aucune information utile ne s’affichent pas.

Le résumé utilise les informations déjà présentes dans votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site Web de cette entreprise.

The Machine effectue aussi une recherche rapide sur le Web à partir du nom de la personne et de son entreprise. Elle utilise votre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous avez configuré un fournisseur de recherche dans OpenClaw, elle l’utilise. Sans fournisseur, aucune recherche n’est effectuée si vous utilisez une clé API OpenAI ou un autre modèle. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de l’entreprise et son site Web sont transmis pour la recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle choisit lui-même les liens et rien ne les vérifie : ouvrez le lien avant de vous fier aux informations. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut faire l’objet d’un résumé avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce qu’elle peut représenter pour vous et, si l’information est connue, l’identité des participants. Si seul un prénom est connu, les résultats de la recherche ne sont conservés que s’ils désignent une seule personne. Si **Rechercher les contacts pro** est désactivé dans les Paramètres, Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente ne donne lieu à un nouveau résumé que s’il y a eu du nouveau depuis la dernière fois : un message, des notes ou une promesse. Le résumé indique les nouveautés, pas le contenu du précédent. Il arrive une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe n’a de résumé que si les notes précédentes de la même série (ou du même titre, si l’une de ces réunions y figure) indiquent qu’il reste un point à régler : une tâche que vous devez effectuer, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les tâches dues uniquement par des collègues ne donnent pas lieu à un résumé. The Machine ne recherche pas d’informations sur vos collègues. Le résumé arrive si possible le matin même de la réunion.

S’il n’y a rien d’utile à indiquer, aucune tâche n’est créée. Les réunions personnelles ou refusées n’en ont pas. Si une réunion est déplacée, sa tâche est conservée à la nouvelle heure. Une tâche écartée ne réapparaît pas. Celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un résumé, les résumés des réunions à venir sont réécrits une fois sous leur nouvelle forme. Leur titre, leurs sources et leur place dans votre liste restent inchangés. Un résumé que vous avez modifié, mis en attente ou fermé ne change pas. C’est aussi le cas de celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**. Touchez-la pour ouvrir son chat.
