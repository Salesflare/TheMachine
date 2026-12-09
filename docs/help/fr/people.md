---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que les façons d’ajouter, de modifier, de fusionner ou de supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8fedb30a059c70b
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, d’après vos messages et vos réunions. Les newsletters, reçus et autres envois ne créent pas de fiche tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, au bas de la liste : **Afficher comme une personne** ajoute leur fiche. Les champs, les tags et l’import fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne indique votre relation (« Vous échangez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent s’affiche sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, une date s’affiche : survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en une pour appeler ou écrire, ou **Copier** pour la copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, le type de contact Travail ou Perso, et votre Fleet Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres services où vous échangez avec cette personne. **Slack** ouvre sa fiche dans Slack ou votre conversation Slack la plus récente avec elle.
- Les **Personnes** et **Projets** auxquels elle appartient, les **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont automatiquement regroupés quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec son adresse personnelle en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si une page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, utilisez **Un problème ?** au bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument les décisions, les demandes, les projets et les promesses, en nommant toutes les personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour ; sous quelques heures si la situation évolue, par exemple lorsqu’une nouvelle échéance est fixée ou qu’une demande est retirée.

Les formulations vagues sont écartées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui redonne la main.

Les préparations de réunion utilisent ce résumé, mais uniquement les lignes correspondant au type de la tâche, Travail ou Perso. Le résumé reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une seule source à la fois. **Afficher plus** charge les éléments plus anciens.

Les prochaines réunions s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres réunions. Une réunion indique les personnes présentes, chacune une seule fois. Celles qui ont des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont privées : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues, en indiquant leur auteur. **Les miens** n’affiche que vos éléments.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre dans le chat lui-même, depuis la chronologie, la recherche ou la boîte de réception, avec le champ de saisie en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services. Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec **Répondre**, **Répondre à tous** et **Transférer** sous le dernier message. Votre réponse est ajoutée au fil, avec les champs **À** et **Objet** déjà remplis.

Un long fil d’e-mails s’ouvre avec le message le plus récent en haut et affiche le premier et le dernier message. Cliquez sur **messages précédents** entre les deux pour voir le reste.

Cliquez sur la photo ou le nom d’une personne dans un chat pour ouvrir sa fiche dans Graph. Cliquez sur la ligne sous le nom, ou sous l’objet d’un e-mail, pour afficher les **Infos sur la conversation** : les personnes, les organisations, les projets et les tâches associés. Chaque élément ouvre sa propre page. Le bouton Retour vous ramène à la conversation. Cliquez sur le nom d’un expéditeur dans un fil d’e-mails pour ouvrir sa fiche. Les personnes que Graph ne connaît pas encore s’affichent sans lien.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée quand elle est sélectionnée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les touches Haut et Bas permettent de passer d’une conversation à l’autre.

Un chat s’affiche comme dans une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour envoyer votre message, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Sur téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste à l’endroit où vous l’aviez laissée.

Une réponse par e-mail s’affiche comme dans une application de messagerie. L’objet apparaît en haut et le fil est affiché en premier pour que vous puissiez le lire. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** sous le fil pour rédiger votre message. Utilisez la flèche à côté de **À** pour ajouter des champs Cc et Cci. Supprimez une personne avec son ×, ou saisissez une adresse pour l’ajouter. Votre signature apparaît sous votre texte, et l’e-mail auquel vous répondez est cité en dessous, comme dans les applications de messagerie. Appuyez sur **•••** pour l’afficher.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou dans la barre d’outils d’un e-mail. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Elle s’efface quand vous saisissez du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer. WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé sous forme de nouvel e-mail, et non dans le fil. L’e-mail et ses pièces jointes s’affichent sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Le menu **⋮** en haut à droite propose **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Il propose aussi **Ouvrir dans** pour les messages auxquels vous ne pouvez pas répondre.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il s’affiche dans Activité comme n’importe quel message que vous envoyez. Si l’envoi échoue, le message attend dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les membres de la famille ou les amis de votre entourage (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

Cliquez sur **Nouvelle personne** en haut de la page Personnes, ou sur **+** dans la barre du haut sur téléphone. Saisissez un nom, puis une adresse e-mail et une organisation si vous les connaissez. Si une personne correspondante existe déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste même si vous n’avez encore aucun message avec elle. Son premier message sera associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, ainsi que son type Travail ou Perso. Le champ **Notes** vous permet de noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos modifications ; **Annuler** rétablit la version précédente.

Vos modifications sont conservées même lorsque les informations de la personne sont consultées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Effacez le contenu d’un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui qui apparaît dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. La photo reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes sont peut-être la même, leur page vous demande de le confirmer et le haut de la page Personnes indique le nombre de doublons possibles. **Vérifier** affiche les fiches sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche quelque temps sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus de cas à vérifier.

Une personne dont l’adresse ressemble simplement à une adresse que vous connaissez, comme acme-corp.example et acmecorp.example, ne sera jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour regrouper deux personnes de domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes contacts ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne sera jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond pour des adresses de domaines différents, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée à partir d’un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit que c’est la sienne, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent par son intermédiaire. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas regroupés automatiquement : ils sont proposés pour vérification.

**Tout fusionner** regroupe en une seule fois toutes les paires de la liste, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour regrouper vous-même deux personnes, ouvrez l’une de leurs pages, puis **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne regroupée indique la raison sous **Regroupée à partir de**, avec **Annuler** pour séparer à nouveau les fiches.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. La personne ne sera pas ajoutée à nouveau, même par un import ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mails rejetés

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse affiche **Rejeté** avec la date, et une autre de ses adresses passe en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, une alerte s’affiche avant l’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. L’indication disparaît lorsque la personne vous écrit à nouveau depuis cette adresse ou lorsqu’un e-mail envoyé à cette adresse est distribué.

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, trouvés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne transmet que leur nom et le domaine de leur entreprise. Pour la photo, Gravatar reçoit un hachage de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations, la page de la personne affiche aussi sa présentation, depuis quand elle occupe son poste actuel et ses deux postes précédents. Les préparations les utilisent également, mais n’utilisent sa présentation que si elle n’a pas de biographie.

Vos contacts se complètent avec les informations qu’ils ont déjà consultées : un poste, un numéro de téléphone et un fuseau horaire depuis Slack ; une biographie et une ville depuis X ; un titre et une photo depuis LinkedIn ; des postes depuis Google Contacts et Salesflare ; et la photo d’un contact depuis Salesflare, si le service en conserve une. Survolez la ligne sous son nom pour voir d’où viennent les informations.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées grâce à votre synchronisation WhatsApp et à votre connexion aux chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Rien ne leur est envoyé. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Toutes ces informations restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, vous sont toujours associés et ne sont jamais considérés comme ceux d’une personne de votre Graph. Une recherche sur vous-même ou l’ajout d’une personne avec l’une de vos adresses ouvre **À propos de vous**. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce qu’elle représente pour vous

Les rôles que votre Machine repère dans vos messages apparaissent sur la page de la personne, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre cliente ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, ou utilisez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne apparaissent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Ne concerne pas cette personne** la transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou l’avancement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement avec **Modifier**, **Retirer**, **Ne concerne pas cette personne**, ou **Annuler** pour remettre un projet à son état précédent. Trois lignes sont affichées. **Afficher plus** affiche les autres.

Une personne dont votre Machine a mis à jour la fiche aujourd’hui est signalée par un petit point dans la liste Personnes. Le haut de la liste indique aussi **4 personnes mises à jour aujourd’hui**, avec leurs noms. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, permet de créer une tâche à son sujet.
