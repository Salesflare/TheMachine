---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 0b2ec3feb5d3bd0e
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches à échéance ce jour-là et les tâches en attente le jour où elles réapparaissent,
- les suivis des tâches que vous avez transférées,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) issus des réservations et billets reçus par e-mail.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’une personne partage avec vous affiche ses événements en grisé, avec son prénom. Ils ne donnent jamais lieu à une tâche. Les événements sur toute la journée ou sur plusieurs jours sont indiqués comme tels pour chaque jour concerné. Dans l’Agenda, un voyage apparaît en premier pour chacun de ses jours. Dans les vues Semaine et Mois, il s’affiche sous la forme d’une seule bande sur les jours concernés, par exemple « Voyage à Lisbonne ».

Un projet élaboré ensemble compte comme une seule promesse, indiquée par « Avec » et le nom de la personne. Une promesse au sujet d’une réunion avec cette même personne le même jour apparaît sur la ligne de la réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche encore ouverte affiche son état : **Préparation prête**, **En préparation** pendant que The Machine la prépare, ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a trouvée terminée, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche les journées une par une. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut (ou sélectionnez **Afficher les jours précédents**) pour voir les jours précédents. La vue remonte jusqu’à une semaine avant la connexion de votre agenda, et une ligne en haut indique à partir de quel jour. Une fois votre [historique](history.md) chargé, elle remonte environ un an en arrière.
- **Semaine** affiche une grille du lundi au dimanche. Sur téléphone, elle affiche trois jours.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent. Touchez-en un pour afficher la liste de la journée.

**Aujourd’hui**, ‹ et › en haut de l’écran permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille hebdomadaire, les événements qui ont lieu à la même heure s’affichent côte à côte, tout en restant lisibles. Les autres sont indiqués par **+N**. Touchez cette indication pour afficher la journée dans l’agenda.

## Ouvrir un élément

Cliquez sur une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, par exemple celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : date, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et projets associés à la réunion, sont des liens vers leur page. Si l’invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou, à défaut, son adresse.

Pour une réunion avec une tâche, la ligne ouvre la réunion et son libellé (**Tâche**, **Préparation prête**) ouvre la tâche. Sur téléphone, ouvrez la réunion et touchez la tâche sous **Tâche**.

**Ouvrir dans Google Agenda** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite ouvre l’événement dans l’application correspondante. La consultation ne modifie rien.

Une salle de réunion réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion s’affiche sous le nom du service, par exemple Zoom, Google Meet ou Teams, ou comme **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Agenda s’affichent sous **Fichiers**. Chacun renvoie vers son emplacement. Votre Machine ne conserve que le titre et le lien, jamais le fichier.

## Voyages et événements

Quand une réservation de vol, d’hôtel, de maison de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking d’aéroport arrive dans vos e-mails, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quel que soit le compte de messagerie concerné : le train pour l’aéroport, les vols, la voiture, le séjour et le trajet retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence à la fin de l’autre.

Le voyage s’affiche sous la forme d’une bande sur les jours concernés. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre siège.

Les billets pour un concert, un match, un festival ou une conférence créent un événement, un par événement, avec son lieu, le code de réservation, le siège et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre compte professionnel est classé Travail, sinon il est classé Personnel. Les billets pour un événement pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et votre hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Si le voyage ne comprend aucun hébergement, rien n’est indiqué au sujet des nuits.

- Chaque ligne indique l’expéditeur de la réservation, par exemple **Depuis Example Tickets**, et ouvre l’e-mail correspondant.
- Si une tâche vient de l’e-mail, par exemple pour payer les billets, **Ouvrir la tâche** l’affiche.
- Une réservation modifiée met sa ligne à jour. Une réservation annulée est supprimée. Lorsque toutes les réservations sont annulées, le voyage ou l’événement est également supprimé.
- Une réservation pour une autre personne, comme le vol d’un collègue que l’on vous a transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs détails dans un format que votre Machine peut lire sans IA. Pour celles qui n’en contiennent pas, comme un e-mail transféré ou celui d’un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques-uns à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois l’historique chargé.

