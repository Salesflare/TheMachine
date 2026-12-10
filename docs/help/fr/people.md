---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous échangez : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2421849026b1dece
---
Toutes les personnes avec qui vous échangez, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne font apparaître personne tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom propre d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

En haut de la page, vous trouverez sa photo, son nom, son poste, son organisation et sa ville, puis une ligne sur vos échanges (« Vous échangez chaque jour · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact le plus récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, la date s’affiche. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son rôle auprès de vous, son type de contact, Travail ou Perso, ainsi que votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre son profil dans Slack ou le fil Slack le plus récent que vous avez avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est clair qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas si une personne avec qui vous chattez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si le message **Impossible de charger cette page.** s’affiche, touchez **Réessayer**. S’il s’affiche toujours, touchez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument les décisions, demandes, projets ou promesses, en nommant les personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous échangez vraiment, et vérifie chaque ligne au préalable. En général, une fois par jour, ou sous quelques heures si un sujet avec cette personne évolue, par exemple en cas de nouvelle échéance ou de retrait d’une demande.

Les lignes vagues sont ignorées. Si rien de précis n’est à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le reformuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui confie à nouveau le résumé.

Les préparations de réunion l’utilisent, avec uniquement les lignes du côté de cette tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation comporte une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les prochaines réunions s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche le reste. Une réunion indique les personnes qui y ont participé, chacune une seule fois. Les réunions avec des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous sont réservées : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche, la boîte de réception ou une tâche. La zone de saisie se trouve en bas. Votre réponse est envoyée dans le même chat, sur LinkedIn, WhatsApp, Slack ou autre.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** se trouvent en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut, et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Les fils longs affichent le premier et le dernier message. Cliquez sur **messages précédents** pour voir le reste. Touchez **à …**, sous l’expéditeur, pour voir les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes que vous pouvez ouvrir ou télécharger.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour afficher **Infos sur la conversation** : avec qui vous échangez, son numéro ou son adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent ses tâches (**Afficher les tâches terminées** pour les tâches terminées), les photos, fichiers et liens partagés dans ses messages, ses personnes et toutes les organisations associées dans le Graph, avec leurs domaines.

Chaque élément ouvre sa propre page. Le bouton Retour vous ramène aux infos sur la conversation à l’endroit où vous les avez laissées, puis à la conversation. Cliquez aussi sur le nom d’un expéditeur dans un fil d’e-mails pour ouvrir sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche le groupe en haut, sous son propre nom (un canal Slack sous la forme #nom), et non sous le nom ou la photo de la personne qui a écrit en dernier. Un groupe Telegram affiche sa propre photo à cet endroit. Ses infos répertorient d’abord les personnes qui ont écrit dans le groupe, de la plus récente à la plus ancienne, puis les autres membres de WhatsApp, Telegram ou Slack, par nom. La photo de l’expéditeur ou ses initiales s’affichent sur chaque message.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Utilisez les flèches Haut et Bas pour passer d’une conversation à l’autre.

Un chat ressemble à celui d’une application de messagerie. En haut, la photo ou les initiales de la personne, accompagnées de l’icône de l’application, son nom et le nom de l’application juste en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre réponse dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

La réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire. Le curseur se place dans votre texte. L’icône avant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité se trouvent sous votre texte, derrière **•••**.

La flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin du fil. Pour l’abandonner, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’écarte pendant que vous écrivez. Les fichiers sont envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus de la zone de saisie, avec un × pour le supprimer. WhatsApp permet d’envoyer un fichier par message, et votre texte s’affiche en dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à une autre personne. Il part comme un nouvel e-mail, pas dans le fil, avec le message et ses pièces jointes sous votre texte. Supprimez une pièce jointe en touchant son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite propose **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail ou autre) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, le menu propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme les messages que vous envoyez. S’il ne peut pas être envoyé, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement quand The Machine peut envoyer une réponse. Les réunions, notifications et messages partagés par des collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** affichent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre épouse, votre père, par exemple), sont classés dans Perso, quelle que soit l’adresse depuis laquelle ils écrivent. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

Touchez **Nouvelle personne** en haut de la liste des personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez un nom, et une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche d’abord pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même si vous n’avez encore reçu aucun message de sa part. Son premier message l’associe à son profil.

## Modifier une personne

L’option **Modifier**, en haut de sa page, vous permet de modifier son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle auprès de vous et son type de contact, Travail ou Perso. Le champ **Notes** permet d’écrire ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos modifications. **Annuler** rétablit la version précédente.

