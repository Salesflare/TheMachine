---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: eb342b5dd8aba342
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de fiche tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, en bas de la liste. **Afficher comme une personne** ajoute une fiche. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’une boutique) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

Une personne apparaît dans la liste dès que son nom est connu. Un chat dont l’expéditeur n’a pas encore de nom reste dans la boîte de réception et rejoint Personnes quand son nom apparaît. Le nom d’un service (LinkedIn, Slack) n’est jamais utilisé comme le sien.

## Page d’une personne

Utilisez **‹ Boîte de réception** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ Personnes** vous ramène à la liste des personnes. Le même lien s’affiche sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne sur vos échanges (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, une date s’affiche. Survolez-la pour voir la date exacte. Ensuite :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou choisissez **Copier**. Sa **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Graph](graph.md#birthday).
- **Avec vous** : son rôle pour vous, son type de contact, Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont cette personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres plateformes où vous échangez avec cette personne. **Slack** ouvre sa fiche dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est clair qu’il s’agit de la même personne, par exemple une adresse professionnelle avec sa propre adresse en copie. C’est aussi le cas si une personne avec qui vous échangez réserve un appel via le lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si le message **Impossible de charger cette page.** s’affiche, touchez **Réessayer**. S’il s’affiche encore, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques lignes en haut de la page d’une personne : ce qui a été décidé, demandé, prévu ou promis, avec le nom des personnes concernées. The Machine le reformule quand il y a du nouveau, uniquement pour les personnes avec qui vous échangez vraiment, et vérifie chaque ligne au préalable. En général, une fois par jour. Dans les heures qui suivent un changement important, comme une nouvelle échéance ou le retrait d’une demande.

Une ligne trop vague est écartée. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source. Les messages d’une même journée sont regroupés sous une seule date, avec leur nombre, et s’ouvrent ensemble.

Choisissez **Modifier** pour reformuler le résumé. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui permet de reprendre la main.

Les préparatifs de réunion utilisent ce résumé, uniquement les lignes liées au type de tâche, Travail ou Perso. Il reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation en a une, classée de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Pour chaque réunion, les participants sont indiqués une seule fois. Les réunions avec des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont personnelles. Le Graph de l’équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, l’onglet **Équipe** au-dessus de la chronologie affiche les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre sous forme de chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres plateformes.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le dernier message ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** s’affichent en dessous. La réponse est envoyée dans le fil, avec les champs **À** et **Objet** préremplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un fil long, seuls les premiers et les derniers messages s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder dans **Plus d’options** (⋮). Sur un écran tactile, seule la commande touchée est brièvement mise en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran séparé. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal utilisé, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent les tâches associées (choisissez **Afficher les tâches terminées** pour voir celles qui sont terminées), les photos, les fichiers, les liens, les personnes et les organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche son nom en haut. Un canal Slack est affiché sous la forme #nom. Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation répertorient d’abord les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. La photo ou les initiales de l’expéditeur s’affichent avec chaque message.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée après l’avoir sélectionnée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Utilisez les flèches Haut et Bas pour passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, un message en bas vous en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer à la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message s’affiche en bas après avoir choisi **Envoyer**.

Les messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Si l’espace permet d’afficher trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie de l’adresse e-mail située avant @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage provenant de la source ou un nom connu dans le Graph s’affiche comme un nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture où vous en étiez.

Si aucun profil n’existe, le nom ouvre un menu qui affiche son adresse ou son numéro, si ces informations sont disponibles. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyez sur Entrée ou Espace sur le nom pour sélectionner la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec le message Chargement… et l’option **Réessayer** si la conversation est inaccessible.

Un chat ressemble à une application de messagerie. En haut figurent la photo ou les initiales de la personne, l’icône de l’application, son nom et l’application utilisée. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement quand vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens quand un nouveau message arrive, choisissez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur un écran séparé. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se place dans le champ de texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, s’affichent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message, avec le fil au-dessus et votre photo à côté. Les noms s’affichent sur une ligne. Cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi les options **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime. Vous pouvez choisir **Annuler** pendant quelques secondes.

Sur téléphone ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte en brouillon à la fin. Pour l’abandonner, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse à un e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’écarte lorsque vous saisissez du texte. Vous pouvez envoyer des fichiers par WhatsApp, Intercom et e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer.

WhatsApp n’accepte qu’un fichier par message, et votre texte s’affiche en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Choisissez **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Le message est envoyé dans un nouvel e-mail, pas dans le fil. L’e-mail et ses pièces jointes s’affichent sous votre texte. Supprimez une pièce jointe en choisissant son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’ouvre alors dans la boîte de réception. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation et conserve votre position de lecture.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message s’affiche en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [arrêter l’envoi](inbox.md#open-and-reply). En cas d’échec, le statut **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour relancer l’envoi. Une réponse envoyée reste dans la conversation, même avant la synchronisation de l’application.

Si vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est associée à cette tâche. Une relance la fait repasser à l’état **En attente des autres**. Lorsque votre Machine doit analyser l’effet de la réponse, la tâche indique qu’elle a été envoyée et que l’analyse de la suite est en cours.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un avis indique qu’elle n’a pas été envoyée. Ouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans l’activité comme les autres messages que vous envoyez. Si **Envoyer plus tard** ou un transfert a été enregistré, mais n’a pas pu être mis en attente, il apparaît dans une tâche pour que vous puissiez l’envoyer depuis là.

**Répondre** n’apparaît que lorsque The Machine peut envoyer une réponse. Les réunions, notifications et messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les membres de votre famille et vos amis (votre épouse, votre père, par exemple), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

Choisissez **Nouvelle personne** en haut de Personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom, puis une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire existe déjà dans votre Graph, le formulaire l’affiche d’abord pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans message. Son premier message lui est associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle pour vous et son type de contact, Travail ou Perso. Le champ **Notes** sert à noter les informations à retenir. Les notes sont conservées lors d’une fusion. **Enregistrer** conserve les modifications. **Annuler** les abandonne.

Sur ordinateur, si le nom affiché dans l’en-tête de modification est trop long, il se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification utilisent toute la largeur du contenu de la page. Les lignes de téléphone et d’adresse e-mail laissent de la place pour le bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son identifiant public s’il est disponible. Sinon, il porte le nom **Profil LinkedIn**. Les deux ouvrent le profil enregistré.

Vos modifications sont conservées, même après une nouvelle recherche de ses coordonnées, et lors d’une **Fusionner** ou d’une **Annuler**. Effacez un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui utilisé dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus et choisissez **Importer une photo**, une photo trouvée pour cette personne ou **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser l’image pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou le pincement pour régler le zoom, jusqu’à ce que la photo entière apparaisse. Les grandes photos prises avec un téléphone sont automatiquement réduites et remises à l’endroit. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux fiches pourraient correspondre à la même personne, la page vous le demande. En haut de Personnes, le nombre de doublons possibles est indiqué. **Vérifier** affiche les fiches sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées. Votre choix s’affiche un instant sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il ne reste plus rien à vérifier.

Une personne dont l’adresse ressemble simplement à une adresse connue, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut en utiliser un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut un élément supplémentaire : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre des domaines différents, comme « Sam » et « Sam Lee », les personnes sont proposées uniquement si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à celui d’une personne liée à une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissez déjà et que seule la personne dans le chat dit qu’elle est à elle, vous devez confirmer. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un contact personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. Choisissez **Annuler** juste après pour toutes les séparer à nouveau.

Pour fusionner deux personnes vous-même, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne fusionnée indique la raison sous **Fusionnée depuis**, avec l’option **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et toutes les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même par un import ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Quand un e-mail envoyé à une personne n’est pas distribué, son adresse porte la mention **Non distribué**, avec la date. Une autre de ses adresses apparaît en premier. Si une autre adresse est connue, les nouveaux brouillons ne lui sont jamais envoyés. Si c’est sa seule adresse, une alerte s’affiche avant l’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme non distribuée lorsque le serveur de messagerie indique qu’elle n’existe pas ou après 3 échecs temporaires sur une semaine. Ce statut est supprimé lorsque la personne écrit de nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

Même si un filtre masque un rapport de non-distribution, celle-ci est quand même prise en compte. Le rapport n’apparaît pas dans la boîte de réception et ne crée ni tâche ni notification.

Si vous avez écrit à la même personne à deux adresses depuis la même boîte mail et que l’un des messages n’a pas été distribué, un suivi utilise l’adresse qui fonctionne et son fil d’e-mails.
Même si Personnes n’associe pas ces adresses, [un nouvel envoi peut indiquer quelle adresse utiliser](follow-ups.md).

## Poste et photo

Les personnes qui ont une adresse d’entreprise reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette fonction dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion et la recherche sur le Web (voir [Prête pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque ces informations ont été trouvées, la page affiche aussi sa présentation, la date de début de son poste actuel et les deux postes précédents. Les préparatifs les utilisent également. La présentation n’est utilisée que si la personne n’a pas sa propre biographie.

Vos contacts sont enrichis avec les informations qu’ils ont déjà consultées : poste, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes proviennent de la synchronisation WhatsApp et de la connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’une Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur provenance. Vous pouvez les modifier dans **Paramètres**, sous Compte. Pour partager vos coordonnées avec un collègue ou un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Son rôle pour vous

Les rôles que votre Machine trouve dans vos messages s’affichent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire que cette personne est votre comptable ou votre client ne suffit pas. Il faut aussi des éléments de votre côté, comme vos messages ou vos réunions avec elle. The Machine n’attend pas votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle. Vous pouvez aussi choisir **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur cette personne se trouvent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. Choisissez **Ajouter** pour en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Pas à son sujet** en fait de nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à leur sujet : un rôle, leur lieu de travail, le lien entre deux personnes, une information ou le changement d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, choisissez **⋯** pour la corriger directement : **Modifier**, **Retirer**, **Pas à son sujet** ou **Annuler** pour remettre un projet à sa place. Trois lignes s’affichent. **Afficher plus** permet de voir les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. Le haut de la liste indique aussi **4 personnes mises à jour aujourd’hui**. Voir [Graph](graph.md).

## Tâche à propos d’une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, crée une tâche à leur sujet. Dans un projet, **Prendre ça en charge** confie le projet dans son ensemble à votre Machine, qui en fait un objectif à atteindre (voir [Objectifs](dashboard.md)).
