---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que les façons d’ajouter, de modifier, de fusionner ou de supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 6302a1ab5a791381
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois n’ajoutent personne tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, au bas de la liste. **Afficher comme une personne** en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, mais chaque liste a ses propres filtres. Consultez [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même si vous lui écrivez.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne qui résume votre relation ("Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct."). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, une date s’affiche. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Contacts Google, Google Agenda, Facebook, vos notes ou vous-même). Consultez [Le Graph](graph.md#birthday).
- **Avec vous** : son rôle pour vous, son type de contact (Travail ou Perso) et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre son profil Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement lorsqu’il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas quand une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message persiste, utilisez **Un problème ?** au bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent les décisions, demandes, projets ou promesses, en nommant toutes les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour, ou en quelques heures si la situation avec cette personne évolue, par exemple en cas de nouvelle échéance ou de retrait d’une demande.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source. Les messages d’une même journée sont regroupés sous une date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui redonne la main.

Les préparatifs de réunion utilisent ce résumé, mais uniquement les lignes correspondant au contexte de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une seule source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir sont affichées en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres réunions. Une réunion indique les personnes présentes, chacune une seule fois. Celles qui ont des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, l’onglet **Équipe**, au-dessus de la chronologie, ajoute ce que vos collègues ont partagé, en indiquant la source de chaque élément. **Les miens** n’affiche que vos éléments.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche, la boîte de réception ou une tâche. La zone de saisie se trouve en bas. Une réponse est envoyée dans le même chat, sur LinkedIn, WhatsApp, Slack ou une autre application.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** se trouvent dessous. La réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, les premier et dernier messages sont affichés. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour voir les champs De, À, Cc et la date. Les pièces jointes s’affichent dans des cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur les écrans tactiles, seul le contrôle sur lequel vous appuyez s’illumine brièvement.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur un téléphone, elles s’ouvrent sur un écran distinct. Faites défiler vers le bas pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal utilisé, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent les tâches de la conversation (**Afficher les tâches terminées**), les photos, les fichiers, les liens, les personnes et les organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton de retour vous ramène à la conversation et aux infos que vous avez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack sous la forme #name). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation listent d’abord les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée dessus, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), écrivez dans la zone de saisie pour publier dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message s’affiche en bas après avoir appuyé sur **Envoyer**.

Les messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur état est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception en affichage côte à côte, le fil d’e-mails et la réponse sont centrés dans le volet de conversation. Si l’espace permet d’afficher trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si seul le nom situé avant le @ dans une adresse e-mail est connu, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph s’affiche comme un nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ que The Machine reconnaît. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

Si aucun profil n’existe, le nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyez sur Entrée ou Espace sur le nom pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec « Chargement… », ainsi que **Réessayer** si elle est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut se trouvent la photo ou les initiales de la personne, l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, les messages les plus récents se trouvant en bas. Faites défiler vers le haut pour voir les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer votre message, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour aller en bas de la conversation.

Sur un téléphone, un message s’ouvre sur un écran distinct. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se trouve dans le texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, s’affichent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message, avec le fil toujours visible au-dessus et votre photo à côté. Les noms tiennent sur une ligne. Cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début du message permet de choisir Répondre, Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte en brouillon. L’icône de corbeille l’abandonne, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur un téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte en brouillon à la fin. Pour l’abandonner, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’écarte lorsque vous écrivez. Les fichiers sont envoyés par WhatsApp et e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus de la zone de saisie, avec un × pour le supprimer. WhatsApp accepte un fichier par message, et votre texte s’affiche dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé comme un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail ou autre) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, ce menu contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Il ouvre le même message. Le bouton Précédent du navigateur vous ramène à la page d’où venait la conversation.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message s’affiche immédiatement en bas à droite, avec « Envoi en cours… » jusqu’à son envoi. En cas d’échec, le statut **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour le renvoyer. Le message reste dans la conversation lorsque vous la rouvrez, avant même que l’application ne le synchronise.

Si vous fermez la fenêtre sans envoyer le message, votre texte est conservé pour la prochaine fois. Il s’affiche dans Activité comme les autres messages que vous envoyez. Si **Envoyer plus tard** ou le transfert ne peut pas être configuré, le message reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer une réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** listent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire se trouve déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page. **Ajouter** crée la nouvelle page.

