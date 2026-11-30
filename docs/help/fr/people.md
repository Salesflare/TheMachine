---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 4345240fa1c6e114
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de fiche tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, en bas de la liste : **Afficher comme personne** ajoute une personne. Les champs, tags et options d’import sont les mêmes dans les trois listes, mais chaque liste a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’une boutique) correspond à son organisation, pas à une personne, même si vous lui écrivez.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne sur vos échanges (« Vous parlez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, la date s’affiche. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son rôle auprès de vous, s’il s’agit d’un contact Travail ou Perso, et votre Fleet Famille ou Fleet Travail, avec **Voir dans Fleet**.
- **Aussi sur** : les autres plateformes où vous échangez avec cette personne. **Slack** ouvre sa fiche dans Slack ou votre conversation Slack la plus récente avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et conversations d’une personne sont automatiquement regroupées lorsqu’il est clair qu’elles appartiennent à la même personne, par exemple une adresse e-mail professionnelle associée à sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, touchez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes courtes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine les reformule quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour. Si quelque chose change dans un dossier, comme une nouvelle échéance ou une demande retirée, le résumé est actualisé en quelques heures.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion utilisent ce résumé, uniquement les lignes liées au contexte de la tâche, Travail ou Perso. Il reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), conversations WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une seule source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. La liste des participants d’une réunion ne mentionne chaque personne qu’une fois. Les réunions avec des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent. Le Graph de l’équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues, en indiquant leur source. **Les miens** affiche uniquement les vôtres.

## Travail et perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais vos contacts perso.

## Ajouter une personne

Touchez **Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez son nom, puis son adresse e-mail et son organisation si vous les connaissez. Si une personne similaire existe déjà dans votre Graph, le formulaire l’affiche en premier pour vous permettre d’ouvrir sa fiche. **Ajouter** ouvre la nouvelle fiche.

Une personne que vous ajoutez reste dans votre liste, même si vous n’avez encore aucun message avec elle. Son premier message est ensuite associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, son rôle auprès de vous et son type Travail ou Perso. Le champ **Notes** sert à noter ce que vous voulez retenir. Les notes sont conservées lors des fusions. **Enregistrer** applique les changements. **Annuler** rétablit les valeurs précédentes.

Vos modifications sont conservées, même lorsque ses informations sont recherchées de nouveau, ainsi qu’après une **Fusionner** ou une **Annuler**. Videz un champ pour utiliser de nouveau la valeur trouvée. Si vous effacez son nom, celui de ses messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux fiches pourraient correspondre à la même personne, une question s’affiche sur leur page et la liste Personnes les regroupe sous **Même personne ?**. **Fusionner** réunit leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche quelque temps sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus de question à poser.

Une personne avec une adresse qui ressemble seulement à une adresse connue, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à fusionner deux personnes sur des domaines différents, car n’importe qui peut le saisir. Deux adresses sur des domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne vous est jamais proposée comme étant vous. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond sur des domaines différents, comme « Sam » et « Sam Lee », la fusion est proposée uniquement si le numéro de téléphone ou le profil LinkedIn est identique.

Si seul le prénom correspond à celui d’une personne dans une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est à elle, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis cette adresse. Un contact professionnel extérieur à votre entreprise et une conversation perso qui n’ont qu’un nom en commun ne sont pas fusionnés automatiquement : ils sont affichés comme une question.

**Tout fusionner** fusionne toutes les paires de la liste, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après sépare de nouveau toutes les personnes.

Pour fusionner vous-même deux personnes, ouvrez l’une de leurs pages, puis touchez **⋯**, **Même personne que…** et choisissez l’autre personne. La page de la personne fusionnée indique la raison sous **Fusionnée depuis**, avec l’option **Annuler** pour séparer de nouveau les fiches.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯, choisissez **Supprimer définitivement…**, puis **Supprimer**. La suppression efface la fiche et tout ce que votre Machine sait sur cette personne : ses coordonnées, les informations trouvées, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est supprimé. La personne ne sera pas ajoutée de nouveau, même par un import ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail non remis

Quand un e-mail envoyé à une personne n’est pas remis, son adresse affiche **Non remis** avec la date, et une autre de ses adresses est affichée en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, l’écran d’envoi vous avertit, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme non valide lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. L’indication disparaît quand la personne vous écrit de nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Pour les personnes qui ont une adresse professionnelle, le poste, la photo, le profil LinkedIn et la ville sont recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne reçoit que leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cette option désactive également la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive aussi la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque des informations sont trouvées, la page affiche aussi la présentation de la personne, la date de début de son poste actuel et ses deux postes précédents. Les préparations les utilisent également, mais ne reprennent la présentation que si la personne n’a pas de biographie.

Vos connexions ajoutent des informations qu’elles ont déjà consultées : un poste, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, ainsi que la photo d’un contact depuis Salesflare si Salesflare en a une. Survolez la ligne sous son nom pour voir la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées depuis la synchronisation WhatsApp et la connexion à vos chats Telegram, jusqu’à 50 par jour pour chacune, uniquement pour les personnes déjà dans votre Graph. Rien ne leur est envoyé. Un import d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous enregistrez ses informations ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos adresses et numéros, y compris vos alias, vous appartiennent toujours et ne sont jamais associés à une personne dans votre Graph. Si vous effectuez une recherche sur vous-même ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Les imports ignorent votre propre ligne.

La page À propos de vous répertorie vos adresses et indique leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre relation avec cette personne

Les rôles que votre Machine détecte dans vos messages s’affichent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Il ne suffit pas que quelqu’un dise être votre comptable ou votre client : il faut aussi des éléments de votre côté, comme vos messages ou réunions avec cette personne. Aucune confirmation n’est nécessaire. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, tout comme **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur cette personne se trouvent sur sa page, sous **Informations connues**. La section Apprentissage contient les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas cette personne** la transforme de nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou le déplacement d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une information est incorrecte, **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes sont affichées. **Afficher plus** affiche les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est marquée d’un petit point dans la liste Personnes. Le message **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
