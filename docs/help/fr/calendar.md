---
title: Agenda
area: calendar
summary: La semaine à venir en un seul endroit : réunions, tâches à échéance, tâches en attente et promesses.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 20ceba23bd9a451f
---
## Ce qui s’affiche

Vos journées à partir d’aujourd’hui, avec :

- les réunions des agendas que vous avez connectés,
- les tâches arrivées à échéance ce jour-là et les tâches en attente le jour où elles reviennent,
- les suivis des tâches transférées,
- les promesses avec une date,
- les [voyages et événements](calendar.md#trips-and-events) issus de vos e-mails de réservation et de billets.

Une réunion présente dans deux agendas ne s’affiche qu’une fois. Un agenda qu’une personne a partagé avec vous affiche ses événements en grisé, avec son prénom ; ces événements ne créent jamais de tâche. Les événements sur une journée entière ou sur plusieurs jours s’affichent comme des événements d’une journée entière, chaque jour concerné. Dans Agenda, un voyage s’affiche en premier chaque jour qu’il couvre. Dans Semaine et Mois, il apparaît sous la forme d’une seule bande sur tous les jours concernés, par exemple « Voyage à Lisbonne ».

Un projet élaboré ensemble compte comme une seule promesse, indiquée par « Avec » et son nom. Une promesse concernant une réunion de la journée avec cette même personne s’affiche sur la ligne de la réunion.

**En retard** s’affiche en premier. Une réunion avec une tâche en cours affiche son état : **Préparation prête**, **En préparation** ou **Tâche**. Une tâche qui semble terminée, parce que vous y avez déjà répondu ou que son exécution l’a trouvée terminée, ne s’affiche pas comme **Échéance**.

## Agenda, semaine ou mois

- **Agenda** affiche chaque journée. Faites défiler vers le bas pour voir les jours suivants, ou vers le haut pour les jours précédents, ou sélectionnez **Afficher les jours précédents**. L’agenda remonte jusqu’à une semaine avant la connexion de votre calendrier, et une ligne en haut indique à partir de quel jour. Une fois son [historique](history.md) importé, il remonte à environ un an.
- **Semaine** affiche une grille du lundi au dimanche. Sur un téléphone, trois jours s’affichent.
- **Mois** affiche le mois entier. Sur ordinateur, jusqu’à trois éléments s’affichent par jour. Sur téléphone, des points s’affichent. Touchez un jour pour afficher sa liste.

**Aujourd’hui**, ‹ et › en haut permettent de parcourir les semaines ou les mois. La vue choisie est mémorisée sur cet appareil.

Dans la grille hebdomadaire, les événements qui ont lieu à la même heure s’affichent côte à côte et restent lisibles. Les autres apparaissent sous la forme **+N**. Sélectionnez cette indication pour ouvrir la journée dans l’agenda.

## Ouvrir un élément

Sélectionnez une ligne pour ouvrir le chat de la tâche, la promesse, le voyage ou l’événement, ou la réunion. Pour une réunion que vous ne pouvez pas modifier ici, comme celle d’une autre personne ou une réunion avec des invités, les détails s’affichent : date, lieu et participants. Les personnes connues de votre Graph, ainsi que les organisations et les projets associés à la réunion, renvoient vers leur page. Si l’invitation ne donne pas le nom d’une personne, son nom dans votre Graph s’affiche, ou, à défaut, son adresse.

**Ouvrir dans Google Calendar** (ou **Ouvrir dans Outlook**) dans le menu **⋮** en haut à droite ouvre l’événement dans le service correspondant. Le simple fait de le consulter ne change rien.

Une salle de réunion réservée pour une réunion s’affiche sous le lieu, jamais comme une personne ni dans votre Graph.

Un lien de réunion s’affiche sous le nom de son service, comme Zoom, Google Meet ou Teams, ou sous **Appel vidéo**. Ouvrez la réunion pour la rejoindre.

Les fichiers joints à une invitation Google Calendar s’affichent sous **Fichiers**. Chacun renvoie vers son emplacement. Votre Machine ne conserve que le titre et le lien, jamais le fichier.

## Voyages et événements

Quand une réservation de vol, d’hôtel, de location de vacances, de train, de bus, de ferry, de voiture de location, de taxi ou de parking d’aéroport arrive dans vos e-mails, votre Machine l’ajoute à un voyage. Les réservations d’un même trajet sont regroupées dans un seul voyage, quelle que soit la boîte mail concernée : le train jusqu’à l’aéroport, les vols, la voiture, le séjour et le trajet de retour. Les réservations sont regroupées lorsque leurs dates se chevauchent ou que l’une commence à la fin de l’autre.

Le voyage s’affiche sous la forme d’une seule bande sur les jours concernés. Ouvrez-le pour voir chaque réservation dans l’ordre chronologique, avec ses horaires, son adresse, son code de réservation et votre place.

Les billets de concert, de match, de festival ou de conférence créent un événement, un par événement, avec son lieu, son code de réservation, votre place et le nombre de billets. Une deuxième commande pour le même événement est ajoutée au même événement. Un événement réservé depuis votre boîte mail professionnelle est classé Travail, sinon Personnel. Les billets pour un événement qui a lieu pendant un voyage sont ajoutés au voyage.

Pour un voyage à venir, votre Machine indique ce qui manque, par exemple **Aucun hébergement réservé pour 2 nuits**, ou l’absence de réservation entre l’aéroport et votre hôtel. Ces lignes sont grisées et portent la mention **Aucune réservation**. Un voyage sans hébergement ne donne aucune indication sur les nuits.

- Chaque ligne indique l’origine de la réservation, par exemple **Depuis Example Tickets**, et ouvre l’e-mail correspondant.
- Si l’e-mail a créé une tâche, par exemple pour payer les billets, **Ouvrir la tâche** l’affiche.
- Une réservation modifiée met à jour sa ligne, et une réservation annulée est supprimée. Quand toutes les réservations sont annulées, le voyage ou l’événement est également supprimé.
- Une réservation pour quelqu’un d’autre, comme le vol d’un collègue qui vous a été transféré, n’apparaît pas dans vos voyages.

La plupart des confirmations contiennent leurs détails sous une forme que votre Machine peut lire sans IA. Pour celles qui n’en contiennent pas, comme un e-mail transféré ou un petit site de réservation, votre [modèle](model.md) lit l’e-mail en arrière-plan, quelques e-mails à la fois, et attend si vous approchez de votre limite d’utilisation. Les e-mails de réservation de l’année couverte par l’[historique](history.md) conservé par votre Machine sont lus en arrière-plan une fois l’historique importé.

## Notes et transcription de réunion

Les détails d’une réunion comprennent deux parties. **Notes** contient le résumé : décisions et actions à mener. **Transcription** reprend mot pour mot ce qui a été dit. Elle est repliée par défaut et indique sa durée ; **Afficher** permet de l’ouvrir.

Si le contenu ne se charge pas, une nouvelle tentative est lancée automatiquement pendant environ une demi-minute. Ensuite, touchez **Réessayer**.

Les notes et la transcription ont chacune leur propre bouton **Ajouter des notes** ou **Ajouter une transcription**, ainsi qu’une option **Importer un fichier** pour un fichier Markdown ou texte, **Modifier** et **Retirer** (touchez deux fois). Le contenu ajouté à l’une reste dans cette partie. Pour une réunion que vous pouvez modifier, sélectionnez **Notes** sous son formulaire pour les ouvrir.

Si [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) est connecté, ses notes s’affichent dans Notes et sa transcription dans Transcription, avec la mention **De Zoom**, **De Google Meet**, **De Teams**, **Depuis Granola**, **Depuis Fireflies** ou **Depuis Notion**. Elles ne remplacent jamais ce que vous avez ajouté : lorsque les deux sont présentes, elles s’affichent toutes les deux.

Les notes peuvent aussi être ajoutées à l’événement correspondant dans l’agenda, après le début de la réunion, ou envoyées par e-mail par Zoom ou Gemini. Après la réunion, The Machine crée des tâches à partir de ces notes uniquement si elles indiquent clairement les prochaines étapes. Si les mêmes notes arrivent par deux moyens, elles ne créent qu’une seule tâche, dont la réunion est la source : « Source : notes de » la réunion.

Les promesses faites pour vous pendant une réunion sont prises en compte, y compris dans les notes transférées par un collègue. Deux types de promesses sont d’abord vérifiés : une personne avec qui vous n’avez jamais traité qui affirme que vous avez accepté du travail gratuit, une réduction ou un paiement, et une demande d’envoyer des éléments à une adresse que vous n’avez jamais utilisée.

Quand les notes ou la transcription d’une réunion arrivent, The Machine rédige ses propres notes, avec la mention **The Machine, avec le contexte**. Elles s’affichent à côté des vôtres et de celles de l’application, sans les remplacer.

Elles comprennent un bref résumé, les décisions et les actions à mener avec le nom des responsables, dans la langue de la réunion, ainsi qu’une ou deux parties adaptées au type de réunion, comme les objections lors d’un appel commercial. Pour bien identifier les noms et les rôles, The Machine lit la transcription (ou les notes de l’application, si elle n’est pas disponible), les participants tels que votre Graph les connaît, les réunions précédentes avec eux et les promesses en cours.

Les noms mal retranscrits sont remplacés par ceux de votre Graph. En cas d’incertitude, The Machine le précise : « Dentrion (probablement Deltrian) ». Un nom n’est attribué aux personnes qui n’ont pas été nommées que si leur identité est claire. La profession ou l’organisation d’une personne mentionnée pendant la réunion s’affiche sous **Personnes**, et votre Graph l’enregistre.

**Vérifié par rapport au diaporama** répertorie les nombres, les noms ou les faits évoqués pendant la réunion qui contredisent un fichier partagé. The Machine vérifie les fichiers envoyés par e-mail aux participants autour de la date de la réunion, ainsi que vos propres documents pertinents dans [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Les fichiers vérifiés sont indiqués.

Cette vérification a lieu une fois par réunion, avec votre modèle d’arrière-plan le moins coûteux, dans les limites de votre utilisation. Pendant la rédaction, la réunion affiche **Rédaction des notes…**. Si la rédaction échoue, l’option **Réessayer** s’affiche.

The Machine peut aussi les ajouter. Demandez-le dans une tâche, par exemple « ajoute cette transcription à la réunion du conseil d’aujourd’hui ». Une transcription est ajoutée dans Transcription, un résumé dans Notes. Une réunion qui en contient affiche **Notes** ou **Transcription** dans l’agenda.

The Machine lit les deux pour trouver les suivis de la réunion. Ils sont classés Travail ou Personnel, comme la réunion, et ne sont envoyés à votre équipe que si la réunion l’est aussi.

Les détails d’une réunion s’affichent partout où vous l’ouvrez : sur une chronologie, dans les résultats d’une recherche de messages ou comme source d’une tâche. **Invitation d’origine** dans le menu **⋮** en haut à droite affiche l’invitation telle qu’elle a été reçue. Sur un téléphone, elle s’ouvre dans un écran dédié : **Retour** en haut à gauche, ou le bouton de retour du téléphone, vous ramène à l’écran précédent.

## Ajouter ou modifier un événement

Vous pouvez modifier votre propre agenda Google ici. Outlook et les autres agendas sont en lecture seule. **Nouvel événement** permet d’en ajouter un (sur un téléphone, l’option se trouve sous **+** dans la barre supérieure) : choisissez l’agenda, un titre et une heure. Sélectionnez un événement sans invités dans cet agenda pour le modifier ou le **Supprimer** (touchez deux fois).

**Lieu** suggère des endroits au fur et à mesure de votre saisie : d’abord ceux que vous avez déjà utilisés et ceux de vos organisations, puis des adresses provenant d’[OpenStreetMap](https://www.openstreetmap.org), une carte gratuite. Seuls les mots que vous saisissez sont envoyés pour la recherche. Choisissez une suggestion ou gardez votre propre texte.

**Inviter** permet d’ajouter des personnes de votre Graph ou n’importe quelle adresse e-mail. Cette option n’est disponible que dans votre propre agenda. Les destinataires de l’invitation sont indiqués au-dessus du bouton, qui précise leur nombre : **Ajouter et inviter 2**. Google envoie les invitations lorsque vous touchez le bouton, pas avant. Sans invités, personne ne reçoit d’invitation ni de mise à jour.

Une tâche peut aussi proposer une modification, par exemple l’ajout d’un lieu de prise en charge. Elle indique précisément ce qui va changer. Seule l’action **Ajouter**, **Enregistrer** ou **Supprimer** de votre part l’effectue.

Aucune réunion pour le moment ? Si aucun agenda n’est connecté, **Connecter votre agenda** ouvre Connexions. Connectez [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) ou [un autre agenda](other-calendars.md).

## Conflits avec votre autre agenda

Lorsqu’une réunion professionnelle chevauche un événement de votre agenda personnel, ou l’inverse, The Machine crée une seule tâche à propos de l’événement le plus récent. Elle peut rédiger un court message pour le déplacer ou proposer de le décliner. Rien n’est envoyé avant votre approbation.

Un événement qui chevauche plusieurs autres événements ne crée qu’une tâche, à son sujet. Un nouveau conflit est ajouté à cette tâche tant qu’elle est en cours. Une fois la tâche terminée ou écartée, seul un événement créé ou modifié par la suite peut la faire réapparaître.

Les événements d’une journée entière, les événements où vous êtes libre et les événements provisoires ne sont jamais pris en compte. Chaque conflit n’est signalé qu’une fois. Le lieu de travail, le temps de concentration et le statut d’absence du bureau de Google ne sont pas pris en compte non plus. Un bloc créé par vous qui contient d’autres réunions, comme une journée au bureau, ne compte pas non plus : seules les réunions qu’il contient peuvent créer un conflit. En revanche, un bloc sans autre participant ni réunion, comme un vol, peut créer un conflit avec un événement auquel d’autres personnes participent.

Une tâche Travail indique uniquement qu’il y a un conflit, afin que votre équipe ne voie jamais l’événement personnel. Vous seul voyez les événements concernés : les deux premiers, puis le nombre des autres. Une tâche à laquelle vous n’avez pas touché se ferme automatiquement si son conflit correspond à une autre tâche ou n’en était finalement pas un.

## Préparer vos réunions

Avant une réunion avec des personnes extérieures à votre entreprise, The Machine crée une tâche : **Préparer la réunion**. Elle contient un bref compte rendu :

- **Qui :** leur identité, d’après votre Graph, et quelques éléments de leur parcours s’ils sont connus.
- **Organisation :** l’activité de leur entreprise, ses clients et ses tarifs, si cela est utile pour la réunion.
- **Jusqu’ici :** les sujets abordés, les questions posées et les propositions faites, ainsi que leur état d’avancement. Une fois la réunion passée, ces messages sont les sources de la tâche.
- **Déjà convenu :**, **Modifié depuis :** et **Encore à faire :** les éléments issus des réunions précédentes avec les mêmes personnes, chaque ligne indiquant la réunion ou le message dont elle provient.
- **Promesses en cours :** ce que vous ou les autres devez encore faire, d’après les promesses enregistrées sur votre Machine.
- **Questions en suspens :** ce qui n’a pas encore reçu de réponse.
- **À décider ou à apporter :** les sujets à trancher ou les éléments à apporter, ainsi que les points qui les intéresseront probablement.

Le compte rendu est créé le matin d’un jour ouvré : le jour même si la réunion a lieu l’après-midi, sinon le jour ouvré précédent. Il est à lire : il passe à **Fait** une fois que vous l’avez lu. Une promesse ou une question qui nécessite une action crée sa propre tâche.

Posez une question sur la réunion dans son chat ou ajoutez ce que vous savez : The Machine vous répond ou intègre votre note au compte rendu, par exemple dans **À décider ou à apporter**, et en tient compte. Rien n’est envoyé depuis un compte rendu.

Les réunions précédentes sont prises en compte si elles comptaient une personne extérieure, quel que soit leur intitulé ou l’adresse utilisée par cette personne. The Machine lit les notes conservées par votre Machine : les vôtres, celles de votre application de réunion ou celles qu’elle vous a envoyées par e-mail ; à défaut, elle lit la transcription ou les notes de l’événement dans l’agenda. Les notes les plus récentes comptent davantage, et un point réglé depuis n’est plus indiqué comme étant en suspens.

Les notes et les messages de l’[Historique](history.md) sont également pris en compte. Le compte rendu connaît ainsi les réunions qui ont eu lieu avant vos débuts.

Un compte rendu professionnel ne lit aucune note personnelle ni aucun contenu provenant de la Machine d’une autre personne. Son contenu reste privé : un transfert ne l’emporte jamais, et il ne peut pas être envoyé pour révision. Sans notes, ces lignes ne s’affichent pas.

The Machine utilise les informations déjà présentes sur votre Machine. Pour une première réunion avec une personne travaillant dans une entreprise, elle consulte aussi la page d’accueil du site de l’entreprise.

The Machine effectue aussi une recherche rapide sur le Web à partir de leur nom et de leur entreprise. Elle utilise le fournisseur de recherche configuré dans OpenClaw ou, à défaut, votre propre compte ChatGPT ou Claude, ce qui consomme une petite partie de votre forfait. Si vous utilisez une clé API OpenAI ou un autre modèle sans fournisseur de recherche, aucune recherche n’est effectuée. Pour désactiver uniquement la recherche avec votre compte, définissez `meeting_prep_signin_search` sur `false` dans `config.json`.

Seuls leur nom public, le nom de leur entreprise et le site Web sont envoyés pour la recherche, jamais vos messages. Les résultats sont accompagnés d’un lien et réutilisés pendant 30 jours. Avec ChatGPT, le modèle indique le lien, mais rien ne le vérifie : ouvrez-le avant de vous fier à son contenu. Le chat de la tâche affiche **A cherché sur le web**.

Ainsi, une première réunion que vous avez acceptée peut avoir son compte rendu avant même que vous ayez échangé un mot : l’activité de leur entreprise, ce que cela signifie pour vous et, si ces informations sont connues, leur identité. Si seul leur prénom est connu, les résultats de la recherche ne sont conservés que s’ils désignent une seule personne. Si l’option **Rechercher les contacts pro** est désactivée dans Paramètres, Sécurité, aucune recherche n’est effectuée.

Une réunion récurrente n’a de compte rendu que s’il y a du nouveau depuis la fois précédente : un message, des notes ou une promesse. Le compte rendu indique les nouveautés, pas le contenu du précédent. Il est créé une fois la réunion précédente terminée, pour deux réunions récurrentes par jour au maximum.

Une réunion avec votre seule équipe n’a un compte rendu que si les notes précédentes de la même série (ou du même intitulé, si au moins l’une d’elles comporte des notes) indiquent un point qui vous concerne : une action en cours qui vous revient, une question qui vous est destinée, une décision à prendre ou une promesse de votre part. Les actions qui incombent uniquement à vos collègues ne suffisent pas. The Machine ne recherche pas d’informations sur vos collègues. Si possible, le compte rendu est créé le matin de la réunion.

S’il n’y a rien d’utile à indiquer, aucune tâche n’est créée. Les réunions personnelles et celles que vous avez déclinées n’en créent pas. Si une réunion est déplacée, sa tâche est conservée à la nouvelle heure. Une tâche écartée ne réapparaît pas, et celle d’une réunion annulée se ferme automatiquement.

Si une mise à jour modifie le contenu d’un compte rendu, les comptes rendus déjà ouverts des réunions à venir sont réécrits une seule fois avec les nouvelles informations. Leur titre, leurs sources et leur place dans votre liste ne changent pas. Un compte rendu que vous avez modifié, mis en attente ou fermé reste inchangé, tout comme celui d’une réunion qui commence dans les prochaines minutes.

Les détails de la réunion affichent sa tâche sous **Tâche**. Touchez-la pour ouvrir son chat.