## Notes et transcription de réunion

Les détails d’une réunion comprennent deux parties. **Notes** est le résumé : décisions et tâches à effectuer. **Transcription** reprend mot pour mot ce qui a été dit. Elle est repliée au départ, avec sa durée. Sélectionnez **Afficher** pour l’ouvrir.

Si le contenu ne se charge pas, une nouvelle tentative se lance automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Chaque partie propose ses propres options **Ajouter des notes** ou **Ajouter une transcription**, **Importer un fichier** Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans celle-ci. Pour une réunion que vous pouvez modifier, **Notes** sous le formulaire permet de les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription. Elles portent la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **Depuis Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : si les deux sont disponibles, les deux s’affichent.

Des notes peuvent aussi être ajoutées à l’événement de la réunion dans l’agenda, après le début de celle-ci, ou envoyées par e-mail par Zoom ou Gemini. Une fois la réunion terminée, The Machine crée des tâches à partir de ces notes uniquement si elles indiquent clairement des étapes à suivre. Si les mêmes notes arrivent par deux moyens, une seule tâche est créée, avec la réunion comme source : « Source : notes de » la réunion.

Les promesses faites en votre nom pendant une réunion comptent aussi, y compris dans les notes qu’un collègue vous transfère. Deux types de promesses font d’abord l’objet d’une vérification : une personne avec qui vous n’avez jamais échangé affirme que vous avez accepté un travail gratuit, une baisse de prix ou un paiement ; ou quelqu’un demande l’envoi d’éléments à une adresse que vous n’avez jamais utilisée.

Lorsque les notes ou la transcription d’une réunion sont disponibles, The Machine rédige ses propres notes, indiquées par **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans jamais les remplacer.

Elles comprennent un bref résumé, les décisions et les tâches à effectuer avec les personnes qui en sont responsables, dans la langue de la réunion, ainsi qu’une ou deux sections adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour bien identifier les noms et les rôles, The Machine lit la transcription (ou les notes de l’application, si elle n’est pas disponible), les personnes invitées telles qu’elles sont connues dans votre Graph, les réunions précédentes avec ces personnes et les promesses encore ouvertes.

Les noms mal compris dans la transcription sont écrits comme dans votre Graph. En cas d’incertitude, The Machine le précise : « Dentrion (probablement Deltrian) ». Une personne dont le nom n’est pas mentionné n’en reçoit un que si son identité est évidente. Le poste ou l’organisation d’une personne mentionnés pendant la réunion s’affichent sous **Personnes**, et votre Graph les mémorise.

**Vérifié par rapport au diaporama** répertorie les chiffres, noms ou faits mentionnés pendant la réunion qui diffèrent de ceux indiqués dans un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux invités autour de la date de la réunion, ainsi que vos propres documents pertinents provenant de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont indiqués.

Cette opération est effectuée une fois par réunion, avec votre modèle d’arrière-plan moins coûteux, dans les limites de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, l’option **Réessayer** s’affiche.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple : « ajoute cette transcription à la réunion du conseil d’aujourd’hui ». Une transcription est ajoutée dans Transcript, un résumé dans Notes. Dans l’Agenda, une réunion qui en contient affiche **Notes** ou **Transcription**.

