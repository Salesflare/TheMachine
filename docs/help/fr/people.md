---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 4cfd598a41c54a87
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres e-mails groupés n’ajoutent personne tant que vous ne répondez pas. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** en ajoute un. Les champs, étiquettes et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est rattachée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

Utilisez **‹ Boîte de réception** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ Personnes** vous ramène à la liste des personnes. Le même lien apparaît sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne résume vos échanges (« Vous échangez chaque jour · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens sont affichés sous forme de date. Survolez la date pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en une pour appeler ou écrire, ou sélectionnez **Copier**. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Graph](graph.md#birthday).
- **Avec vous** : son lien avec vous, son type de contact, Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : ses fichiers Google Docs et Word, qu’elle possède ou a modifiés en dernier, du plus récent au plus ancien. Voir [Docs](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** dont elle fait partie, les **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est évident qu’il s’agit de la même personne, par exemple si une adresse e-mail professionnelle apparaît en copie avec son adresse personnelle. C’est aussi le cas si une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le problème persiste, sélectionnez **Un problème ?** en bas de la page.

## Résumé

Quelques courtes lignes en haut de la page d’une personne résument les décisions, demandes, projets ou promesses, en indiquant les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne d’abord. En général, une fois par jour ; sous quelques heures lorsqu’un sujet lié à cette personne change, par exemple une nouvelle échéance ou une demande retirée.

Une ligne vague est ignorée. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et indiquent leur nombre. Ils s’ouvrent ensemble.

Sélectionnez **Modifier** pour le reformuler. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée** avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion utilisent ce résumé, mais uniquement les lignes liées au type de tâche concerné, Travail ou Perso. Il reste sur votre Machine et votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation en a une, du plus récent au plus ancien : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche le reste. Une réunion indique qui y a participé, chaque personne une seule fois. Les réunions avec des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont privées : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la Chronologie, ajoute les éléments partagés par vos collègues, en indiquant leur source. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme le chat lui-même, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** apparaissent en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Le sujet d’un fil d’e-mails s’affiche en grand en haut et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont repliés sur une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Les fils longs affichent le premier et le dernier message. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom d’un expéditeur pour afficher De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur les écrans tactiles, seul l’élément touché est brièvement mis en évidence.

Dans la boîte de réception sur un grand écran, Infos sur la conversation s’ouvre à côté de la conversation. Sur téléphone, la page s’ouvre en plein écran. Faites défiler vers le bas pour voir les sections suivantes.

Infos sur la conversation indique avec qui vous échangez, son numéro ou son adresse et le canal utilisé, ainsi que **Profil** et **Nouvelle tâche**. En dessous figurent les tâches de la conversation (**Afficher les tâches terminées** pour les tâches terminées), les photos, les fichiers, les liens, les personnes et les organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton de retour ramène à la conversation et à toute fiche d’informations que vous aviez ouverte.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut, par exemple #nom pour un canal Slack. Les groupes WhatsApp et Telegram affichent leur propre photo, si elle est disponible. Infos sur la conversation répertorie d’abord les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer à la conversation, ou sélectionnez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Après avoir appuyé sur **Envoyer**, votre message apparaît en bas.

Vos messages WhatsApp affichent [des coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Quand il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom vient de la partie de l’adresse e-mail située avant @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph apparaît comme un nom.

Cliquez sur le nom ou la photo de l’expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.

Sans profil, le nom ouvre un menu qui affiche son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle n’apparaît pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche à son nom. Appuyez sur Entrée ou Espace sur le nom pour accéder à la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec « Chargement… » et l’option **Réessayer** si elle est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut figurent la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, le message le plus récent étant en bas. Faites défiler vers le haut pour voir les messages plus anciens. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une nouvelle ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens lorsqu’un nouveau message arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre en plein écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton de retour de votre téléphone pour revenir à la liste là où vous l’aviez quittée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se place dans votre texte. L’icône devant les noms permet de passer d’une option à l’autre. Sélectionnez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, masqués derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message, tandis que le fil reste affiché au-dessus et que votre photo apparaît à côté. Les destinataires tiennent sur une ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans une fenêtre entière.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte dans un brouillon. L’icône de corbeille le supprime, avec la possibilité de **Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir sélectionné **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et conserve votre texte dans un brouillon à la fin. Pour le supprimer, sélectionnez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur téléphone, l’appareil photo à côté prend une photo. Dans un chat, il s’écarte pendant que vous écrivez. Les fichiers sont envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus du champ avec un × pour le supprimer. WhatsApp accepte un fichier par message et votre texte apparaît en dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Le message est envoyé comme un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’avez pas appuyé sur Envoyer. Le menu **⋮** en haut à droite propose **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est représenté par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’y ouvre. Le bouton de retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton de retour vous ramène à la même conversation, à l’endroit où vous en étiez.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message apparaît immédiatement en bas à droite. Sélectionnez **Annuler**, à côté de **En attente d’envoi**, pour [l’arrêter](inbox.md#open-and-reply). Si l’envoi échoue, le statut **Non envoyé** apparaît. Appuyez sur **Réessayer** pour recommencer. Une réponse envoyée reste dans la conversation lorsque vous la rouvrez, même si l’application ne l’a pas encore synchronisée.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme tous les messages que vous envoyez. Si **Envoyer plus tard** ou un transfert ne peut pas être configuré, le message reste dans une tâche pour que vous puissiez l’envoyer depuis là.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou vos amis (une épouse, un père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts personnels.

## Ajouter une personne

Sélectionnez **Nouvelle personne** en haut de la liste des personnes, ou **+** dans la barre supérieure sur téléphone. Saisissez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire existe déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans votre liste, même si vous n’avez encore aucun message avec elle. Son premier message est associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, son lien avec vous, ainsi que son type Travail ou Perso. Le champ **Notes** sert à noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** sauvegarde les modifications. **Annuler** conserve les informations précédentes.

Sur ordinateur, si un nom long ne tient pas dans l’en-tête de modification, il est suivi de points de suspension. Survolez-le ou consultez le champ **Nom** pour voir le nom complet.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de téléphone et d’adresse e-mail laissent de la place pour le bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche le nom d’utilisateur public, s’il est disponible. Sinon, il indique **Profil LinkedIn**. Dans les deux cas, le lien ouvre le profil enregistré.

Vos modifications sont conservées même si les informations sont consultées à nouveau, et après une **Fusionner** ou une **Annuler**. Effacez un champ pour réutiliser la valeur trouvée automatiquement. Si vous effacez le nom, celui qui apparaît dans ses messages est rétabli.

Pour modifier sa photo, cliquez dessus : sélectionnez **Importer une photo**, choisissez une photo trouvée pour cette personne ou sélectionnez **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites glisser l’image pour la déplacer dans le cercle, puis utilisez le curseur, la molette de la souris ou le pincement pour ajuster le zoom jusqu’à ce que l’image entière rentre. Les grandes photos prises avec un téléphone sont automatiquement réduites et orientées correctement. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux fiches pourraient correspondre à la même personne, leur page vous demande s’il s’agit de la même personne. En haut de la liste des personnes, le nombre de doublons potentiels est indiqué. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les rassemble avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre choix apparaît brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus de cas à examiner.

Une personne dont l’adresse ressemble seulement à celle de quelqu’un que vous connaissez, par exemple acme-corp.example et acmecorp.example, n’est jamais proposée comme la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour fusionner des personnes de domaines différents, car tout le monde peut saisir un nom. Deux adresses appartenant à des domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut un élément supplémentaire : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines, par exemple « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée à partir d’un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat affirme qu’elle est à elle, on vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement : ils sont proposés à la vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** permet de toutes les séparer à nouveau juste après.

Pour fusionner vous-même deux personnes, ouvrez l’une de leurs pages, puis sélectionnez **⋯**, **Même personne que…** et choisissez l’autre personne. La page de la personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et sélectionnez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et toutes les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris par un import ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse porte la mention **Rejetée** avec la date, et une autre de ses adresses apparaît en premier. Si une autre adresse est connue, les nouveaux brouillons ne sont jamais envoyés à l’adresse rejetée. Si c’est sa seule adresse, la fenêtre d’envoi vous avertit, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires en une semaine. Le statut est supprimé lorsque la personne écrit à nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes ayant une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation de sites Web avant une première réunion et la recherche Web (voir [Prêts pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque des informations sont trouvées, la page affiche aussi la présentation de la personne, la date depuis laquelle elle occupe son poste actuel et ses deux postes précédents. Les préparatifs les prennent également en compte, mais n’utilisent la présentation que si la personne n’a pas de biographie.

Vos contacts sont enrichis à partir des informations qu’ils ont déjà partagées : poste, numéro de téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées via la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import d’anniversaires Facebook ajoute, lorsque vous l’enregistrez, la photo de profil d’une personne qui n’en a pas ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée de la personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à quelqu’un d’autre dans votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, sélectionnez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre lien avec cette personne

Les rôles que votre Machine détecte dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, tout comme **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les faits connus à son sujet apparaissent sur sa page, sous **Connu à son sujet**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une autre avec vos propres mots. Chaque fait dispose d’un menu :

- **Modifier** le change directement.
- **Pas à son sujet** le transforme à nouveau en fait général, sous **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Pas à son sujet** ou **Annuler** pour remettre un projet à sa place. Trois lignes s’affichent. **Afficher plus** montre le reste.

Une personne mise à jour aujourd’hui par votre Machine est signalée par un petit point dans la liste des personnes, et la mention **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Graph](graph.md).

## Une tâche au sujet d’une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, crée une tâche à son sujet.
