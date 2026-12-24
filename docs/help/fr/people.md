---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que la façon d’ajouter, de modifier, de fusionner ou de supprimer quelqu’un.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: ff089df6609de7a5
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et de vos réunions. Les newsletters, reçus et autres envois ne font apparaître personne tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Recherchez un nom ou décrivez la personne que vous cherchez, par exemple *avocats à Londres* : voir [Recherche](graph.md#search).

Une boîte de réception partagée (info@, service client, nom propre d’un magasin) est associée à son organisation, pas à une personne, même après lui avoir écrit.

Une personne apparaît dans la liste dès que son nom est identifié. Un chat dont l’expéditeur n’a pas encore de nom reste dans Inbox et apparaît dans Personnes dès que son nom est disponible. Le nom d’un service (LinkedIn, Slack) n’est jamais utilisé comme le sien.

## Page d’une personne

Le lien en haut vous ramène à la page depuis laquelle vous avez ouvert celle-ci : **Boîte de réception**, **Tâches** ou **Agenda**, ou **Personnes** si vous l’avez ouverte depuis la liste Personnes. C’est pareil sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne sur vos échanges ("Échanges quotidiens · dernier contact hier · prochaine réunion le mar. 27 oct."). Le dernier contact est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours » ; les contacts plus anciens sont affichés sous forme de date. Survolez-la pour voir la date exacte. Viennent ensuite :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google contacts, Google Calendar, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son rôle pour vous, son type de contact, Travail ou Perso, et votre Family ou Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers et liens que vous vous êtes envoyés, ainsi que les documents et notes qui lui appartiennent ou la concernent, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre son profil Slack ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle mise en copie de son adresse personnelle. C’est aussi le cas si une personne avec qui vous chattez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si une page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le problème persiste, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques lignes en haut de la page d’une personne résument les décisions, demandes, projets ou promesses, en nommant chaque personne. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour ; en quelques heures si un sujet avec cette personne évolue, par exemple une nouvelle échéance ou une demande retirée.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et indiquent leur nombre. Ils s’ouvrent ensemble.

**Modifier** le résumé pour le reformuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion s’en servent, mais uniquement pour les lignes liées au côté Travail ou Perso de cette tâche. Le résumé reste sur votre Machine ; votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus éloignée ; **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Si elle comporte des notes ou une transcription, **Notes** ou **Transcription** s’affiche. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute ce que vos collègues ont partagé, chaque élément indiquant sa source. **Les miens** affiche uniquement les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre sous forme de chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même type.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert, avec **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Dans un fil d’e-mails, l’objet apparaît en gros en haut et chaque message sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, seuls le premier et le dernier message s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes apparaissent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle touché est brièvement mis en surbrillance.

Dans la boîte de réception sur un grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent dans un écran séparé. Faites défiler vers le bas pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse, ainsi que le canal. Elles donnent aussi accès à **Profil** et **Nouvelle tâche**. Plus bas se trouvent ses tâches (**Afficher les tâches terminées**), ses photos, ses fichiers, ses liens, ainsi que les personnes et organisations associées, avec leurs domaines.

Les entrées qui ont un profil Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux informations ouvertes.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche son propre nom en haut (un canal Slack apparaît sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation répertorient les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Utilisez les flèches Haut et Bas pour passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), écrivez dans le champ pour envoyer un message dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Vos messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) quand leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception affichée côte à côte, le fil d’e-mails et la réponse sont centrés dans le volet de conversation. Quand il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre propose toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible provient de la partie de l’adresse e-mail située avant @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph apparaît toujours comme un nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

Sans profil, le nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyez sur Entrée ou Espace sur le nom pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement…, puis **Réessayer** si elle est inaccessible.

Un chat ressemble à une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, les messages les plus récents étant en bas. Faites défiler vers le haut pour voir les plus anciens. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens lorsqu’un nouveau message arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre dans un écran séparé. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste à l’endroit où vous l’avez quittée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire, le curseur étant placé dans votre texte. L’icône devant les noms permet de passer de l’une à l’autre de ces trois options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour voir son adresse, ou le × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre sous le dernier message dans une carte, avec le fil au-dessus et votre photo à côté. Les noms apparaissent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu en haut permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui affiche la réponse dans une fenêtre entière.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte comme brouillon. L’icône de corbeille le supprime, avec **Annuler** disponible pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, l’objet et les premiers mots de l’e-mail auquel vous répondez restent au-dessus de votre texte. Touchez-les pour lire l’e-mail en entier. La flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il se déplace pour vous laisser écrire. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le supprimer.

