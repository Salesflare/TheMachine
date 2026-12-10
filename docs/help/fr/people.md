---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 9a7c78db11d04632
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de fiche tant que vous n’y répondez pas. Ils se trouvent sous **Expéditeurs masqués**, en bas de la liste. **Afficher comme personne** en ajoute une. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, qui ont chacune leurs propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son titre, son organisation et son lieu, puis une ligne sur vos échanges ("Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct."). Le dernier contact est indiqué par exemple par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, une date s’affiche. Passez le curseur dessus pour voir la date exacte. Viennent ensuite :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son lien avec vous, son type de contact, Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres plateformes où vous échangez avec cette personne. **Slack** ouvre sa fiche dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont automatiquement associés quand il est évident qu’ils appartiennent à la même personne, par exemple une adresse e-mail professionnelle avec son adresse personnelle en copie. C’est aussi le cas quand une personne avec qui vous discutez réserve un appel depuis le lien que vous lui avez envoyé et que le nom de son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, et par qui. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, après avoir vérifié chaque ligne. En général, une fois par jour. Le résumé est actualisé en quelques heures si un sujet avec cette personne évolue, par exemple en cas de nouvelle échéance ou de retrait d’une demande.

Les lignes trop vagues sont ignorées. S’il n’y a rien de précis à dire, le résumé reste vide. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui confie à nouveau le résumé.

Les préparatifs de réunion s’en servent aussi, mais uniquement pour les lignes du côté de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les participants, chaque personne une seule fois. Les réunions avec des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont personnelles : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la chronologie ajoute les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** affiche uniquement les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre dans le chat lui-même, depuis la chronologie, la recherche, la boîte de réception ou une tâche. Le champ de saisie se trouve en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres plateformes.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le plus récent étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** se trouvent en dessous. Votre réponse est envoyée dans le fil, avec les champs **À** et **Objet** préremplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut et chaque message apparaît sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez l’un d’eux pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, le premier et le dernier message s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour afficher **Infos sur la conversation** : les personnes concernées, leur numéro ou adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. En dessous figurent ses tâches (utilisez **Afficher les tâches terminées** pour voir celles qui sont terminées), les photos, fichiers et liens partagés dans ses messages, ses personnes et toutes les organisations que le Graph associe à ces personnes, avec leurs domaines.

