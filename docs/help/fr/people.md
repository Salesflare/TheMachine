---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que les façons d’ajouter, de modifier, de fusionner ou de supprimer une personne.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/people/departures.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e73fb79d8a2d995
---
Toutes les personnes avec qui vous êtes en contact, en commençant par les plus proches, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent aucune fiche tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** ajoute l’expéditeur. Les champs, tags et options d’import sont identiques dans les trois listes, mais chacune a ses propres filtres : voir [Le Graph](graph.md).

Recherchez un nom ou décrivez la personne que vous cherchez, par exemple *des avocats à Londres* : voir [Rechercher](graph.md#search).

Une boîte de réception partagée (info@, service client, nom d’un commerce) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

Une personne apparaît dans la liste dès que son nom est disponible. Un chat dont l’expéditeur n’a pas encore de nom reste dans la boîte de réception et rejoint la liste Personnes quand son nom est disponible. Le nom d’un service (LinkedIn, Slack) n’est jamais utilisé à sa place.

## Page d’une personne

Le lien en haut de la page vous ramène à l’endroit d’où vous l’avez ouverte : **Boîte de réception**, **Tâches** ou Agenda, ou **Personnes** si vous l’avez ouverte depuis la liste. Le fonctionnement est le même sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne indique vos échanges (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué comme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date s’affiche. Passez la souris dessus pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. S’il y a plus de trois numéros de téléphone, **Tout afficher** affiche les autres. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son rôle auprès de vous, le type de contact Travail ou Perso et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** permet de préparer une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers et liens que vous vous êtes envoyés, ainsi que les documents et notes qui lui appartiennent ou la concernent, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres plateformes où vous échangez. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec cette personne.
- **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **N’aura pas lieu**, ainsi que les tâches ouvertes qui la concernent ou la mentionnent. Pour une tâche mise en attente, la date de reprise est indiquée), et sa **Chronologie**.

Les adresses et les chats d’une personne sont automatiquement regroupés quand il est clair qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle associée à sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel depuis le lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le problème persiste, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant chaque personne. The Machine les reformule quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour. Le résumé est mis à jour en quelques heures si quelque chose change, par exemple une nouvelle échéance ou une demande retirée.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et un nombre de messages, et s’ouvrent ensemble.

**Modifier** le résumé pour le rédiger à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée** avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

La préparation des réunions utilise ce résumé, mais seulement les lignes associées au type de tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation en a une, du plus récent au plus ancien : e-mails, réunions et leurs résumés Zoom, conversations Intercom avec **Ouvrir dans Intercom**, conversations WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une seule source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres réunions. Pour chaque réunion, les participants sont indiqués, chacun une seule fois. Les réunions avec des notes ou une transcription sont marquées **Notes** ou **Transcription**. Cliquez dessus pour les consulter.

Vos chronologies sont privées : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, affiche les informations partagées par vos collègues, avec le nom de la personne qui les a partagées. **Les miens** affiche uniquement les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres plateformes.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** se trouvent en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Le sujet d’un fil d’e-mails s’affiche en grand en haut, et chaque message apparaît sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont réduits sur une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Pour les fils longs, seuls les premier et dernier messages s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour voir les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle que vous touchez est brièvement mis en surbrillance.

Dans la boîte de réception sur un grand écran, les infos sur la conversation s’ouvrent à côté de la conversation. Sur téléphone, elles s’ouvrent sur un écran séparé. Faites défiler vers le bas pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse, ainsi que le canal. Elles proposent aussi **Profil** et **Nouvelle tâche**. En dessous, vous trouverez ses tâches (**Afficher les tâches terminées**), ses photos, ses fichiers, ses liens, ainsi que les personnes et organisations associées, avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton de retour vous ramène à la conversation et aux infos que vous avez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son nom en haut, par exemple le nom d’un canal Slack précédé de #. Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation répertorient d’abord les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son auteur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même manière. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, la raison s’affiche en bas.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), écrivez dans le champ pour envoyer un message dans la conversation, ou choisissez **Répondre dans le fil** sous un message. Une réponse à un message dans un fil s’ouvre dans ce fil. Fermez la réponse dans le fil avec **×** pour revenir à la conversation. Après avoir appuyé sur **Envoyer**, votre message s’affiche en bas de la conversation ou dans son fil.

Les messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) quand leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Quand il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre propose toujours **Infos sur la conversation** dans son menu.

