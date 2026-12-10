---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: e85f06a458922f53
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres e-mails automatiques n’ajoutent personne tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, en bas de la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son titre, son organisation et sa ville, puis une ligne sur vos échanges (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent s’affiche sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens sous forme de date. Passez la souris dessus pour voir la date exacte. Voici ce qui s’affiche ensuite :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, si c’est un contact Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil Slack ou votre échange Slack le plus récent.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message revient, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument les décisions, demandes, projets ou promesses, en nommant toutes les personnes concernées. The Machine les reformule quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les heures qui suivent un changement dans un sujet qui la concerne, comme une nouvelle échéance ou le retrait d’une demande.

Les lignes vagues sont ignorées. Si rien de précis ne peut être dit, il n’y a pas de résumé. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui confie à nouveau le résumé.

Les préparations de réunion l’utilisent, mais uniquement les lignes correspondant au type de la tâche, Travail ou Perso. Le résumé reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, dans **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne n’étant affichée qu’une fois. Les réunions avec des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute ce que vos collègues ont partagé, en indiquant la personne à l’origine de chaque élément. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre dans le chat lui-même, depuis la chronologie, la recherche ou la boîte de réception. Le champ de saisie se trouve en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même genre. Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le message le plus récent ouvert et les options **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est ajoutée au fil, avec les champs **À** et **Objet** déjà remplis.

Le sujet d’un fil d’e-mails s’affiche en grand en haut, et chaque message apparaît sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans les longs fils, seuls le premier et le dernier message s’affichent. Cliquez sur **messages précédents** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour voir les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes que vous pouvez ouvrir ou télécharger.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour ouvrir **Infos sur la conversation** : les personnes concernées, leur numéro ou adresse et le canal, **Profil** et **Nouvelle tâche**. En dessous se trouvent ses tâches (**Afficher les tâches terminées** pour celles qui sont finies), les photos, fichiers et liens partagés dans les messages, les personnes concernées et toutes les organisations associées dans le Graph, avec leurs domaines.

Chaque personne ouvre sa propre page. Le bouton Retour vous ramène aux infos de la conversation à l’endroit où vous en étiez, puis à la conversation. Dans un fil d’e-mails, cliquez aussi sur le nom d’un expéditeur pour ouvrir sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche le groupe en haut, sous son propre nom (un canal Slack s’affiche sous la forme #nom), et non sous le nom ou la photo de la dernière personne à avoir écrit. Un groupe Telegram affiche sa propre photo. Ses infos répertorient, par ordre de date, les personnes qui y ont écrit, puis les autres membres de WhatsApp, Telegram ou Slack, par nom. Chaque message affiche la photo de son expéditeur ou ses initiales.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour ouvrir la conversation de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre.

Un chat ressemble à celui d’une application de messagerie. En haut, la photo ou les initiales de la personne s’affichent avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre dans un écran distinct. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste où vous étiez.

Une réponse à un e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire, le curseur étant placé dans le texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou sa croix × pour le supprimer. Votre signature et l’e-mail cité, accessibles derrière **•••**, s’affichent sous votre texte.

La flèche de retour vous ramène au fil et enregistre ce que vous avez écrit comme brouillon à la fin du fil. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’appareil photo à côté du trombone permet de prendre une photo. Dans un chat, il s’écarte pendant que vous écrivez. L’envoi de fichiers est disponible sur WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec une croix × pour le supprimer. WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à une autre personne. Il sera envoyé dans un nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec sa croix ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon modifiable. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite propose **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour les messages auxquels vous ne pouvez pas répondre, le menu propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme les autres messages que vous envoyez. S’il ne peut pas être envoyé, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

L’option **Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, affiché sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre femme, votre père), sont considérés comme des contacts Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

Choisissez **Nouvelle personne** en haut de la section Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne correspond déjà dans votre Graph, elle s’affiche en premier dans le formulaire, pour que vous puissiez ouvrir sa page plutôt que d’en créer une autre. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans votre Graph, même sans message. Son premier message lui est associé.

## Modifier une personne

L’option **Modifier**, en haut de sa page, vous permet de modifier son nom, son titre, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, et son type Travail ou Perso. Le champ **Notes** sert à noter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** garde les modifications, **Annuler** les ignore.

Vos modifications sont conservées même si ses informations sont recherchées à nouveau, et restent après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous effacez son nom, celui utilisé dans ses messages réapparaît.

Pour modifier sa photo, cliquez dessus : choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites-la glisser pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou un pincement pour zoomer, jusqu’à ce que la photo entière s’affiche. Les grandes photos prises avec un téléphone sont réduites automatiquement et remises à l’endroit. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient être la même, leur page vous demande si c’est le cas, et le haut de la section Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les rassemble avec leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît aussi lorsqu’il ne reste plus rien à vérifier.

Une personne dont l’adresse ressemble simplement à une adresse que vous connaissez, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme doublon. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut saisir ce nom. Deux adresses de domaines différents ne sont proposées comme doublons que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom avec une adresse qui n’est pas la vôtre ne vous est jamais proposée comme doublon. Ajoutez plutôt vos autres adresses dans Paramètres, sous [Vos adresses](settings.md#your-addresses).

Quand seul le prénom correspond entre différents domaines, comme « Sam » et « Sam Lee », ces personnes ne sont proposées comme doublons que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Quand seul le prénom correspond pour une réunion créée à partir d’un chat, ou que l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat affirme qu’il s’agit de la sienne, vous devez confirmer. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent par son intermédiaire. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement : ils sont proposés comme doublons à vérifier.

**Tout fusionner** rassemble toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après permet de toutes les séparer à nouveau.

Pour associer deux personnes vous-même, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même par un import ou une tâche d’anniversaire Facebook qui porte son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Quand un e-mail envoyé à une personne est rejeté, son adresse porte la mention **Rejetée** avec la date, et une autre de ses adresses s’affiche en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, une alerte s’affiche avant l’envoi, mais vous pouvez tout de même envoyer l’e-mail.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires en une semaine. La mention disparaît lorsque la personne vous écrit depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse d’entreprise ont un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne reçoit que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand des informations sont trouvées, la page de la personne affiche aussi sa présentation, la date depuis laquelle elle occupe son poste actuel et ses deux postes précédents. Les préparations les utilisent aussi, mais n’incluent la présentation que si la personne n’a pas sa propre biographie.

Vos connexions s’enrichissent aussi des informations déjà lues par les services connectés : le poste, le numéro de téléphone et le fuseau horaire depuis Slack, une biographie et une ville depuis X, un titre et une photo depuis LinkedIn, les postes depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare si le service en conserve une. Passez la souris sur la ligne sous son nom pour voir d’où elle provient.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont synchronisées depuis votre compte WhatsApp et votre connexion aux chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Aucun message ne leur est envoyé. Un import des anniversaires Facebook ajoute la photo de profil des personnes qui n’en ont pas lorsque vous l’enregistrez ([Routines](routines.md)). Toutes ces informations restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris les alias, sont toujours associés à vous, jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Lors d’un import, votre propre ligne est ignorée.

La page À propos de vous répertorie vos adresses et leur provenance. Pour les modifier, allez dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce qu’une personne représente pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Il ne suffit pas qu’une personne se présente comme votre comptable ou votre client : vos propres messages ou réunions avec elle doivent aussi le confirmer. Vous n’avez pas besoin de donner votre avis. Une erreur ? **Modifier** sur sa page corrige le rôle, ou choisissez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les faits à son sujet s’affichent sur sa page, sous **Informations connues**. Les informations générales se trouvent dans Apprentissage. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque fait a un menu :

- **Modifier** le change directement.
- **Ne concerne pas cette personne** le transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou le déplacement d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. La mention **4 personnes mises à jour aujourd’hui** en haut de la liste indique qui. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
