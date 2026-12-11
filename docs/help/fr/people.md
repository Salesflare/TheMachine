---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: ff616b87aef29d0f
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de contact tant que vous n’y avez pas répondu. Ils se trouvent sous Expéditeurs masqués, sous la liste : choisissez **Afficher comme une personne** pour en ajouter un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, qui ont chacune leurs propres filtres : consultez [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est rattachée à son organisation, pas à une personne, même si vous lui écrivez.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne sur votre relation (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent s’affiche sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Le contact plus ancien s’affiche sous forme de date. Survolez-la pour voir la date exacte. Viennent ensuite :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou choisissez **Copier**. Son **Anniversaire** s’affiche aussi, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : consultez [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, contact Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres services où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (dans les deux sens, avec **Marquer comme fait** et **Abandonner**), ainsi que sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement lorsqu’il est clair qu’ils appartiennent à la même personne, par exemple une adresse professionnelle mise en copie d’un e-mail envoyé depuis sa propre adresse. Cela peut aussi arriver lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé dans le chat et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, choisissez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, et qui était présent. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour, ou dans les heures qui suivent un changement, comme une nouvelle échéance ou le retrait d’une demande.

Les formulations vagues sont exclues. S’il n’y a rien de précis à dire, le résumé n’apparaît pas. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une seule date, avec leur nombre, et s’ouvrent ensemble.

Choisissez **Modifier** pour le reformuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, mais uniquement les lignes correspondant au contexte de la tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation a sa chronologie, classée de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom avec **Ouvrir dans Intercom**, chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Si elle contient des notes ou une transcription, elle affiche **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, l’onglet **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues et indique leur source. **Les miens** affiche uniquement les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme un chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche. La zone de saisie se trouve en bas. Votre réponse est envoyée dans le même chat, sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le dernier message ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** se trouvent en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Un fil d’e-mails affiche son objet en grand en haut, puis chaque message sous forme de carte, le plus récent en haut de l’écran. Les messages plus anciens sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Un long fil affiche les premiers et les derniers messages. Cliquez sur **plus de messages** pour afficher les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur un écran tactile, seule la commande touchée est brièvement mise en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur un téléphone, elles s’ouvrent dans un écran séparé. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse, ainsi que le canal. Elles proposent également **Profil** et **Nouvelle tâche**. Plus bas, vous trouverez ses tâches, avec **Afficher les tâches terminées**, ses photos, fichiers, liens, personnes et organisations, ainsi que les domaines associés.

Les entrées qui ont un profil Graph ouvrent leur propre page. Revenir en arrière vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche son propre nom en haut, par exemple #nom pour un canal Slack. Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation listent d’abord les personnes dont les messages ont été repérés, de la plus récente à la plus ancienne, puis les autres membres répertoriés par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée après l’avoir sélectionnée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, un message en bas vous en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans la zone de texte pour l’envoyer dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir choisi **Envoyer**.

Quand leur statut est connu, vos messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads). Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Quand l’espace permet d’afficher trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre propose toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible provient de la partie d’une adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Le nom d’affichage de la source ou un nom connu dans le Graph reste affiché comme un nom.

Cliquez sur le nom ou la photo de l’expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.

Si la personne n’a pas de profil, son nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante du même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyer sur Entrée ou Espace lorsque son nom est sélectionné donne le focus à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement…, puis **Réessayer** si la conversation est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut figurent la photo ou les initiales de la personne, l’icône de l’application et son nom, avec le nom de l’application en dessous. La conversation occupe l’écran, les messages les plus récents étant en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, choisissez **Nouveaux messages** pour revenir en bas.

Sur un téléphone, un message s’ouvre dans un écran séparé. Touchez la flèche de retour en haut à gauche, ou utilisez la commande Retour de votre téléphone, pour revenir à la liste où vous étiez.

Une réponse à un e-mail ressemble à celle de Gmail. Choisissez **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se trouve dans le champ de texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur un ordinateur, la réponse s’ouvre dans une carte sous le dernier message, avec le fil au-dessus et votre photo à côté. Les noms apparaissent sur une ligne. Cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début de la réponse permet de choisir entre Répondre, Répondre à tous et Transférer. Il propose aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui affiche la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime. Vous pouvez choisir **Annuler** pendant quelques secondes.

Sur un téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et conserve votre texte comme brouillon à la fin de celui-ci. Pour le supprimer, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse à un e-mail. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, le trombone s’écarte pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus de la zone de saisie, avec un × pour le supprimer. WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Choisissez **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Choisissez l’icône en forme d’étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’avez pas choisi Envoyer. Le menu **⋮** en haut à droite propose **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Cela ouvre le même message dans la boîte de réception. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Après l’envoi, la conversation reste ouverte et votre message apparaît immédiatement en bas à droite, avec la mention « Envoi en cours… » jusqu’à ce qu’il soit envoyé. Si l’envoi échoue, le message **Non envoyé** s’affiche. Choisissez **Réessayer** pour renvoyer le message. Une fois la réponse synchronisée par l’application, le message affiche l’heure à laquelle il a été envoyé.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme n’importe quel message que vous envoyez. Si **Envoyer plus tard** ou le transfert ne peut pas être programmé, le message attend dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer une réponse. Les réunions, notifications et messages partagés par des collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

Choisissez **Nouvelle personne** en haut de la section Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez son nom, ainsi que son adresse e-mail et son organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans la liste, même si vous n’avez encore reçu aucun message d’elle. Son premier message sera associé à sa fiche.

## Modifier une personne

L’option **Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, ce qu’elle représente pour vous, ainsi que son classement Travail ou Perso. Le champ **Notes** sert à noter ce que vous voulez retenir. Les notes sont conservées lors des fusions. **Enregistrer** sauvegarde les changements. **Annuler** rétablit la version précédente.

Vos modifications sont conservées, même lorsque ses informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Effacez un champ pour réutiliser la valeur trouvée automatiquement. Si vous effacez le nom, celui qui apparaît dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus. Vous pouvez choisir **Importer une photo**, en sélectionner une trouvée pour cette personne ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites glisser l’image pour la déplacer dans le cercle, puis utilisez le curseur, la molette de la souris ou le pincement pour zoomer, jusqu’à ce que l’image entière tienne dans le cercle. Les grandes photos prises avec un téléphone sont réduites automatiquement et remises à l’endroit. **Enregistrer** met immédiatement la nouvelle photo à jour partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux fiches peuvent appartenir à la même personne, un message s’affiche sur leur page pour vous le demander. En haut de la section Personnes, un compteur indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les rassemble avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre choix s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus de paires à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, par exemple acme-corp.example au lieu de acmecorp.example, ne sera jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom ne suffit jamais à établir une correspondance entre deux domaines, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des contacts communs ou un petit projet. Un prénom seul (« Sam » et « Sam Lee ») ne suffit pas non plus : il faut aussi une entreprise, un numéro de téléphone ou un profil LinkedIn commun.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne sera jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Lorsque seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Lorsque seul le prénom correspond à une réunion créée à partir d’un chat, ou que l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est la sienne, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent. Un contact professionnel extérieur à votre entreprise et un contact personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils sont présentés sous forme de question.

**Tout fusionner** rassemble toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. Choisissez **Annuler** juste après pour toutes les séparer à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre personne. La page de la personne fusionnée indique la raison sous **Fusionnée depuis**, avec l’option **Annuler** pour séparer les fiches.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯, puis choisissez **Supprimer définitivement…**, puis **Supprimer**. La fiche et les informations que votre Machine connaît sur cette personne sont supprimées : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous, ainsi que vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris par une importation ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Lorsqu’un e-mail adressé à une personne est rejeté, son adresse affiche la mention **Rejetée** avec la date. Une autre de ses adresses s’affiche en premier. Si une autre adresse est connue, les nouveaux brouillons ne seront jamais envoyés à l’adresse rejetée. Si c’est la seule adresse, la fenêtre d’envoi vous avertit, mais vous pouvez tout de même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires en une semaine. La mention disparaît lorsque la personne écrit à nouveau depuis cette adresse ou qu’un e-mail envoyé à cette adresse est distribué.

## Poste et photo

Les personnes qui ont une adresse d’entreprise peuvent avoir un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur une organisation](organization-data.md). Sur une Machine hébergée, la recherche n’envoie que leur nom et le domaine de leur entreprise. Pour obtenir une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive également la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive aussi la lecture du site Web avant une première réunion et la recherche Web (consultez [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Si la recherche trouve des informations sur une personne, sa page affiche aussi sa présentation, la date à laquelle elle a commencé son poste actuel et ses deux postes précédents. Les préparations les consultent aussi. Sa présentation n’est utilisée que si elle n’a pas de biographie personnelle.

Vos connexions s’enrichissent également à partir des informations déjà consultées : poste, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre professionnel et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, ainsi que photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes proviennent de votre synchronisation WhatsApp et de votre connexion aux chats Telegram : jusqu’à 50 recherches par jour et par service, uniquement pour les personnes déjà présentes dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous et jamais à une autre personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et indique leur provenance. Vous pouvez les modifier dans **Paramètres**, sous Compte. Pour transmettre vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Consultez [Partager un contact](share-contact.md).

## Ce qu’une personne représente pour vous

Les rôles que votre Machine déduit de vos messages s’affichent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent ce rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des indices de votre côté, comme vos propres messages ou vos réunions avec elle. Aucune confirmation ne vous est demandée. Une erreur ? **Modifier** sur sa page permet de la corriger, ou choisissez **⋯** sur la ligne correspondante dans **Modifications récentes**. Votre Machine apprend de vos modifications.

## Ce que votre Machine sait sur une personne

Les informations sur une personne apparaissent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. Choisissez **Ajouter** pour en noter une autre avec vos propres mots. Chaque fait possède un menu :

- **Modifier** permet de le modifier directement.
- **Pas à son sujet** le transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou le changement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une information est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Pas à son sujet**, ou **Annuler** pour remettre un projet à sa place précédente. Trois lignes sont affichées. **Afficher plus** permet de voir les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste Personnes. Le haut de la liste indique aussi **4 personnes mises à jour aujourd’hui**. Consultez [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à son sujet.
