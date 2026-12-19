---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que les façons d’ajouter, de modifier, de fusionner ou de supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 20085557735d22bc
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de fiche tant que vous n’y avez pas répondu. Ils se trouvent sous Expéditeurs masqués, sous la liste : choisissez Afficher comme personne pour en ajouter un. Les champs, étiquettes et imports fonctionnent de la même façon dans les trois listes, qui ont chacune leurs propres filtres : voir [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’une boutique) est rattachée à son organisation, pas à une personne, même après que vous lui avez écrit.

Une personne apparaît dans la liste dès que son nom est connu. Un chat dont l’expéditeur n’a pas encore de nom reste dans la boîte de réception et rejoint Personnes quand son nom est disponible. Le nom d’un service (LinkedIn, Slack) n’est jamais utilisé comme nom de personne.

## Page d’une personne

Choisissez **‹ Boîte de réception** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ Personnes** vous ramène à la liste Personnes. Le même lien apparaît sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne sur vos échanges (« Vous vous parlez chaque jour · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date est affichée. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou choisissez **Copier**. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Graph](graph.md#birthday).
- **Avec vous** : son rôle auprès de vous, le type de contact Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de préparer une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont cette personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack, ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** dont elle fait partie, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), et sa **Chronologie**.

Les adresses et chats d’une personne sont automatiquement regroupés quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas si une personne avec qui vous échangez réserve un appel depuis le lien que vous lui avez envoyé et que le nom de son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message réapparaît, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, en nommant tout le monde. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous échangez vraiment, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour. Si quelque chose change dans une affaire qui vous concerne tous les deux, comme une nouvelle échéance ou une demande retirée, le résumé est mis à jour dans les heures qui suivent.

Les informations vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé n’est affiché. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une seule date, avec leur nombre, et s’ouvrent ensemble.

