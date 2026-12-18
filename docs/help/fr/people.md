---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: aaae2a1752631a1b
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne sont pas ajoutés tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : consultez [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est rattachée à son organisation, pas à une personne, même après que vous lui avez écrit.

Une personne apparaît dans la liste dès que son nom est connu. Un chat dont l’expéditeur n’a pas encore de nom reste dans la boîte de réception et rejoint Personnes dès que son nom arrive. Le nom du service lui-même (LinkedIn, Slack) n’est jamais utilisé comme nom de la personne.

## Page d’une personne

Utilisez **‹ Boîte de réception** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ Personnes** vous ramène à la liste. Le même lien s’affiche sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne résume vos échanges (« Discussions quotidiennes · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué par exemple par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date s’affiche. Passez le curseur dessus pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou choisissez **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (contacts Google, Google Agenda, Facebook, vos notes ou vous) : consultez [Graph](graph.md#birthday).
- **Avec vous** : son rôle pour vous, son type de contact (Travail ou Perso) et votre Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont la personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Consultez [Docs](docs.md#on-people-and-projects).
- **Aussi sur** : les autres plateformes où vous échangez avec elle. **Slack** l’ouvre dans Slack, ou ouvre votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** dont elle fait partie, les éléments **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement lorsqu’il est clair qu’ils appartiennent à la même personne, par exemple une adresse professionnelle qui apparaît en copie dans un e-mail envoyé depuis son adresse personnelle. C’est aussi le cas lorsqu’une personne avec qui vous discutez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant chaque personne. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour. Si un sujet évolue, par exemple avec une nouvelle échéance ou une demande annulée, le résumé est mis à jour en quelques heures.

Les éléments trop vagues sont omis. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source. Les messages d’une même journée sont regroupés sous une seule date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion utilisent ce résumé, mais uniquement les lignes liées au côté Travail ou Perso de la tâche. Il reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation en a une, classée de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres réunions. Une réunion indique qui y a participé, chaque personne n’étant affichée qu’une fois. Les réunions avec des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de votre équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, **Équipe** au-dessus de la chronologie ajoute les éléments partagés par vos collègues, chacun indiquant sa source. **Les miens** n’affiche que vos éléments.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme un chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche. La zone de saisie se trouve en bas. Une réponse est envoyée dans le même chat, sur LinkedIn, WhatsApp, Slack ou autre.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le dernier message ouvert et les options **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans le fil, avec les champs **À** et **Objet** déjà remplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Les longs fils affichent le premier et le dernier message. Cliquez sur **plus de messages** pour voir le reste. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur les écrans tactiles, seul le contrôle sur lequel vous appuyez est brièvement mis en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran séparé. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse, ainsi que le canal, et proposent **Profil** et **Nouvelle tâche**. Plus bas : ses tâches (**Afficher les tâches terminées** pour les tâches terminées), photos, fichiers, liens, personnes et organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton de retour vous ramène à la conversation et aux infos ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack apparaît sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo lorsqu’elle est disponible. Les infos sur la conversation répertorient les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même manière. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas explique pourquoi.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), écrivez dans la zone de saisie pour publier dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Quand leur statut est connu, vos messages WhatsApp affichent [des coches à côté de l’heure](whatsapp.md#what-it-reads). Les autres applications ne les affichent pas.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Lorsqu’il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre propose toujours **Infos sur la conversation** dans son menu.

Si le seul nom connu vient de la partie d’une adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph s’affiche quand même comme nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture où vous en étiez.

Sans profil, le nom ouvre un menu qui indique son adresse ou son numéro s’il est disponible. **Message** ouvre une conversation existante en tête-à-tête depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyez sur Entrée ou Espace lorsque le nom est sélectionné pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement… et l’option **Réessayer** si elle est inaccessible.

Un chat ressemble à une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, avec les messages les plus récents en bas. Faites défiler vers le haut pour consulter les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre sur un écran séparé. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous en étiez.

La réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se place dans votre texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour voir son adresse, ou sur × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message. Le fil reste au-dessus et votre photo s’affiche à côté. Les noms tiennent sur une ligne. Cliquez dessus pour modifier À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer, et propose **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec la possibilité de choisir **Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans la zone de saisie WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’écarte pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’acceptent que du texte. Chaque fichier apparaît au-dessus de la zone de saisie, avec un × pour le retirer.

WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé comme un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Appuyez sur le × d’une pièce jointe pour la retirer.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur Envoyer. Le menu **⋮** en haut à droite propose **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail ou autre) et **Envoyer plus tard**. Pour les messages auxquels vous ne pouvez pas répondre, il propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’y ouvre. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation et conserve votre position de lecture.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message apparaît en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [interrompre l’envoi](inbox.md#open-and-reply). En cas d’échec, le statut **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour tenter à nouveau. Une réponse envoyée reste dans la conversation même avant sa synchronisation avec l’application elle-même.

Lorsque vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est prise en compte dans cette tâche. Une relance la fait repasser à **En attente des autres**. Lorsque votre Machine doit lire la réponse pour voir ce qu’elle a changé, la tâche indique que la réponse a été envoyée et qu’elle vérifie ce qu’il reste à faire.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un avis vous indique qu’elle n’a pas été envoyée. Ouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité comme tous les messages que vous envoyez. Si un envoi différé ou un transfert a été enregistré sans pouvoir être mis en file d’attente, il attend dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer une réponse. Les réunions, notifications et messages partagés par des collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** classent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre Famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

**Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Saisissez un nom, et une adresse e-mail et une organisation si vous les connaissez. Si une personne correspond déjà à quelqu’un dans votre Graph, le formulaire l’affiche en premier afin que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans message. Son premier message est associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, son rôle pour vous, ainsi que son type Travail ou Perso. Le champ **Notes** sert à noter ce que vous voulez retenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos modifications. **Annuler** rétablit la version précédente.

Sur ordinateur, si le nom est trop long pour l’en-tête de modification, il se termine par des points de suspension. Passez le curseur dessus ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de téléphone et d’adresse e-mail laissent de la place pour un bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son identifiant public s’il est disponible. Sinon, il affiche **Profil LinkedIn**. Dans les deux cas, il ouvre le profil enregistré.

Vos modifications sont conservées même lorsque les informations de la personne sont recherchées à nouveau, ainsi qu’après une **Fusionner** ou une **Annuler**. Videz un champ pour réutiliser la valeur trouvée automatiquement. Si vous videz le nom, celui qui apparaît dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus et choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites glisser l’image dans le cercle pour la déplacer et réglez le zoom avec le curseur, la molette ou un pincement. Dézoomez jusqu’à ce que l’image entière soit visible. Les grandes photos prises avec un téléphone sont réduites et remises dans le bon sens automatiquement. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux fiches pourraient appartenir à la même personne, leur page vous demande s’il s’agit de la même personne, et le haut de la liste Personnes indique le nombre de doublons potentiels. **Vérifier** affiche les fiches sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre choix s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut saisir le même nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les associe, comme des personnes communes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut un élément supplémentaire : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Lorsque seul le prénom correspond entre des domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Lorsqu’un prénom correspond uniquement à celui d’une personne inscrite à une réunion depuis un chat, ou lorsque l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est la sienne, The Machine vous demande de confirmer. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis cette adresse. Un contact professionnel extérieur à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement : ils apparaissent comme une association à vérifier.

**Tout fusionner** regroupe toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** permet de toutes les séparer à nouveau juste après.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre personne. La page de la personne fusionnée indique la raison sous **Associée à partir de**, avec **Annuler** pour séparer à nouveau les fiches.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les détails trouvés automatiquement, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches auxquelles elle est associée sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris à la suite d’une importation ou d’une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse affiche **Rejeté** avec la date, et une autre de ses adresses apparaît en premier. Si une autre adresse est connue, les nouveaux brouillons ne sont jamais envoyés à l’adresse rejetée. Si c’est la seule adresse, une alerte s’affiche sur la feuille d’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires sur une semaine. Le statut est supprimé lorsque la personne vous écrit à nouveau depuis cette adresse ou lorsqu’un e-mail lui est envoyé avec succès.

Même si un filtre masque un avis de non-remise, le rejet est quand même pris en compte. L’avis reste en dehors de la boîte de réception, ne crée pas de tâche et n’envoie pas de notification.

Si vous avez écrit à la même personne depuis la même boîte aux lettres à deux adresses et que l’une est rejetée, un suivi utilise l’adresse qui fonctionne et son fil d’e-mails.
Même si Personnes n’associe pas ces adresses, [un nouvel envoi peut indiquer quelle adresse utiliser](follow-ups.md).

## Poste et photo

Les personnes qui ont une adresse professionnelle obtiennent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce paramètre désactive aussi la consultation du site Web avant une première réunion et la recherche sur le Web (consultez [Préparer vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque des informations sont trouvées, la page de la personne affiche aussi sa présentation, la date depuis laquelle elle occupe son poste actuel et ses deux postes précédents. Les préparations les utilisent également, mais ne reprennent la présentation que si la personne n’a pas de biographie.

Vos connexions se complètent grâce aux informations qu’elles ont déjà partagées : poste, téléphone et fuseau horaire depuis Slack, biographie et ville depuis X, titre et photo depuis LinkedIn, postes depuis les contacts Google, Salesflare et photo d’un contact depuis Salesflare lorsque ce service en conserve une. Passez le curseur sur la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées via la synchronisation WhatsApp et la connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’une Fleet Travail, une petite copie d’une photo professionnelle est ajoutée à la fiche partagée d’une personne. Les photos provenant des contacts Google, de WhatsApp, de Telegram ou de Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une autre personne dans votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et indique leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Consultez [Partager un contact](share-contact.md).

## Son rôle pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent ce rôle, comme un titre. Dire que quelqu’un est votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec cette personne. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page corrige le rôle, ou choisissez **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur une personne figurent sur sa page, sous Informations connues. Les informations générales restent sous **Apprentissage**. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Pas à propos de cette personne** en fait à nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, repliées juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à leur sujet : un rôle, leur lieu de travail, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Pour corriger une ligne, son menu **⋯** permet de le faire directement : **Modifier**, **Retirer**, **Pas à propos de cette personne** ou **Annuler** pour remettre un projet à sa place précédente. Trois lignes sont affichées. **Afficher plus** donne accès aux autres.

Une personne mise à jour aujourd’hui par votre Machine est signalée par un petit point dans la liste Personnes. Le message **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Consultez [Graph](graph.md).

## Une tâche sur une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à son sujet.
