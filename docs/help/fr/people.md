---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous échangez : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8e72a089933355cf
---
Toutes les personnes avec qui vous échangez, en commençant par les plus proches, d’après vos messages et vos réunions. Les newsletters, reçus et autres envois ne sont pas ajoutés tant que vous n’y répondez pas. Ils apparaissent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme personne** en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom propre d’un magasin) est associée à son organisation, pas à une personne, même si vous lui écrivez.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne indique votre lien ("Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct."). Le contact récent est indiqué comme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Les contacts plus anciens sont indiqués par une date. Survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou sélectionnez **Copier**. Sa **Anniversaire** apparaît aussi ici, avec sa source (Google contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : le rôle de cette personne pour vous, son statut de contact professionnel ou personnel et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et les **Projets** auxquels elle participe, les **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les coordonnées et les chats d’une personne sont associés automatiquement quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec son adresse personnelle en copie. C’est aussi le cas quand une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message revient, sélectionnez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne indiquent ce qui a été décidé, demandé, prévu ou promis, et par qui. The Machine les réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous échangez vraiment, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les heures qui suivent un changement important, comme une nouvelle échéance ou le retrait d’une demande.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source. Les messages d’une même journée partagent une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le reformuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion s’en servent, mais uniquement pour les lignes du côté de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, classée de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir sont affichées en haut sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres réunions. Une réunion indique qui y a participé, chaque personne une seule fois. Les réunions avec des notes ou une transcription affichent **Notes** ou **Transcription**. Sélectionnez-les pour les lire.

Vos chronologies sont personnelles : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la Chronologie affiche aussi les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Sélectionnez un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme chat, depuis la chronologie, la recherche ou la boîte de réception, avec le champ de saisie en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services. Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec **Répondre**, **Répondre à tous** et **Transférer** sous le dernier message. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** déjà remplis.

Un long fil d’e-mails s’ouvre avec le dernier message en haut. Le premier et le dernier message sont affichés. Sélectionnez **messages précédents** entre les deux pour voir le reste.

Touchez n’importe où en haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour afficher **Infos sur la conversation** : d’abord ses tâches, puis les personnes, organisations et projets associés. Chaque élément ouvre sa propre page. Le bouton Retour vous ramène à la conversation. Dans un fil d’e-mails, sélectionnez aussi le nom de l’expéditeur pour ouvrir sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Pour un groupe, un canal ou un e-mail adressé à plusieurs personnes, le groupe s’affiche en haut à la place de la photo d’un membre. Les infos du groupe indiquent toutes les personnes qui y ont écrit. La photo de l’expéditeur, ou ses initiales, apparaît sur chaque message.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas vous permettent de passer d’une conversation à l’autre.

Un chat s’affiche comme dans une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom, puis le nom de l’application. La conversation occupe l’écran, avec les messages les plus récents en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement si vous touchez le champ.

Sur un téléphone, un message s’ouvre dans un écran à part. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste où vous étiez.

Une réponse à un e-mail s’affiche comme dans une application de messagerie. L’objet apparaît en haut, puis le fil pour que vous puissiez le lire. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** en dessous pour écrire. Utilisez la flèche à côté de **À** pour afficher les champs Cc et Cci. Supprimez une personne en touchant son ×, ou saisissez une adresse pour l’ajouter. Votre signature apparaît sous votre texte, et l’e-mail auquel vous répondez est cité en dessous, comme dans les applications de messagerie. Appuyez sur **•••** pour l’afficher.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou dans la barre d’outils d’un e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’efface pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le supprimer. WhatsApp accepte un fichier par message, et votre texte est envoyé en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé comme un nouvel e-mail, hors du fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe en touchant son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, il est conservé pour la prochaine fois. Il apparaît dans Activité comme n’importe quel message envoyé. S’il ne peut pas être envoyé, il reste dans une tâche, où vous pourrez l’envoyer.

**Répondre** apparaît uniquement quand The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** affichent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre femme, votre père), sont classés comme contacts personnels, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

