---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1ca010870b5fd7a7
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne sont pas ajoutés tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : consultez [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après lui avoir écrit.

## Page d’une personne

La page commence par sa photo, son nom, son titre, son organisation et son lieu, puis une ligne indique la nature de vos échanges ("Discussions quotidiennes · dernier contact hier · prochaine réunion mar. 27 oct."). Le contact récent s’affiche sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens sous forme de date. Survolez cette date pour afficher la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou **Copier**. Sa **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : consultez [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, contact Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack, ou le fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas si une personne avec qui vous échangez réserve un appel depuis le lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message continue de s’afficher, touchez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, et nomment toutes les personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les heures qui suivent un changement dans une affaire avec cette personne, comme une nouvelle échéance ou une demande retirée.

Une ligne vague est écartée. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, uniquement avec les lignes du contexte de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une seule source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Les réunions avec des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les consulter.

Vos chronologies sont privées : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues. Chaque élément indique sa source. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche, la boîte de réception ou une tâche. Le champ de saisie se trouve en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert, avec **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** remplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut, et chaque message dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Un long fil affiche son premier et son dernier message. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder depuis **Plus d’options** (⋮). Sur les écrans tactiles, seul le contrôle sur lequel vous appuyez est brièvement mis en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur un téléphone, elles s’ouvrent sur un écran séparé. Faites défiler vers le bas pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui se déroule la conversation, son numéro ou son adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent ses tâches (**Afficher les tâches terminées**), photos, fichiers, liens, personnes et organisations avec leurs domaines.

Chaque élément ouvre sa propre page. Le bouton Retour vous ramène à la conversation et aux infos que vous aviez ouvertes. Le nom d’un expéditeur dans un fil d’e-mails ouvre également sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation listent les personnes ayant écrit, de la plus récente à la plus ancienne, puis les autres membres répertoriés par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Les messages WhatsApp que vous avez envoyés affichent [des coches indiquant leur distribution et leur lecture](whatsapp.md#what-it-reads) à côté de l’heure. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Quand il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et ne s’affiche donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom vient de la partie d’une adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage provenant de la source ou un nom connu du Graph s’affiche toujours comme un nom.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement…, puis **Réessayer** si elle est inaccessible.

Un chat s’affiche comme dans une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, avec les messages les plus récents en bas. Faites défiler vers le haut pour consulter les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne, et le clavier s’ouvre uniquement quand vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous consultez des messages plus anciens à l’arrivée d’un nouveau message, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur un téléphone, un message s’ouvre sur un écran séparé. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail s’affiche comme dans Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se trouve dans le champ de texte. L’icône avant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, s’affichent sous votre texte.

Sur un ordinateur, la réponse s’ouvre dans une carte sous le dernier message. Le fil reste au-dessus, avec votre photo à côté. Les noms s’affichent sur une ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de choisir Répondre, Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse en plein écran.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte dans un brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur un téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et conserve votre texte dans un brouillon à la fin du fil. Pour l’abandonner, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’écarte lorsque vous saisissez du texte. Les fichiers sont envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le retirer. WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à une autre personne. Le message est envoyé dans un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Retirez une pièce jointe avec son ×.

Appuyez sur l’étincelle (**Rédiger un brouillon pour moi**) pour générer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est représenté par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’y ouvre. Le bouton Retour de votre navigateur vous ramène à la page d’où venait la conversation.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message s’affiche immédiatement en bas à droite, avec la mention « Envoi… » jusqu’à son envoi. En cas d’échec, la mention **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour le renvoyer. Le message reste dans la conversation lorsque vous l’ouvrez plus tard, avant même sa synchronisation par l’application.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il s’affiche dans Activité comme n’importe quel message envoyé. Si **Envoyer plus tard** ou un transfert ne peut pas être programmé, le message attend dans une tâche pour que vous puissiez l’envoyer depuis là.

**Répondre** s’affiche uniquement quand The Machine peut envoyer la réponse. Il n’est pas disponible pour les réunions, les notifications et les messages partagés par vos collègues.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les membres de votre famille ou vos amis (votre femme, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

**Nouvelle personne** en haut de la section Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire se trouve déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans votre liste, même sans messages. Son premier message est associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de modifier son nom, son titre, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, et son classement Travail ou Perso. Le champ **Notes** sert à noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les modifications, et **Annuler** les abandonne.

Vos modifications sont conservées, même si ses informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si le nom est vide, celui qui apparaît dans ses messages est rétabli.

Pour modifier sa photo, cliquez dessus : choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser la photo pour la déplacer dans le cercle, puis ajustez le zoom avec le curseur, la molette de votre souris ou un pincement, jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites automatiquement et remises dans le bon sens. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient être la même, leur page vous demande si c’est le cas, et le haut de la section Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les associe, avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées. Votre réponse s’affiche quelques instants sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus de cas à vérifier.

Une personne dont l’adresse ressemble seulement à une adresse connue, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, puisque n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les associe, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre n’est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Quand seul un prénom correspond pour des domaines différents, comme « Sam » et « Sam Lee », les personnes sont proposées uniquement si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Quand seul un prénom correspond à une réunion créée depuis un chat, ou que l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit que l’adresse est la sienne, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel externe à votre entreprise et une personne avec qui vous échangez à titre personnel, dont le seul point commun est un nom, ne sont pas associés automatiquement. Ils sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. Vous pouvez les séparer à nouveau avec **Annuler** juste après.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne associée indique la raison sous **Associé depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cette action supprime la personne et tout ce que votre Machine sait à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches auxquelles elle participe sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même après un import ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Quand un e-mail envoyé à une personne n’est pas distribué, son adresse est marquée **Non distribué** avec la date, et une autre de ses adresses est affichée en premier. Les nouveaux brouillons ne lui sont jamais envoyés si une autre adresse est connue. Si c’est sa seule adresse, un avertissement s’affiche dans la fenêtre d’envoi, mais vous pouvez quand même envoyer l’e-mail.

Une adresse est considérée comme non distribuée quand le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. La mention disparaît quand la personne écrit à nouveau depuis cette adresse ou quand un e-mail lui est distribué.

## Titre et photo

Les personnes qui ont une adresse d’entreprise ont un titre, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit un hachage de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion et la recherche sur le Web (consultez [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve des informations sur une personne, sa page affiche aussi sa présentation, la date à laquelle elle a commencé son poste actuel et ses deux postes précédents. Les préparations les consultent aussi, et n’utilisent la présentation que si la personne n’a pas sa propre bio.

Vos connexions s’enrichissent également d’informations déjà consultées : un titre, un numéro de téléphone et un fuseau horaire depuis Slack, une bio et un lieu depuis X, un titre et une photo depuis LinkedIn, des intitulés de poste depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare si Salesflare en conserve une. Survolez la ligne sous son nom pour connaître la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les intitulés de poste et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées via votre synchronisation WhatsApp et votre connexion aux chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas quand vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une copie réduite d’une photo professionnelle est associée à la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours les vôtres, jamais ceux d’une personne dans votre Graph. Une recherche sur vous-même, ou l’ajout d’une personne avec l’une de vos adresses, ouvre **À propos de vous**. Un import ignore votre propre ligne.

À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour transmettre vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Consultez [Partager un contact](share-contact.md).

## Ce qu’elle représente pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page sous **Pour vous**, uniquement avec les mots qui indiquent le rôle, comme un intitulé de poste. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos messages ou vos réunions avec elle. Il n’est pas nécessaire de confirmer. Une erreur ? **Modifier** sur sa page permet de la corriger, ou choisissez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les faits concernant une personne figurent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque fait a un menu :

- **Modifier** permet de le modifier directement.
- **Ne concerne pas cette personne** en fait une information générale et la replace dans **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

**Modifications récentes**, dans une section repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à leur sujet : un rôle, leur lieu de travail, le lien entre deux personnes, un fait ou le déplacement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Quand une ligne est erronée, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour remettre un projet à sa place. Trois lignes s’affichent. **Afficher plus** affiche les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. En haut de la liste, **4 personnes mises à jour aujourd’hui** indique lesquelles. Consultez [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, permet de créer une tâche à leur sujet.