Chaque élément ouvre sa propre page. Le bouton Retour vous ramène aux Infos sur la conversation à l’endroit où vous les avez quittées, puis à la conversation. Dans un fil d’e-mails, le nom d’un expéditeur ouvre également sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche le groupe en haut, sous son propre nom (un canal Slack sous la forme #nom), et non sous le nom ou la photo de la dernière personne qui a écrit. Un groupe Telegram y affiche sa propre photo. Ses infos indiquent d’abord les personnes qui y ont écrit, de la plus récente à la plus ancienne, puis les autres membres de WhatsApp, Telegram ou Slack, par nom. Chaque message affiche la photo de son expéditeur ou ses initiales.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Utilisez les flèches haut et bas pour passer d’une conversation à l’autre. Une conversation à laquelle vous ne pouvez pas répondre depuis cet écran s’ouvre aussi pour être lue, avec une explication en bas. Par exemple, vos propres publications dans un canal Slack, car les réponses envoyées depuis cet écran ne peuvent être adressées qu’à une seule personne.

Si le seul nom disponible vient de la partie d’une adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage provenant de la source ou un nom connu dans le Graph s’affiche bien comme un nom.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche tout de suite avec « Chargement… », puis **Réessayer** si la conversation est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut, la photo ou les initiales de la personne sont accompagnées de l’icône de l’application, de son nom et de l’application utilisée. La conversation occupe l’écran, le message le plus récent étant en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une nouvelle ligne et le clavier s’ouvre uniquement quand vous touchez le champ.

Les chats restent positionnés sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens quand un nouveau message arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste, à l’endroit où vous l’aviez quittée.

Une réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire, le curseur étant placé dans votre texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, s’affichent sous votre texte.

Sur un ordinateur, la réponse s’ouvre sous forme de carte sous le dernier message. Le fil reste au-dessus et votre photo apparaît à côté de la réponse. Les noms s’affichent sur une seule ligne. Cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu en début de ligne permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui affiche la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur un téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et enregistre votre texte comme brouillon à la fin du fil. Pour l’abandonner, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’appareil photo à côté du trombone permet de prendre une photo. Dans un chat, il s’efface pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer. WhatsApp accepte un seul fichier par message, et votre texte est ajouté en dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé comme un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe à l’aide de son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour les messages auxquels vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Après l’envoi, la conversation reste ouverte et votre message s’affiche tout de suite en bas, avec la mention « Envoi en cours… » jusqu’à son envoi. En cas d’échec, le message **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour le renvoyer. Il reste dans la conversation quand vous l’ouvrez plus tard, avant même la synchronisation de l’application.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il s’affiche dans Activité comme les autres messages que vous envoyez. Si la programmation avec **Envoyer plus tard** ou le transfert ne peut pas être configuré, l’action reste dans une tâche pour que vous puissiez l’effectuer depuis celle-ci.

**Répondre** s’affiche uniquement quand The Machine peut envoyer une réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** classent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis à vos yeux (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire existe déjà dans votre Graph, le formulaire l’affiche d’abord pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans la liste, même sans message. Son premier message sera associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son lien avec vous et son type, Travail ou Perso. Le champ **Notes** permet d’ajouter ce que vous voulez retenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les modifications. **Annuler** rétablit la version précédente.

Vos modifications sont conservées, même après une nouvelle recherche de ses informations, et lors d’une **Fusion** ou d’une **Annulation**. Effacez un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui qui figure dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites glisser la photo pour la déplacer dans le cercle, puis utilisez le curseur, la molette de la souris ou le pincement pour ajuster le zoom jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites et remises à l’endroit automatiquement. **Enregistrer** affiche tout de suite la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes sont peut-être la même, leur page vous demande si c’est le cas et le haut de la page Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les associe en réunissant tous leurs messages, notes, rôles et projets. **Pas la même** les garde définitivement séparées. Votre choix s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus de question à poser.

Une personne associée à une adresse qui ressemble seulement à une adresse connue, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut saisir le même nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut un élément supplémentaire : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond entre une personne d’une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle lui appartient, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement. Ils sont proposés pour vérification.

**Tout fusionner** associe toutes les paires de la liste, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer deux personnes vous-même, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page d’une personne associée indique la raison sous **Associée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. La personne ne sera pas ajoutée à nouveau, y compris par une importation ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Quand un e-mail envoyé à quelqu’un est rejeté, son adresse affiche **Rejeté** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre adresse est connue. Si c’est sa seule adresse, un avertissement apparaît sur la feuille d’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée quand le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. L’indication disparaît quand la personne vous écrit à nouveau depuis cette adresse ou quand un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un titre, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion, ainsi que la recherche sur le Web (voir [Préparer vos réunions](calendar.md#ready-for-your-meetings)).

Quand ces informations sont trouvées, la page affiche aussi sa présentation, la date de début de son poste actuel et ses deux postes précédents. Les préparatifs les utilisent également. La présentation n’est utilisée que si la personne n’a pas de biographie.

Vos connexions sont complétées par les informations déjà consultées : un titre, un numéro de téléphone et un fuseau horaire depuis Slack, une bio et un lieu depuis X, un titre et une photo depuis LinkedIn, des titres de poste depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare si elle y est enregistrée. Passez le curseur sur la ligne sous son nom pour voir la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les titres de poste et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram proviennent de la synchronisation WhatsApp et de la connexion aux chats Telegram : jusqu’à 50 par jour pour chaque application, uniquement pour les personnes déjà dans votre Graph. Aucune information ne leur est envoyée. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’a pas de photo quand vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours les vôtres, jamais ceux d’une personne dans votre Graph. Si vous recherchez votre propre nom ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous liste vos adresses et indique leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre lien avec cette personne

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Une personne qui dit être votre comptable ou votre client ne suffit pas : il faut aussi que vos échanges le confirment, par exemple vos propres messages ou réunions avec elle. Inutile d’attendre que vous le précisiez. Une erreur ? **Modifier** sur sa page ou **⋯** sur la ligne correspondante dans **Modifications récentes** permet de la corriger. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. Apprentissage contient les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a son menu :

- **Modifier** la modifie directement.
- **Pas à propos de cette personne** la redevient une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, liste les informations que votre Machine a modifiées ou apprises à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou le changement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Pas à propos de cette personne** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** donne accès aux autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est marquée d’un petit point dans la liste Personnes. Le haut de la liste indique aussi **4 personnes mises à jour aujourd’hui** et les nomme. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
