---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que les façons d’ajouter, de modifier, de fusionner ou de supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: ad77082c9f6afed6
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, d’après vos messages et vos réunions. Les newsletters, reçus et autres envois n’ajoutent personne tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** permet d’ajouter un expéditeur. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, qui ont chacune leurs propres filtres : voir [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un commerce) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

Utilisez **‹ Boîte de réception** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ Personnes** vous ramène à la liste des personnes. Le même lien apparaît sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne résume vos échanges (« Vous échangez chaque jour · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, la date s’affiche : survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en une pour appeler ou écrire, ou **Copier**. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, si c’est un contact professionnel ou personnel, et votre Family ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Aussi sur** : les autres plateformes où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les sections **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est évident qu’il s’agit de la même personne, par exemple une adresse professionnelle avec sa propre adresse en copie. C’est aussi le cas quand une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message persiste, touchez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant chaque personne. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous échangez vraiment, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les heures qui suivent un changement important, comme une nouvelle échéance ou une demande retirée.

Les informations vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et indiquent leur nombre. Ils s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion utilisent ce résumé, mais seulement les lignes de la partie correspondante de la tâche, Travail ou Perso. Le résumé reste sur votre Machine : votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation en a une, classée de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut n’affichent qu’une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne n’apparaissant qu’une fois. Les réunions avec des notes ou une transcription sont marquées **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues, chacun indiquant sa source. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre dans le chat lui-même, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec la zone de saisie en bas. Une réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même type.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le plus récent étant ouvert, avec **Répondre**, **Répondre à tous** et **Transférer** en dessous. La réponse est envoyée dans le fil, avec les champs **À** et **Objet** préremplis.

Un fil d’e-mails affiche son objet en grand en haut et chaque message dans une carte, le plus récent se trouvant en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un fil long, seuls le premier et le dernier message s’affichent : cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder sous **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle que vous touchez est brièvement mis en évidence.

Dans la boîte de réception sur un grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran distinct. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal utilisé, puis affichent **Profil** et **Nouvelle tâche**. Plus bas se trouvent les tâches (avec **Afficher les tâches terminées** pour celles qui sont finies), les photos, les fichiers, les liens, les personnes et les organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton de retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack s’affiche sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo, si elle est disponible. Les infos sur la conversation répertorient les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas indique pourquoi.

Dans un [canal Slack ou un DM de groupe](slack.md#what-it-can-send), écrivez dans la zone de saisie pour publier dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Quand leur statut est connu, vos messages WhatsApp affichent [des coches à côté de l’heure](whatsapp.md#what-it-reads). Les autres applications n’affichent pas ces coches.

Dans la boîte de réception à deux volets, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Quand l’espace permet d’afficher trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie de l’adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph s’affiche quand même comme un nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.

S’il n’y a pas de profil, le nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation existante en tête-à-tête depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyer sur Entrée ou Espace lorsque le nom est sélectionné met l’accent sur la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement…, puis **Réessayer** si elle est inaccessible.

Un chat ressemble à une application de messagerie. En haut se trouvent la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application juste en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour lire les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer le message, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement quand vous touchez le champ.

Les chats restent positionnés sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens quand un nouveau message arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre sur un écran distinct. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste et à l’endroit où vous l’aviez laissée.

Une réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se place dans le texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message, le fil restant au-dessus, avec votre photo à côté. Les destinataires s’affichent sur une ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de choisir entre Répondre, Répondre à tous et Transférer. Il comprend aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte en tant que brouillon. L’icône de corbeille le supprime. Vous disposez de quelques secondes pour **Annuler**.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte en tant que brouillon à la fin de celui-ci. Pour le supprimer, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle se déplace pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus de la zone de saisie, avec un × pour le supprimer. WhatsApp accepte un fichier par message, et votre texte s’affiche dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé sous forme de nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône en forme d’étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est représenté par un i entouré. Hors de la boîte de réception, le menu **⋮** propose également **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’ouvre alors dans la boîte de réception. Le bouton Retour du navigateur vous ramène à la page d’où venait la conversation.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message apparaît immédiatement en bas à droite. Choisissez **Annuler** à côté de **En attente d’envoi** pour [l’interrompre](inbox.md#open-and-reply). En cas d’échec, le message **Non envoyé** apparaît : appuyez sur **Réessayer**. Une réponse envoyée reste dans la conversation quand vous l’ouvrez plus tard, même avant que l’application elle-même ne se synchronise.

Si vous fermez la fenêtre sans envoyer le message, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme n’importe quel message envoyé. Si l’envoi via **Envoyer plus tard** ou le transfert ne peut pas être configuré, le message reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement quand The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre Family et vos Friends, ainsi que les personnes qui sont de votre famille ou de vos amis (votre femme, votre père), sont des contacts personnels, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

Choisissez **Nouvelle personne** en haut de la liste des personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne correspond déjà à quelqu’un dans votre Graph, le formulaire l’affiche en premier pour vous permettre d’ouvrir sa fiche existante. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans messages. Son premier message lui est ensuite associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, la relation que vous avez avec elle, ainsi que le choix Travail ou Perso. Le champ **Notes** sert à noter ce que vous souhaitez retenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les modifications, tandis que **Annuler** les abandonne.

Sur ordinateur, si le nom est trop long pour l’en-tête de modification, il se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour voir le nom complet.

Les champs de modification utilisent toute la largeur du contenu de la page. Les lignes de téléphone et d’e-mail laissent de la place pour le bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son identifiant public, s’il est disponible. Sinon, il affiche **Profil LinkedIn**. Les deux ouvrent le profil enregistré.

Vos modifications sont conservées, même lorsque ses informations sont recherchées à nouveau, ainsi qu’après une **Fusionner** ou une **Annuler**. Videz un champ pour réutiliser la valeur trouvée automatiquement. Si vous videz le nom, celui qui apparaît dans ses messages est rétabli.

Pour modifier sa photo, cliquez dessus et choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne, ou choisissez **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser l’image pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou un geste de pincement pour la réduire jusqu’à ce que la photo entière tienne dans le cadre. Les grandes photos de téléphone sont automatiquement réduites et orientées correctement. **Enregistrer** affiche aussitôt la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux fiches correspondent peut-être à la même personne, la page vous pose la question et le haut de la liste des personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse apparaît brièvement sur la paire, qui disparaît ensuite de la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à une adresse connue, par exemple acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à rapprocher deux personnes de domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents sont proposées uniquement si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom avec une adresse qui n’est pas la vôtre n’est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », les personnes sont proposées uniquement si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat affirme qu’elle lui appartient, vous devez confirmer. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent par son intermédiaire. Un contact professionnel extérieur à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement : ils sont proposés comme correspondance à vérifier.

**Tout fusionner** regroupe toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après permet de toutes les séparer à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre personne. La page d’une personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cette action supprime la personne et les informations que votre Machine possède à son sujet : sa fiche, ses adresses, les informations trouvées automatiquement, les messages échangés uniquement entre vous, ainsi que vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. La personne ne sera pas ajoutée à nouveau, y compris lors d’un import ou d’une tâche d’anniversaire Facebook associée à son nom ou à son adresse. Cette action est irréversible.

## E-mail non distribué

Quand un e-mail envoyé à une personne est rejeté, son adresse est marquée **Non distribué**, avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, un avertissement apparaît dans l’écran d’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme non distribuée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires sur une semaine. Le statut est effacé quand la personne écrit à nouveau depuis cette adresse ou quand un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive également la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive aussi la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve des informations, la page affiche aussi sa présentation, la date depuis laquelle la personne occupe son poste actuel et ses deux postes précédents. Les préparations les utilisent aussi, mais ne reprennent sa présentation que si elle n’a pas de biographie.

Vos connexions s’enrichissent aussi des informations déjà récupérées par d’autres services : poste, numéro de téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, ainsi que la photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir d’où provient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos de profil WhatsApp et Telegram proviennent de la synchronisation WhatsApp et de la connexion à vos chats Telegram : jusqu’à 50 recherches par jour pour chaque service, et uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos issues de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, correspondent toujours à vous et jamais à une personne dans votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La section À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce qu’elle représente pour vous

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos messages ou vos réunions avec elle. The Machine n’attend pas votre confirmation. Une information incorrecte ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations à son sujet se trouvent sur sa page, sous **Informations connues**. La section Apprentissage contient les informations générales. **Ajouter** permet d’enregistrer une autre information avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Ne la concerne pas** en fait une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou l’évolution d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une information est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne la concerne pas** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste des personnes, et **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, permet de créer une tâche à leur sujet.
