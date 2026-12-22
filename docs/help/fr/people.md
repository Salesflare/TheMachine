---
title: Contacts
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: c11e0c4a3308126f
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et de vos réunions. Les newsletters, reçus et autres envois n’ajoutent personne tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** permet de les ajouter. Les champs, les tags et l’import fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après lui avoir écrit.

Une personne apparaît dans la liste dès que son nom est détecté. Un chat dont l’expéditeur n’a pas encore de nom reste dans la boîte de réception et apparaît dans Contacts dès que son nom est connu. Le nom d’un service (LinkedIn, Slack) n’est jamais utilisé comme le sien.

## Page d’une personne

Le lien en haut vous ramène à l’endroit d’où vous avez ouvert la page : **Boîte de réception**, **Tâches** ou **Agenda**, ou **Contacts** si vous l’avez ouverte depuis la liste Contacts. C’est pareil sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son titre, son organisation et son lieu, puis une ligne sur vos échanges (« Vous parlez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et par une date pour les contacts plus anciens. Survolez la date pour voir la date exacte. Voici ce qui suit :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en une pour appeler ou écrire, ou **Copier** pour la copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, si c’est un contact professionnel ou personnel, et votre Fleet Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de préparer une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont elle est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Docs](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre dernier fil Slack avec elle.
- Les **Contacts** et les **Projets** auxquels elle participe, les éléments **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est clair qu’il s’agit de la même personne, par exemple une adresse professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous discutez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message revient, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques courtes lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, avec le nom de toutes les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les quelques heures si quelque chose change avec cette personne, par exemple une nouvelle échéance ou une demande annulée.

Une ligne vague est ignorée. S’il n’y a rien de précis à dire, aucun résumé n’apparaît. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et un nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. Lorsqu’il y a du nouveau, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, mais uniquement les lignes liées au contexte de cette tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation en a une, classée de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Une réunion avec des notes ou une transcription affiche **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues. Chaque élément indique qui l’a partagé. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même type.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** se trouvent en dessous. Votre réponse est envoyée dans ce fil, et les champs **À** et **Objet** sont déjà remplis.

Le sujet du fil d’e-mails apparaît en grand en haut. Chaque message s’affiche sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, seuls le premier et le dernier message s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour voir De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou un espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder dans **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle que vous touchez est brièvement mis en surbrillance.

Dans la boîte de réception sur un grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran séparé. Faites défiler vers le bas pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse, et le canal, ainsi que **Profil** et **Nouvelle tâche**. En dessous se trouvent ses tâches (**Afficher les tâches terminées**), ses photos, ses fichiers, ses liens, ses contacts et ses organisations avec leurs domaines.

Les entrées avec un profil Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous avez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack sous la forme #name). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation listent d’abord les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres répertoriés par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée lorsqu’elle est sélectionnée, pour ouvrir la conversation de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, la raison s’affiche en bas.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer dans la conversation, ou choisissez **Répondre dans le fil** sous un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message s’affiche en bas après avoir appuyé sur **Envoyer**.

Quand leur statut est connu, les messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads). Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le volet de conversation. Quand il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie de l’adresse e-mail située avant @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph reste affiché comme nom.

Cliquez sur le nom ou la photo de l’expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

Si aucun profil n’existe, le nom ouvre un menu avec son adresse ou son numéro, s’ils sont disponibles. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle n’apparaît pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyez sur Entrée ou Espace lorsque le nom est sélectionné pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement…, et **Réessayer** apparaît si elle est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom, puis le nom de l’application. La conversation remplit l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre sur un écran séparé. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste où vous en étiez.

La réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se trouve dans le champ de texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour voir son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, s’affichent sous votre texte.

Sur ordinateur, la réponse s’ouvre sous forme de carte sous le dernier message. Le fil reste au-dessus, avec votre photo à côté de la réponse. Les noms s’affichent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte comme brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin du fil. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse à un e-mail. Sur téléphone, touchez l’appareil photo à côté pour prendre une photo. Dans un chat, il se décale lorsque vous commencez à écrire. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’acceptent que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer.