La personne que vous ajoutez reste dans la liste, même si vous n’avez encore aucun message avec elle. Son premier message lui est associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle pour vous ainsi que son type (Travail ou Perso). Le champ **Notes** sert à noter ce que vous souhaitez retenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les modifications. **Annuler** rétablit la version précédente.

Vos modifications sont conservées, même si ses informations sont recherchées à nouveau, ainsi qu’après une **Fusionner** ou une annulation. Videz un champ pour utiliser à nouveau la valeur trouvée. Si vous effacez le nom, celui provenant de ses messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites-la glisser pour la déplacer dans le cercle et ajustez le zoom avec le curseur, la molette de la souris ou un pincement, jusqu’à ce que la photo entière apparaisse. Les grandes photos prises avec un téléphone sont réduites et remises à l’endroit. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient être la même, leur page vous demande si c’est le cas et le haut de la page Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse s’affiche brièvement sur la paire, qui disparaît ensuite de la liste. La liste disparaît quand il n’y a plus de paire à vérifier.

Une personne dont l’adresse ressemble seulement à une adresse que vous connaissez, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes contacts ou un petit projet. Pour un simple prénom (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre n’est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée depuis un chat, ou si l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est à elle, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et une conversation personnelle qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez la page de l’une d’elles, puis **⋯**, **Même personne que…** et choisissez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et tout ce que votre Machine sait sur elle : son entrée, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches auxquelles elle participe sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris par un import ou une tâche d’anniversaire Facebook qui contient son nom ou son adresse. Cette action est irréversible.

## Échec de livraison

Lorsqu’un e-mail envoyé à une personne n’arrive pas à destination, son adresse affiche **Échec de livraison** avec la date, et une autre de ses adresses est affichée en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, une alerte s’affiche avant l’envoi, mais vous pouvez tout de même envoyer l’e-mail.

L’échec est confirmé lorsque le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut disparaît lorsque la personne vous écrit à nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur une organisation](organization-data.md). Sur une Machine hébergée, la recherche n’utilise que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit un hachage de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive également la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive aussi la consultation du site Web avant une première réunion et la recherche sur le Web (consultez [Prêts pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations, la page affiche aussi sa biographie, la date de début de son poste actuel et les deux postes précédents. Les préparatifs de réunion les consultent également, mais n’utilisent la biographie que si la personne n’en a pas rédigé une.

Vos contacts s’enrichissent aussi des informations qu’ils ont déjà rendues accessibles : poste, téléphone et fuseau horaire depuis Slack ; biographie et ville depuis X ; titre de profil et photo depuis LinkedIn ; postes depuis Contacts Google et Salesflare ; et photo d’un contact depuis Salesflare lorsque le service en possède une. Survolez la ligne sous son nom pour voir d’où viennent les informations.

Outlook ajoute les photos de vos collègues dans votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos de profil WhatsApp et Telegram sont récupérées par la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas, lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Contacts Google, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours les vôtres et ne correspondent jamais à une personne de votre Graph. Si vous vous recherchez ou si vous ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous liste vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Consultez [Partager un contact](share-contact.md).

## Son rôle pour vous

Les rôles que votre Machine déduit de vos messages s’affichent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent ce rôle, comme un titre. Le fait qu’une personne se dise votre comptable ou votre client ne suffit pas : vos propres messages ou réunions avec elle doivent aussi le confirmer. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur sa ligne sous **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. La section Apprentissage contient les informations générales. **Ajouter** permet d’enregistrer une autre information avec vos propres mots. Chaque information a son propre menu :

- **Modifier** permet de la modifier directement.
- **Pas à propos de cette personne** la transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a changé ou appris à son sujet : un rôle, son lieu de travail, un lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement avec **Modifier**, **Retirer**, **Pas à propos de cette personne** ou **Annuler** pour rétablir l’emplacement précédent d’un projet. Trois lignes sont affichées. **Afficher plus** affiche les autres.

Une personne mise à jour aujourd’hui par votre Machine est marquée d’un petit point dans la liste Personnes. **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Consultez [Le Graph](graph.md).

## Une tâche au sujet d’une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
