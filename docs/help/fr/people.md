---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f1dbdf63ed6cd41e
---
Toutes les personnes avec qui vous êtes en contact, classées de la plus proche à la plus éloignée, à partir de vos messages et réunions. Les newsletters, reçus et autres envois groupés n’ajoutent personne tant que vous ne répondez pas. Ils se trouvent sous Expéditeurs masqués, en bas de la liste : Afficher comme une personne en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom propre d’une boutique) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne indique vos échanges ("Parlez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct."). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et le contact plus ancien par une date. Survolez la date pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Sa **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son lien avec vous, le type de contact Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre sa fiche dans Slack, ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** dont elle fait partie, les **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont automatiquement associés lorsqu’il est clair qu’ils appartiennent à la même personne, par exemple une adresse e-mail professionnelle copiée en CC. C’est aussi le cas si une personne avec qui vous chattez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, touchez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne : ce qui a été décidé, demandé, prévu ou promis, avec le nom de chaque personne. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les heures qui suivent un changement dans une affaire les concernant, comme une nouvelle échéance ou le retrait d’une demande.

Les lignes trop vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé n’apparaît. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion l’utilisent, avec uniquement les lignes liées au côté de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation en a une, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche le reste. Une réunion indique qui y a participé, chaque personne une seule fois. Les réunions avec des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues. Chaque élément indique qui l’a partagé. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement dans le chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche. La zone de saisie se trouve en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même type.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le dernier message ouvert et les options **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les messages plus anciens sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Les longs fils affichent le premier et le dernier message. Cliquez sur **plus de messages** pour voir le reste. Touchez **à …**, sous le nom de l’expéditeur, pour afficher les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes que vous pouvez ouvrir ou télécharger.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour ouvrir **Infos sur la conversation** : les personnes concernées, leur numéro ou adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. En dessous se trouvent ses tâches (**Afficher les tâches terminées** pour celles qui sont terminées), les photos, fichiers et liens partagés dans ses messages, ses personnes et toutes les organisations que le Graph leur associe, avec leurs domaines.

Chaque élément ouvre sa propre page. Le bouton Retour vous ramène aux Infos sur la conversation, là où vous en étiez, puis à la conversation. Le nom d’un expéditeur dans un fil d’e-mails ouvre aussi sa page. Les personnes que le Graph ne connaît pas encore apparaissent sans lien.

