---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2780d2176bc1fe20
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et de vos réunions. Les newsletters, reçus et autres envois ne font apparaître personne tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** permet d’ajouter quelqu’un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Recherchez un nom ou décrivez la personne que vous cherchez, par exemple *des avocats à Londres* : voir [Rechercher](graph.md#search).

Une boîte de réception partagée (info@, service client, nom d’une boutique) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

Une personne apparaît dans la liste dès que son nom est connu. Un chat dont l’expéditeur n’a pas encore de nom reste dans la **Boîte de réception** et rejoint la liste Personnes dès que son nom est disponible. Le nom d’un service (LinkedIn, Slack) n’est jamais utilisé comme le sien.

## Page d’une personne

Le lien en haut permet de revenir à l’endroit depuis lequel vous avez ouvert la page : **Boîte de réception**, **Tâches** ou **Agenda**, ou **Personnes** si vous venez de la liste. Il fonctionne de la même façon sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son titre, son organisation et son lieu, puis une ligne indique comment vous êtes en contact (« Discussions quotidiennes · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date est affichée. Pointez dessus pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son lien avec vous, contact professionnel ou personnel, et votre famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** permet de préparer une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont la personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est clair qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle mise en copie avec sa propre adresse. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si le message **Impossible de charger cette page.** s’affiche, touchez **Réessayer**. S’il revient, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour. Si un élément concernant cette personne change, comme une nouvelle échéance ou une demande annulée, le résumé est mis à jour en quelques heures.

Les éléments vagues sont omis. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le reformuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée** avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui redonne la main.

Les préparatifs de réunion utilisent ce résumé, mais uniquement les lignes correspondant au contexte de cette tâche (Travail ou Perso). Il reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne ou d’organisation en a une, du plus récent au plus ancien : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une seule source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Si elle contient des notes ou une transcription, **Notes** ou **Transcription** s’affiche. Cliquez dessus pour les lire.

Vos chronologies sont personnelles : le Graph de l’équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, l’onglet **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues et indique qui les a partagés. **Les miens** affiche uniquement les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme un chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec la zone de saisie en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le message le plus récent ouvert et les options **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Le sujet du fil d’e-mails s’affiche en grand en haut. Chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont repliés sur une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Les longs fils affichent leur premier et leur dernier message. Cliquez sur **plus de messages** pour afficher les autres. Touchez **à …** sous le nom de l’expéditeur pour voir De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur un écran tactile, seule la commande touchée est brièvement mise en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’affichent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran à part. Faites défiler vers le bas pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal utilisé, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent ses tâches (**Afficher les tâches terminées** pour celles qui sont terminées), ses photos, ses fichiers, ses liens, ses personnes et ses organisations, avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche son propre nom en haut (un canal Slack apparaît sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation listent d’abord les personnes dont les messages ont été détectés, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, un message en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans la zone de texte pour l’envoyer à la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Vos messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Si l’espace permet d’afficher trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie d’une adresse e-mail située avant @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph apparaît toujours comme un nom.

Cliquez sur le nom ou la photo de l’expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.

Si aucun profil n’existe, le nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la boîte de réception actuelle. **Nouvelle tâche** crée une tâche associée à son nom. Appuyez sur Entrée ou Espace lorsque son nom est sélectionné pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec le message Chargement… et **Réessayer** si elle est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut, vous trouverez la photo ou les initiales de la personne, l’icône de l’application et son nom, avec le nom de l’application en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les messages plus anciens. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens lorsqu’un nouveau message arrive, sélectionnez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur un écran à part. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message, le curseur étant placé dans le texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour voir son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, masqués derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message. Le fil reste visible au-dessus et votre photo s’affiche à côté. Les destinataires sont regroupés sur une ligne : cliquez dessus pour modifier À, Cc et Cci.

Le menu au début du message permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte en brouillon. L’icône de corbeille le supprime, avec la possibilité de **Annuler** pendant quelques secondes.

Sur téléphone ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte en brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’écarte pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus de la zone de texte avec un × pour le retirer.

WhatsApp accepte un fichier par message. Le texte que vous saisissez apparaît sous celui-ci. Un e-mail ou une réponse Intercom peut contenir jusqu’à cinq fichiers et doit inclure du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé sous forme de nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Touchez le × d’une pièce jointe pour la retirer.

Appuyez sur l’étincelle (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour les messages auxquels vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est représenté par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Il ouvre le même message. Le bouton Retour de votre navigateur vous ramène à la page d’où provenait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation, à l’endroit où vous en étiez dans votre lecture.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message apparaît en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [interrompre l’envoi](inbox.md#open-and-reply). Si l’envoi échoue, **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour recommencer. Une réponse envoyée reste dans la conversation même avant sa synchronisation par l’application.

Lorsque vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est associée à cette tâche. Une relance la renvoie à **En attente des autres**. Lorsque votre Machine doit lire les conséquences de la réponse, la tâche indique qu’elle a été envoyée et que The Machine vérifie ce qu’il reste à faire.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un message vous indique qu’elle n’a pas été envoyée. Ouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité comme n’importe quel message que vous envoyez. Si **Envoyer plus tard** ou un transfert a été enregistré, mais n’a pas pu être mis en attente, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer une réponse. Les réunions, notifications et messages partagés par vos collègues n’en proposent pas.

## Travail et Perso

Les onglets **Travail** et **Perso** regroupent les personnes selon leur type, indiqué sur leur page. Votre propre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes dont vous êtes un proche (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire existe déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans la liste, même si vous n’avez encore aucun message avec elle. Son premier message est associé à son profil.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son lien avec vous, ainsi que son classement dans Travail ou Perso. Le champ **Notes** vous permet de noter ce que vous souhaitez retenir. Les notes sont conservées lors des fusions. **Enregistrer** garde les modifications. **Annuler** les abandonne.

Sur ordinateur, si le nom est trop long pour l’en-tête de modification, il se termine par des points de suspension. Pointez dessus ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification utilisent toute la largeur du contenu de la page. Les lignes de téléphone et d’adresse e-mail laissent de la place au bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche le nom public de son profil, s’il est disponible. Sinon, il indique **Profil LinkedIn**. Les deux ouvrent le profil enregistré.

Vos modifications sont conservées, même lorsque ses informations sont recherchées à nouveau, ainsi qu’après une **Fusionner** ou une annulation avec **Annuler**. Videz un champ pour utiliser de nouveau la valeur trouvée. Si vous effacez le nom, celui qui figure dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser l’image pour la déplacer dans le cercle, puis réglez le zoom avec le curseur, la molette ou un geste de pincement, en dézoomant jusqu’à ce que toute la photo soit visible. Les grandes photos prises avec un téléphone sont réduites automatiquement et remises à l’endroit. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient n’en former qu’une, leur page vous demande si c’est la même personne et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche brièvement sur la paire, qui disparaît ensuite de la liste. La liste disparaît lorsqu’il n’y a plus de paires à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut saisir un nom. Deux adresses de domaines différents sont proposées uniquement si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom avec une adresse qui n’est pas la vôtre n’est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Lorsque seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », les personnes sont proposées uniquement si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée à partir d’un chat, ou si l’adresse appartient à une personne que vous connaissez déjà et que seule la personne dans le chat affirme qu’elle lui appartient, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis celle-ci. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement : ils apparaissent sous forme de question.

**Tout fusionner** regroupe toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare à nouveau juste après la fusion.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour séparer à nouveau les profils.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et tout ce que votre Machine sait à son sujet sont supprimés : son entrée, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris lors d’une importation ou d’une tâche d’anniversaire Facebook qui inclut son nom ou son adresse. Cette action est irréversible.

## E-mails rejetés

Lorsqu’un e-mail envoyé à une personne est rejeté, la mention **Rejeté** et la date apparaissent à côté de son adresse. Une autre de ses adresses est alors affichée en premier. Les nouveaux brouillons ne sont jamais envoyés à l’adresse rejetée lorsqu’une autre est connue. Si c’est sa seule adresse, un avertissement apparaît sur l’écran d’envoi, mais vous pouvez tout de même envoyer l’e-mail.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires sur une semaine. Le statut est effacé lorsque la personne écrit à nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

Même si un filtre masque un rapport de remise, le rejet est tout de même pris en compte. Le rapport n’apparaît pas dans la boîte de réception et ne crée ni tâche ni notification.

Si vous avez écrit à la même personne à deux adresses depuis la même boîte mail et que l’une d’elles est rejetée, votre réponse utilise l’adresse qui fonctionne et son fil d’e-mails.
Même si la liste Personnes n’associe pas ces adresses, [un nouvel envoi peut indiquer quelle adresse utiliser](follow-ups.md).

## Fonction et photo

Les personnes qui ont une adresse d’entreprise peuvent avoir un titre, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur une organisation](organization-data.md). Sur une Machine hébergée, la recherche n’utilise que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cette option désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Elle désactive aussi la consultation du site Web avant une première réunion et la recherche Web (voir [Prêts pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque des informations sont trouvées, sa page affiche aussi sa présentation, la date depuis laquelle elle occupe son poste actuel et ses deux postes précédents. Les préparatifs les utilisent aussi, mais n’incluent la présentation que si la personne n’a pas sa propre biographie.

Vos connexions s’enrichissent également des informations qu’elles lisent déjà : un titre, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre et une photo depuis LinkedIn, des titres professionnels depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare lorsque le service en conserve une. Pointez sur la ligne sous son nom pour voir sa source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les titres professionnels et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes apparaissent grâce à votre synchronisation WhatsApp et à votre connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou retirées, ne sont jamais partagées.

## À propos de vous

Vos adresses et vos numéros, y compris vos alias, sont toujours associés à vous, jamais à quelqu’un de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous liste vos adresses et indique leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre lien avec cette personne

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Si quelqu’un dit être votre comptable ou votre client, cela ne suffit pas : vos propres messages ou réunions avec cette personne doivent le confirmer. Rien n’est en attente de votre réponse. Une erreur ? **Modifier** sur sa page permet de la corriger. Vous pouvez aussi choisir **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les informations la concernant figurent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’enregistrer une information supplémentaire avec vos propres mots. Chaque élément a un menu :

- **Modifier** permet de le modifier directement.
- **Pas à son sujet** le transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou l’évolution d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Pas à son sujet**, ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes sont affichées. **Afficher plus** permet de voir les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste Personnes. Le message **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à son sujet. Pour un projet, **Prendre ça en charge** confie le projet dans son ensemble à votre Machine comme objectif à atteindre (voir [Objectifs](dashboard.md)).
