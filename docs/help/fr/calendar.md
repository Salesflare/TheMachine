---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 6d364ba0821a501c
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches à échéance ce jour-là et les tâches en attente le jour où elles reviennent,
- les suivis du travail que vous avez transféré,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) tirés des e-mails de réservation et de billetterie.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’on a partagé avec vous affiche les événements de son propriétaire en grisé, avec son prénom. Ces événements ne créent jamais de tâche. Les événements sur toute la journée et sur plusieurs jours s’affichent comme des événements sur toute la journée, chacun des jours concernés. Dans Agenda, un voyage apparaît en premier chaque jour. Dans les vues Semaine et Mois, il s’affiche sous forme d’une bande sur plusieurs jours, comme « Voyage à Lisbonne ».

Un projet élaboré ensemble constitue une seule promesse, indiquée par « Avec » et son nom. Une promesse liée à une réunion qui a lieu le même jour avec la même personne apparaît sur la ligne de cette réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche en cours affiche son état : **Préparation prête**, **En préparation** pendant que The Machine s’en occupe, ou **Tâche**. Une tâche qui semble terminée (vous y avez déjà répondu ou son exécution l’a marquée comme terminée) ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque jour. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou touchez **Afficher les jours précédents**) pour les jours précédents. La vue remonte à la semaine précédant la connexion de votre agenda, avec une ligne en haut indiquant à partir de quel jour. Une fois l’[historique](history.md) chargé, elle remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur un téléphone, trois jours s’affichent.
- **Mois** affiche le mois entier. Sur un ordinateur, jusqu’à trois éléments s’affichent par jour. Sur un téléphone, des points s’affichent ; touchez-en un pour afficher la liste du jour.

**Aujourd’hui**, ‹ et › en haut permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille de la semaine, les événements qui ont lieu au même moment s’affichent côte à côte, tout en restant lisibles. Les autres sont regroupés sous **+N**. Touchez cette indication pour ouvrir ce jour dans Agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle de quelqu’un d’autre ou avec des invités, les détails s’affichent : quand et où elle a lieu, et qui y participe. Les personnes connues de votre Graph, ainsi que les organisations et projets liés à la réunion, sont des liens vers leurs pages. Si l’invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou son adresse à défaut.

Pour une réunion avec une tâche, cliquez sur la ligne pour ouvrir la réunion et sur son libellé (**Tâche**, **Préparation prête**) pour ouvrir la tâche. Sur un téléphone, ouvrez la réunion et touchez sa tâche sous **Tâche**.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite permet d’ouvrir l’événement dans l’application correspondante. Le fait de le consulter ne le modifie pas.

Une salle réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Le lien d’une réunion affiche le nom du service, comme Zoom, Google Meet ou Teams, ou **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chacun renvoie vers son emplacement. Votre Machine ne conserve que le titre et le lien, jamais le fichier.

## Voyages et événements

Quand une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking à l’aéroport arrive dans vos e-mails, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, depuis n’importe laquelle de vos boîtes mail : le train jusqu’à l’aéroport, les vols, la voiture, le séjour et le trajet du retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence là où l’autre se termine.

Le voyage s’affiche sous forme d’une bande sur plusieurs jours. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets pour un concert, un match, un festival ou une conférence créent un événement, un par événement, avec le lieu, le code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est un événement Travail, sinon c’est un événement Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou aucune réservation entre l’aéroport et votre hôtel. Ces lignes sont grisées et portent le libellé **Aucune réservation**. Un voyage sans aucun hébergement n’indique rien sur les nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **De Example Tickets**, et ouvre l’e-mail correspondant.
- Si un e-mail a créé une tâche, par exemple pour payer les billets, **Ouvrir la tâche** permet de l’afficher.
- Une réservation modifiée met à jour sa ligne. Une réservation annulée est supprimée. Quand toutes les réservations sont annulées, le voyage ou l’événement disparaît aussi.
- Une réservation pour quelqu’un d’autre, comme le vol d’un collègue qu’on vous a transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations présentent leurs détails dans un format que votre Machine peut lire sans IA. Pour les autres, comme un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois cet historique chargé.

## Notes et transcription de réunion

Les détails d’une réunion comportent deux parties. **Notes** est le résumé : décisions et tâches à effectuer. **Transcription** reprend mot pour mot ce qui a été dit. Elle est repliée au départ, avec sa durée ; **Afficher** permet de l’ouvrir.

Si elles ne se chargent pas, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Chaque partie a ses propres commandes **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** au format Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans celle-ci. Pour une réunion que vous pouvez modifier, la commande **Notes** sous son formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes apparaissent dans Notes et sa transcription dans Transcription. Elles portent le libellé **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **De Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais celles que vous avez ajoutées : si les deux versions sont présentes, elles s’affichent toutes les deux.

Des notes peuvent aussi être ajoutées à l’événement correspondant dans l’agenda après le début de la réunion, ou envoyées par e-mail depuis Zoom ou Gemini. Après la réunion, The Machine n’en tire des tâches que pour les prochaines étapes clairement définies. Si les mêmes notes arrivent de deux façons, elles ne créent qu’une tâche, dont la source est la réunion : « Source : notes de » la réunion.