Si seul le texte avant le @ dans une adresse e-mail permet d’identifier une personne, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Le nom affiché par la source ou le nom connu dans le Graph reste affiché comme un nom.

Cliquez sur le nom ou la photo de l’expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

Si aucun profil n’existe, le nom ouvre un menu affichant son adresse ou son numéro, si disponible. **Message** ouvre une conversation privée existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche associée à cette personne. Appuyez sur Entrée ou Espace lorsque le nom est sélectionné pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement… et l’option **Réessayer** si elle est inaccessible.

Un chat ressemble à une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, les messages les plus récents étant en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur un écran séparé. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

La réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se trouve dans le champ de saisie. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour voir son adresse, ou son × pour le retirer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre message.

Tous les destinataires de l’e-mail sont conservés, quel que soit leur nombre. Un e-mail peut être envoyé à 500 personnes maximum. Au-delà, The Machine vous l’indique au moment de l’envoi, et rien n’est envoyé.

Sur ordinateur, la réponse s’ouvre sous forme de carte sous le dernier message, avec le fil au-dessus et votre photo à côté. Les noms s’affichent sur une ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de choisir entre Répondre, Répondre à tous et Transférer. Il propose aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec **Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, l’objet et les premiers mots de l’e-mail auquel vous répondez restent affichés au-dessus de votre texte. Touchez-les pour lire l’e-mail en entier. La flèche de retour vous ramène au fil et enregistre votre texte comme brouillon à la fin du fil. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse à un e-mail. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’efface pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’acceptent que le texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le retirer.