Pour un groupe, un canal ou un e-mail adressé à plusieurs personnes, le groupe s’affiche en haut sous son propre nom (un canal Slack sous la forme #nom), et non sous le nom ou la photo de la dernière personne à avoir écrit. Un groupe Telegram affiche sa propre photo. Ses infos répertorient d’abord les personnes qui y ont écrit, des plus récentes aux plus anciennes, puis les autres membres de WhatsApp, Telegram ou Slack, par nom. Chaque message affiche la photo de son expéditeur ou ses initiales.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée lorsque la ligne est sélectionnée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Une conversation à laquelle vous ne pouvez pas répondre depuis ici s’ouvre aussi pour être lue, avec une explication en bas. Par exemple, votre propre publication dans un canal Slack, car les réponses envoyées d’ici sont adressées à une seule personne.

Un chat ressemble à celui d’une application de messagerie. En haut se trouvent la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour lire les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer votre message, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur un téléphone, un message s’ouvre dans un écran dédié. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se place dans le texte. L’icône devant les noms permet de passer d’une option à l’autre. Sélectionnez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et l’objet. Touchez un nom pour voir son adresse, ou le × à côté pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur un ordinateur, la réponse s’ouvre dans une carte sous le dernier message, tandis que le fil reste au-dessus, avec votre photo à côté. Les noms apparaissent sur une seule ligne. Cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui affiche la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime. Vous pouvez **Annuler** pendant quelques secondes.

Sur un téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et conserve votre texte comme brouillon à la fin. Pour l’abandonner, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’écarte pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus de la zone de saisie, avec un × pour le retirer. WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il part dans un nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Touchez le × d’une pièce jointe pour la retirer.

Appuyez sur l’icône en forme d’étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, ce menu contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme les autres messages que vous envoyez. S’il ne peut pas être envoyé, il reste dans une tâche pour que vous puissiez l’envoyer depuis là.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues n’ont pas cette option.

## Travail et perso

Les onglets **Travail** et **Perso** affichent les personnes selon le type indiqué sur leur page. Le type que vous choisissez (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (une épouse, un père), sont classés en Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne semblable figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche à la place. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans la liste, même si vous n’avez encore aucun message avec elle. Son premier message l’associe à ses échanges.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son lien avec vous et son type de contact Travail ou Perso. Le champ **Notes** permet d’ajouter ce que vous souhaitez retenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos modifications. **Annuler** rétablit la version précédente.

Vos modifications sont conservées même lorsque ses informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Effacez un champ pour réutiliser la valeur trouvée lors de la recherche. Si vous effacez le nom, celui de ses messages réapparaît.

Pour changer sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites-la glisser dans le cercle pour la déplacer, puis utilisez le curseur, la molette de la souris ou le pincement pour effectuer un zoom arrière jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites et automatiquement remises à l’endroit. **Enregistrer** affiche la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux fiches pourraient correspondre à la même personne, leur page vous demande si c’est le cas. En haut de la page Personnes, un compteur indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les réunit avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse apparaît brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à fusionner deux personnes de domaines différents, car n’importe qui peut saisir le même nom. Deux adresses de domaines différents ne sont proposées ensemble que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne vous est jamais proposée comme doublon. Ajoutez plutôt vos autres adresses dans Paramètres, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », les personnes ne sont proposées ensemble que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond pour une réunion créée à partir d’un chat, ou si l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat dit que c’est la sienne, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas automatiquement associés. Ils apparaissent sous forme de question.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, à l’exception de celles que vous avez marquées **Pas la même**. **Annuler**, juste après, les sépare à nouveau.

Pour fusionner vous-même deux personnes, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page d’une personne fusionnée indique la provenance sous **Fusionnée à partir de**, avec **Annuler** pour la séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime sa fiche et tout ce que votre Machine sait à son sujet : sa fiche, ses adresses, les détails trouvés, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée de nouveau, y compris lors d’un import ou d’une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## E-mail non remis

Lorsqu’un e-mail envoyé à une personne n’est pas remis, son adresse porte la mention **Non remis** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, la feuille d’envoi vous avertit, mais vous pouvez quand même envoyer le message.

Une erreur de remise est comptabilisée lorsque le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. La mention disparaît lorsque la personne vous écrit à nouveau depuis cette adresse ou lorsqu’un e-mail envoyé à cette adresse est remis.

## Poste et photo

Les personnes qui ont une adresse professionnelle obtiennent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne reçoit que leur nom et le domaine de leur entreprise. Pour la photo, Gravatar reçoit le hash de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive également la consultation des sites Web avant une première réunion et la recherche Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations, leur page affiche aussi leur texte de présentation, la date à laquelle elles ont commencé leur poste actuel et leurs deux postes précédents. Les préparatifs les consultent aussi, mais n’utilisent leur texte de présentation que si elles n’ont pas de bio.

Vos contacts sont enrichis par les informations qu’ils ont déjà lues : poste, téléphone et fuseau horaire depuis Slack, bio et lieu depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si cette application en conserve une. Survolez la ligne sous son nom pour voir la provenance de ces informations.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées via votre synchronisation WhatsApp et votre connexion aux chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Rien ne leur est envoyé. Un import des anniversaires Facebook ajoute, lorsque vous l’enregistrez, la photo de profil d’une personne qui n’a pas de photo ([Routines](routines.md)). Tout reste sur votre Machine.

Dans un [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou retirées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, vous sont toujours associés et ne sont jamais attribués à quelqu’un dans votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

À propos de vous répertorie vos adresses et indique leur provenance. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre lien avec cette personne

Les rôles que votre Machine trouve dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi un élément de votre côté, comme vos propres messages ou vos réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, ou choisissez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les informations à son sujet se trouvent sur sa page, sous **Informations connues**. Apprentissage conserve les informations générales. **Ajouter** permet d’enregistrer une autre information avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Ne la concerne pas** la requalifie en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, dans la section réduite juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne la concerne pas** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** montre le reste.

Une personne dont votre Machine a mis la fiche à jour aujourd’hui porte un petit point dans la liste Personnes. **4 personnes mises à jour aujourd’hui**, en haut de la liste, indique lesquelles. Voir [Le Graph](graph.md).

## Tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à leur sujet.
