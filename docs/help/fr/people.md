---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 39bca55947d5458d
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de personne tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Graph](graph.md).

Recherchez un nom ou décrivez la personne que vous cherchez, par exemple *des avocats à Londres* : voir [Recherche](graph.md#search).

Une boîte de réception partagée (info@, service client, nom propre d’un magasin) est associée à son organisation, et non à une personne, même après que vous lui avez écrit.

Une personne apparaît dans la liste dès que son nom est récupéré. Une conversation dont l’expéditeur n’a pas encore de nom reste dans la **Boîte de réception** et apparaît dans Personnes quand son nom est connu. Le nom d’un service (LinkedIn, Slack) n’est jamais utilisé comme son nom.

## Page d’une personne

Le lien en haut vous ramène à l’endroit où vous avez ouvert la page : **Boîte de réception**, **Tâches** ou **Agenda**, ou à **Personnes** depuis la liste Personnes. Le fonctionnement est le même sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son titre, son organisation et son lieu, puis une phrase qui résume vos échanges (« Vous vous parlez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). La date du dernier contact s’affiche sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et sous forme de date pour les contacts plus anciens. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (contacts Google, Google Agenda, Facebook, vos notes ou vous-même) : voir [Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, contact professionnel ou personnel, et votre Fleet Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : ses fichiers Google Docs et Word, dont elle est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Docs](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack, ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** dont elle fait partie, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), et sa **Chronologie**.

Les adresses et conversations d’une personne sont automatiquement réunies lorsqu’il est évident qu’elles appartiennent à la même personne, par exemple une adresse professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message persiste, ouvrez **Aide**, puis **Signaler un bug**.

## Résumé

Quelques phrases en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, en nommant chaque personne. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque phrase au préalable. En général, une fois par jour, ou en quelques heures lorsqu’un élément concernant cette personne change, comme une nouvelle échéance ou une demande retirée.

Les phrases vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque phrase renvoie à sa source : les messages d’une même journée partagent une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le reformuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

La préparation des réunions s’appuie sur ce résumé, mais uniquement sur les phrases liées au type de tâche, Travail ou Perso. Le résumé reste sur votre Machine, votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), conversations WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Celles qui ont des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute ce que vos collègues ont partagé, chaque élément indiquant sa source. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Une conversation à laquelle vous pouvez répondre s’ouvre sous forme de chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche. Le champ de saisie se trouve en bas. Une réponse est envoyée dans la même conversation sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le message le plus récent étant ouvert. **Répondre**, **Répondre à tous** et **Transférer** se trouvent en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Un fil d’e-mails affiche son objet en grand en haut et chaque message dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, seuls le premier et le dernier message s’affichent. Cliquez sur **plus de messages** pour afficher les autres. Touchez **à …** sous le nom de l’expéditeur pour voir les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou un espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder sous **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle sur lequel vous appuyez est brièvement mis en évidence.

Dans la boîte de réception sur grand écran, Infos sur la conversation s’ouvre à côté de la conversation. Sur téléphone, elle s’ouvre sur un écran séparé. Faites défiler vers le bas pour voir les sections suivantes.

Infos sur la conversation indique avec qui vous échangez, son numéro ou son adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent ses tâches (**Afficher les tâches terminées**), ses photos, fichiers, liens, personnes et organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton de retour vous ramène à la conversation et aux informations que vous avez ouvertes.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Infos sur la conversation répertorie les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Utilisez les flèches haut et bas pour passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une phrase en bas en indique la raison.