WhatsApp accepte un fichier par message. Le texte que vous saisissez s’affiche en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, pas dans le fil d’origine, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation se trouve dans votre boîte de réception. Le même message s’y ouvre. Le bouton Retour du navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis la conversation, le bouton Retour vous ramène à la même conversation, à l’endroit où vous en étiez.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message s’affiche en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [annuler l’envoi](inbox.md#open-and-reply). Si l’envoi échoue, le message **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour tenter à nouveau. La réponse envoyée reste dans la conversation même avant la synchronisation de l’application.

Si vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est comptabilisée pour cette tâche. Une relance la remet en **En attente des autres**. Quand votre Machine doit lire la réponse pour savoir ce qu’elle a changé, la tâche indique que la réponse a été envoyée et qu’elle vérifie ce qu’il reste à faire.

Si vous fermez la fenêtre sans envoyer votre message, votre texte sera conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un avis vous indique qu’elle n’a pas été envoyée. Rouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité comme tous les messages que vous envoyez. Si **Envoyer plus tard** ou un transfert a été enregistré sans pouvoir être mis en file d’attente, il reste dans une tâche afin que vous puissiez l’envoyer depuis celle-ci.

**Répondre** apparaît uniquement quand The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** classent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (votre femme, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de Contacts, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom, puis une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire existe déjà dans votre Graph, le formulaire vous la propose d’abord pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même si vous n’avez encore aucun message avec elle. Son premier message vient s’y ajouter.

## Modifier une personne

L’option **Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, ainsi que son classement Travail ou Perso. Le champ **Notes** sert à noter ce que vous voulez garder en mémoire. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos modifications. **Annuler** rétablit la version précédente.

Sur ordinateur, un nom trop long dans l’en-tête de modification se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification utilisent toute la largeur du contenu de la page. Les lignes de téléphone et d’adresse e-mail laissent de la place pour le bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son identifiant public s’il est disponible. Sinon, il porte le nom **Profil LinkedIn**. Les deux ouvrent le profil enregistré.

Vos modifications sont conservées, même après une nouvelle recherche de ses coordonnées, ainsi qu’après une **Fusionner** ou une annulation. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui qui apparaît dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou sélectionnez **Retirer la photo**. Avant d’enregistrer, recadrez-la : faites glisser la photo pour la déplacer dans le cercle, puis zoomez avec le curseur, la molette de la souris ou un pincement jusqu’à ce que la photo entière s’affiche. Les grandes photos prises avec un téléphone sont réduites et remises à l’endroit automatiquement. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Si deux personnes sont peut-être la même, leur page vous demande si c’est le cas. En haut de Contacts, le nombre de doublons possibles est indiqué. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les associe en conservant tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’une personne que vous connaissez, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents sont proposées uniquement si un autre élément les relie, comme des contacts communs ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre n’est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Quand seul le prénom correspond entre deux domaines différents, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Quand seul le prénom correspond à une réunion créée à partir d’un chat, ou que l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle lui appartient, The Machine vous demande de vérifier. The Machine n’ouvre jamais de lien pour le découvrir.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent par son intermédiaire. Un contact professionnel extérieur à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement : ils sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en même temps, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare toutes si vous le faites tout de suite.

Pour associer vous-même deux personnes, ouvrez la page de l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne fusionnée indique la raison sous **Fusionné à partir de**, avec **Annuler** pour les séparer.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et toutes les informations que votre Machine a à son sujet sont supprimées : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris par un import ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## Adresse en erreur

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse porte la mention **En erreur** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre adresse est connue. Si c’est sa seule adresse, un avertissement apparaît sur la feuille d’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée en erreur lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires sur une semaine. Le statut est effacé si la personne vous écrit à nouveau depuis cette adresse ou si un e-mail lui est envoyé avec succès.

Même si un filtre masque un rapport de non-remise, l’adresse est toujours considérée en erreur. Le rapport n’apparaît pas dans la boîte de réception et ne crée pas de tâche ni de notification.

Si vous avez écrit à la même personne depuis la même boîte aux lettres en utilisant deux adresses différentes et que l’une d’elles est en erreur, un suivi utilise son adresse valide et le fil d’e-mails correspondant.
Même si Contacts n’associe pas ces adresses, [un nouvel envoi peut indiquer quelle adresse utiliser](follow-ups.md).

## Poste et photo

Les personnes ayant une adresse d’entreprise peuvent avoir un poste, une photo, un profil LinkedIn et une ville, obtenus comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive également la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation du site Web avant une première réunion et la recherche Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque les informations sont trouvées, sa page affiche également sa présentation, depuis quand elle occupe son poste actuel et ses deux postes précédents. Les préparations les consultent aussi, mais n’utilisent sa présentation que si elle n’a pas sa propre biographie.

Vos contacts s’enrichissent aussi des informations déjà lues par The Machine : un poste, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos des contacts WhatsApp et Telegram sont récupérées via la synchronisation WhatsApp et la connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée de la personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une autre personne de votre Graph. Si vous vous recherchez vous-même ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

À propos de vous répertorie vos adresses et leur provenance. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce qu’elle représente pour vous

Les rôles que votre Machine détecte dans vos messages s’affichent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire qu’elle est votre comptable ou votre cliente ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec elle. Rien n’attend que vous confirmiez. Si le rôle est incorrect, **Modifier** sur sa page permet de le corriger, ou choisissez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait d’une personne

Les informations à son sujet se trouvent sur sa page, sous **Informations connues**. Les informations générales restent dans Apprentissage. **Ajouter** permet d’en ajouter une autre, avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Pas à son sujet** la transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou le déplacement d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Pas à son sujet** ou **Annuler** pour remettre un projet à sa place précédente. Trois lignes sont affichées. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste Contacts. En haut de la liste, **4 personnes mises à jour aujourd’hui** indique leur nombre. Voir [Le Graph](graph.md).

## Une tâche à propos d’une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet. Pour un projet, **Prendre ça en charge** confie l’ensemble du projet à votre Machine comme objectif à réaliser (voir [Objectifs](dashboard.md)).