Les promesses faites pour vous pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux éléments font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais échangé affirme que vous avez accepté du travail gratuit, une baisse de prix ou un paiement ; ou quelqu’un demande l’envoi d’éléments à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion arrivent, The Machine rédige ses propres notes automatiquement. Elles portent le libellé **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un résumé court, les décisions et les tâches à effectuer avec le nom de la personne responsable, dans la langue de la réunion, ainsi qu’une ou deux sections adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour identifier correctement les noms et les rôles, The Machine lit la transcription (ou, à défaut, les notes de l’application), consulte la liste des invités telle qu’elle apparaît dans votre Graph, les réunions précédentes avec ces personnes et les promesses en cours.

Les noms mal transcrits sont remplacés par ceux de votre Graph. En cas d’incertitude, The Machine le précise : « Dentrion (probablement Deltrian) ». Les personnes non identifiées ne reçoivent un nom que si leur identité est claire. Le poste ou l’organisation d’une personne mentionné pendant la réunion apparaît sous **Personnes**, et votre Graph l’enregistre.

**Vérifié par rapport au diaporama** répertorie les chiffres, noms ou faits mentionnés pendant la réunion qui contredisent un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la réunion et vos propres documents pertinents provenant de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les noms des fichiers vérifiés sont indiqués.

Cette opération est lancée une fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans la limite de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si l’opération échoue, la commande **Réessayer** est disponible.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple : « ajoute cette transcription à la réunion du conseil d’administration d’aujourd’hui ». Une transcription est ajoutée dans Transcript, un résumé dans Notes. Une réunion qui en contient affiche **Notes** ou **Transcription** dans l’Agenda.

The Machine lit les deux pour trouver les suivis de la réunion. Ils sont classés Travail ou Personnel selon la réunion, et ne sont transmis à votre équipe que si la réunion l’est aussi.

