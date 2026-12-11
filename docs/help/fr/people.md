---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1e0a27f5153e6248
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de personne tant que vous ne répondez pas. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme une personne** en ajoute une. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’une boutique) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne indique votre relation (« Vous échangez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué comme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Survolez cette date pour voir la date exacte. En dessous :

- **Contact** : ses téléphones et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, contact professionnel ou personnel, et votre Fleet Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack, ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont automatiquement regroupés lorsqu’il est clair qu’ils appartiennent à la même personne, par exemple une adresse e-mail professionnelle accompagnée de sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous discutez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument les décisions, demandes, projets ou promesses, en nommant toutes les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les heures qui suivent un changement important, comme une nouvelle échéance ou le retrait d’une demande.

Les lignes vagues sont ignorées. Si rien de précis n’est à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. Lorsqu’il y a du nouveau, The Machine propose une **Mise à jour suggérée**, que vous pouvez **L’utiliser** ou **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, mais uniquement les lignes du contexte de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine, votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom avec **Ouvrir dans Intercom**, chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Les réunions avec des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement dans le chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche. La zone de saisie se trouve en bas. Une réponse est envoyée dans le même chat, sur LinkedIn, WhatsApp, Slack ou autre.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le plus récent étant ouvert. **Répondre**, **Répondre à tous** et **Transférer** apparaissent en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les messages plus anciens sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, seuls les premiers et derniers messages s’affichent. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher les champs De, À, Cc et la date. Les pièces jointes s’affichent dans des cartes que vous pouvez ouvrir ou télécharger.

Touchez le nom, la photo ou un espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder dans **Plus d’options** (⋮). Sur un écran tactile, seul le contrôle que vous touchez s’illumine brièvement.

Dans la boîte de réception, sur un grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur un téléphone, elles s’ouvrent sur un écran distinct. Faites défiler vers le bas pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent ses tâches (**Afficher les tâches terminées** pour les tâches faites), ses photos, fichiers, liens, personnes et organisations avec leurs domaines.

Chaque élément ouvre sa propre page. Le bouton de retour vous ramène aux infos sur la conversation, à l’endroit où vous les aviez laissées, puis à la conversation. Cliquez sur le nom d’un expéditeur dans un fil d’e-mails pour ouvrir aussi sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son nom en haut, comme le nom d’un canal Slack précédé de #. Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation répertorient les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, un message en bas vous en indique la raison.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), saisissez votre message dans le champ pour l’envoyer dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message s’affiche en bas après avoir appuyé sur **Envoyer**.

Si le seul nom vient de la partie d’une adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu du Graph reste affiché comme nom.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec « Chargement… », puis **Réessayer** si elle est inaccessible.

Un chat ressemble à une appli de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, le message le plus récent étant en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour du téléphone, pour revenir à la liste à l’endroit où vous l’aviez laissée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se trouve dans le champ de texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le retirer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur un ordinateur, la réponse s’ouvre dans une carte sous le dernier message, le fil restant au-dessus, avec votre photo à côté. Les noms apparaissent sur une seule ligne. Cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte comme brouillon. L’icône de corbeille le supprime, avec **Annuler** pendant quelques secondes.

Sur un téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et conserve votre texte comme brouillon à la fin. Pour l’abandonner, choisissez **Abandonner le brouillon** dans ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’écarte pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’acceptent que le texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le retirer. WhatsApp accepte un fichier par message, et votre texte apparaît en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé comme nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Retirez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pourrez modifier. Rien n’est envoyé avant que vous appuyiez sur Envoyer. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est indiqué par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’y ouvre. Le bouton Retour du navigateur vous ramène à la page d’où venait la conversation.

Après avoir appuyé sur Envoyer, la conversation reste ouverte et votre message s’affiche immédiatement en bas à droite, avec « Envoi en cours… » jusqu’à son envoi. Si l’envoi échoue, le message **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour l’envoyer à nouveau. Il reste dans la conversation lorsque vous l’ouvrez plus tard, avant même la synchronisation de l’application.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il s’affiche dans Activité comme n’importe quel message envoyé. Si **Envoyer plus tard** ou un transfert ne peut pas être configuré, une tâche est créée pour vous permettre de l’envoyer depuis là.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** affichent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre épouse, votre père), sont des contacts personnels, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la section Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez un nom et, si vous les avez, une adresse e-mail et une organisation. Si une personne similaire figure déjà dans votre Graph, le formulaire la propose en premier pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans message. Son premier message est associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses téléphones et ses adresses e-mail, ce qu’elle représente pour vous, ainsi que Travail ou Perso. Le champ **Notes** permet d’ajouter ce que vous voulez retenir. Les notes sont conservées lors d’une fusion. **Enregistrer** conserve les changements, tandis que **Annuler** rétablit les valeurs précédentes.

Vos modifications sont conservées, même lorsque ses coordonnées sont à nouveau recherchées, et après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui indiqué dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites-la glisser pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou un pincement pour zoomer jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites et remises à l’endroit automatiquement. **Enregistrer** affiche immédiatement la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient n’en faire qu’une, leur page demande si elles sont la même personne, et le haut de la section Personnes indique le nombre de doublons possibles. **Vérifier** affiche les profils sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde définitivement séparées. Votre choix s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus de profils à vérifier.

Une personne dont l’adresse ressemble simplement à une adresse connue, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour regrouper deux personnes de domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un simple prénom (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans les paramètres, sous [Vos adresses](settings.md#your-addresses).

Lorsque seul le prénom correspond entre des domaines différents, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Lorsque seul le prénom correspond à une réunion créée à partir d’un chat, ou que l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat affirme que l’adresse est la sienne, vous devez confirmer. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis cette adresse. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas automatiquement associés. Ils sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare toutes à nouveau si vous le faites tout de suite.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et toutes les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même par une importation ou une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## E-mails rejetés

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse est indiquée comme **Rejetée**, avec la date. Une autre de ses adresses s’affiche en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, un avertissement s’affiche sur l’écran d’envoi, mais vous pouvez quand même envoyer l’e-mail.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut est effacé lorsque la personne vous écrit à nouveau depuis cette adresse ou qu’un e-mail envoyé à cette adresse est distribué.

## Poste et photo

Les personnes avec une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne récupère que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive également la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations, la page affiche aussi la présentation de la personne, la date de début de son poste actuel et ses deux postes précédents. Les préparations les consultent aussi, mais n’utilisent la présentation que si la personne n’a pas sa propre biographie.

Vos contacts se complètent grâce aux informations déjà consultées : poste, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir sa source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes proviennent de votre synchronisation WhatsApp et de la connexion à vos chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle est jointe à la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une personne de votre Graph. Une recherche sur vous-même ou l’ajout d’une personne avec l’une de vos adresses ouvre **À propos de vous**, et une importation ignore votre propre ligne.

La section À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que vous représentez pour elle

Les rôles que votre Machine repère dans vos messages s’affichent sur la page de la personne sous **Pour vous**, avec uniquement les mots qui indiquent son rôle, comme un titre. Dire qu’on est votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos messages ou vos réunions avec cette personne. Aucune confirmation de votre part n’est nécessaire. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. L’apprentissage conserve les informations générales. **Ajouter** permet d’enregistrer une information supplémentaire avec vos propres mots. Chaque information possède un menu :

- **Modifier** la modifie directement.
- **Ne concerne pas cette personne** en fait à nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou le déplacement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une information est erronée, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne**, ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** affiche les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste Personnes. Le haut de la liste indique **4 personnes mises à jour aujourd’hui**, avec leurs noms. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
