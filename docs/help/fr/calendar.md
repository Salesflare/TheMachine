---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: f5880a11037237d0
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches qui arrivent à échéance ce jour-là, et les tâches en attente le jour où elles reviennent,
- les points de suivi sur le travail que vous avez transféré,
- les promesses qui ont une date,
- les [voyages et événements](calendar.md#trips-and-events) repérés dans les e-mails de réservation et de billets.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’une personne a partagé avec vous affiche ses événements en grisé, avec son prénom. Ils ne donnent jamais lieu à une tâche. Les événements sur toute la journée et ceux de plusieurs jours s’affichent sur toute la journée, pour chaque jour concerné. Dans Agenda, un voyage apparaît en premier pour chacun de ses jours. Dans les vues Semaine et Mois, il s’affiche sous forme d’une seule bande sur toute sa durée, par exemple « Voyage à Lisbonne ».

Un projet élaboré à plusieurs compte comme une seule promesse, indiquée par « Avec » et le nom de l’autre personne. Une promesse liée à une réunion prévue ce jour-là avec cette même personne apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche en cours affiche son statut : **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a trouvée terminée, ne s’affiche pas comme **Échéance**.

## Vue Agenda, Semaine ou Mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou sélectionnez **Afficher les jours précédents**) pour voir les jours précédents. La vue remonte jusqu’à une semaine avant la connexion de votre agenda, avec une ligne en haut qui indique la date de début. Une fois son [historique](history.md) chargé, elle remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, seuls trois jours s’affichent.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments par jour s’affichent. Sur téléphone, des points s’affichent et une pression affiche la liste du jour.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu en même temps s’affichent côte à côte, tout en restant lisibles. Les autres sont regroupés sous **+N**. Sélectionnez cette indication pour afficher le jour dans la vue Agenda.

## Ouvrir un élément

Sélectionnez une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : quand, où et avec qui. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, renvoient vers leur page. Si l’invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou, à défaut, son adresse.

Pour une réunion associée à une tâche, sélectionnez la ligne pour ouvrir la réunion et son libellé (**Tâche**, **Préparation prête**) pour ouvrir la tâche. Sur téléphone, ouvrez la réunion, puis sélectionnez la tâche sous **Tâche**.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite permet d’ouvrir la réunion dans l’application correspondante. La consultation ne modifie rien.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ou dans votre Graph.

Un lien de réunion s’affiche avec le nom de son service, comme Zoom, Google Meet ou Teams, ou sous **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chaque fichier renvoie vers son emplacement. Votre Machine ne conserve que le titre et le lien, jamais le fichier.

## Voyages et événements

Quand un e-mail de réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive, votre Machine l’ajoute à un voyage. Les réservations liées à un même trajet, quelle que soit votre boîte mail, sont regroupées dans un seul voyage : le train jusqu’à l’aéroport, les vols, la voiture, l’hébergement et le trajet retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage s’affiche sous forme d’une seule bande sur toute sa durée. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets de concert, de match, de festival ou de conférence créent un événement, un par événement, avec son lieu, son code de réservation, votre siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est classé dans Travail, sinon dans Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et l’hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Si le voyage ne comporte aucun hébergement, rien n’est indiqué à propos des nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **Depuis Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a généré une tâche, par exemple pour payer les billets, sélectionnez **Ouvrir la tâche** pour l’afficher.
- Une réservation modifiée met à jour sa ligne, et une réservation annulée disparaît. Si toutes les réservations sont annulées, le voyage ou l’événement disparaît aussi.
- Une réservation pour quelqu’un d’autre, comme le vol d’un collègue qui vous a été transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent les détails dans un format que votre Machine peut lire sans IA. Pour les autres, comme un e-mail transféré ou provenant d’un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois cet historique chargé.

## Notes et transcription de réunion

Les détails d’une réunion comportent deux parties. **Notes** est le résumé : décisions et tâches à effectuer. **Transcription** reprend mot pour mot ce qui a été dit. Elle est repliée par défaut et sa durée est indiquée. Sélectionnez **Afficher** pour l’ouvrir.

Si le chargement échoue, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, sélectionnez **Réessayer**.

Vous pouvez ajouter des éléments séparément avec **Ajouter des notes** ou **Ajouter une transcription**, importer un fichier Markdown ou texte avec **Importer un fichier**, ou **Modifier** et **Retirer** un élément (sélectionnez deux fois). Le contenu ajouté à l’un ne va pas dans l’autre. Pour une réunion que vous pouvez modifier, la section **Notes** sous son formulaire permet d’ouvrir les notes.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **Depuis Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais les éléments que vous avez ajoutés. Si les deux sont présents, les deux s’affichent.

Des notes peuvent aussi être ajoutées à l’événement de calendrier de la réunion après son début, ou envoyées par e-mail par Zoom ou Gemini. Une fois la réunion terminée, The Machine n’en crée des tâches que pour les prochaines étapes clairement définies. Si les mêmes notes arrivent par deux moyens, une seule tâche est créée, avec la réunion comme source : « Source : notes de » la réunion.

Les promesses faites en votre nom pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux situations font l’objet d’une vérification : une personne avec qui vous n’avez jamais eu affaire affirme que vous avez accepté du travail gratuit, une baisse de prix ou un paiement ; ou elle demande d’envoyer des éléments à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion sont reçues, The Machine rédige ses propres notes, indiquées par **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un bref résumé, les décisions et les tâches à effectuer, avec le nom des personnes qui s’en chargent, dans la langue de la réunion. Elles peuvent aussi contenir une ou deux sections adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour bien identifier les noms et les rôles, The Machine lit la transcription ou, à défaut, les notes de l’application, les invités tels qu’ils sont connus dans votre Graph, les réunions précédentes avec eux et les promesses en cours.

Les noms mal retranscrits sont corrigés selon ceux de votre Graph. En cas de doute, The Machine le précise : « Dentrion (probablement Deltrian) ». Un nom n’est attribué à une personne qui n’a pas été nommée que si son identité est claire. Le poste ou l’organisation d’une personne mentionné pendant la réunion s’affiche sous **Personnes**, et votre Graph l’enregistre.

**Vérifié par rapport au diaporama** répertorie les nombres, les noms ou les faits mentionnés en réunion qui ne correspondent pas à un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la date de la réunion, ainsi que vos propres documents pertinents dans [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les noms des fichiers vérifiés sont indiqués.

Cette opération est effectuée une fois par réunion, avec votre modèle d’arrière-plan moins coûteux et dans les limites de votre utilisation. Pendant la rédaction, le statut de la réunion indique **Rédaction des notes…**. Si l’opération échoue, l’option **Réessayer** s’affiche.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple : « ajoute cette transcription aux notes de la réunion d’équipe d’aujourd’hui ». Une transcription est ajoutée à Transcription, et un résumé à Notes. Dans Agenda, une réunion contenant ces éléments affiche **Notes** ou **Transcription**.

The Machine lit les deux pour repérer les actions à effectuer après la réunion. Elles sont classées dans Travail ou Personnel, comme la réunion, et ne sont transmises à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion sont accessibles partout où vous la trouvez : dans une chronologie, dans les résultats d’une recherche de messages ou comme source d’une tâche. L’option **Invitation d’origine** dans le menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre sur un écran séparé. Sélectionnez **Retour** en haut à gauche ou utilisez le bouton Retour du téléphone pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** en ajoute un (sur téléphone, sélectionnez **+** dans la barre supérieure) : choisissez l’agenda, un titre et un horaire. Sélectionnez un événement sans invités dans cet agenda pour le modifier ou **Supprimer** (sélectionnez deux fois).

Le champ **Lieu** suggère des lieux au fur et à mesure de la saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses tirées d’[OpenStreetMap](https://www.openstreetmap.org), un service de cartographie gratuit. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez une suggestion ou gardez votre propre texte.

Avec une Machine auto-hébergée, vous pouvez aussi choisir votre propre service de recherche d’adresses Photon, ou le désactiver : `place_search` dans `config.json`.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont listées au-dessus du bouton, qui indique leur nombre : **Ajouter et inviter 2**. Google envoie les invitations quand vous sélectionnez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’une prise en charge. Les changements sont indiqués précisément et ne sont effectués que si vous sélectionnez **Ajouter**, **Enregistrer** ou **Supprimer**.

Vous n’avez encore aucune réunion ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre Connexions. Vous pouvez alors connecter [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Chevauchements avec un autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou l’inverse, The Machine crée une tâche concernant l’événement le plus récent. Elle peut rédiger un court message pour le déplacer ou proposer de le décliner. Rien n’est envoyé tant que vous ne l’avez pas approuvé.

Un événement qui chevauche plusieurs autres événements ne donne lieu qu’à une seule tâche, qui le concerne. Tout nouveau chevauchement y est ajouté tant que la tâche est en cours. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié par la suite la fait réapparaître.

Les événements sur toute la journée, libres ou provisoires ne sont jamais pris en compte, et chaque chevauchement n’est signalé qu’une fois. Les lieux de travail, les périodes de concentration et les absences de Google ne sont pas pris en compte non plus. Il en va de même pour vos propres événements qui regroupent d’autres réunions, comme une journée au bureau : seules les réunions qu’ils contiennent peuvent créer un chevauchement. En revanche, un événement sans autre participant et sans réunion, comme un vol, peut chevaucher un événement avec d’autres participants.

Une tâche Travail signale seulement un conflit, pour que votre équipe ne voie jamais l’événement personnel. Vous seul voyez l’événement concerné : les deux premiers, puis le nombre d’autres événements. Une tâche sur laquelle vous n’avez rien fait se ferme automatiquement si le conflit concerne une autre tâche ou s’il s’avère qu’il n’y en avait pas.

## Bien préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Il s’agit d’un bref compte rendu :

- **Qui :** leur identité, d’après votre Graph, et des informations sur leur parcours si elles sont connues.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si ces informations sont pertinentes pour la réunion.
- **Jusqu’ici :** vos échanges, vos demandes et vos propositions, ainsi que leur état d’avancement. Après la réunion, ces messages figurent parmi les sources de la tâche.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les points issus de réunions précédentes avec les mêmes personnes. Chaque ligne indique la réunion ou le message correspondant.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées sur votre Machine.
- **Questions en suspens :** les questions qui n’ont pas encore de réponse.
- **À décider ou à apporter :** les points à trancher ou les éléments à apporter, et les sujets qui les intéresseront probablement.

Le compte rendu arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est à consulter, puis à marquer **Fait**. Une promesse ou une question qui nécessite une action donne lieu à sa propre tâche.

Posez vos questions sur la réunion dans son chat, ou ajoutez les informations dont vous disposez : The Machine vous répond ou les intègre au compte rendu, par exemple dans **À décider ou à apporter**, et en tient compte. Aucun message n’est envoyé depuis un compte rendu.

**S’entraîner pour cette réunion** est une fonctionnalité en aperçu anticipé. Elle est désactivée tant que `meeting_practice` n’est pas activé dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Une fois activée, si un compte rendu Travail contient des éléments historiques et des points à trancher, sélectionnez **S’entraîner pour cette réunion**. Vous pouvez ajouter un objectif. Saisissez votre réponse ou utilisez le micro, vérifiez les mots, puis sélectionnez **Répondre**. Une simulation pose jusqu’à trois questions en s’appuyant sur le compte rendu et vos réponses. Elle ne sait pas ce que les autres pensent. Si une voix locale est disponible, elle peut lire les questions à voix haute après que vous avez utilisé le micro.

Si [Parler en direct](talk-live.md) est configuré, sélectionnez plutôt **S’entraîner à l’oral** pour vous exercer à voix haute. La personne simulée parle en premier et réagit à vos propos, pendant 10 minutes maximum. Ses interventions sont indiquées par **Simulation**. Rien de ce qui est dit n’est conservé dans le chat de la tâche.

Sélectionnez **Recevoir des commentaires** après une réponse pour découvrir une occasion manquée et obtenir une réponse plus convaincante, si le compte rendu le permet. La simulation utilise les paramètres de votre modèle et de saisie vocale. Elle ne peut rien approuver, envoyer de messages, faire de promesses ni apprendre quoi que ce soit à The Machine. Fermez-la pour l’abandonner. Utilisez le chat habituel pour conserver les modifications.

Les réunions précédentes sont prises en compte lorsqu’une personne extérieure y a participé et participe aussi à la réunion à venir, quel que soit le titre des réunions ou l’adresse utilisée. The Machine lit les notes présentes sur votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, il consulte la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont davantage de poids, et un point réglé depuis n’est pas indiqué comme étant encore en suspens.

Les notes et les messages de l’[Historique](history.md) sont également pris en compte. Le compte rendu peut donc inclure des réunions antérieures à votre inscription.

Un compte rendu Travail ne consulte aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Son contenu reste privé : il n’est pas transmis lors d’un transfert et ne peut pas être envoyé pour vérification. Sans notes, les sections correspondantes n’apparaissent pas.

Le compte rendu utilise les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site de l’entreprise.

Une courte recherche sur le Web est également effectuée au sujet de cette personne et de son entreprise. The Machine utilise le moteur de recherche configuré dans OpenClaw, ou votre compte ChatGPT ou Claude, auquel cas une petite partie de votre forfait est utilisée. Si vous utilisez une clé API OpenAI ou un autre modèle sans moteur de recherche configuré, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche via le compte connecté, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de l’entreprise et son site Web sont envoyés au moteur de recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais rien ne le vérifie. Ouvrez-le avant de vous fier aux informations qu’il contient. Le chat de la tâche indique **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut avoir son compte rendu avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce que cela signifie pour vous et, si l’information est disponible, l’identité de la personne. Si vous n’avez que son prénom, les résultats de recherche sont utilisés uniquement s’ils désignent une seule personne. Si **Rechercher les contacts pro** est désactivé dans Paramètres, aucune recherche n’est effectuée.

Une réunion récurrente ne donne lieu à un compte rendu que si quelque chose a changé depuis la dernière fois : un message, des notes ou une promesse. Le compte rendu indique les nouveautés, pas le contenu du précédent. Il arrive après la fin de la réunion précédente, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe n’a un compte rendu que si les notes précédentes de la même série, ou d’une réunion du même nom à laquelle une de ces personnes a participé, contiennent un point qui vous concerne : une tâche qui vous incombe, une question qui vous est destinée, une décision à prendre ou une promesse que vous avez faite. Les tâches qui incombent uniquement à des collègues ne sont pas prises en compte. The Machine ne recherche pas d’informations sur vos collègues. Si possible, le compte rendu arrive le matin de la réunion.

Si aucune information utile n’est disponible, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez déclinées n’en donnent pas lieu non plus. Si une réunion est déplacée, sa tâche est conservée et son horaire est mis à jour. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un compte rendu, les comptes rendus des réunions encore à venir sont réécrits une seule fois dans leur nouvelle version. Leur titre, leurs sources et leur emplacement dans la liste restent les mêmes. Ceux que vous avez modifiés, mis en attente ou fermés ne changent pas. Il en va de même pour ceux des réunions qui commencent dans les prochaines minutes.

Les détails d’une réunion affichent sa tâche sous **Tâche**. Sélectionnez-la pour accéder directement à son chat.
