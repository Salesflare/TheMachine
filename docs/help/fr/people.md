---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: machine/graph/core.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e92da05bf24038f
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de fiche tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, au bas de la liste : **Afficher comme une personne** ajoute une fiche. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, mais chacune a ses propres filtres : voir [The Graph](graph.md).

Recherchez un nom ou décrivez la personne que vous cherchez, par exemple *avocats à Londres* : voir [Recherche](graph.md#search).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même si vous lui écrivez.

Une personne apparaît dans la liste dès que son nom est connu. Un chat dont l’expéditeur n’a pas encore de nom reste dans la boîte de réception et apparaît dans Personnes quand son nom est renseigné. Le nom d’un service (LinkedIn, Slack) ne sera jamais utilisé comme le sien.

## Page d’une personne

Le lien en haut vous ramène à l’endroit depuis lequel vous avez ouvert la page : **Boîte de réception**, **Tâches** ou **Agenda**, ou **Personnes** si vous êtes parti de la liste des personnes. Le fonctionnement est le même sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne sur vos échanges ("Vous échangez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct."). Le dernier contact est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date s’affiche. Survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [The Graph](graph.md#birthday).
- **Avec vous** : son rôle pour vous, contact professionnel ou personnel, et votre Famille ou Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont la personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Docs](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** dont elle fait partie, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement quand il est clair qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas si une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si le message **Impossible de charger cette page.** s’affiche, touchez **Réessayer**. S’il s’affiche encore, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques lignes en haut de la page d’une personne : ce qui a été décidé, demandé, planifié ou promis, avec les noms des personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour. Si une situation évolue, par exemple avec une nouvelle échéance ou une demande retirée, la mise à jour arrive dans les heures qui suivent.

Les lignes trop vagues sont omises. S’il n’y a rien de précis à dire, il n’y a pas de résumé. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une seule date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui confie à nouveau la rédaction.

Les préparatifs de réunion l’utilisent, mais seulement les lignes liées au contexte de cette tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut n’affichent qu’une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les prochaines réunions s’affichent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Si elle a des notes ou une transcription, **Notes** ou **Transcription** s’affiche. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la chronologie affiche les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec un champ de saisie en bas. Une réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert, avec **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Un fil d’e-mails affiche son objet en grand en haut et chaque message sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, les premiers et derniers messages s’affichent. Cliquez sur **plus de messages** pour afficher les autres. Touchez **à …** sous le nom de l’expéditeur pour voir les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou un espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle sur lequel vous appuyez est brièvement mis en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran séparé. Faites défiler la page pour voir les sections suivantes.

Les infos sur la conversation indiquent les personnes concernées, leur numéro ou adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. Plus bas, vous trouverez les tâches associées (**Afficher les tâches terminées** pour les tâches terminées), les photos, les fichiers, les liens, les personnes et les organisations avec leurs domaines.

Les entrées qui ont un profil Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack s’affiche sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation répertorient les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres répertoriés par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, un message en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer à la conversation, ou choisissez **Répondre dans le fil** sous un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message s’affiche en bas après avoir appuyé sur **Envoyer**.

Vos messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) quand leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le volet de conversation. S’il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie d’une adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse entière. Un nom d’affichage fourni par la source ou un nom connu dans le Graph s’affiche comme un nom.

Cliquez sur le nom ou la photo de l’expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

S’il n’y a pas de profil, le nom ouvre un menu qui affiche son adresse ou son numéro si ces informations sont disponibles. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche à son nom. Appuyez sur Entrée ou Espace quand le nom est sélectionné pour placer le focus sur la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement… et **Réessayer** si elle est inaccessible.

Un chat ressemble à une application de messagerie. En haut, vous trouverez la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, avec les messages les plus récents en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée passe à la ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages quand un nouveau arrive, sélectionnez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur son propre écran. Touchez la flèche Retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message, le curseur étant placé dans le texte. L’icône devant les noms permet de passer de l’une à l’autre de ces options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour voir son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, masqués derrière **•••**, s’affichent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message, avec le fil au-dessus et votre photo à côté. Les noms s’affichent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec **Annuler** disponible pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche Retour vous ramène au fil et conserve votre texte comme brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il se déplace pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer.

WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail ou une réponse Intercom peut contenir jusqu’à cinq fichiers et doit inclure du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à une autre personne. Il est envoyé sous forme de nouvel e-mail, hors du fil, avec l’e-mail et ses pièces jointes sous votre texte. Appuyez sur son × pour supprimer une pièce jointe.

Appuyez sur l’icône en forme d’étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Un message auquel vous ne pouvez pas répondre contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est indiqué par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose également **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’ouvre alors dans la boîte de réception. Le bouton Retour de votre navigateur vous ramène à la page depuis laquelle vous avez ouvert la conversation.

Si vous ouvrez le profil d’une personne depuis la conversation, le bouton Retour vous ramène à la même conversation et conserve votre position de lecture.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message s’affiche en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [l’interrompre](inbox.md#open-and-reply). En cas d’échec, le message **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour tenter à nouveau. Une réponse envoyée reste dans la conversation même avant la synchronisation de l’application.

Quand vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est associée à cette tâche. Une relance la fait repasser à l’état **En attente des autres**. Lorsque votre Machine doit vérifier ce que la réponse a changé, la tâche indique que la réponse a été envoyée et qu’elle vérifie ce qu’il reste à faire.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un message vous indique qu’elle n’a pas été envoyée. Ouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans l’activité comme tous les messages que vous envoyez. Si un message **Envoyer plus tard** ou un transfert a été enregistré sans pouvoir être mis en file d’attente, il reste dans une tâche afin que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement quand The Machine peut envoyer une réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes de votre entourage qui sont de la famille ou des amis (votre épouse, votre père), sont des contacts personnels, quelle que soit l’adresse depuis laquelle ils écrivent. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom, et une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir cette fiche. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans votre liste, même sans messages. Son premier message est associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de modifier son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle pour vous et le type Travail ou Perso. Le champ **Notes** sert à noter tout ce que vous voulez garder en mémoire. Les notes sont conservées lors d’une fusion. **Enregistrer** conserve les modifications. **Annuler** rétablit la fiche telle qu’elle était.

Sur ordinateur, si un nom long ne tient pas dans l’en-tête de modification, il se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes du téléphone et de l’e-mail laissent de la place pour un bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche le nom public de la personne si disponible. Sinon, il indique **Profil LinkedIn**. Dans les deux cas, il ouvre le profil enregistré.

Vos modifications sont conservées même si ses informations sont recherchées à nouveau, et après **Fusionner** et **Annuler**. Videz un champ pour réutiliser les informations trouvées. Si le nom est vide, le nom utilisé dans ses messages réapparaît.

Pour modifier sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites-la glisser pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou le pincement pour régler le zoom, jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites et remises à l’endroit automatiquement. **Enregistrer** affiche la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient n’en être qu’une, leur page vous demande s’il s’agit de la même personne et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** affiche ces fiches sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les laisse séparées. Votre réponse s’affiche brièvement sur la paire, qui disparaît ensuite de la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble simplement à une adresse que vous connaissez, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut utiliser ce nom. Deux adresses de domaines différents ne sont proposées ensemble que si un autre élément les relie, comme des personnes en commun ou un petit projet. Un prénom seul (« Sam » et « Sam Lee ») nécessite un élément supplémentaire : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne sera jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », ces personnes ne sont proposées ensemble que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est la sienne, vous devrez confirmer. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent par son intermédiaire. Un contact professionnel hors de votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement. Ils sont soumis à votre vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare toutes si vous le faites immédiatement.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis **⋯**, **Même personne que…** et choisissez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour séparer à nouveau les fiches.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la fiche et tout ce que votre Machine sait à son sujet : son entrée, ses adresses, les détails trouvés, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris après un import ou dans une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## Adresse en échec

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse affiche **Adresse en échec** avec la date, et une autre de ses adresses est affichée en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, un avertissement s’affiche dans la fenêtre d’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme en échec lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires en une semaine. Le statut est effacé quand la personne écrit à nouveau depuis cette adresse ou quand un e-mail lui est envoyé avec succès.

Même si un filtre masque un rapport de remise, l’échec est pris en compte. Le rapport n’apparaît pas dans la boîte de réception et ne crée pas de tâche ni de notification.

Si vous avez écrit à la même personne depuis la même boîte aux lettres à deux adresses et que l’une des deux ne fonctionne pas, un suivi utilise son adresse valide et son fil d’e-mails.
Même si Personnes n’associe pas ces adresses, [un renvoi peut indiquer quelle adresse utiliser](follow-ups.md).

## Poste et photo

Les personnes ayant une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit un hachage de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive aussi la consultation du site Web avant une première réunion et la recherche Web (voir [Prêts pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand une recherche trouve ces informations, leur page affiche aussi leur présentation, la date de début de leur poste actuel et les deux postes précédents. Les préparatifs les utilisent aussi, mais n’incluent leur présentation que s’ils n’ont pas leur propre bio.

Vos connexions s’enrichissent aussi des informations déjà accessibles : poste, téléphone et fuseau horaire depuis Slack, bio et ville depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en a une. Survolez la ligne sous son nom pour voir sa source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées par votre synchronisation WhatsApp et votre connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chacun, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans un [Graph d’équipe](team-graph.md) de Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une personne de votre Graph. Si vous vous recherchez vous-même ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Son rôle pour vous

Les rôles que votre Machine trouve dans vos messages apparaissent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise qu’elle est votre comptable ou votre cliente ne suffit pas : cela doit aussi ressortir de votre côté, par exemple dans vos messages ou réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page la corrige, ou utilisez **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne figurent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une autre avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas cette personne** la retransforme en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou un changement de projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** affiche les autres.

Une personne mise à jour aujourd’hui par votre Machine est marquée d’un petit point dans la liste Personnes, et **4 personnes mises à jour aujourd’hui** les nomme en haut de la liste. Voir [The Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à leur sujet. Sur un projet, **Prendre ça en charge** confie le projet entier à votre Machine, comme un objectif qu’elle doit atteindre (voir [Objectifs](dashboard.md)).
