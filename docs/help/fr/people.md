---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2dc71132cb41173c
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, d’après vos messages et vos réunions. Les newsletters, reçus et autres envois ne sont associés à personne tant que vous n’y répondez pas. Ils apparaissent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, qui ont chacune leurs propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’une boutique) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne indique vos échanges (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué par « à l’instant », « il y a 3 h », « hier » ou « il y a 3 jours » s’il est récent, et par une date s’il est plus ancien. Passez la souris dessus pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** apparaît également ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son lien avec vous, contact Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre son profil dans Slack ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle est associée, les **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont automatiquement regroupés quand il est évident qu’ils appartiennent à la même personne, par exemple une adresse e-mail professionnelle mise en copie sur un message envoyé à son adresse personnelle. C’est aussi le cas si la personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si une page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche encore, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument les décisions, demandes, projets ou promesses, en nommant toutes les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou sous quelques heures si un élément lié à cette personne change, par exemple une nouvelle échéance ou une demande retirée.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. Lorsqu’il y a du nouveau, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, mais uniquement les lignes du contexte de cette tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, des éléments les plus récents aux plus anciens : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Les réunions avec des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe affiche uniquement ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la chronologie ajoute les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche ou la boîte de réception, avec le champ de saisie en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même type. Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec **Répondre**, **Répondre à tous** et **Transférer** sous le dernier message. Votre réponse est ajoutée au fil, avec les champs **À** et **Objet** déjà remplis.

Un long fil d’e-mails s’ouvre avec le message le plus récent en haut et affiche les premier et dernier messages. Cliquez sur **messages précédents** entre les deux pour afficher le reste.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour afficher **Infos sur la conversation** : les personnes concernées, leur numéro ou adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. Plus bas se trouvent ses tâches (**Afficher les tâches terminées** pour celles qui sont terminées), les photos, fichiers et liens de ses messages, les personnes qui y participent et toutes les organisations que le Graph leur associe, avec leurs domaines.

Chaque élément ouvre sa propre page. Revenez à la conversation avec le bouton Retour. Le nom de l’expéditeur dans un fil d’e-mails ouvre aussi sa page. Les personnes que le Graph ne connaît pas encore apparaissent sans lien.

Dans un groupe, un canal ou un e-mail envoyé à plusieurs personnes, le groupe s’affiche en haut, et non la photo d’un membre. Un groupe Telegram affiche sa propre photo. Ses infos répertorient d’abord, de la plus récente à la plus ancienne, toutes les personnes qui y ont écrit, puis les autres membres du groupe WhatsApp, Telegram ou Slack, par nom. Chaque message affiche la photo de son expéditeur ou ses initiales.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée lorsqu’elle est sélectionnée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Utilisez les flèches Haut et Bas pour passer d’une conversation à l’autre.

Un chat s’affiche comme dans une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les messages plus anciens. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer le message, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre dans son propre écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour du téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail s’affiche comme dans une application de messagerie. L’objet apparaît en haut et le fil en premier, pour que vous puissiez le lire. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** en dessous pour écrire. Utilisez la flèche à côté de **À** pour afficher les champs Cc et Cci. Supprimez une personne avec son ×, ou saisissez une adresse pour l’ajouter. Votre signature apparaît sous votre texte et l’e-mail auquel vous répondez est cité en dessous, comme dans les applications de messagerie. Appuyez sur **•••** pour l’afficher.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou dans la barre d’outils d’un e-mail. Sur un téléphone, touchez l’icône de l’appareil photo à côté pour prendre une photo. Dans un chat, le champ se déplace pendant que vous saisissez votre message. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer. WhatsApp accepte un fichier par message. Votre texte apparaît en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à une autre personne. Il est envoyé sous forme de nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et les autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il apparaît dans l’activité, comme tous les messages que vous envoyez. S’il ne peut pas être envoyé, il est placé dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Le choix que vous faites (**Modifier**) est prioritaire. Sinon, les personnes de votre Fleet Famille et vos amis, ainsi que les membres de votre famille ou vos amis (votre épouse, votre père, par exemple), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez son nom, ainsi que son adresse e-mail et son organisation si vous les connaissez. Si une personne qui lui ressemble figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans votre liste même si vous n’avez encore reçu aucun message d’elle. Son premier message est associé à sa fiche.

## Modifier une personne

L’option **Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, son lien avec vous et son type, Travail ou Perso. Le champ **Notes** vous permet de noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** garde vos changements. **Annuler** rétablit la version précédente.

Vos modifications sont conservées, même lorsque ses informations sont de nouveau recherchées, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui qui apparaît dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux fiches peuvent correspondre à la même personne, leurs pages vous demandent si c’est bien le cas. En haut de la page Personnes, le nombre de doublons possibles est indiqué. **Vérifier** les ouvre sous **Même personne ?**. **Fusionner** les rassemble avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse s’affiche un instant sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus de cas à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’une personne connue, par exemple acme-corp.example au lieu de acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour fusionner des personnes de domaines différents, car n’importe qui peut saisir ce nom. Deux adresses sur des domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un simple prénom (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre n’est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Lorsque seul le prénom correspond sur des domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Lorsque seul le prénom correspond à celui d’une réunion créée depuis un chat, ou que l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit que cette adresse est la sienne, vous devez confirmer. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis cette adresse. Un contact professionnel extérieur à votre entreprise et un contact personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne issue de la fusion indique les raisons sous **Fusionnée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et tout ce que votre Machine sait à son sujet sont supprimés : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée de nouveau, y compris lors d’un import ou d’une tâche d’anniversaire Facebook qui contient son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Lorsqu’un e-mail envoyé à une personne n’est pas distribué, son adresse affiche **Non distribué** avec la date. Une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, une alerte s’affiche sur l’écran d’envoi, mais vous pouvez quand même envoyer le message.

Un échec de distribution est signalé lorsque le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. L’alerte disparaît lorsque la personne vous écrit de nouveau depuis cette adresse ou lorsqu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse d’entreprise obtiennent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur une organisation](organization-data.md). Sur une Machine hébergée, la recherche ne transmet que leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion et la recherche Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque ces informations sont disponibles, leur page affiche aussi leur présentation, la date depuis laquelle ils occupent leur poste actuel et les deux postes précédents. Les préparations les consultent également. Leur présentation n’est utilisée que s’ils n’ont pas de bio personnelle.

Vos connexions s’enrichissent aussi des informations qu’elles ont déjà consultées : un poste, un numéro de téléphone et un fuseau horaire depuis Slack, une bio et un lieu depuis X, un titre et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare si le service en conserve une. Passez la souris sur la ligne sous son nom pour voir sa source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont ajoutées via la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Aucune notification ne leur est envoyée. Un import des anniversaires Facebook ajoute la photo de profil des personnes qui n’en ont pas lorsque vous l’enregistrez ([Routines](routines.md)). Toutes ces données restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle est ajoutée à la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, vous appartiennent toujours et ne sont jamais associés à une autre personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. L’import ignore également votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre lien avec cette personne

Les rôles que votre Machine trouve dans vos messages s’affichent sur la page de la personne, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire qu’on est votre comptable ou votre client ne suffit pas : il faut aussi des éléments venant de vous, comme vos messages ou vos réunions avec cette personne. Aucune confirmation n’est requise. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, tout comme **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que votre Machine sait sur une personne

Les informations sur une personne apparaissent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une autre avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas cette personne** la retransforme en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a changé ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une information est erronée, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** montre le reste.

Une personne mise à jour aujourd’hui par votre Machine est signalée par un petit point dans la liste Personnes. En haut de la liste, **4 personnes mises à jour aujourd’hui** indique lesquelles. Voir [Le Graph](graph.md).

## Une tâche à propos d’une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
