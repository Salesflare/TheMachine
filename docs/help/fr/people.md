---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que les façons d’ajouter, de modifier, de fusionner ou de supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 0403a1a3dfcbea0b
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, d’après vos messages et vos réunions. Les newsletters, reçus et autres envois n’ajoutent personne tant que vous ne répondez pas. Ils apparaissent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** en ajoute un. Les champs, étiquettes et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même si vous lui écrivez.

## Page d’une personne

Utilisez **‹ Inbox** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ Personnes** vous ramène à la liste des personnes. Le même lien apparaît sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son titre, son organisation et son lieu, puis une ligne sur vos échanges (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, une date s’affiche. Survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** apparaît également ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, contact professionnel ou personnel, ainsi que votre Fleet Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont cette personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), ainsi que sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est clair qu’il s’agit d’une seule personne, par exemple une adresse professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel depuis le lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message persiste, utilisez **Un problème ?** au bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, en précisant le nom de chaque personne. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les heures qui suivent un changement important, comme une nouvelle échéance ou une demande retirée.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date avec leur nombre et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion utilisent ce résumé, mais uniquement les lignes du type de cette tâche (Travail ou Perso). Il reste sur votre Machine : votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation en a une, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Celle qui contient des notes ou une transcription affiche **Notes** ou **Transcription** : cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la Chronologie, ajoute les éléments partagés par vos collègues, en indiquant leur nom pour chacun. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même genre.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** se trouvent en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Dans un fil d’e-mails, l’objet apparaît en grand en haut et chaque message sous forme de carte, le plus récent en haut de l’écran. Les messages plus anciens sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, seuls les premiers et derniers messages s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom d’un expéditeur pour afficher De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle sur lequel vous appuyez est brièvement mis en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de la conversation. Sur téléphone, elles s’affichent sur un écran à part. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent les participants, leur numéro ou adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. En dessous figurent les tâches associées (**Afficher les tâches terminées** pour celles qui sont terminées), les photos, les fichiers, les liens, les personnes et les organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton Retour ramène à la conversation et à toutes les infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack s’affiche sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation listent les personnes dont les messages ont été repérés, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), écrivez dans le champ pour envoyer un message à la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Vos messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. S’il y a assez de place pour trois colonnes, **Infos sur la conversation** reste affiché à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre conserve **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie de l’adresse e-mail située avant @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph reste affiché comme nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.

Si aucun profil n’existe, le nom ouvre un menu qui indique son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle n’apparaît pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche à son nom. Appuyez sur Entrée ou Espace lorsque le nom est sélectionné pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec « Chargement… », puis **Réessayer** si elle est inaccessible.

Un chat ressemble à une application de chat. En haut figurent la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, avec les messages les plus récents en bas. Faites défiler vers le haut pour voir les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer, ou sur Maj+Entrée pour aller à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre sur un écran à part. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous en étiez.

La réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire, le curseur étant placé dans votre texte. L’icône devant les noms permet de passer de l’une à l’autre de ces trois options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour voir son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre sous le dernier message dans une carte, le fil restant au-dessus, avec votre photo à côté. Les destinataires s’affichent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il comprend aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui affiche la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et conserve votre texte comme brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse à un e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’écarte pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer. WhatsApp accepte un fichier par message et votre texte s’affiche en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé comme nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’ouvre alors dans la boîte de réception. Le bouton Retour de votre navigateur ramène à la page d’où provenait la conversation.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message apparaît aussitôt en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [l’arrêter](inbox.md#open-and-reply). En cas d’échec, **Non envoyé** s’affiche : appuyez sur **Réessayer**. Une réponse envoyée reste dans la conversation lorsque vous la rouvrez plus tard, même si l’application ne l’a pas encore synchronisée.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme n’importe quel message envoyé. Si **Envoyer plus tard** ou le transfert ne peut pas être configuré, le message est mis en attente dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** listent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais les contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Saisissez un nom, puis une adresse e-mail et une organisation si vous les connaissez. Si une personne semblable existe déjà dans votre Graph, le formulaire l’affiche en premier pour vous permettre d’ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans la liste, même si vous n’avez encore aucun message avec elle. Son premier message permet de l’associer à son profil.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, ce qu’elle représente pour vous, ainsi que son type Travail ou Perso. Le champ **Notes** sert à noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les modifications. **Annuler** les abandonne.

Sur ordinateur, si le nom est trop long pour l’en-tête de modification, il se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de téléphone et d’e-mail laissent de la place pour un bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son nom d’utilisateur public lorsqu’il est disponible. Sinon, il s’intitule **Profil LinkedIn**. Les deux ouvrent le profil enregistré.

Vos modifications sont conservées même lorsque ses informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour utiliser de nouveau la valeur trouvée. Si vous videz le nom, celui qui figure dans ses messages réapparaît.

Pour modifier sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites-la glisser pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou le pincement pour zoomer ou dézoomer jusqu’à ce que la photo entière tienne. Les grandes photos prises avec un téléphone sont réduites automatiquement et réorientées correctement. **Enregistrer** applique immédiatement la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient être la même, leur page vous demande s’il s’agit d’une seule personne et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus de cas à examiner.

Une personne dont l’adresse ressemble seulement à une adresse que vous connaissez, par exemple acme-corp.example et acmecorp.example, ne sera jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour fusionner des personnes de deux domaines différents, car n’importe qui peut saisir un nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut un élément supplémentaire : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne sera jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, sous [Vos adresses](settings.md#your-addresses).

Lorsque seul le prénom correspond entre différents domaines, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit que c’est la sienne, The Machine vous pose la question. Elle n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis celle-ci. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement : ils sont présentés sous forme de question.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après permet de toutes les séparer à nouveau.

Pour fusionner vous-même deux personnes, ouvrez l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne fusionnée indique la raison sous **Fusionnée à partir de**, avec l’option **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée de nouveau, même à la suite d’une importation ou d’une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## Adresse rejetée

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse affiche **Rejeté** avec la date, et une autre de ses adresses apparaît en premier. Si une autre adresse est connue, les nouveaux brouillons ne lui sont jamais envoyés. S’il s’agit de sa seule adresse, un avertissement apparaît sur l’écran d’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires en une semaine. Le statut disparaît lorsque la personne écrit de nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Titre et photo

Les personnes qui ont une adresse professionnelle reçoivent un titre, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit le hachage de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêts pour vos réunions](calendar.md#ready-for-your-meetings)).

Si la recherche trouve cette personne, sa page affiche aussi sa présentation, depuis quand elle occupe son poste actuel et les deux postes précédents. Les préparatifs les utilisent également, mais n’incluent sa présentation que si elle n’a pas sa propre biographie.

Vos contacts s’enrichissent aussi des informations déjà lues par les services connectés : titre, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre de profil et photo depuis LinkedIn, titres de poste depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir sa source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les titres de poste et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram proviennent de votre synchronisation WhatsApp et de la connexion à vos chats Telegram : jusqu’à 50 recherches par jour pour chacun, uniquement pour les personnes déjà présentes dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’une Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris les alias, sont toujours associés à vous, jamais à une autre personne de votre Graph. Lorsque vous vous recherchez ou que vous ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous liste vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que vous représentez pour cette personne

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait que quelqu’un se présente comme votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, par exemple vos propres messages ou réunions avec cette personne. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine tient compte de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur cette personne se trouvent sur sa page, sous **Informations connues**. Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Ne la concerne pas** permet d’en faire de nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, dans la section repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à leur sujet : un rôle, leur lieu de travail, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement avec **Modifier**, **Retirer**, **Ne la concerne pas** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** permet de voir les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. La mention **4 personnes mises à jour aujourd’hui** en haut de la liste indique leur nom. Voir [Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à leur sujet.
