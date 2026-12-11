---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que la façon d’ajouter, de modifier, de fusionner ou de supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 15ac704c14c643a9
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et de vos réunions. Les newsletters, les reçus et les autres envois ne créent pas de contact tant que vous n’y répondez pas. Ils apparaissent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme une personne** en ajoute un. Les champs, les tags et l’importation fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, et non à une personne, même après lui avoir écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne sur vos échanges (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Survolez cette date pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en une pour appeler ou écrire, ou **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son rôle pour vous, son statut de contact professionnel ou personnel, et votre Family ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre son profil Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et les **Projets** auxquels elle est associée, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est évident qu’ils appartiennent à la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche encore, touchez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour. En quelques heures si un sujet avec cette personne évolue, par exemple une nouvelle échéance ou une demande retirée.

Les lignes vagues sont ignorées. Si rien de précis n’est à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui permet de reprendre la main.

Les préparations de réunion l’utilisent, mais uniquement les lignes correspondant au type de la tâche, Travail ou Perso. Le résumé reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, classée de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, dans **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres réunions. Une réunion indique les personnes présentes, chacune une seule fois. Pour les réunions avec des notes ou une transcription, touchez **Notes** ou **Transcription** pour les consulter.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la chronologie ajoute les informations partagées par vos collègues, en indiquant leur source. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre dans le chat lui-même, depuis la chronologie, la recherche, la boîte de réception ou une tâche. La zone de saisie se trouve en bas. Une réponse est envoyée dans le même chat, sur LinkedIn, WhatsApp, Slack ou l’application concernée.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le plus récent étant ouvert, avec **Répondre**, **Répondre à tous** et **Transférer** en dessous. La réponse est envoyée dans le fil, avec les champs **À** et **Objet** préremplis.

Le sujet du fil d’e-mails s’affiche en grand en haut. Chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Les longs fils affichent le premier et le dernier message. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes, à ouvrir ou à télécharger.

Touchez le nom, la photo ou un espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder dans **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle que vous touchez est brièvement mis en évidence.

Dans la boîte de réception, sur grand écran, les infos sur la conversation s’ouvrent à côté de la conversation. Sur téléphone, elles s’ouvrent sur un écran à part. Faites défiler vers le bas pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal utilisé, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent les tâches associées (**Afficher les tâches terminées** pour les tâches achevées), les photos, les fichiers, les liens, les personnes et les organisations avec leur domaine.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack apparaît sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo lorsqu’elle est disponible. Les infos sur la conversation listent les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), écrivez dans la zone de saisie pour envoyer un message dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Vos messages WhatsApp affichent [des coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Si l’écran est assez large pour afficher trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre conserve **Infos sur la conversation** dans son menu.

Si le seul nom disponible provient de la partie de l’adresse e-mail située avant le @, la boîte de réception, l’en-tête de conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom affiché par la source ou un nom connu dans le Graph reste affiché comme un nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.

Si aucun profil n’existe, le nom ouvre un menu qui affiche l’adresse ou le numéro, s’il est disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche associée à cette personne. Appuyez sur Entrée ou Espace lorsque le nom est sélectionné pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec « Chargement… », puis **Réessayer** si elle est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut se trouvent la photo ou les initiales de la personne, accompagnées de l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, le message le plus récent étant en bas. Faites défiler vers le haut pour voir les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens lorsqu’un nouveau message arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre sur un écran à part. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour du téléphone pour revenir à la liste, à l’endroit où vous l’aviez laissée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire, le curseur étant placé dans votre texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, masqués derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message. Le fil reste affiché au-dessus et votre photo apparaît à côté. Les noms s’affichent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début de la ligne permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui affiche la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec **Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et conserve votre texte comme brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’écarte pendant que vous écrivez. L’envoi de fichiers est possible par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ avec un × pour le supprimer. WhatsApp accepte un fichier par message et votre texte s’affiche en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pouvez modifier. Rien n’est envoyé avant que vous appuyiez sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail ou autre) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, ce menu contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation se trouve dans votre boîte de réception. La même conversation s’y ouvre. Le bouton Retour du navigateur vous ramène à la page d’où vous avez ouvert la conversation.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message apparaît immédiatement en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [interrompre l’envoi](inbox.md#open-and-reply). Si l’envoi échoue, **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour relancer l’envoi. Une réponse envoyée reste dans la conversation lorsque vous l’ouvrez plus tard, même si l’application n’est pas encore synchronisée.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme tous les messages que vous envoyez. Si **Envoyer plus tard** ou le transfert ne peut pas être configuré, un rappel est créé dans une tâche pour vous permettre d’envoyer le message depuis là.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues ne permettent pas de répondre.

## Travail et Perso

Les onglets **Travail** et **Perso** classent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou vos amis (une épouse, un père), sont classés comme personnels, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

Choisissez **Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom et, si vous les avez, une adresse e-mail et une organisation. Si une personne qui lui ressemble figure déjà dans votre Graph, le formulaire l’affiche d’abord afin que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans la liste, même si aucun message n’a encore été échangé. Son premier message lui est associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle pour vous et son statut professionnel ou personnel. Le champ **Notes** sert à noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos modifications, tandis que **Annuler** les annule.

Vos modifications sont conservées, même lorsque les informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Effacez un champ pour réutiliser la valeur recherchée. Si vous effacez un nom, celui figurant dans ses messages réapparaît.

Pour modifier sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser la photo pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou le pincement pour zoomer en arrière jusqu’à ce que la photo entière s’affiche. Les grandes photos prises avec un téléphone sont réduites et orientées correctement. **Enregistrer** applique immédiatement la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes sont peut-être la même, leur page vous demande si c’est le cas. En haut de la liste Personnes, le nombre de doublons possibles est indiqué. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les associe en conservant tous leurs messages, notes, rôles et projets. **Pas la même** les maintient séparées définitivement. Votre réponse s’affiche brièvement pour la paire, qui disparaît ensuite de la liste. La liste disparaît lorsqu’il n’y a plus de doublons à vérifier.

Une personne associée à une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme acme-corp.example par rapport à acmecorp.example, ne sera jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, car n’importe qui peut saisir le même nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne vous sera jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Lorsque seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Lorsque seul le prénom correspond à une réunion créée à partir d’un chat, ou que l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle lui appartient, nous vous demandons de confirmer. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel externe à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement : ils apparaissent comme une paire à vérifier.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** permet de toutes les séparer à nouveau juste après.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne associée indique la raison sous **Associée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯, choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris lors d’une importation ou d’une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Lorsqu’un e-mail envoyé à une personne n’est pas distribué, son adresse est marquée **Non distribué**, avec la date, et une autre de ses adresses s’affiche en premier. Si une autre adresse est connue, les nouveaux brouillons ne sont jamais envoyés à celle-ci. Si c’est sa seule adresse, la fenêtre d’envoi vous avertit, mais vous pouvez quand même envoyer le message.

Un échec est pris en compte lorsque le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. L’indication disparaît lorsque la personne vous écrit à nouveau depuis cette adresse ou lorsqu’un e-mail envoyé à cette adresse est distribué.

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne transmet que leur nom et le domaine de leur entreprise. Pour les photos, Gravatar reçoit un hachage de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations sur une personne, sa page affiche aussi sa présentation, la date depuis laquelle elle occupe son poste actuel et ses deux postes précédents. Les préparations les consultent également, mais n’utilisent la présentation que si la personne n’a pas de biographie.

Vos connexions s’enrichissent avec les informations qu’elles lisent déjà : un poste, un téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre de profil et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare si ce service en conserve une. Survolez la ligne sous son nom pour voir la source de l’information.

Outlook ajoute les photos de vos collègues et contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes proviennent de votre synchronisation WhatsApp et de votre connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos issues de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, correspondent toujours à vous et jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La section À propos de vous liste vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Son rôle pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur la page de la personne, sous **Pour vous**, avec uniquement les mots qui indiquent son rôle, comme un titre. Le fait qu’une personne se dise votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou des réunions avec elle. Aucune confirmation ne vous est demandée. Une erreur ? **Modifier** sur sa page permet de corriger son rôle, ou choisissez **⋯** sur sa ligne dans **Modifications récentes**. The Machine tient compte de vos modifications.

## Ce que votre Machine sait sur une personne

Les informations sur une personne figurent sur sa page, sous **Informations connues**. L’apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas cette personne** en fait à nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou le déplacement d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Lorsqu’une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne**, ou **Annuler** pour remettre un projet à sa place. Trois lignes s’affichent. **Afficher plus** affiche les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est indiquée par un petit point dans la liste Personnes. Le haut de la liste affiche également **4 personnes mises à jour aujourd’hui**, avec leur nom. Voir [Le Graph](graph.md).

## Une tâche au sujet d’une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à leur sujet.
