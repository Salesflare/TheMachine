---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1ee1b98bceea2f0b
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, d’après vos messages et vos réunions. Les newsletters, reçus et autres envois ne créent pas de personne tant que vous n’y avez pas répondu. Ils se trouvent sous Expéditeurs masqués, au bas de la liste : **Afficher comme une personne** en ajoute une. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, chacune ayant ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne indique comment vous êtes en contact (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Les contacts plus anciens sont indiqués par une date. Passez le curseur dessus pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, son type de contact (Travail ou Perso) et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre sa fiche dans Slack ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, ce qui est **En cours entre vous** (les promesses de part et d’autre, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement lorsqu’il est clair qu’ils appartiennent à la même personne, par exemple une adresse e-mail professionnelle mise en copie d’un message envoyé à son adresse personnelle. C’est aussi le cas si une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé, et que le nom de son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche encore, utilisez **Un problème ?** au bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, et nomment toutes les personnes concernées. The Machine le reformule dès qu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne d’abord. En général, une fois par jour, ou en quelques heures si quelque chose change avec cette personne, comme une nouvelle échéance ou une demande retirée.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et un nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. Lorsqu’il y a du nouveau, The Machine propose une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, uniquement pour les lignes correspondant au côté de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation en possède une, par ordre chronologique inverse : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les pastilles en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Celles qui ont des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous sont personnelles : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la Chronologie ajoute les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme chat, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec la zone de saisie en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert, avec les options **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut, et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Les longs fils affichent les premiers et les derniers messages. Cliquez sur **plus de messages** pour voir le reste. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes apparaissent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder dans **Plus d’options** (⋮). Sur les écrans tactiles, seule la commande sur laquelle vous appuyez est brièvement mise en évidence.

Dans la boîte de réception sur grand écran, Infos sur la conversation s’ouvre à côté de la conversation. Sur téléphone, elle s’ouvre sur un écran séparé. Faites défiler pour voir les sections suivantes.

Infos sur la conversation indique avec qui vous échangez, son numéro ou son adresse et le canal utilisé, ainsi que **Profil** et **Nouvelle tâche**. En dessous se trouvent les tâches associées (**Afficher les tâches terminées**), les photos, fichiers, liens, personnes et organisations avec leurs domaines.

Chaque élément ouvre sa propre page. Le bouton Retour vous ramène à Infos sur la conversation, à l’endroit où vous l’avez quittée, puis à la conversation. Vous pouvez aussi ouvrir la fiche d’un expéditeur en touchant son nom dans un fil d’e-mails. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur photo, si elle est disponible. Infos sur la conversation répertorie d’abord les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres indiqués par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Une conversation à laquelle vous ne pouvez pas répondre depuis cet écran s’ouvre aussi pour la lecture, avec une explication en bas : par exemple, votre propre publication dans un canal Slack, car les réponses envoyées depuis cet écran sont destinées à une seule personne.

Si le seul nom est tiré de la partie de l’adresse e-mail située avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu du Graph s’affiche quand même comme nom.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche tout de suite, avec « Chargement… », puis **Réessayer** si la conversation est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut se trouvent la photo ou les initiales de la personne avec l’icône de l’application, son nom et l’application en dessous. La conversation remplit l’écran, les messages les plus récents étant en bas. Faites défiler vers le haut pour lire les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous lisez des messages plus anciens quand un nouveau arrive, sélectionnez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur un écran séparé. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste, à l’endroit où vous l’avez quittée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message. Le curseur se place dans votre texte. L’icône devant les noms permet de choisir entre les trois options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour afficher son adresse, ou sur × pour le retirer. Votre signature et l’e-mail cité, derrière **•••**, s’affichent sous votre texte.

Sur ordinateur, la réponse s’ouvre dans une carte sous le dernier message, avec le fil au-dessus et votre photo à côté. Les noms s’affichent sur une seule ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi les options **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui affiche la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte en brouillon. L’icône de corbeille le supprime, avec l’option **Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour ramène au fil et conserve votre texte en brouillon à la fin. Pour l’abandonner, choisissez **Abandonner le brouillon** dans ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, le champ se déplace pour vous laisser écrire. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le retirer. WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé sous forme de nouvel e-mail, pas dans le fil, avec le message et ses pièces jointes sous votre texte. Retirez une pièce jointe avec le × correspondant.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour générer un brouillon que vous pourrez modifier. Rien n’est envoyé avant que vous appuyiez sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Une conversation à laquelle vous ne pouvez pas répondre propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Après avoir appuyé sur le bouton d’envoi, la conversation reste ouverte et votre message apparaît tout de suite en bas, avec la mention « Envoi… » jusqu’à son envoi. En cas d’échec, **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour renvoyer le message. Il reste dans la conversation lorsque vous la rouvrez, avant même que l’application ne le synchronise.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il s’affiche dans Activité comme tous les messages que vous envoyez. Si l’envoi différé ou le transfert ne peut pas être configuré, le message reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (une épouse, un père), sont classés comme Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

**Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne correspond déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans messages. Son premier message lui sera associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, ce qu’elle représente pour vous et son type (Travail ou Perso). Le champ **Notes** permet de noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les modifications. **Annuler** rétablit les valeurs précédentes.

Vos modifications sont conservées même lorsque ses informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Effacez un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui utilisé dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus : choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser la photo dans le cercle pour la déplacer, puis réglez le zoom avec le curseur, la molette de la souris ou un geste de pincement, jusqu’à ce que l’image entière soit visible. Les grandes photos prises avec un téléphone sont réduites et remises à l’endroit. **Enregistrer** met à jour la photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux fiches pourraient correspondre à la même personne, leur page vous demande s’il s’agit de la même personne et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** affiche les fiches sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse s’affiche un instant sur la paire, qui disparaît ensuite de la liste. La liste disparaît lorsqu’il n’y a plus de fiches à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, car n’importe qui peut saisir ce nom. Deux adresses appartenant à des domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Lorsque seul un prénom correspond entre deux domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Lorsque seul un prénom correspond à une réunion créée depuis un chat, ou que l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est à elle, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis cette adresse. Un contact professionnel extérieur à votre entreprise et un contact perso avec seulement un nom en commun ne sont pas associés automatiquement : ils apparaissent parmi les fiches à vérifier.

**Tout fusionner** fusionne toutes les paires de la liste à la fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne fusionnée indique la raison sous **Fusionnée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine a à son sujet sont supprimées : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même à la suite d’un import ou d’une tâche d’anniversaire Facebook qui contient son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse affiche **Rejetée** avec la date, et une autre de ses adresses est affichée en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est la seule adresse, la fenêtre d’envoi vous avertit, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas ou après 3 échecs temporaires sur une semaine. Le statut est supprimé si la personne vous écrit à nouveau depuis cette adresse ou si un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse d’entreprise obtiennent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, seules leur nom et le domaine de leur entreprise sont transmis pour la recherche. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations, la page affiche aussi leur présentation, la date depuis laquelle la personne occupe son poste actuel et ses deux postes précédents. Les préparations les consultent également, mais n’utilisent la présentation que si la personne n’a pas de biographie.

Vos contacts sont enrichis par les informations déjà consultées : poste, téléphone et fuseau horaire depuis Slack, biographie et ville depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si ce service en conserve une. Passez le curseur sur la ligne sous son nom pour voir la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées grâce à votre synchronisation WhatsApp et à la connexion de vos chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Lors d’un import, votre propre ligne est ignorée.

La page À propos de vous répertorie vos adresses et indique leur source. Vous pouvez les modifier dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce qu’elle représente pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre cliente ne suffit pas : il faut aussi des éléments de votre côté, comme vos messages ou réunions avec elle. Vous n’avez pas besoin de confirmer. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, ou utilisez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne s’affichent sur sa page, sous **À son sujet**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la changer sur place.
- **Pas à son sujet** en fait de nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, réduit juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a changé ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une information est erronée, son menu **⋯** permet de la corriger sur place : **Modifier**, **Retirer**, **Pas à son sujet** ou **Annuler** pour remettre un projet à sa place. Trois lignes sont affichées. **Afficher plus** montre les autres.

Une personne mise à jour aujourd’hui par votre Machine est signalée par un petit point dans la liste Personnes. Le nombre de personnes mises à jour aujourd’hui s’affiche en haut de la liste, par exemple « 4 personnes mises à jour aujourd’hui ». Voir [Le Graph](graph.md).

## Une tâche sur une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