Dans un [canal Slack ou un message direct de groupe](slack.md#what-it-can-send), écrivez dans le champ pour publier dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Les messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur état est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le volet de conversation. Quand il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si seul le texte avant le @ dans une adresse e-mail permet de connaître le nom, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage provenant de la source ou un nom connu dans le Graph s’affiche comme un nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous en étiez.

Si aucun profil n’existe, le nom ouvre un menu indiquant son adresse ou son numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche avec son nom. Appuyez sur Entrée ou Espace sur le nom pour sélectionner la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement…, puis **Réessayer** si elle est inaccessible.

Un chat ressemble à une application de messagerie. En haut se trouvent la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, le message le plus récent étant en bas. Faites défiler vers le haut pour lire les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée passe à la ligne et le clavier ne s’ouvre que si vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur téléphone, un message s’ouvre sur un écran séparé. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour du téléphone pour revenir à la liste, à l’endroit où vous l’aviez quittée.

La réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire, le curseur étant placé dans votre texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message, avec le fil toujours au-dessus et votre photo à côté. Les noms s’affichent sur une ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de choisir Répondre, Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans une fenêtre entière.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte en brouillon. L’icône de corbeille le supprime, avec **Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte en brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse à un e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’écarte pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer.

WhatsApp accepte un fichier par message, et votre texte apparaît en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Appuyez sur **Transférer** sous un fil d’e-mails pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est indiqué par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’y ouvre. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton Retour vous ramène à la même conversation et conserve votre position de lecture.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message apparaît en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [arrêter l’envoi](inbox.md#open-and-reply). En cas d’échec, **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour recommencer. Une réponse envoyée reste dans la conversation même avant que l’application ne la synchronise.

Si vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée compte pour cette tâche. Une relance la fait repasser à **En attente des autres**. Quand votre Machine doit lire ce qu’a donné la réponse, la tâche indique qu’elle a été envoyée et que votre Machine vérifie ce qu’il reste à faire.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Si une réponse n’a pas pu être enregistrée après que vous avez changé de conversation, une notification vous indique qu’elle n’a pas été envoyée. Ouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité comme tous les messages que vous envoyez. Si **Envoyer plus tard** ou un transfert a été enregistré sans pouvoir être mis en file d’attente, il reste dans une tâche afin que vous puissiez l’envoyer depuis celle-ci.

**Répondre** ne s’affiche que si The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues ne le permettent pas.

## Travail et perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (une épouse, un père), sont des contacts personnels, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur téléphone. Saisissez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier afin que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste même si vous n’avez encore aucun message avec elle. Son premier message sera associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, ce qu’elle représente pour vous, et de choisir Travail ou Perso. Le champ **Notes** permet d’ajouter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les modifications, **Annuler** rétablit la version précédente.

Sur ordinateur, si un nom est trop long pour l’en-tête de modification, il se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification utilisent toute la largeur du contenu de la page. Les lignes de numéro de téléphone et d’adresse e-mail laissent de la place pour un bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son identifiant public, si disponible. Sinon, il est indiqué **Profil LinkedIn**. Les deux ouvrent le profil enregistré.

Vos modifications sont conservées même lorsque les informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Effacez un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui qui figure dans ses messages réapparaît.

Pour modifier sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou un pincement pour zoomer, jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites et orientées dans le bon sens. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes sont peut-être la même, leur page vous demande s’il s’agit de la même personne, et le haut de la page Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse reste brièvement affichée sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il ne reste plus rien à vérifier.

Une personne qui utilise une adresse ressemblant seulement à une adresse connue, comme acme-corp.example à la place de acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour fusionner deux personnes de domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes communes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre propre nom avec une adresse qui ne vous appartient pas n’est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre des domaines différents, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat indique qu’elle lui appartient, on vous demande de confirmer. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent. Un contact professionnel extérieur à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement : une vérification vous est proposée.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare à nouveau juste après.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée depuis**, avec **Annuler** pour les séparer.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯, choisissez **Supprimer définitivement…**, puis **Supprimer**. Cette action supprime la personne et les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même lors d’une importation ou d’une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Lorsqu’un e-mail envoyé à une personne n’est pas distribué, son adresse affiche **Non distribué** avec la date, et une autre de ses adresses apparaît en premier. Si une autre adresse est connue, les nouveaux brouillons ne seront jamais envoyés à celle-ci. Si c’est sa seule adresse, une alerte s’affiche avant l’envoi, mais vous pouvez tout de même envoyer le message.

L’adresse est considérée comme non valide lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires sur une semaine. Le statut est supprimé lorsque la personne écrit à nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

Même si un filtre masque un rapport de non-distribution, le statut est quand même pris en compte. Le rapport n’apparaît pas dans la boîte de réception et ne crée pas de tâche ni de notification.

Si vous avez écrit à la même personne depuis la même boîte aux lettres à deux adresses et que l’une d’elles n’est pas valide, un suivi utilise l’adresse qui fonctionne et son fil d’e-mails.
Même si Personnes n’associe pas ces adresses, [un nouvel envoi peut indiquer l’adresse à utiliser](follow-ups.md).

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un titre de poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation de sites Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve une personne, sa page affiche aussi sa présentation, la date de début de son poste actuel et ses deux postes précédents. Les préparations les consultent également, mais n’utilisent sa présentation que si elle n’a pas sa propre biographie.

Vos connexions s’enrichissent aussi des informations qu’elles ont déjà consultées : un titre, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre et une photo depuis LinkedIn, des titres de poste depuis les contacts Google et Salesflare, ainsi que la photo d’un contact depuis Salesflare si elle y est conservée. Survolez la ligne sous son nom pour voir sa source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les titres de poste et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées grâce à la synchronisation WhatsApp et à la connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, et uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’a pas de photo lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant des contacts Google, de WhatsApp, de Telegram ou de Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours les vôtres et ne correspondent jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce qu’elle représente pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne se dise votre comptable ou votre cliente ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, ou choisissez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne figurent sur sa page, sous **Informations connues**. Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne la concernant pas** la transforme de nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, repliées juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorient ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou l’avancement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne la concernant pas** ou **Annuler** pour remettre un projet à son état précédent. Trois lignes sont affichées. **Afficher plus** affiche les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. **4 personnes mises à jour aujourd’hui**, en haut de la liste, indique lesquelles. Voir [Graph](graph.md).

## Une tâche à propos d’une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à leur sujet. Sur un projet, **Prendre ça en charge** confie le projet entier à votre Machine comme objectif à atteindre (voir [Objectifs](dashboard.md)).