WhatsApp accepte un fichier par message, et votre texte apparaît en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, pas dans le fil d’origine, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Un message auquel vous ne pouvez pas répondre propose également **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’y ouvre. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation et conserve votre position de lecture.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message apparaît en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [arrêter l’envoi](inbox.md#open-and-reply). Si l’envoi échoue, **Non envoyé** s’affiche : appuyez sur **Réessayer** pour recommencer. Une réponse envoyée reste dans la conversation même avant sa synchronisation par l’application.

Si vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est comptabilisée pour cette tâche. Une relance la fait repasser à **En attente des autres**. Lorsque votre Machine doit lire la réponse pour savoir ce qu’elle a déclenché, la tâche indique que la réponse a été envoyée et qu’elle vérifie ce qu’il reste à faire.

Si vous fermez la fenêtre sans envoyer votre texte, il est conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un avis indique qu’elle n’a pas été envoyée. Ouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité comme tout message que vous envoyez. Si **Envoyer plus tard** ou un transfert a été enregistré, mais n’a pas pu être mis en attente, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer une réponse. Les réunions, les notifications et les messages partagés par vos collègues ne le proposent pas.

## Travail et Perso

Les onglets **Travail** et **Perso** affichent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou vos amis (votre femme, votre père), sont classés en Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

**Nouvelle personne**, en haut de la page Personnes, ou **+** dans la barre supérieure sur téléphone. Saisissez un nom, puis une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page plutôt que d’en créer une autre. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans votre liste, même sans message. Son premier message lui est associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle pour vous, ainsi que son type Travail ou Perso. Le champ **Notes** sert à noter les informations dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** garde vos modifications ; **Annuler** les abandonne.

Sur ordinateur, si un nom long ne tient pas dans l’en-tête de modification, il se termine par des points de suspension. Survolez-le ou regardez le champ **Nom** pour voir le nom complet.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de téléphone et d’adresse e-mail laissent de la place pour un bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son identifiant public lorsqu’il est disponible. Sinon, il indique **Profil LinkedIn**. Dans les deux cas, il ouvre le profil enregistré.

Vos modifications sont conservées, même lorsque ses informations sont recherchées à nouveau, ainsi qu’après une **Fusionner** et une **Annuler**. Videz un champ pour réutiliser la valeur trouvée automatiquement. Si vous videz le nom, celui qui apparaît dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus : choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites-la glisser pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou un pincement pour régler le zoom jusqu’à ce que la photo entière apparaisse. Les grandes photos de téléphone sont automatiquement réduites et redressées. **Enregistrer** affiche immédiatement la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient n’en être qu’une, leur page vous demande si elles sont la même personne et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse s’affiche brièvement pour cette paire, puis elle disparaît de la liste. La liste disparaît lorsqu’il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’une personne que vous connaissez, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer des personnes de deux domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des contacts communs ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre n’est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Quand seul le prénom correspond entre deux domaines différents, comme « Sam » et « Sam Lee », ces personnes sont proposées uniquement si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Quand seul le prénom correspond à celui d’une personne rencontrée à la suite d’un chat, ou quand l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle lui appartient, on vous demande de confirmer. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement : ils sont proposés pour vérification.

**Tout fusionner** regroupe toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** permet de toutes les séparer à nouveau juste après.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et tout ce que votre Machine sait à son sujet : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même par un import ou une tâche Facebook Anniversaire portant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Quand un e-mail envoyé à quelqu’un est rejeté, son adresse affiche **Rejetée** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, un avertissement apparaît dans la fenêtre d’envoi, mais vous pouvez quand même envoyer l’e-mail.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut est effacé si la personne vous écrit à nouveau depuis cette adresse ou si un e-mail lui est envoyé avec succès.

Même si un filtre masque un rapport de remise, le rejet est quand même pris en compte. Le rapport reste en dehors de la boîte de réception et ne crée ni tâche ni notification.

Si vous avez écrit à la même personne à deux adresses depuis la même boîte aux lettres et que l’une d’elles est rejetée, la relance utilise son adresse qui fonctionne et le fil d’e-mails correspondant.
Même si Personnes n’associe pas ces adresses, [un nouvel envoi peut vous indiquer laquelle utiliser](follow-ups.md).

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur une organisation](organization-data.md). Sur une Machine hébergée, la recherche récupère uniquement leur nom et le domaine de leur entreprise. Pour la photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation de sites Web avant une première réunion, ainsi que la recherche Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand les informations sont trouvées, sa page affiche aussi sa présentation, la date depuis laquelle elle occupe son poste actuel et les deux postes précédents. Les préparatifs les consultent aussi, mais n’utilisent la présentation que si la personne n’a pas de biographie.

Vos contacts s’enrichissent avec les informations déjà consultées par vos services : poste, téléphone et fuseau horaire depuis Slack ; biographie et ville depuis X ; titre et photo depuis LinkedIn ; poste depuis Google contacts et Salesflare ; photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes proviennent de votre synchronisation WhatsApp et de votre connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chacun, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil des personnes qui n’en ont pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, vous appartiennent toujours et ne sont jamais attribués à une autre personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous affiche vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour transmettre vos coordonnées à un collègue ou un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que cette personne représente pour vous

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, par exemple vos propres messages ou vos réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou choisissez **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

La recherche et le chat trouvent aussi des personnes à partir de leur rôle : demandez « qu’est-ce que mon comptable a demandé ? ». Si personne n’a encore ce rôle, la recherche vous demande de qui il s’agit et garde votre choix ici. Voir [Poser une question](keyboard.md#ask-a-question).

## Ce que The Machine sait sur une personne

Les informations à son sujet se trouvent sur sa page, sous **Informations connues**. La section Apprentissage contient les informations générales. **Ajouter** permet d’enregistrer une autre information avec vos propres mots. Chaque information a un menu :

- **Modifier** la modifie directement.
- **Ne concerne pas cette personne** en fait à nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, section repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une information est erronée, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne**, ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste Personnes. **4 personnes mises à jour aujourd’hui**, en haut de la liste, indique leurs noms. Voir [Le Graph](graph.md).

## Une tâche à propos d’une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, crée une tâche à son sujet. Sur un projet, **Prendre ça en charge** confie le projet entier à votre Machine, sous forme d’objectif à atteindre (voir [Objectifs](dashboard.md)).