Sélectionnez **Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez son nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire existe déjà dans votre Graph, le formulaire l’affiche d’abord pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans la liste même sans message. Son premier message l’associe à ses échanges.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle pour vous et son statut professionnel ou personnel. Le champ **Notes** sert à noter ce que vous souhaitez retenir. Les notes sont conservées lors des fusions. **Enregistrer** garde les modifications. **Annuler** les abandonne.

Vos modifications sont conservées quand ses informations sont recherchées à nouveau, ainsi qu’après une **Fusionner** ou une **Annuler**. Videz un champ pour réutiliser la valeur trouvée automatiquement. Si vous videz le champ du nom, celui-ci reprend le nom indiqué dans ses messages.

Pour changer sa photo, sélectionnez-la, puis choisissez **Importer une photo**, une photo trouvée pour cette personne ou **Retirer la photo**. La photo reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes semblent être la même, leur page vous demande de le confirmer et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** affiche les personnes sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche un moment sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’une personne connue, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour associer deux personnes de domaines différents, car n’importe qui peut saisir un nom. Deux adresses de domaines différents ne sont proposées que si autre chose les relie, comme des personnes communes ou un petit projet. Pour un prénom seul ("Sam" et "Sam Lee"), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses sous Paramètres, [Vos adresses](settings.md#your-addresses).

Quand seul un prénom correspond pour des personnes de domaines différents, comme "Sam" et "Sam Lee", elles ne sont proposées que si elles ont le même numéro de téléphone ou profil LinkedIn.

Quand seul un prénom correspond à une réunion créée depuis un chat, ou que l’adresse appartient à quelqu’un que vous connaissiez déjà et que la personne dans le chat est la seule à dire que cette adresse est la sienne, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent. Un contact professionnel extérieur à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement : ils sont proposés pour vérification.

**Tout fusionner** regroupe toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** permet de toutes les séparer à nouveau juste après.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne fusionnée indique la raison sous **Associé depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et sélectionnez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations trouvées automatiquement, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris par un import ou une tâche d’anniversaire Facebook indiquant son nom ou son adresse. Cette action est irréversible.

## E-mail renvoyé

Quand un e-mail envoyé à une personne est renvoyé, son adresse affiche **Renvoyé** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est la seule, une alerte apparaît avant l’envoi, qui reste possible.

Un e-mail est considéré comme renvoyé quand le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. L’indication disparaît si la personne écrit de nouveau depuis cette adresse ou si un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne transmet que leur nom et le domaine de leur entreprise. Pour la photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve des informations, la page de la personne affiche aussi sa présentation, la date depuis laquelle elle occupe son poste actuel et ses deux postes précédents. Les préparations en tiennent aussi compte, mais n’utilisent sa présentation que si elle n’a pas de bio.

Vos contacts s’enrichissent aussi des informations déjà consultées : poste, numéro de téléphone et fuseau horaire depuis Slack, bio et lieu depuis X, titre et photo depuis LinkedIn, postes depuis Google contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées par la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 par jour pour chaque service, et uniquement pour les personnes déjà dans votre Graph. Rien ne leur est envoyé. Un import d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas quand vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos issues de Google contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une personne de votre Graph. Si vous recherchez votre propre nom ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, sélectionnez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre rôle pour cette personne

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire que l’on est votre comptable ou votre client ne suffit pas. Il faut aussi un élément de votre côté, comme vos propres messages ou réunions avec cette personne. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle. Vous pouvez aussi sélectionner **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que l’assistante sait sur une personne

Les informations connues à son sujet figurent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’ajouter une information avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Pas à propos de cette personne** la transforme de nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou le déplacement d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est erronée, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Pas à propos de cette personne**, ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** affiche les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste Personnes. Le haut de la liste indique aussi **4 personnes mises à jour aujourd’hui** et les nomme. Voir [Le Graph](graph.md).

## Une tâche à propos d’une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à leur sujet.
