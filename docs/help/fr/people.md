---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 3908f68c3b8eb6cb
---
Toutes les personnes avec qui vous êtes en contact, en commençant par les plus proches, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de personne tant que vous n’y répondez pas. Ils apparaissent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme une personne** en ajoute une. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Recherchez un nom ou décrivez la personne que vous cherchez, par exemple *avocats à Londres* : voir [Rechercher](graph.md#search).

Une boîte de réception partagée (info@, service client, nom propre d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

Une personne apparaît dans la liste dès que son nom est connu. Un chat dont l’expéditeur n’a pas encore de nom reste dans la **Boîte de réception** et rejoint la liste Personnes quand son nom est disponible. Le nom d’un service (LinkedIn, Slack) n’est jamais utilisé comme le sien.

## Page d’une personne

Le lien en haut vous ramène à l’endroit d’où vous avez ouvert la page : **Boîte de réception**, **Tâches** ou **Agenda**, ou **Personnes** si vous l’avez ouverte depuis la liste des personnes. Le fonctionnement est le même sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne qui résume votre relation (« Vous échangez chaque jour · dernier contact hier · prochaine réunion le mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, une date s’affiche. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son rôle pour vous, son type de contact, Travail ou Perso, ainsi que votre famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont la personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack, ou le fil Slack le plus récent entre vous.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses de part et d’autre, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est clair qu’il s’agit de la même personne, par exemple si une adresse e-mail professionnelle est en copie de son adresse personnelle. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé, et que le nom de son entreprise ou son nom de famille correspond.

Si le message **Impossible de charger cette page.** apparaît, touchez **Réessayer**. S’il réapparaît, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques lignes en haut de la page d’une personne : les décisions, demandes, projets ou promesses, avec le nom de toutes les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour. Il est actualisé en quelques heures si la situation évolue, par exemple en cas de nouvelle échéance ou de retrait d’une demande.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** ou **Garder la mienne**. **Laisser The Machine l’écrire** lui redonne la main.

Les préparatifs de réunion utilisent le résumé, mais uniquement les lignes du contexte de cette tâche, Travail ou Perso. Il reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une seule source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Celles qui ont des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont privées : le Graph de l’équipe n’affiche que ce qu’autorisent vos règles de partage. Sur une page, **Équipe** au-dessus de la chronologie ajoute les éléments partagés par vos collègues. Chaque élément indique qui l’a partagé. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement dans la conversation, depuis la chronologie, la recherche, la boîte de réception ou une tâche. Le champ de saisie se trouve en bas. Une réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le plus récent étant ouvert. **Répondre**, **Répondre à tous** et **Transférer** apparaissent en dessous. Votre réponse est envoyée dans le fil, avec les champs **À** et **Objet** préremplis.

Le sujet du fil s’affiche en grand en haut. Chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, seuls le premier et le dernier message s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes apparaissent sous forme de cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou un espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder sous **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle que vous touchez est brièvement mis en évidence.

Dans la boîte de réception sur un grand écran, les infos sur la conversation s’affichent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran à part. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse, ainsi que le canal, **Profil** et **Nouvelle tâche**. Plus bas : ses tâches (**Afficher les tâches terminées** pour les tâches terminées), ses photos, fichiers, liens, personnes et organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut, par exemple #nom pour un canal Slack. Les groupes WhatsApp et Telegram affichent leur photo si elle est disponible. Les infos sur la conversation répertorient d’abord les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres répertoriés par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, un message en bas explique pourquoi.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer à la conversation, ou choisissez **Répondre dans le fil** sous un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Quand le statut de vos messages WhatsApp est connu, des [coches s’affichent à côté de l’heure](whatsapp.md#what-it-reads). Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et votre réponse sont centrés dans le panneau de conversation. S’il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre propose toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible provient de la partie de l’adresse e-mail située avant @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph s’affiche toujours comme un nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ que The Machine reconnaît. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

Sans profil, le nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche à son nom. Appuyer sur Entrée ou Espace lorsque le nom est sélectionné place le curseur sur la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec le message Loading… et le bouton **Réessayer** si la conversation est inaccessible.

Un chat s’affiche comme dans une application de messagerie. En haut, la photo ou les initiales de la personne, accompagnées de l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages quand un nouveau arrive, sélectionnez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur un écran à part. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste où vous étiez.

La réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se trouve dans le champ de texte. L’icône avant les noms permet de passer de l’une à l’autre de ces options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, masqués derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message. Le fil reste visible au-dessus, avec votre photo à côté de la réponse. Les destinataires tiennent sur une ligne : cliquez dessus pour modifier À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, l’objet et les premiers mots de l’e-mail auquel vous répondez restent affichés au-dessus de votre texte. Touchez-les pour lire l’e-mail en entier. La flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il se décale lorsque vous écrivez. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’acceptent que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le supprimer.

WhatsApp accepte un fichier par message. Votre texte s’affiche en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Appuyez sur **Transférer** sous un fil d’e-mails pour l’envoyer à quelqu’un d’autre. Il est envoyé comme un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’étincelle (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est représenté par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’ouvre alors dans la boîte de réception. Le bouton Retour de votre navigateur vous ramène à la page d’où provenait la conversation.

Si vous ouvrez le profil d’une personne depuis la conversation, le bouton Retour vous ramène à la même conversation, à l’endroit où vous en étiez.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message apparaît en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [interrompre l’envoi](inbox.md#open-and-reply). En cas d’échec, **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour recommencer. La réponse envoyée reste dans la conversation même si l’application ne l’a pas encore synchronisée.

Si vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est associée à cette tâche. Une relance la fait repasser à **En attente des autres**. Quand votre Machine doit lire la réponse pour savoir ce qu’elle a changé, la tâche indique que la réponse a été envoyée et que la vérification des éléments restants est en cours.

Si vous fermez la fenêtre sans envoyer votre réponse, votre texte est conservé pour la prochaine fois. Si la réponse n’a pas pu être enregistrée après que vous êtes passé à une autre conversation, un message vous en informe. Rouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité comme n’importe quel message que vous envoyez. Si un message **Envoyer plus tard** ou un transfert a été enregistré, mais n’a pas pu être mis en attente, une tâche vous permet de l’envoyer depuis cet endroit.

**Répondre** ne s’affiche que lorsque The Machine peut envoyer une réponse. Les réunions, notifications et messages partagés par des collègues ne proposent pas cette option.

## Travail et perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (votre épouse, votre père), sont classés comme Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts perso.

## Ajouter une personne

Choisissez **Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Saisissez son nom, puis son adresse e-mail et son organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même si vous n’avez pas encore échangé de messages. Son premier message sera associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle pour vous et son type de contact, Travail ou Perso. Le champ **Notes** sert à noter ce dont vous voulez vous souvenir. Les notes sont conservées après une fusion. **Enregistrer** conserve les changements. **Annuler** rétablit les valeurs précédentes.

Sur ordinateur, si le nom est trop long pour l’en-tête de modification, il est tronqué et se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification utilisent toute la largeur du contenu de la page. Les lignes des numéros de téléphone et des adresses e-mail laissent de la place pour un bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche le nom d’utilisateur public de la personne, s’il est disponible. Sinon, il indique **Profil LinkedIn**. Dans les deux cas, le profil enregistré s’ouvre.

Vos modifications sont conservées, même lorsque les informations sont recherchées à nouveau, ainsi qu’après une **Fusionner** ou une action **Annuler**. Effacez un champ pour réutiliser la valeur trouvée automatiquement. Si vous effacez le nom, celui qui figure dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites-la glisser pour la déplacer dans le cercle, puis utilisez le curseur, la molette de la souris ou le zoom par pincement pour ajuster le cadrage jusqu’à ce que toute la photo soit visible. Les grandes photos de téléphone sont réduites automatiquement et remises à l’endroit. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient être la même, leur page vous demande si c’est le cas et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe, avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées. Votre réponse apparaît brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus de cas à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’une personne que vous connaissez, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à fusionner deux personnes de domaines différents, car n’importe qui peut le saisir. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Quand seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », la fusion n’est proposée que si les personnes ont le même numéro de téléphone ou le même profil LinkedIn.

Quand seul le prénom correspond à celui d’une personne invitée à une réunion depuis un chat, ou que l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est la sienne, la fusion vous est proposée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent à cette adresse. Un contact professionnel extérieur à votre entreprise et un contact perso avec seulement un nom en commun ne sont pas associés automatiquement : ils vous sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare à nouveau si vous le faites juste après.

Pour fusionner vous-même deux personnes, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne fusionnée indique les raisons sous **Fusionné à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯, choisissez **Supprimer définitivement…**, puis **Supprimer**. Cette action supprime la personne et tout ce que votre Machine sait à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris par une importation ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mails rejetés

Quand un e-mail envoyé à une personne est rejeté, son adresse affiche **Rejetée**, avec la date. Une autre de ses adresses apparaît en premier. Si une autre adresse est connue, les nouveaux brouillons ne sont jamais envoyés à l’adresse rejetée. Si c’est sa seule adresse, la fenêtre d’envoi vous avertit, mais vous pouvez tout de même envoyer l’e-mail.

Une adresse est considérée comme rejetée si le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut est effacé si la personne vous écrit de nouveau depuis cette adresse ou si un e-mail lui est envoyé avec succès.

Même si un filtre masque un rapport de non-remise, le rejet est quand même pris en compte. Le rapport reste en dehors de la boîte de réception et ne crée ni tâche ni notification.

Si vous avez écrit à la même personne depuis la même boîte aux lettres à deux adresses et que l’une est rejetée, une relance utilise son adresse fonctionnelle et le fil d’e-mails correspondant. Même si Personnes ne relie pas ces adresses, [un nouvel envoi peut indiquer quelle adresse utiliser](follow-ups.md).

## Poste et photo

Les personnes ayant une adresse professionnelle obtiennent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive également la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêts pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve des informations, la page de la personne affiche aussi sa présentation, la date à laquelle elle a commencé son poste actuel et ses deux postes précédents. Les préparatifs en tiennent également compte. La présentation n’est utilisée que si la personne n’a pas sa propre biographie.

Vos contacts sont enrichis à partir des informations qu’ils ont déjà publiées : poste, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées par la synchronisation WhatsApp et la connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos adresses et numéros, y compris vos alias, correspondent toujours à vous, jamais à une autre personne dans votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre relation avec cette personne

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent ce rôle, comme un intitulé de poste. Il ne suffit pas qu’une personne dise être votre comptable ou votre client : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec cette personne. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle. Vous pouvez aussi choisir **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

La recherche et le chat permettent aussi de trouver des personnes par leur rôle : demandez « qu’a demandé mon comptable ? ». Si personne ne correspond encore, la recherche vous demande de qui il s’agit et conserve votre choix ici. Voir [Poser une question](keyboard.md#ask-a-question).

## Ce que The Machine sait sur une personne

Les informations sur une personne figurent sur sa page, sous **Informations connues**. Les informations générales se trouvent sous Apprentissage. **Ajouter** permet d’ajouter une information avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas** la personne permet de la remettre parmi les informations générales, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement avec **Modifier**, **Retirer**, **Ne concerne pas**, ou **Annuler** pour remettre un projet à sa place. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste Personnes. Le haut de la liste indique aussi **4 personnes mises à jour aujourd’hui** et donne leur nom. Voir [Le Graph](graph.md).

## Une tâche sur une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à son sujet. Dans un projet, **Prendre ça en charge** confie l’ensemble du projet à votre Machine comme objectif à atteindre (voir [Objectifs](dashboard.md)).
