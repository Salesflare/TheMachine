---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment les ajouter, modifier, fusionner ou supprimer.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 13c24539ed718f05
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois groupés n’ajoutent personne tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, en bas de la liste : **Afficher comme personne** permet d’ajouter quelqu’un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’enseigne) est associée à l’organisation concernée, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

Utilisez **‹ Boîte de réception** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ Personnes** vous ramène à la liste des personnes. Le même lien apparaît sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne indique comment vous êtes en contact ("Vous échangez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct."). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, une date s’affiche. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Calendar, Facebook, vos notes ou vous-même) : voir [Graph](graph.md#birthday).
- **Avec vous** : son rôle auprès de vous, son type de contact (Travail ou Perso) et votre famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de préparer une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont la personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Docs](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les sections **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses de part et d’autre, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement quand il est évident qu’il s’agit de la même personne, par exemple une adresse professionnelle avec sa propre adresse en copie. C’est aussi le cas si une personne avec qui vous échangez réserve un appel depuis le lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message revient, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour, ou dans les heures qui suivent un changement important, comme une nouvelle échéance ou une demande retirée.

Les lignes vagues sont omises. Si rien de précis n’est à signaler, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une seule date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui redonne la main.

Les préparatifs de réunion utilisent ce résumé, mais seulement les lignes associées au type de tâche (Travail ou Perso). Il reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Pour chaque réunion, les personnes présentes sont indiquées une seule fois. Une réunion accompagnée de notes ou d’une transcription porte la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous sont réservées : le Graph de l’équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, **Équipe**, au-dessus de la chronologie, affiche les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** affiche uniquement les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse part dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** apparaissent en dessous. Votre réponse est envoyée dans le fil, avec les champs **À** et **Objet** préremplis.

Dans un fil d’e-mails, l’objet apparaît en grand en haut et chaque message dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans les longs fils, seuls le premier et le dernier message s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes apparaissent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur écran tactile, seule la commande que vous touchez est brièvement mise en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’affichent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran séparé. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent les personnes concernées, leur numéro ou adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. Plus bas : les tâches associées (**Afficher les tâches terminées** pour les tâches terminées), les photos, les fichiers, les liens, les personnes et les organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack s’affiche sous la forme #name). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation listent d’abord les personnes dont les messages ont été détectés, de la plus récente à la plus ancienne, puis les autres membres répertoriés par le service, par nom. La photo ou les initiales de l’expéditeur apparaissent sur chaque message.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Utilisez les flèches Haut et Bas pour passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, un message vous en indique la raison en bas.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), écrivez dans le champ pour envoyer un message dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Vos messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le volet de conversation. Si l’écran est assez large pour afficher trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre propose toujours **Infos sur la conversation** dans son menu.

Si le seul nom disponible vient de la partie d’une adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Si la source fournit un nom d’affichage ou si un nom connu apparaît dans le Graph, ce nom s’affiche.

Cliquez sur le nom ou la photo de l’expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ que The Machine reconnaît. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

Si aucun profil n’existe, le nom ouvre un menu qui indique son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche associée à cette personne. Appuyer sur Entrée ou Espace quand le nom est sélectionné met l’accent sur la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche tout de suite avec « Chargement… », puis **Réessayer** si elle reste inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, le message le plus récent étant en bas. Faites défiler vers le haut pour voir les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer, ou sur Shift+Enter pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens lorsqu’un nouveau message arrive, sélectionnez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur un écran séparé. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire, le curseur étant placé dans le texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message. Le fil reste visible au-dessus, avec votre photo à côté de la réponse. Les noms s’affichent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début de la réponse permet de passer de Répondre à Répondre à tous ou Transférer. Il propose aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, pour afficher la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Enter ou ⌘Enter pour envoyer. Échap ferme la carte et conserve votre texte comme brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin de celui-ci. Pour le supprimer, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’écarte lorsque vous écrivez. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le supprimer.

WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail ou une réponse Intercom peut contenir jusqu’à cinq fichiers, mais doit aussi contenir du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il part comme un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, ce menu propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’ouvre alors dans la boîte de réception. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation et conserve votre position de lecture.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message apparaît aussitôt en bas à droite. Choisissez **Annuler** à côté de **En attente d’envoi** pour [l’interrompre](inbox.md#open-and-reply). En cas d’échec, le statut **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour relancer l’envoi. Une réponse envoyée reste dans la conversation lorsque vous la rouvrez, même avant sa synchronisation avec l’application.

Si vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée est associée à cette tâche. Une relance la fait repasser à **En attente des autres**. Une réponse que vous deviez envoyer peut terminer la tâche si elle accomplit ce qui était attendu.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme tout autre message envoyé. Si l’envoi différé ou le transfert ne peut pas être configuré, une tâche est créée pour que vous puissiez envoyer le message depuis celle-ci.

**Répondre** apparaît uniquement quand The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par des collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** classent les personnes selon leur Type, indiqué sur leur page. Le type que vous choisissez (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

**Nouvelle personne** en haut de la liste des personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même si vous n’avez encore reçu aucun message d’elle. Son premier message l’associe à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle auprès de vous et son type de contact (Travail ou Perso). Le champ **Notes** permet de noter tout ce que vous voulez retenir. Les notes sont conservées lors d’une fusion. **Enregistrer** conserve vos modifications. **Annuler** les annule.

Sur ordinateur, si le nom est trop long pour l’en-tête de modification, il se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de numéro de téléphone et d’adresse e-mail laissent la place à un bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche le nom public de la personne, s’il est disponible. Sinon, il indique **Profil LinkedIn**. Dans les deux cas, le lien ouvre le profil enregistré.

Vos modifications sont conservées, y compris lorsque les informations de la personne sont recherchées à nouveau, et après **Fusionner** et **Annuler**. Videz un champ pour utiliser de nouveau la valeur trouvée automatiquement. Si vous videz le nom, celui qui apparaît dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus, puis choisissez **Importer une photo**, une photo trouvée pour cette personne, ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites glisser l’image pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou un pincement pour dézoomer jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites automatiquement et remises à l’endroit. **Enregistrer** affiche aussitôt la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux fiches pourraient correspondre à la même personne, une question apparaît sur leur page. Le haut de la liste des personnes indique aussi le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les laisse séparées définitivement. Votre choix apparaît brièvement sur les deux fiches, puis elles quittent la liste. Celle-ci disparaît lorsqu’il n’y a plus de cas à vérifier.

Une personne associée à une adresse qui ressemble seulement à une adresse connue, par exemple acme-corp.example au lieu de acmecorp.example, n’est jamais proposée comme doublon. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour rapprocher des personnes sur deux domaines différents, car n’importe qui peut saisir un nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous sera jamais proposée comme doublon. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond sur des domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit que l’adresse est la sienne, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et une personne avec qui vous échangez à titre personnel, qui n’ont qu’un nom en commun, ne sont pas associés automatiquement : ils sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler**, juste après, les sépare toutes de nouveau.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne fusionnée indique la raison sous **Fusionnée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯, choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous, ainsi que vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée de nouveau, même à la suite d’un import ou d’une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse affiche **Rejetée** avec la date, et une autre de ses adresses apparaît en premier. Si une autre adresse est connue, les nouveaux brouillons ne sont jamais envoyés à l’adresse rejetée. S’il s’agit de sa seule adresse, un avertissement apparaît sur l’écran d’envoi, mais vous pouvez tout de même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires sur une semaine. Le statut est effacé si la personne vous écrit de nouveau depuis cette adresse ou si un e-mail lui est envoyé avec succès.

## Poste et photo

Pour les personnes qui ont une adresse professionnelle, le poste, la photo, le profil LinkedIn et la ville sont recherchés, comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche transmet uniquement leur nom et le domaine de leur entreprise. Pour la photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette recherche dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive également la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque des informations sont trouvées, la page affiche aussi sa présentation, la date depuis laquelle la personne occupe son poste actuel et ses deux postes précédents. Les préparatifs en tiennent compte aussi, mais n’utilisent la présentation que si la personne n’a pas sa propre biographie.

Vos contacts sont aussi enrichis à partir des informations déjà consultées : poste, téléphone et fuseau horaire depuis Slack ; biographie et ville depuis X ; titre et photo depuis LinkedIn ; postes depuis Google Contacts et Salesflare ; photo d’un contact depuis Salesflare lorsque le service en conserve une. Survolez la ligne sous son nom pour voir sa source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées par la synchronisation WhatsApp et la connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute, lors de l’enregistrement, la photo de profil des personnes qui n’en ont pas ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’une Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous liste vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre rôle auprès d’une personne

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire que la personne est votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos messages ou vos réunions avec elle. Aucune confirmation ne vous est demandée. Une erreur ? **Modifier** sur sa page permet de la corriger, tout comme **⋯** sur sa ligne dans **Modifications récentes**. The Machine tient compte de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. Les informations générales restent dans Apprentissage. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Ne concerne pas** cette personne la transforme de nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou le changement d’étape d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** cette personne ou **Annuler** pour remettre un projet à son étape précédente. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un point dans la liste des personnes. Le haut de la liste indique aussi **4 personnes mises à jour aujourd’hui** avec leurs noms. Voir [Graph](graph.md).

## Tâche associée à une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche associée à cette personne.