The Machine lit les deux pour trouver les suivis de la réunion. Ils sont classés Travail ou Personnel comme la réunion et ne sont transmis à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion sont accessibles partout où vous la trouvez : sur une chronologie, dans une recherche de messages ou comme source d’une tâche. **Invitation d’origine** dans le menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur téléphone, elle s’ouvre sur son propre écran : touchez **Retour** en haut à gauche, ou utilisez le bouton Retour du téléphone, pour revenir à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** en ajoute un (sur téléphone, l’option se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et une heure. Cliquez sur un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

**Lieu** suggère des endroits au fil de votre saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses provenant d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots saisis sont envoyés pour la recherche. Choisissez une suggestion ou gardez votre propre texte.

Avec une Machine auto-hébergée, vous pouvez aussi choisir votre propre service de recherche d’adresses Photon, ou le désactiver : `place_search` dans `config.json`.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option est disponible uniquement dans votre propre agenda. Les personnes invitées sont indiquées au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2**. Google envoie les invitations lorsque vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un point de ramassage. Les changements sont indiqués précisément et ne sont appliqués que si vous sélectionnez **Ajouter**, **Enregistrer** ou **Supprimer**.

Vous n’avez pas encore de réunion ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre les Connexions : connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou inversement, The Machine crée une tâche au sujet de l’événement le plus récent. Elle peut rédiger un court message pour le déplacer ou proposer de le refuser. Rien n’est envoyé sans votre approbation.

Un événement qui chevauche plusieurs autres événements donne lieu à une seule tâche, au sujet de cet événement. Tout nouveau chevauchement s’y ajoute tant que la tâche est ouverte. Une fois terminée ou écartée, elle ne réapparaît que si une réunion est créée ou modifiée par la suite.

Les événements sur toute la journée, libres ou provisoires ne sont jamais pris en compte, et chaque conflit n’est signalé qu’une fois. Les lieux de travail, plages de concentration et absences du bureau définis dans Google ne sont pas pris en compte non plus. Il en va de même pour un bloc que vous avez créé et qui contient d’autres réunions, comme une journée au bureau : seules les réunions qu’il contient peuvent créer un conflit. Un bloc sans autre participant ni réunion, comme un vol, peut toutefois créer un conflit avec un événement qui comprend d’autres personnes.

Une tâche Travail indique seulement qu’il y a un conflit, pour que votre équipe ne voie jamais l’événement personnel. Vous seul voyez les événements concernés : les deux premiers, puis le nombre d’autres événements. Une tâche sur laquelle vous n’avez rien fait se ferme automatiquement si le conflit concerne une autre tâche ou s’il n’existait finalement pas.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer la réunion**. Elle contient un bref résumé :

- **Qui :** leur identité, d’après votre Graph, et des informations sur leur parcours quand elles sont disponibles.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si ces informations sont utiles pour la réunion.
- **Jusqu’ici :** les sujets abordés, les demandes et les offres, ainsi que leur état d’avancement. Après la réunion, les messages concernés sont ajoutés comme sources de la tâche.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec ces mêmes personnes, chaque ligne indiquant la réunion ou le message d’origine.
- **Promesses en attente :** ce que vous ou ces personnes devez encore faire, d’après les promesses enregistrées dans votre Machine.
- **Questions en suspens :** les questions qui n’ont pas encore de réponse.
- **À décider ou à apporter :** les décisions à prendre ou les éléments à apporter, ainsi que les sujets susceptibles de les intéresser.

Si de nouveaux messages concernant la réunion arrivent ensuite, leur contenu apparaît en haut sous **Modifié depuis :**. Le reste du résumé reste inchangé.

La tâche arrive le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Elle est là pour être consultée : sélectionnez **Fait** une fois que vous l’avez lue. Une promesse ou une question qui nécessite une action donne lieu à sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez ce que vous savez. The Machine vous répond ou intègre votre note au résumé, par exemple dans **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis le résumé.

**S’entraîner pour cette réunion** est une version préliminaire, désactivée par défaut. Pour l’activer, il faut que `meeting_practice` soit activé dans le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Une fois la fonction activée, si un résumé Travail contient un historique et des éléments à régler, sélectionnez **S’entraîner pour cette réunion**. Vous pouvez ajouter un objectif. Saisissez votre réponse ou utilisez le micro, vérifiez les mots, puis touchez **Répondre**. Une simulation pose jusqu’à trois questions en fonction du résumé et de vos réponses. Elle ne sait pas ce que les autres pensent. Si une voix locale est disponible, elle peut lire les questions à voix haute après que vous avez utilisé le micro.

Une réunion au sujet de laquelle vous venez d’envoyer un e-mail a souvent déjà une tâche et n’a alors pas de résumé. **S’entraîner pour cette réunion** figure plutôt sur cette tâche jusqu’au début de la réunion, et s’appuie sur son contenu et ses messages.

Lorsque [Parler en direct](talk-live.md) est configuré, sélectionnez **S’entraîner à l’oral** pour répéter à voix haute. La personne simulée parle en premier et réagit à vos réponses, pendant 10 minutes maximum. Ses répliques sont indiquées comme **Simulation**. Rien de ce qui est dit n’est conservé dans le chat de la tâche.

Après une réponse, sélectionnez **Recevoir des commentaires** pour connaître une occasion manquée et obtenir une réponse plus efficace, si le résumé contient suffisamment d’éléments. L’entraînement utilise les paramètres de votre modèle et de saisie vocale. Il ne peut rien approuver, envoyer de messages, faire de promesses ni entraîner The Machine. Fermez la session pour l’abandonner. Utilisez le chat habituel pour conserver les modifications souhaitées.

Les réunions précédentes sont prises en compte lorsqu’une personne extérieure y a participé, quel que soit le titre de la réunion ou l’adresse utilisée. The Machine lit les notes conservées par votre Machine : les vôtres, celles de votre application de réunion ou celles qui vous ont été envoyées par e-mail. À défaut, elle consulte la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes ont plus de poids, et un sujet réglé depuis n’est plus indiqué comme étant en suspens.

Les notes et les messages de l’[Historique](history.md) sont également pris en compte. Le résumé peut donc inclure des réunions qui ont eu lieu avant que vous commenciez à utiliser The Machine.

Un résumé Travail ne consulte aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Son texte reste privé : un transfert ne l’inclut jamais et il ne peut pas être envoyé pour révision. S’il n’y a pas de notes, ces lignes ne s’affichent pas.

Le résumé utilise les informations déjà présentes dans votre Machine. Pour une première réunion avec une personne d’une entreprise, il consulte aussi la page d’accueil du site Web de l’entreprise.

The Machine effectue également une courte recherche sur le Web à partir du nom de la personne et de celui de son entreprise. Elle utilise votre propre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous avez configuré un fournisseur de recherche dans OpenClaw, elle utilise celui-ci. Si vous utilisez une clé API OpenAI ou un autre modèle sans fournisseur de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec le compte connecté, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls le nom public de la personne, le nom de son entreprise et le site Web sont envoyés pour la recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle choisit le lien et rien ne le vérifie : ouvrez-le avant de vous fier à son contenu. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut avoir un résumé avant même que vous ayez échangé un mot : l’activité de l’entreprise, ce que cela signifie pour vous et, si l’information est disponible, l’identité de la personne. Si vous n’avez que son prénom, les résultats de recherche ne sont conservés que s’ils désignent une seule personne. Si **Rechercher les contacts pro** est désactivé dans Paramètres, Sécurité, aucune recherche n’est effectuée, sur le Web ou ailleurs.

Une réunion récurrente ne donne lieu à un résumé que si quelque chose s’est passé depuis la dernière fois : un message, des notes ou une promesse. Le résumé présente les nouveautés, et non le contenu du précédent. Il arrive une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe ne donne lieu à un résumé que si des notes antérieures de la même série (ou du même titre, avec l’un des membres de l’équipe) indiquent un élément qui vous concerne : une tâche que vous devez effectuer, une question qui vous est adressée, une décision à prendre ou une promesse que vous avez faite. Les tâches dues uniquement par des collègues ne donnent pas lieu à un résumé. The Machine ne recherche pas d’informations sur vos collègues. Le résumé arrive si possible le matin même de la réunion.

Si rien d’utile n’est à signaler, aucune tâche n’est créée. Les réunions personnelles et refusées n’en donnent pas lieu non plus. Une réunion déplacée conserve sa tâche à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un résumé, les résumés des réunions à venir encore ouverts sont réécrits une fois sous leur nouvelle forme. Leur titre, leurs sources et leur place dans la liste restent les mêmes. Un résumé que vous avez modifié, mis en attente ou fermé reste inchangé. C’est aussi le cas d’un résumé pour une réunion qui commence dans quelques minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**, accessible d’un seul geste depuis son chat.
