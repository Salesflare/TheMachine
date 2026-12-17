---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que la façon d’ajouter, de modifier, de fusionner ou de supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 7d8c1997315d1685
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de fiche tant que vous n’avez pas répondu. Ils apparaissent sous Expéditeurs masqués, sous la liste : **Afficher comme personne** en ajoute une. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom propre d’un magasin) est associée à son organisation, pas à une personne, même après lui avoir écrit.

## Page d’une personne

Utilisez **‹ Boîte de réception** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ Personnes** vous ramène à la liste des personnes. Le même lien apparaît sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son titre, son organisation et son lieu, puis une ligne indique la nature de votre relation (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Passez le curseur dessus pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Sa date d’**Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Graph](graph.md#birthday).
- **Avec vous** : son rôle auprès de vous, son type de contact, Travail ou Perso, et votre famille ou Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont cette personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement lorsqu’il est clair qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message revient, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes courtes en haut de la page d’une personne : ce qui a été décidé, demandé, prévu ou promis, avec le nom de toutes les personnes concernées. The Machine le reformule lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour. Si un sujet avec cette personne évolue, par exemple avec une nouvelle échéance ou une demande retirée, le résumé est actualisé en quelques heures.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé n’apparaît. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date, suivie de leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le rédiger à votre façon. Lorsqu’il y a du nouveau, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, mais seulement les lignes concernant le côté de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine et votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation en a une, avec les éléments les plus récents en premier : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les prochaines réunions apparaissent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Chaque réunion indique les personnes présentes, une seule fois chacune. Les réunions accompagnées de notes ou d’une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les consulter.

Vos chronologies sont personnelles : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la chronologie ajoute les éléments partagés par vos collègues, en indiquant leur source. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le dernier message ouvert et les options **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Le sujet d’un fil d’e-mails s’affiche en grand en haut, et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits sur une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, seuls les premiers et les derniers messages sont affichés. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom d’un expéditeur pour afficher De, À, Cc et la date. Les pièces jointes apparaissent dans des cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder dans **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle que vous touchez est brièvement mis en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent dans un écran distinct. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal, puis **Profil** et **Nouvelle tâche**. Plus bas se trouvent ses tâches (**Afficher les tâches terminées**), ses photos, ses fichiers, ses liens, ses personnes et ses organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton Retour ramène à la conversation et aux infos que vous avez ouvertes.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche son propre nom en haut, par exemple #nom pour un canal Slack. Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation répertorient les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer dans la conversation, ou choisissez **Répondre dans le fil** sous un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Quand leur statut est connu, vos messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads). Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le volet de conversation. Si l’espace suffit pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible provient de la partie d’une adresse e-mail située avant @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph reste affiché comme nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.

Sans profil, le nom ouvre un menu qui affiche l’adresse ou le numéro de la personne, si disponible. **Message** ouvre une conversation existante en tête-à-tête depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyez sur Entrée ou Espace quand le nom est sélectionné pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement… et **Réessayer** si elle est inaccessible.

Un chat ressemble à une application de messagerie. En haut figurent la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les messages précédents. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre dans un écran distinct. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste à l’endroit où vous l’aviez quittée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message, le curseur étant placé dans le texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour voir son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message, avec le fil au-dessus et votre photo à côté. Les noms apparaissent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début du message permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec **Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et enregistre votre texte comme brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’écarte pendant que vous écrivez. Vous pouvez envoyer des fichiers par WhatsApp, Intercom et e-mail. Les autres chats n’acceptent que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le supprimer.

WhatsApp accepte un fichier par message, et votre texte apparaît en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’étincelle (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’y ouvre. Le bouton Retour de votre navigateur ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour ramène à la même conversation et conserve votre position de lecture.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message apparaît en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [l’arrêter](inbox.md#open-and-reply). Si l’envoi échoue, le message **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour recommencer. Une réponse envoyée reste dans la conversation même avant sa synchronisation par l’application.

Si vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est prise en compte dans cette tâche. Une relance la fait repasser à l’état **En attente des autres**. Lorsque votre Machine doit lire les effets de la réponse, la tâche indique qu’elle a été envoyée et que votre Machine vérifie ce qu’il reste à faire.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un avis vous indique qu’elle n’a pas été envoyée. Ouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité, comme tout message que vous envoyez. Si **Envoyer plus tard** ou un transfert a été enregistré sans pouvoir être mis en file d’attente, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues n’en proposent pas.

## Travail et Perso

Les onglets **Travail** et **Perso** classent les personnes selon leur type, indiqué sur leur page. Le type que vous choisissez (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis à vos yeux (votre femme, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

**Nouvelle personne** en haut de la liste des personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom et, si vous les connaissez, une adresse e-mail et une organisation. Si une personne similaire figure déjà dans votre Graph, elle apparaît en premier dans le formulaire, pour que vous puissiez ouvrir sa fiche à la place. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste même si vous n’avez pas encore échangé avec elle. Son premier message l’associe à la conversation.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, son rôle auprès de vous et son type de contact, Travail ou Perso. Le champ **Notes** sert à noter tout ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** garde les modifications. **Annuler** les abandonne.

Sur ordinateur, si un nom trop long ne tient pas dans l’en-tête de modification, il se termine par des points de suspension. Passez le curseur dessus ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de téléphone et d’adresse e-mail prévoient un espace pour le bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche l’identifiant public de la personne lorsqu’il est disponible. Sinon, il indique **Profil LinkedIn**. Dans les deux cas, il ouvre le profil enregistré.

Vos modifications sont conservées même lorsque les informations de la personne sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui qui apparaît dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites-la glisser pour la déplacer dans le cercle et ajustez le zoom avec le curseur, la molette de la souris ou un geste de pincement, jusqu’à ce que la photo entière tienne dans le cadre. Les grandes photos prises avec un téléphone sont réduites et automatiquement remises à l’endroit. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes sont peut-être la même, leur page vous le demande, et le haut de la liste des personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre choix apparaît brièvement pour la paire, qui disparaît ensuite de la liste. La liste disparaît lorsqu’il n’y a plus de choix à faire.

Une personne dont l’adresse ressemble seulement à celle d’une personne que vous connaissez, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre propre nom avec une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Lorsque seul un prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Lorsqu’un prénom seul correspond à une réunion créée depuis un chat, ou que l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est à elle, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement : ils apparaissent comme une question à vérifier.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare toutes de nouveau si vous le faites juste après.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne fusionnée indique la raison sous **Associée à partir de**, avec **Annuler** pour les séparer de nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée de nouveau, y compris par un import ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail non remis

Lorsqu’un e-mail envoyé à une personne n’est pas remis, son adresse affiche **Non remis**, avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, une alerte apparaît sur l’écran d’envoi, mais vous pouvez quand même envoyer l’e-mail.

Une non-remise est comptabilisée lorsque le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut est effacé si la personne écrit de nouveau depuis cette adresse ou si un e-mail lui est envoyé avec succès.

Même si un filtre masque un avis de remise, la non-remise est quand même comptabilisée. L’avis reste en dehors de la boîte de réception et ne crée ni tâche ni notification.

Si vous avez écrit à la même personne à deux adresses depuis la même boîte aux lettres et que l’une d’elles ne fonctionne pas, le suivi utilise l’adresse qui fonctionne et son fil d’e-mails.
Même si la liste des personnes n’associe pas ces adresses, [un nouvel envoi peut indiquer quelle adresse utiliser](follow-ups.md).

## Titre de poste et photo

Les personnes qui ont une adresse d’entreprise obtiennent un titre de poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive également la consultation de sites Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque les informations sont trouvées, la page de la personne affiche aussi sa présentation, la date depuis laquelle elle occupe son poste actuel et ses deux postes précédents. Les préparations les consultent également, mais n’utilisent la présentation que si la personne n’a pas sa propre biographie.

Vos connexions s’enrichissent aussi des informations déjà trouvées : titre, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre et photo depuis LinkedIn, titres de poste depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Passez le curseur sur la ligne sous son nom pour voir sa source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les titres de poste et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes proviennent de votre synchronisation WhatsApp et de la connexion à vos chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’une Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous et jamais à une personne de votre Graph. Une recherche sur vous-même ou l’ajout d’une personne avec l’une de vos adresses ouvre **À propos de vous**, et un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et indique leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre rôle auprès d’une personne

Les rôles que votre Machine repère dans vos messages apparaissent sur la page de la personne, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec elle. The Machine n’attend pas votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine tient compte de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une autre avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier sur place.
- **Ne concerne pas cette personne** la transforme de nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou le déplacement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes sont affichées. **Afficher plus** permet de voir les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste des personnes. En haut de la liste, **4 personnes mises à jour aujourd’hui** indique lesquelles. Voir [Graph](graph.md).

## Tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à son sujet.
