---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 04d108ab276957d6
---
Toutes les personnes avec qui vous êtes en contact, en commençant par les plus proches, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de contact tant que vous n’y répondez pas. Ils apparaissent sous Expéditeurs masqués, sous la liste : Afficher comme une personne ajoute un contact. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, qui ont chacune leurs propres filtres : voir [Le Graph](graph.md).

Recherchez un nom ou décrivez la personne que vous cherchez, par exemple *des avocats à Londres* : voir [Rechercher](graph.md#search).

Une boîte de réception partagée (info@, service client, nom d’un commerce) est associée à son organisation, et non à une personne, même après que vous lui avez écrit.

Une personne apparaît dans la liste dès que son nom est connu. Un chat dont l’expéditeur n’a pas encore de nom reste dans la **Boîte de réception** et rejoint Personnes quand son nom est disponible. Le nom d’un service (LinkedIn, Slack) n’est jamais utilisé à sa place.

## Page d’une personne

Le lien en haut de la page vous ramène à l’endroit depuis lequel vous l’avez ouverte : **Boîte de réception**, **Tâches** ou Agenda, ou **Personnes** si vous l’avez ouverte depuis la liste Personnes. Le fonctionnement est le même sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son titre, son organisation et sa ville, puis une ligne sur vos échanges (« Vous parlez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date s’affiche. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, son type de contact, Travail ou Perso, ainsi que votre Fleet Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation apparaît sous le statut.
- **Documents** : les fichiers Google Docs et Word dont la personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Docs](docs.md#on-people-and-projects).
- **Aussi sur** : les autres services où vous échangez avec elle. **Slack** ouvre son profil dans Slack, ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement quand il est clair qu’il s’agit de la même personne, par exemple une adresse professionnelle mise en copie avec sa propre adresse. C’est aussi le cas quand une personne avec qui vous chattez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche encore, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant chaque personne concernée. The Machine les reformule quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour ; quelques heures après un changement dans un sujet qui la concerne, comme une nouvelle échéance ou le retrait d’une demande.

Les lignes vagues sont écartées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et indiquent leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le reformuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, mais uniquement les lignes du type correspondant à la tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation possède une chronologie, classée de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent tout en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Une réunion avec des notes ou une transcription porte la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe ne montre que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la chronologie ajoute les éléments partagés par vos collègues, avec le nom de la personne qui a partagé chacun d’eux. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme une conversation, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse à un chat est envoyée dans le même chat, sur LinkedIn, WhatsApp, Slack ou le service concerné.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le dernier message ouvert et les options **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Le fil d’e-mails affiche son objet en grand en haut, puis chaque message sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont repliés sur une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, seuls le premier et le dernier message s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour voir De, À, Cc et la date. Les pièces jointes apparaissent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur un écran tactile, seule la commande que vous touchez est brièvement mise en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de la conversation. Sur téléphone, elles s’ouvrent sur un écran dédié. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le service utilisé, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent les tâches associées (**Afficher les tâches faites** pour les tâches terminées), les photos, les fichiers, les liens, les personnes et les organisations avec leurs domaines.

Les éléments associés à un profil du Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo, si elle est disponible. Les infos sur la conversation répertorient d’abord les personnes dont un message a été détecté, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour le publier dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Vos messages WhatsApp affichent [des coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Quand l’espace permet d’afficher trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre conserve **Infos sur la conversation** dans son menu.

Si seul le texte avant le @ dans une adresse e-mail permet d’identifier la personne, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par le service ou un nom connu dans le Graph reste affiché comme nom.

Cliquez sur le nom ou la photo de l’expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.

S’il n’y a pas de profil, le nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante dans le même compte, même si elle n’apparaît pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche à son nom. Appuyez sur Entrée ou Espace lorsque le nom est sélectionné pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec « Chargement… », puis **Réessayer** si elle reste inaccessible.

Un chat ressemble à une application de messagerie. En haut, la photo ou les initiales de la personne s’affichent avec l’icône de l’application, suivies de son nom et du nom de l’application. La conversation occupe l’écran, le message le plus récent étant en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer le message, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une nouvelle ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages quand un nouveau arrive, sélectionnez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur un écran dédié. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste, à l’endroit où vous l’aviez quittée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message, avec le curseur dans le champ de texte. L’icône devant les noms permet de passer de l’une à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour voir son adresse, ou son × pour le retirer. Votre signature et l’e-mail cité, masqués derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message. Le fil reste au-dessus et votre photo apparaît à côté. Les noms s’affichent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de choisir Répondre, Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui affiche la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin de celui-ci. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il se décale pendant que vous saisissez du texte. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Dans les autres chats, seul le texte peut être envoyé. Chaque fichier apparaît au-dessus du champ, avec un × pour le retirer.

WhatsApp accepte un fichier par message. Le texte que vous saisissez s’affiche sous le fichier. Un e-mail ou une réponse Intercom peut contenir jusqu’à cinq fichiers et doit inclure du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé sous forme de nouvel e-mail, en dehors du fil, avec l’e-mail et ses pièces jointes sous votre texte. Retirez une pièce jointe avec son ×.

Appuyez sur l’icône étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail ou autre) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’ouvre alors dans la boîte de réception. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation, à l’endroit où vous en étiez.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message apparaît en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [interrompre l’envoi](inbox.md#open-and-reply). Si l’envoi échoue, le message **Non envoyé** s’affiche : appuyez sur **Réessayer**. Une réponse envoyée reste dans la conversation même avant sa synchronisation par l’application.

Quand vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est associée à cette tâche. Une relance la remet en **En attente des autres**. Quand votre Machine doit lire les effets de la réponse, la tâche indique que la réponse a été envoyée et qu’elle vérifie ce qu’il reste à faire.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un avis vous indique qu’elle n’a pas été envoyée. Ouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité, comme les autres messages que vous envoyez. Si un **Envoyer plus tard** ou un transfert a été enregistré sans pouvoir être mis en attente, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer une réponse. Les réunions, notifications et messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** regroupent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre femme, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne qui lui ressemble se trouve déjà dans votre Graph, le formulaire l’affiche en premier afin que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans messages. Son premier message est associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, ainsi que son type, Travail ou Perso. Le champ **Notes** sert à noter ce dont vous voulez vous souvenir. Les notes sont conservées lors d’une fusion. **Enregistrer** conserve les changements. **Annuler** les abandonne.

Sur ordinateur, si un nom long ne tient pas dans l’en-tête de modification, il se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de téléphone et d’adresse e-mail laissent de la place pour le bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son identifiant public s’il est disponible. Sinon, il indique **Profil LinkedIn**. Dans les deux cas, le lien ouvre le profil enregistré.

Vos modifications sont conservées même quand ses informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui de ses messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser la photo pour la déplacer dans le cercle, puis ajustez le zoom avec le curseur, la molette ou un pincement pour dézoomer jusqu’à voir la photo entière. Les grandes photos prises avec un téléphone sont réduites et remises dans le bon sens. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient être la même, leur page vous demande de confirmer et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à une adresse connue, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut plus d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée à partir d’un chat, ou si l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle lui appartient, vous devez confirmer. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent à partir de cette adresse. Un contact professionnel extérieur à votre entreprise et un chat personnel dont seul le nom correspond ne sont pas associés automatiquement : ils apparaissent sous forme de question.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis **⋯**, **Même personne que…** et choisissez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les détails recherchés, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même par une importation ou une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## Adresse e-mail refusée

Quand un e-mail envoyé à une personne est refusé, son adresse porte la mention **Refusée**, avec la date. Si une autre adresse est connue, elle apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à l’adresse refusée si une autre adresse est connue. Si c’est la seule adresse, la feuille d’envoi vous avertit, mais vous pouvez quand même envoyer l’e-mail.

Une adresse est considérée comme refusée si le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. La mention disparaît quand la personne vous écrit à nouveau depuis cette adresse ou qu’un e-mail envoyé à cette adresse arrive à destination.

Même si un filtre masque un rapport de remise, le refus est quand même pris en compte. Le rapport reste en dehors de la boîte de réception et ne crée pas de tâche ni de notification.

Si vous avez écrit à la même personne à deux adresses depuis la même boîte e-mail et que l’une d’elles est refusée, les relances utilisent son adresse valide et le fil d’e-mails correspondant.
Même si Personnes n’associe pas ces adresses, [un nouvel envoi peut indiquer quelle adresse utiliser](follow-ups.md).

## Titre de poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un titre de poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne récupère que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand les informations ont été trouvées, leur page affiche aussi leur texte de présentation, la date depuis laquelle elles occupent leur poste actuel et les deux postes précédents. Les préparations les consultent également, mais n’utilisent le texte de présentation que si elles n’ont pas leur propre biographie.

Les informations de vos contacts se complètent à partir de ce qu’ils ont déjà partagé : titre, téléphone et fuseau horaire depuis Slack, biographie et ville depuis X, intitulé et photo depuis LinkedIn, titres de poste depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en possède une. Survolez la ligne sous son nom pour voir sa source.

Outlook ajoute les photos de vos collègues dans votre organisation et de vos contacts Outlook, ainsi que les titres de poste et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes proviennent de votre synchronisation WhatsApp et de votre connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chacun, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas quand vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une autre personne de votre Graph. Une recherche sur votre nom ou l’ajout d’une personne avec l’une de vos adresses ouvre **À propos de vous**. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce qu’elle représente pour vous

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec elle. Vous n’avez pas besoin de confirmer. Une erreur ? **Modifier** sur sa page corrige le rôle, ou utilisez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

La recherche et le chat permettent aussi de retrouver des personnes par leur rôle : demandez « qu’est-ce que mon comptable m’a demandé ? » Voir [Poser une question](keyboard.md#ask-a-question).

## Ce qu’elle sait sur une personne

Les informations à son sujet apparaissent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’ajouter une information avec vos propres mots. Chaque information possède un menu :

- **Modifier** permet de la changer directement.
- **Ne concerne pas** cette personne en fait une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, repliées juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou l’évolution d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est erronée, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** cette personne, ou **Annuler** pour remettre un projet à son état précédent. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a modifié les informations aujourd’hui est signalée par un petit point dans la liste Personnes. La mention **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Le Graph](graph.md).

## Une tâche sur une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à leur sujet. Pour un projet, **Prendre ça en charge** confie le projet dans son ensemble à votre Machine comme objectif à atteindre (voir [Objectifs](dashboard.md)).
