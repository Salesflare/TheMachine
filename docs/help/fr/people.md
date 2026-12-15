---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8a3b40c9b8cc4b79
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, d’après vos messages et vos réunions. Les newsletters, reçus et autres envois n’ajoutent personne tant que vous ne répondez pas. Ils se trouvent sous Expéditeurs masqués, au-dessous de la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) correspond à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

Utilisez **‹ Inbox** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ People** renvoie à la liste des personnes. Le même lien apparaît sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne indique vos échanges ("Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct."). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Pointez dessus pour voir la date exacte. Ensuite :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Graph](graph.md#birthday).
- **Avec vous** : son lien avec vous, contact Travail ou Perso, ainsi que votre Fleet Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont cette personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** l’ouvre dans Slack, ou ouvre votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** dont elle fait partie, les éléments **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est évident qu’ils correspondent à la même personne, par exemple une adresse professionnelle mise en copie avec sa propre adresse. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel depuis le lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message persiste, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour. Dans les quelques heures qui suivent un changement de situation, comme une nouvelle échéance ou une demande retirée.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé n’apparaît. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et un nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion utilisent ce résumé, uniquement les lignes correspondant au contexte de cette tâche (Travail ou Perso). Il reste sur votre Machine, votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation en a une, du plus récent au plus ancien : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Celles qui ont des notes ou une transcription sont marquées **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont personnelles : le Graph de l’équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, **Équipe** au-dessus de la chronologie ajoute les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche. La zone de saisie se trouve en bas. Une réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** se trouvent en dessous. La réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, seuls les premiers et les derniers messages s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher les champs De, À, Cc et la date. Les pièces jointes apparaissent dans des cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou un espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur les écrans tactiles, seul le contrôle sur lequel vous appuyez est brièvement mis en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent dans un écran séparé. Faites défiler vers le bas pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal utilisé, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent ses tâches (**Afficher les tâches terminées** pour celles qui sont terminées), ses photos, fichiers, liens, personnes et organisations, avec leurs domaines.

Les entrées avec un profil Graph ouvrent leur propre page. Le bouton de retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche son propre nom en haut (un canal Slack sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation répertorient les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres répertoriés par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas en indique la raison.

Dans un [canal Slack ou un DM de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Quand leur statut est connu, vos messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads). Les autres applications ne les affichent pas.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Quand l’espace permet d’afficher trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre propose toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie d’une adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph s’affiche toujours comme un nom.

Cliquez sur le nom ou la photo d’une personne au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

S’il n’y a pas de profil, le nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyer sur Entrée ou Espace lorsque le nom est sélectionné place le curseur sur la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec « Chargement… », puis **Réessayer** si elle est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut, la photo ou les initiales de la personne apparaissent avec l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, les messages les plus récents étant en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre dans un écran séparé. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger. Le curseur se trouve dans le champ de texte. L’icône devant les noms permet de choisir entre les trois options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le retirer. Votre signature et l’e-mail cité, masqués derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message, tandis que le fil reste au-dessus, avec votre photo à côté. Les noms apparaissent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu en début de réponse permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui affiche la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte en brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour renvoie au fil et conserve votre texte en brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’écarte lorsque vous saisissez du texte. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le retirer.

WhatsApp permet d’envoyer un fichier par message. Le texte saisi apparaît sous le fichier. Un e-mail ou une réponse Intercom peut contenir jusqu’à cinq fichiers et doit comporter du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé comme nouvel e-mail, et non dans le fil, avec le message et ses pièces jointes sous votre texte. Retirez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour les messages auxquels vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est indiqué par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Cela ouvre le même message. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation et conserve votre position de lecture.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message apparaît immédiatement en bas à droite. Choisissez **Annuler** à côté de **En attente d’envoi** pour [l’arrêter](inbox.md#open-and-reply). En cas d’échec, le statut **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour tenter à nouveau. Une réponse envoyée reste dans la conversation lorsque vous l’ouvrez plus tard, même si l’application elle-même ne l’a pas encore synchronisée.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il apparaît dans l’activité comme tous les messages que vous envoyez. Si **Envoyer plus tard** ou un transfert ne peut pas être configuré, l’envoi est mis en attente dans une tâche pour que vous puissiez le faire depuis celle-ci.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues n’ont pas cette option.

## Travail et perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les personnes de votre famille et vos amis, ainsi que les personnes de votre famille ou vos amis (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts perso.

## Ajouter une personne

**Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour vous permettre d’ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez est conservée, même si vous n’avez encore aucun message avec elle. Son premier message l’associe à vos échanges.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son lien avec vous et son type Travail ou Perso. Le champ **Notes** vous permet d’ajouter ce que vous souhaitez retenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les modifications. **Annuler** rétablit la version précédente.

Sur ordinateur, si un nom long ne tient pas dans l’en-tête de modification, il se termine par des points de suspension. Pointez dessus ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de téléphone et d’e-mail laissent de la place pour le bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son identifiant public s’il est disponible. Sinon, il indique **Profil LinkedIn**. Les deux ouvrent le profil enregistré.

Vos modifications sont conservées, même lorsque les informations de la personne sont de nouveau recherchées, ainsi qu’après une **Fusionner** et une **Annuler**. Videz un champ pour réutiliser la valeur recherchée. Si le nom est vide, celui de ses messages réapparaît.

Pour modifier sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser l’image pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou le geste de pincement pour ajuster le zoom jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont automatiquement réduites et remises à l’endroit. **Enregistrer** affiche immédiatement la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes sont susceptibles d’être une seule et même personne, leur page vous demande si c’est le cas, et le haut de la liste Personnes indique le nombre de doublons potentiels. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les associe avec tous leurs messages, notes, rôles et projets. **Pas la même** les laisse séparées définitivement. Votre réponse s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il ne reste plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à une adresse connue, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, car n’importe qui peut en utiliser un. Deux adresses de domaines différents sont proposées uniquement si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond dans des domaines différents, comme « Sam » et « Sam Lee », ces personnes sont proposées uniquement si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à celui d’une personne rencontrée lors d’une réunion organisée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat affirme qu’elle lui appartient, The Machine vous demande confirmation. The Machine n’ouvre jamais un lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent par son intermédiaire. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils sont signalés comme une question à vérifier.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare toutes à nouveau immédiatement.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis **⋯**, **Même personne que…** et choisissez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne est supprimée, ainsi que les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les détails trouvés, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris par une importation ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse affiche **Rejetée** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse lorsqu’une autre est connue. Si c’est la seule, une alerte apparaît dans la fenêtre d’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut est effacé lorsque la personne vous écrit à nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Pour les personnes qui ont une adresse professionnelle, le poste, la photo, le profil LinkedIn et la ville sont recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne reçoit que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive aussi la consultation de sites Web avant une première réunion, ainsi que la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Si la recherche trouve des informations, la page affiche aussi sa présentation, la date à laquelle la personne a commencé son poste actuel et ses deux postes précédents. Les préparatifs les consultent aussi. La présentation n’est utilisée que si la personne n’a pas de biographie.

Vos contacts sont enrichis par les informations qu’ils ont déjà partagées : poste, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre de profil et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Pointez sur la ligne sous son nom pour voir sa source.

Outlook ajoute les photos de vos collègues et contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées par la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation d’anniversaires Facebook ajoute, lorsque vous l’enregistrez, la photo de profil d’une personne qui n’en a pas ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, vous appartiennent toujours et ne correspondent jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre lien avec cette personne

Les rôles que votre Machine déduit de vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un poste. Dire qu’on est votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec cette personne. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur la ligne correspondante dans **Modifications récentes**. Votre Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations à son sujet figurent sur sa page, sous **Informations connues**. L’Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une autre avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas cette personne** la transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou le changement d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour remettre un projet à sa place. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste Personnes. En haut de la liste, **4 personnes mises à jour aujourd’hui** indique lesquelles. Voir [Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