Choisissez **Modifier** pour reformuler le résumé. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion utilisent ce résumé, mais uniquement les lignes correspondant au type de tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Les pages des personnes et des organisations ont toutes une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique ses participants, chacun une seule fois. Celles qui ont des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont personnelles : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute ce que vos collègues ont partagé. Chaque élément indique sa source. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** apparaissent dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Le sujet du fil d’e-mails apparaît en grand en haut. Chaque message est présenté dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans les longs fils, seuls les premiers et les derniers messages sont affichés. Cliquez sur **plus de messages** pour voir le reste. Touchez **à …** sous un expéditeur pour afficher De, À, Cc et la date. Les pièces jointes apparaissent dans des cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou une zone vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle que vous touchez est brièvement mis en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran séparé. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent les tâches associées (**Afficher les tâches terminées**), les photos, les fichiers, les liens, les personnes et les organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche son propre nom en haut (un canal Slack apparaît sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo lorsqu’elle est disponible. Les infos sur la conversation répertorient d’abord les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, la raison est indiquée en bas.

Dans un [canal Slack ou un groupe DM](slack.md#what-it-can-send), écrivez dans le champ pour publier dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir choisi **Envoyer**.

Vos messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur statut est connu. Les autres applications ne les affichent pas.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Quand l’espace suffit pour trois colonnes, **Infos sur la conversation** reste visible à droite : l’option n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie de l’adresse e-mail située avant @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse entière. Un nom d’affichage fourni par la source ou un nom connu dans le Graph reste affiché comme nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture où vous l’aviez laissée.

Sans profil, le nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation existante en tête-à-tête depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche à son nom. Appuyer sur Entrée ou Espace lorsque le nom est sélectionné place le focus sur la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche tout de suite avec « Chargement… », ainsi que **Réessayer** si elle est inaccessible.

Un chat ressemble à une application de chat. En haut figurent la photo ou les initiales de la personne, accompagnées de l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, les messages les plus récents étant en bas. Faites défiler vers le haut pour voir les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer le message, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent positionnés sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages à l’arrivée d’un nouveau, choisissez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur un écran séparé. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour du téléphone, pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle de Gmail. Choisissez **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger, avec le curseur dans votre texte. L’icône devant les noms permet de passer de l’une à l’autre de ces options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour voir son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message. Le fil reste au-dessus et votre photo apparaît à côté. Les noms s’affichent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de choisir Répondre, Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille l’abandonne, avec la possibilité de choisir **Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et enregistre votre texte comme brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’écarte pendant que vous écrivez. Vous pouvez envoyer des fichiers par WhatsApp, Intercom et e-mail. Les autres chats n’acceptent que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le supprimer.

WhatsApp accepte un fichier par message, et votre texte apparaît en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Choisissez **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé sous forme de nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Choisissez l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’avez pas choisi Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour les messages auxquels vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’ouvre alors dans la boîte de réception. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation, à l’endroit où vous en étiez.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message apparaît en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [arrêter l’envoi](inbox.md#open-and-reply). En cas d’échec, **Non envoyé** s’affiche. Choisissez **Réessayer** pour renvoyer le message. Une réponse envoyée reste dans la conversation, même avant sa synchronisation par l’application.

Si vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est associée à cette tâche. Une relance la fait repasser à **En attente des autres**. Lorsque votre Machine doit lire les effets de la réponse, la tâche indique qu’elle a été envoyée et qu’elle vérifie ce qu’il reste à faire.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un avis vous indique qu’elle n’a pas été envoyée. Rouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité comme n’importe quel message que vous envoyez. Si **Envoyer plus tard** ou un transfert a été enregistré sans pouvoir être mis en file d’attente, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer une réponse. Les réunions, les notifications et les messages partagés par vos collègues n’en proposent pas.

## Travail et Perso

Les onglets **Travail** et **Perso** affichent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou vos amis (votre épouse, votre père), sont classés comme contacts Perso, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

Choisissez **Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom et, si vous les connaissez, une adresse e-mail et une organisation. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans message. Son premier message est associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle auprès de vous, ainsi que son type, Travail ou Perso. Le champ **Notes** sert à noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les changements, **Annuler** rétablit les valeurs précédentes.

Sur ordinateur, si un nom est trop long pour l’en-tête de modification, il se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de numéro de téléphone et d’adresse e-mail laissent de la place pour un bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche le nom d’utilisateur public de la personne, s’il est disponible. Sinon, il indique **Profil LinkedIn**. Dans les deux cas, le lien ouvre le profil enregistré.

Vos modifications sont conservées, même lorsque les informations de la personne sont recherchées à nouveau, ainsi qu’après une **Fusionner** ou une **Annuler**. Effacez un champ pour réutiliser la valeur recherchée. Si vous effacez le nom, le nom utilisé dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus : choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites-la glisser pour la déplacer dans le cercle, puis utilisez le curseur, la molette de la souris ou le pincement pour la dézoomer jusqu’à ce que la photo entière apparaisse. Les grandes photos prises avec un téléphone sont réduites et orientées correctement. **Enregistrer** affiche immédiatement la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes sont susceptibles d’être la même, leur page vous demande si c’est le cas, et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** réunit leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche un instant sur les deux fiches, puis celles-ci disparaissent de la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example au lieu de acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour proposer une fusion entre deux domaines, car n’importe qui peut utiliser ce nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes communes ou un petit projet. Un prénom seul (« Sam » et « Sam Lee ») ne suffit pas non plus : il faut aussi la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Quand seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Quand seul le prénom correspond à celui d’une personne rencontrée lors d’une réunion organisée depuis un chat, ou que l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle lui appartient, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent. Un contact professionnel externe à votre entreprise et un contact personnel qui n’ont qu’un nom en commun ne sont pas fusionnés automatiquement : ils apparaissent sous forme de question.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. Choisissez **Annuler** juste après pour toutes les séparer à nouveau.

Pour fusionner vous-même deux personnes, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre personne. La page d’une personne fusionnée indique la source sous **Fusionnée à partir de**, avec **Annuler** pour séparer les fiches.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et toutes les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même par un import ou une tâche d’anniversaires Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Quand un e-mail envoyé à une personne n’est pas distribué, son adresse affiche **Non distribué** avec la date, et une autre de ses adresses apparaît en premier. Si une autre adresse est connue, les nouveaux brouillons ne sont jamais envoyés à l’adresse non distribuée. Si c’est sa seule adresse, la fenêtre d’envoi vous avertit, mais vous pouvez quand même envoyer le message.

Un échec de distribution est pris en compte quand le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut est effacé si la personne vous écrit à nouveau depuis cette adresse ou si un e-mail envoyé à cette adresse est distribué.

Même si un filtre masque un avis de non-distribution, l’échec est pris en compte. L’avis reste hors de la boîte de réception et ne crée pas de tâche ni de notification.

Si vous avez écrit à la même personne depuis la même boîte de réception en utilisant deux adresses et que l’une d’elles n’a pas été distribuée, le suivi utilise son adresse valide et le fil d’e-mails associé.
Même si Personnes ne relie pas ces adresses, [un nouvel envoi peut indiquer quelle adresse utiliser](follow-ups.md).

## Poste et photo

Les personnes qui ont une adresse d’entreprise reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne récupère que leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve une personne, sa page affiche aussi sa présentation, depuis quand elle occupe son poste actuel et les deux postes précédents. Les préparations de réunion les consultent aussi, mais n’utilisent la présentation que si la personne n’a pas sa propre biographie.

Vos connexions se complètent grâce aux informations qu’elles ont déjà lues : un poste, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre professionnel et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare quand le service en conserve une. Survolez la ligne sous son nom pour voir sa source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées par votre synchronisation WhatsApp et votre connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas, lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une personne de votre Graph. Une recherche sur votre nom ou l’ajout d’une personne avec l’une de vos adresses ouvre **À propos de vous**. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur provenance. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre rôle auprès de cette personne

Les rôles que votre Machine repère dans vos messages apparaissent sur la page de la personne, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Une personne qui dit être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec elle. Rien n’est en attente de votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les faits sur une personne apparaissent sur sa page, sous **Informations connues**. Apprentissage conserve les informations générales. Choisissez **Ajouter** pour ajouter un fait avec vos propres mots. Chaque fait a son menu :

- **Modifier** permet de le modifier directement.
- **Pas à propos de cette personne** le transforme à nouveau en fait général, sous **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

**Modifications récentes**, dans une section repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a changé ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une information est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Pas à propos de cette personne**, ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes sont affichées. **Afficher plus** montre le reste.

Une personne mise à jour aujourd’hui par votre Machine est signalée par un petit point dans la liste Personnes, et **4 personnes mises à jour aujourd’hui** les répertorie en haut de la liste. Voir [Graph](graph.md).

## Une tâche sur une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, crée une tâche à leur sujet.