Vos modifications sont conservées même lorsque ses informations sont de nouveau recherchées, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour utiliser de nouveau la valeur trouvée. Si vous videz le champ du nom, le nom utilisé dans ses messages est rétabli.

Pour modifier sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser l’image pour la déplacer dans le cercle, puis utilisez le curseur, la molette de la souris ou le geste de pincement pour ajuster le zoom jusqu’à ce que l’image entière s’affiche. Les grandes photos prises avec un téléphone sont automatiquement réduites et orientées dans le bon sens. **Enregistrer** applique la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient être la même, leur page vous demande de confirmer et le haut de la liste des personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** regroupe leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche un instant sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus de paire à vérifier.

Une personne dont l’adresse ressemble seulement à une adresse connue, par exemple acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à établir que deux personnes de domaines différents sont les mêmes, car n’importe qui peut saisir un nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, par exemple les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée comme doublon. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul un prénom correspond entre deux domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul un prénom correspond à une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est à elle, The Machine vous demande confirmation. The Machine n’ouvre jamais un lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et une personne avec qui vous avez un chat personnel ne sont pas associés automatiquement sur la seule base d’un nom en commun : ils apparaissent dans la liste pour que vous puissiez trancher.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare toutes de nouveau.

Pour associer deux personnes vous-même, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour séparer de nouveau les profils.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cette action supprime la personne et tout ce que votre Machine sait à son sujet : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches associées à cette personne sont conservées, mais son nom en est retiré. La personne ne sera pas ajoutée de nouveau, même après une importation ou l’ajout d’une tâche d’anniversaire Facebook avec son nom ou son adresse. Cette action est irréversible.

## E-mails non distribués

Quand un e-mail envoyé à quelqu’un n’est pas distribué, son adresse affiche **Non distribué** avec la date, et une autre de ses adresses s’affiche en premier. Si une autre adresse est connue, les nouveaux brouillons ne sont jamais envoyés à celle-ci. Si c’est sa seule adresse, une alerte s’affiche avant l’envoi, mais vous pouvez tout de même envoyer le message.

Une non-distribution est signalée quand le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. L’indication disparaît quand la personne vous écrit à partir de cette adresse ou quand un e-mail qui lui est envoyé arrive à destination.

## Poste et photo

Pour les personnes qui ont une adresse professionnelle, le poste, la photo, le profil LinkedIn et la ville sont recherchés comme les [informations sur l’organisation](organization-data.md). Sur une Machine hébergée, la recherche transmet uniquement leur nom et le domaine de leur entreprise. Pour la photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation de sites Web avant une première réunion et la recherche sur le Web (voir [Préparer vos réunions](calendar.md#ready-for-your-meetings)).

Si la recherche trouve des informations sur la personne, sa page affiche aussi sa présentation, depuis quand elle occupe son poste actuel et les deux postes précédents. Les préparations les utilisent également. La présentation est utilisée uniquement si la personne n’a pas de bio.

Vos contacts s’enrichissent aussi d’informations qu’ils ont déjà publiées : un poste, un numéro de téléphone et un fuseau horaire depuis Slack, une bio et une ville depuis X, un titre et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir la source des informations.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont importées via la synchronisation WhatsApp et la connexion à vos chats Telegram, jusqu’à 50 par jour pour chaque service, et uniquement pour les personnes déjà présentes dans votre Graph. Aucune information ne leur est envoyée. Une importation d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans un [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle est associée à la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous et jamais à une autre personne dans votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Lors d’une importation, votre propre ligne est ignorée.

La page À propos de vous répertorie vos adresses et indique la source de chacune. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre rôle auprès de cette personne

Les rôles que votre Machine repère dans vos messages s’affichent sur la page de la personne, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire que cette personne est votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec elle. The Machine n’attend pas votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle. Vous pouvez aussi choisir **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. Apprentissage regroupe les informations générales. **Ajouter** vous permet d’en ajouter une avec vos propres mots. Chaque information possède un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas** cette personne transforme de nouveau l’information en fait général, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie les informations que votre Machine a modifiées ou apprises : un rôle, le lieu de travail d’une personne, le lien entre deux personnes, un fait ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une information est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** cette personne ou **Annuler** pour rétablir l’emplacement précédent d’un projet. Trois lignes s’affichent. **Afficher plus** montre le reste.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste des personnes. La liste indique aussi **4 personnes mises à jour aujourd’hui** en haut, avec leurs noms. Voir [Le Graph](graph.md).

## Tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à leur sujet.