La réunion s’ouvre avec ces détails partout où vous la trouvez : sur une chronologie, dans une recherche de messages ou comme source d’une tâche. **Invitation d’origine**, dans le menu **⋮** en haut à droite, affiche l’invitation telle qu’elle a été reçue. Sur un téléphone, elle s’ouvre sur son propre écran : touchez **Retour** en haut à gauche ou utilisez le bouton Retour du téléphone pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre agenda Google personnel depuis cette page. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un (sur un téléphone, la commande se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et un horaire. Cliquez sur un événement sans invités dans cet agenda pour le modifier, ou sur **Supprimer** pour le supprimer (touchez deux fois).

**Où** suggère des lieux au fil de la saisie : d’abord ceux que vous avez déjà utilisés et vos organisations, puis des adresses tirées d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour rechercher les lieux. Choisissez un lieu suggéré ou conservez votre texte.

Avec une Machine hébergée par vos soins, vous pouvez aussi choisir votre propre service Photon de recherche d’adresses ou le désactiver : `place_search` dans `config.json`.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont listées au-dessus du bouton, qui indique leur nombre : **Ajouter et inviter 2**. Google envoie les invitations quand vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Le détail des changements est affiché. Ils ne sont appliqués que si vous touchez **Ajouter**, **Enregistrer** ou **Supprimer**.

Vous n’avez pas encore de réunions ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre Connexions. Connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche à propos de l’événement le plus récent. Elle peut rédiger un court message pour le déplacer ou proposer de le décliner. Rien n’est envoyé avant votre approbation.

Un événement qui chevauche plusieurs autres événements ne crée qu’une tâche, à propos de cet événement. Tout nouveau chevauchement s’y ajoute tant que la tâche est en cours. Une fois terminée ou écartée, elle ne réapparaît qu’à la suite d’une réunion créée ou modifiée plus tard.

Les événements sur toute la journée, libres ou provisoires ne sont jamais pris en compte, et chaque conflit n’est signalé qu’une fois. Les lieux de travail, les plages de concentration et les absences du bureau de Google ne sont pas pris en compte non plus. Il en va de même pour un bloc que vous avez créé et qui contient d’autres réunions, comme une journée au bureau : seules les réunions qu’il contient peuvent créer un conflit. En revanche, un bloc sans autre participant ni réunion, comme un vol, peut créer un conflit avec un événement auquel d’autres personnes participent.

Une tâche Travail signale seulement qu’il y a un conflit, pour que votre équipe ne voie jamais l’événement personnel. Vous seul voyez ce avec quoi il entre en conflit : les deux premiers éléments, puis le nombre d’autres éléments. Une tâche à laquelle vous n’avez pas touché se ferme automatiquement si son conflit concerne une autre tâche ou s’il s’avère qu’il n’y avait pas de conflit.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer** la réunion. Elle contient un bref aperçu :

- **Qui :** leur identité, d’après votre Graph, et quelques informations sur leur parcours, si elles sont connues.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les questions posées et les offres faites, ainsi que la situation actuelle. Après la réunion, ces messages sont les sources de la tâche.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les résultats des réunions précédentes avec les mêmes personnes. Chaque ligne indique la réunion ou le message dont elle provient.
- **Promesses en cours :** ce que vous ou ces personnes devez encore faire, d’après les promesses sur votre Machine.
- **Questions en suspens :** les questions qui restent sans réponse.
- **À décider ou à apporter :** ce qu’il faut régler ou apporter, et ce qui les intéressera probablement.

L’aperçu arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est là pour être lu : touchez **Fait** une fois que vous l’avez lu. Une promesse ou une question qui nécessite une action crée sa propre tâche.

Posez une question sur la réunion dans son chat, ou ajoutez les informations dont vous disposez : The Machine répond ou intègre votre note à l’aperçu, par exemple dans **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis un aperçu.

**S’entraîner pour cette réunion** est une fonctionnalité en avant-première, désactivée tant que `meeting_practice` n’est pas activé dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Une fois cette fonctionnalité activée, choisissez **S’entraîner pour cette réunion** lorsqu’un aperçu Travail contient des échanges antérieurs et un sujet à régler. Vous pouvez ajouter un objectif. Saisissez votre réponse ou utilisez le micro, vérifiez le texte, puis touchez **Répondre**. Une simulation pose jusqu’à trois questions en fonction de l’aperçu et de vos réponses. Elle ne sait pas ce que pensent les participants. Si une voix locale est disponible, elle peut lire les questions à voix haute après que vous avez utilisé le micro.

Une fois [Parler en direct](talk-live.md) configuré, choisissez **S’entraîner à l’oral** pour vous exercer à voix haute. Le personnage simulé parle en premier et réagit à ce que vous dites, pendant 10 minutes maximum. Ses interventions sont indiquées par **Simulation**. Rien de ce qui est dit n’est conservé dans le chat de la tâche.

Choisissez **Recevoir des commentaires** après une réponse pour obtenir une occasion manquée et une réponse plus convaincante, si l’aperçu le permet. L’entraînement utilise les paramètres de votre modèle et de saisie vocale. Il ne peut rien approuver, envoyer de messages, faire de promesses ni entraîner The Machine. Fermez la simulation pour l’abandonner. Utilisez le chat habituel pour conserver vos modifications.

Les réunions précédentes sont prises en compte dès qu’une personne extérieure y a participé et participe aussi à la réunion actuelle, quel que soit le nom de la réunion et l’adresse utilisée. The Machine lit les notes conservées par votre Machine : les vôtres, celles de votre application de réunion ou celles qu’elle vous a envoyées par e-mail. À défaut, elle lit la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes comptent davantage, et un point réglé depuis n’est plus indiqué comme étant en suspens.

Les notes et les messages de l’[Historique](history.md) sont également pris en compte. L’aperçu peut donc tenir compte des réunions qui ont eu lieu avant que vous commenciez à utiliser The Machine.

Un aperçu Travail ne lit aucune note personnelle ni aucun contenu provenant de la Machine de quelqu’un d’autre. Son texte reste privé : un transfert ne l’emporte jamais, et il ne peut pas être envoyé pour révision. Les sections pour lesquelles il n’y a aucune note n’apparaissent pas.

L’aperçu utilise les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site Web de cette entreprise.

Il effectue également une recherche rapide sur le Web à partir de son nom et de celui de son entreprise. Il utilise votre propre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous avez configuré un fournisseur de recherche dans OpenClaw, il utilise celui-ci. Sans fournisseur, aucune recherche n’est effectuée si vous utilisez une clé API OpenAI ou un autre modèle. Pour désactiver uniquement la recherche liée à votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de l’entreprise et le site Web sont envoyés au service de recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais rien ne le vérifie : ouvrez-le avant de vous fier aux informations qu’il contient. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut faire l’objet d’un aperçu avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce qu’elle représente pour vous et, si l’information est connue, l’identité de la personne. Avec un prénom seul, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Si **Rechercher les contacts pro** est désactivé (Paramètres, Sécurité), aucune recherche ni vérification n’est effectuée.

Une réunion récurrente ne donne lieu à un nouvel aperçu que s’il y a eu du nouveau depuis la dernière fois : un message, des notes ou une promesse. L’aperçu présente les nouveautés, pas le contenu du précédent. Il arrive une fois la réunion précédente terminée, pour un maximum de deux réunions récurrentes par jour.

Une réunion avec votre seule équipe donne lieu à un aperçu uniquement si des notes précédentes de la même série (ou du même titre, avec au moins une personne en commun) laissent un point à traiter : une étape que vous devez effectuer, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les étapes dues uniquement par des collègues ne donnent pas lieu à un aperçu. The Machine ne recherche pas d’informations sur vos collègues. L’aperçu arrive si possible le matin même de la réunion.

S’il n’y a rien d’utile à indiquer, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez déclinées ne donnent pas lieu à une tâche. Si une réunion est déplacée, sa tâche est conservée à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un aperçu, les aperçus des réunions à venir sont rédigés une nouvelle fois, dans leur version mise à jour. Leur titre, leurs sources et leur place dans la liste restent les mêmes. Un aperçu que vous avez modifié, mis en attente ou fermé reste inchangé, tout comme celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**, accessible en un toucher depuis son chat.
