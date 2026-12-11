---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8da60a83ad4a3ee
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, d’après vos messages et vos réunions. Les newsletters, reçus et autres envois ne créent pas de contact tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme une personne** permet d’en ajouter un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, qui ont chacune leurs propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom propre d’une boutique) est associée à son organisation, pas à une personne, même après lui avoir écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne résume vos échanges (« Parle tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact récent s’affiche sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens sous forme de date. Pointez dessus pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou sélectionnez **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : le lien qui vous unit, le type de contact (Travail ou Perso), ainsi que votre famille ou votre Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres services où vous échangez. **Slack** ouvre la personne dans Slack, ou votre dernière conversation Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle en copie avec son adresse personnelle. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé dans ce chat, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, sélectionnez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes courtes en haut de la page d’une personne : les décisions, demandes, projets ou promesses, avec le nom de chaque personne. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour ; sous quelques heures lorsqu’un sujet avec cette personne évolue, par exemple avec une nouvelle échéance ou une demande retirée.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et affichent leur nombre. Touchez cette date pour les ouvrir ensemble.

Sélectionnez **Modifier** pour reformuler le résumé. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui confie à nouveau le résumé.

Les préparations de réunion l’utilisent, mais uniquement les lignes du type de tâche correspondant (Travail ou Perso). Le résumé reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, avec les éléments les plus récents en premier : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres réunions. Une réunion indique qui y a participé, chaque personne une seule fois. Une réunion avec des notes ou une transcription porte la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont privées : le Graph de l’équipe n’affiche que les informations autorisées par vos règles de partage. Sur une page, l’onglet **Équipe** au-dessus de la chronologie ajoute ce que vos collègues ont partagé, avec le nom de la personne à l’origine de chaque élément. L’onglet **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le dernier message ouvert et les options **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Un fil d’e-mails affiche son objet en grand en haut et chaque message dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Un long fil affiche ses premier et dernier messages. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes apparaissent dans des cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder dans **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle sur lequel vous appuyez est brièvement mis en évidence.

Dans la boîte de réception sur un grand écran, les infos sur la conversation s’ouvrent à côté de la conversation. Sur un téléphone, elles s’ouvrent sur un écran à part. Faites défiler pour afficher les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal, ainsi que les options **Profil** et **Nouvelle tâche**. En dessous, vous trouverez ses tâches (**Afficher les tâches terminées**), photos, fichiers, liens, personnes et organisations, avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur page. Le bouton de retour ramène à la conversation et aux infos ouvertes.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche son nom en haut (un canal Slack sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo, si elle est disponible. Les infos sur la conversation répertorient d’abord les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. La photo ou les initiales de l’expéditeur s’affichent sur chaque message.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas explique pourquoi.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer à la conversation, ou sélectionnez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message s’affiche en bas après avoir appuyé sur **Envoyer**.

Les messages WhatsApp que vous envoyez affichent [des coches indiquant leur envoi et leur lecture](whatsapp.md#what-it-reads) à côté de l’heure. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Lorsqu’il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie d’une adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph s’affiche comme nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

Sans profil, le nom ouvre un menu qui affiche son adresse ou son numéro si ces informations sont disponibles. **Message** ouvre une conversation individuelle existante dans le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyez sur Entrée ou Espace lorsque le nom est sélectionné pour mettre en évidence la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche aussitôt avec « Chargement… », puis **Réessayer** si la conversation est inaccessible.

Un chat ressemble à une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, avec les messages les plus récents en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée passe à la ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens à l’arrivée d’un nouveau message, sélectionnez **Nouveaux messages** pour aller en bas.

Sur un téléphone, un message s’ouvre sur un écran à part. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton de retour du téléphone, pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire, le curseur étant placé dans votre texte. L’icône devant les noms permet de passer de l’une à l’autre de ces options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, masqués derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message. Le fil reste au-dessus, avec votre photo à côté de la réponse. Les noms s’affichent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de choisir entre Répondre, Répondre à tous et Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans une fenêtre entière.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille l’abandonne, avec la possibilité de sélectionner **Annuler** pendant quelques secondes.

Sur un téléphone, ou après avoir sélectionné **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et conserve votre texte comme brouillon à la fin. Pour l’abandonner, sélectionnez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’écarte pendant que vous écrivez. Les fichiers sont envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ avec un × pour le supprimer. WhatsApp n’accepte qu’un fichier par message, et votre texte s’affiche en dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est représenté par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation se trouve dans votre boîte de réception. Il ouvre le même message à cet endroit. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message s’affiche aussitôt en bas à droite, avec la mention « Envoi… » jusqu’à son envoi. Si l’envoi échoue, la mention **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour renvoyer le message. Il reste dans la conversation lorsque vous la rouvrez, avant même que l’application elle-même ne se synchronise.

Si vous fermez la fenêtre sans envoyer votre texte, il est conservé pour la prochaine fois. Il s’affiche dans Activité comme n’importe quel message envoyé. Si **Envoyer plus tard** ou le transfert ne peut pas être configuré, le message reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** ne s’affiche que lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par des collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

Sélectionnez **Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez un nom et, si vous les avez, une adresse e-mail et une organisation. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans votre Graph même si vous n’avez pas encore échangé de messages. Son premier message lui est associé.

## Modifier une personne

L’option **Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, votre lien avec elle et son type de contact (Travail ou Perso). Le champ **Notes** permet de noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les changements. **Annuler** les abandonne.

Vos modifications sont conservées, même lorsque ses informations sont recherchées à nouveau, et après une **Fusionner** ou une **Annuler**. Videz un champ pour réutiliser la valeur trouvée lors de la recherche. Si vous videz le nom, celui de ses messages réapparaît.

Pour changer sa photo, cliquez dessus, puis sélectionnez **Importer une photo**, choisissez-en une trouvée pour cette personne ou sélectionnez **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites-la glisser pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou un pincement pour zoomer ou dézoomer jusqu’à ce que l’image entière s’affiche. Les grandes photos prises avec un téléphone sont réduites et remises à l’endroit automatiquement. **Enregistrer** affiche aussitôt la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes sont peut-être la même, leur page demande si elles correspondent, et le haut de la page Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde définitivement séparées. Votre réponse s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus de paire à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes contacts ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, [Vos adresses](settings.md#your-addresses).

Lorsque seul un prénom correspond entre différents domaines, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Lorsqu’un prénom seul correspond à une réunion créée à partir d’un chat, ou lorsque l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat indique que cette adresse est la sienne, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis cette adresse. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles marquées **Pas la même**. **Annuler** permet de toutes les séparer à nouveau, juste après.

Pour fusionner vous-même deux personnes, ouvrez l’une d’elles, puis sélectionnez **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne fusionnée indique les raisons sous **Fusionnée à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et sélectionnez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine a à son sujet sont supprimées : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris à la suite d’un import ou d’une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Lorsqu’un e-mail envoyé à une personne n’est pas distribué, son adresse porte la mention **Non distribué** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, un avertissement s’affiche avant l’envoi, mais vous pouvez toujours envoyer l’e-mail.

Un échec de distribution est enregistré lorsque le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires en une semaine. La mention disparaît lorsque la personne vous écrit à nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse professionnelle obtiennent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne récupère que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation des sites Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations, leur page affiche aussi leur présentation, la date depuis laquelle ils occupent leur poste actuel et leurs deux postes précédents. Les préparations les lisent également, mais n’utilisent leur présentation que s’ils n’ont pas de biographie personnelle.

Vos connexions s’enrichissent avec les informations déjà consultées : un poste, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre de profil et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, ainsi que la photo d’un contact depuis Salesflare, si le service en conserve une. Pointez sur la ligne sous son nom pour voir sa source.

Outlook ajoute les photos de vos collègues et contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées grâce à votre synchronisation WhatsApp et à votre connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour des personnes déjà présentes dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil des personnes sans photo lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une personne dans votre Graph. Une recherche sur vous-même ou l’ajout d’une personne avec l’une de vos adresses ouvre **À propos de vous**. Vos propres lignes sont ignorées lors d’un import.

La section À propos de vous répertorie vos adresses et indique leur source. Vous pouvez les modifier dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, sélectionnez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que cette personne représente pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page, sous **Pour vous**. Seuls les mots qui indiquent le rôle sont pris en compte, comme un intitulé de poste. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, tout comme **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos corrections.

## Ce que votre Machine sait sur une personne

Les faits à son sujet figurent sur sa page, sous **Informations connues**. Apprentissage contient les informations générales. **Ajouter** permet d’en noter une autre avec vos propres mots. Chaque fait a un menu :

- **Modifier** permet de le changer directement.
- **Ne concerne pas cette personne** permet de le rendre à nouveau général, sous **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie les changements ou les informations apprises par votre Machine : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou un changement de projet. Chaque ligne indique une date et une source. Touchez la source pour lire le message.

Si une ligne est incorrecte, le menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour replacer un projet comme avant. Trois lignes s’affichent. **Afficher plus** permet de voir les autres.

Une personne dont les informations ont été mises à jour aujourd’hui par votre Machine est signalée par un petit point dans la liste Personnes. Le texte **4 personnes mises à jour aujourd’hui** en haut de la liste indique leur nombre. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, crée une tâche à son sujet.