WhatsApp accepte un seul fichier par message, et votre texte s’affiche en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Appuyez sur **Transférer** sous un fil d’e-mails pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Retirez une pièce jointe en appuyant sur son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pourrez modifier. Il remplace le texte saisi. **Annuler** rétablit votre texte. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite propose **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Il ouvre le même message à cet endroit. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation, à l’endroit où vous en étiez.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message s’affiche en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [interrompre l’envoi](inbox.md#open-and-reply). Si l’envoi échoue, le message **Non envoyé** s’affiche : appuyez sur **Réessayer**. Une réponse envoyée reste dans la conversation même avant sa synchronisation avec l’application.

Si vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée compte pour cette tâche. Une relance la renvoie à **En attente des autres**. Lorsque votre Machine doit vérifier l’effet de la réponse, la tâche indique que la réponse a été envoyée et que la vérification des éléments restants est en cours.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois, dans un e-mail avec les destinataires, l’objet et le champ **De** que vous avez modifiés. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un avis vous indique qu’elle n’a pas été envoyée. Rouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité comme tous les messages que vous envoyez. Si **Envoyer plus tard** ou un transfert a été enregistré, mais n’a pas pu être mis en file d’attente, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer une réponse. Les réunions, notifications et messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les membres de votre famille ou vos amis pour qui vous êtes une personne proche (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

**Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Saisissez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, elle apparaît d’abord dans le formulaire pour que vous puissiez ouvrir sa fiche à la place. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même si vous n’avez encore aucun message avec elle. Son premier message sera associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle auprès de vous, ainsi que son type Travail ou Perso. Le champ **Notes** permet de noter ce que vous voulez retenir. Les notes sont conservées lors des fusions. **Enregistrer** garde les modifications, tandis que **Annuler** les abandonne.

Sur ordinateur, si un nom long ne tient pas dans l’en-tête de modification, il est tronqué par des points de suspension. Passez la souris dessus ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. **Modifier** répertorie tous les numéros de téléphone de sa page, chacun avec sa source. Supprimer un numéro ne supprime que celui-ci ; en ajouter un ne modifie pas les autres.

Dans **Contact**, le lien LinkedIn affiche son nom d’utilisateur public s’il est disponible. Sinon, il indique **Profil LinkedIn**. Dans les deux cas, il ouvre le profil enregistré.

Vos modifications sont conservées, y compris lorsque ses informations sont de nouveau recherchées, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour utiliser de nouveau la valeur trouvée. Lorsqu’une information permet d’afficher sa source, une valeur trouvée que vous avez effacée reste supprimée. Si vous effacez le nom, celui qui figure dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus : choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites-la glisser pour la déplacer dans le cercle et réglez le zoom avec le curseur, la molette de la souris ou un pincement, jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites et remises à l’endroit automatiquement. **Enregistrer** met la nouvelle photo à jour partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes sont peut-être la même, leur page vous demande si elles correspondent, et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre choix s’affiche brièvement pour la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble simplement à celle d’une personne que vous connaissez, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour rapprocher deux personnes de domaines différents, car n’importe qui peut saisir un nom. Deux adresses de domaines différents ne sont proposées ensemble que si un autre élément les relie, par exemple des personnes en commun ou un petit projet. Un prénom seul (« Sam » et « Sam Lee ») ne suffit pas non plus : il faut que l’entreprise, le numéro de téléphone ou le profil LinkedIn corresponde.

Une personne qui utilise votre nom avec une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond pour des domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées ensemble que si leur numéro de téléphone ou leur profil LinkedIn correspond.

Si seul le prénom correspond entre une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat affirme qu’elle est à elle, la question vous est posée. The Machine n’ouvre jamais un lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas automatiquement regroupés : ils sont proposés pour vérification.

**Tout fusionner** regroupe toutes les paires de la liste à la fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare de nouveau.

Pour fusionner vous-même deux personnes, ouvrez la page de l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. Sur la page de la personne fusionnée, la section **Fusionnée à partir de** indique les profils réunis. **Annuler** les sépare de nouveau et chacune récupère les numéros, les notes et les informations que vous aviez ajoutés sur sa page.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cette action supprime sa fiche et tout ce que votre Machine sait à son sujet : ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes qui la concernent.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. La personne ne sera pas ajoutée de nouveau, y compris par un import ou une tâche d’anniversaire Facebook qui contient son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Lorsqu’un e-mail envoyé à une personne n’est pas distribué, son adresse affiche **Non distribué** et la date. Une autre adresse connue apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, une alerte apparaît dans la fenêtre d’envoi, mais vous pouvez tout de même envoyer l’e-mail.

L’échec est pris en compte lorsque le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. Il est effacé lorsque la personne vous écrit de nouveau depuis cette adresse ou lorsqu’un e-mail lui est envoyé avec succès.

Même si un filtre masque un rapport de non-distribution, l’échec est pris en compte. Le rapport reste hors de la boîte de réception et ne crée ni tâche ni notification.

Si vous avez écrit à la même personne depuis la même boîte aux lettres à deux adresses différentes et que l’une d’elles n’est pas valide, votre suivi utilise son adresse fonctionnelle et le fil d’e-mails correspondant. Même si Personnes ne relie pas ces adresses, [un nouvel envoi peut indiquer l’adresse à utiliser](follow-ups.md).

## A quitté une organisation

Cette fonctionnalité est en cours de test. Vous ne la verrez peut-être pas encore. Lorsqu’une réponse automatique indique qu’une personne ne travaille plus dans une organisation, sa page l’indique sous son nom : **A quitté Oak Ltd, dernier jour le 12 Dec**. Appuyez sur cette mention pour voir sa source et lire la réponse, ou pour indiquer **Incorrect**. Si la réponse précise qui contacter à la place, cette personne apparaît sous forme de lien à côté.

Un e-mail que vous vous apprêtez à envoyer à cette adresse affiche la même mention : sur la tâche, au-dessus de l’e-mail dans le panneau d’envoi et dans une réponse si la personne a quitté l’organisation depuis la réception du message. Vous pouvez tout de même l’envoyer. Un nouveau brouillon sera adressé à sa nouvelle adresse dès qu’elle vous aura écrit depuis celle-ci. Une conversation déjà ouverte conserve son adresse.

Un congé ou des vacances ne sont pas pris en compte et ne créent jamais de tâche. La mention disparaît quand la personne vous écrit de nouveau depuis cette adresse.

## Poste et photo

Pour les personnes qui ont une adresse professionnelle, le poste, la photo, le profil LinkedIn et la ville sont recherchés comme les [informations sur une organisation](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement son nom et le domaine de son entreprise. Pour la photo, Gravatar reçoit une empreinte de son adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cette option désactive aussi la consultation de sites Web et la recherche sur le Web avant une première réunion (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand les informations sont trouvées, sa page affiche aussi sa présentation, la date à laquelle elle a commencé son poste actuel et ses deux postes précédents. Les préparations les utilisent aussi, mais n’utilisent la présentation que si la personne n’a pas de biographie.

Vos connexions ajoutent les informations qu’elles ont déjà lues : poste, numéro de téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre de profil et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Passez la souris sur la ligne sous son nom pour voir la source.

## Comment le savez-vous ?

Touchez une information sur la page d’une personne : son nom, son poste, son lieu, son anniversaire ou son adresse. Pour un numéro de téléphone, une adresse e-mail ou un lien, touchez le mot qui le précède. Sur ordinateur, un trait sous l’information indique qu’elle est cliquable. Une ligne indique sa source, qui d’autre la mentionne et quelle était sa valeur précédente.

**Toutes les sources** répertorie chaque valeur une fois, avec les personnes qui la mentionnent. **Lire** ouvre le message où elle a été relevée. Si deux sources se contredisent et qu’aucun élément ne permet de trancher, les deux s’affichent avec leur source : choisissez la bonne.

**Incorrect** supprime définitivement une valeur, même si une autre source la mentionne de nouveau. Une nouvelle valeur peut toujours être trouvée, mais pas un ancien poste, une ancienne organisation ou un ancien lieu. Appuyez sur **Modifier**, puis sur **Toutes les sources** pour les consulter. **Annuler** ou la saisie manuelle dans **Modifier** permet de rétablir une valeur. Cette fonction existe aussi sur la page d’une organisation.

La signature des e-mails envoyés par une personne renseigne son poste, ses numéros de téléphone, son site Web, son profil LinkedIn et son adresse. The Machine lit jusqu’à 250 signatures par mois, en commençant par les personnes que vous connaissez le mieux. La plus récente est prise en compte, et les informations que vous avez saisies vous-même restent prioritaires. Les informations communes à vos collègues, comme l’adresse et le numéro de téléphone principaux du bureau, s’affichent sur la page de leur organisation.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram proviennent de votre synchronisation WhatsApp et de votre connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas, lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos adresses et numéros, y compris vos alias, sont toujours associés à vous et jamais à une personne de votre Graph. Une recherche sur vous-même ou l’ajout d’une personne avec l’une de vos adresses ouvre **À propos de vous**. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Vous pouvez les modifier dans **Paramètres**, sous Compte. Pour partager vos coordonnées avec un collègue ou un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que cette personne représente pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page sous **Pour vous**, uniquement avec les mots qui indiquent le rôle, comme un titre. Une personne qui dit être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec elle. Rien n’attend votre confirmation. Si une information est incorrecte, **Modifier** sur sa page permet de la corriger, ou choisissez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

La recherche et le chat permettent aussi de trouver des personnes selon leur rôle. Demandez, par exemple : « Qu’est-ce que mon comptable m’a demandé ? » Si personne ne correspond encore à ce rôle, la recherche vous demande de qui il s’agit et conserve votre choix ici. Voir [Poser une question](keyboard.md#ask-a-question).

## Ce qu’elle sait sur une personne

Les informations sur cette personne se trouvent sur sa page, sous **Informations connues**. La section Apprentissage contient les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas cette personne** la remet parmi les informations générales, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

Les corrections que vous apportez sont conservées. Sous chaque information, vous pouvez voir sa source. Appuyez sur **De vos notes** pour la modifier.

Le tri de ces informations est en cours de test. Vous ne le verrez peut-être pas encore. La Santé et l’alimentation s’affichent en premier. Les préférences de communication ont leur propre petit groupe, **Quand vous écrivez à**. Lorsque deux informations sont incompatibles, la seconde apparaît sous la première. Appuyez sur **Garder la première**, **Utiliser celle-ci** ou **Les deux sont correctes**.

Un numéro de compte bancaire figure sous **Contact**, dans la section **Banque** : seuls ses derniers chiffres s’affichent et **Copier** permet de copier le numéro complet. Pour supprimer un numéro incorrect, choisissez **⋯**, puis **Retirer**.

## Modifications récentes

**Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, la relation entre deux personnes, une information ou le changement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une information est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a modifié les informations aujourd’hui est signalée par un petit point dans la liste Personnes. La ligne **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Le Graph](graph.md).

## Tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à son sujet. Sur la page d’un projet, **Prendre ça en charge** confie tout le projet à votre Machine comme objectif à réaliser (voir [Objectifs](dashboard.md)).
