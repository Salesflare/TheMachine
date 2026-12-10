---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous échangez : leur page, leur résumé et leur chronologie, et comment les ajouter, les modifier, les fusionner ou les supprimer.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2622d9fafc928b59
---
Toutes les personnes avec qui vous échangez, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois n’ajoutent personne tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste. **Afficher comme une personne** en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom propre d’une boutique) est rattachée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne indique comment vous êtes en contact (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent s’affiche sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, la date s’affiche. Passez le curseur dessus pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Sa **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, le type de contact Travail ou Perso, et votre famille ou votre Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack, ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** dont elle fait partie, les **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas si une personne avec qui vous échangez réserve un appel via le lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message revient, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour. Cela peut se faire au bout de quelques heures si un sujet avec cette personne évolue, par exemple en cas de nouvelle échéance ou de retrait d’une demande.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source. Les messages d’une même journée sont regroupés sous une date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion utilisent ce résumé, uniquement les lignes correspondant au type de tâche (Travail ou Perso). Il reste sur votre Machine, votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et évolutions de projets. Les filtres en haut n’affichent qu’une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres réunions. Une réunion indique qui y a participé, chaque personne une seule fois. Celles qui ont des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, **Équipe** au-dessus de la chronologie ajoute les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme un chat, depuis la chronologie, la recherche ou la boîte de réception, avec le champ de saisie en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même type. Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec **Répondre**, **Répondre à tous** et **Transférer** sous le dernier message. La réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Un long fil d’e-mails s’ouvre avec le dernier message en haut et affiche le premier et le dernier message. Cliquez sur **messages précédents** entre les deux pour voir le reste.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour ouvrir **Infos sur la conversation** : les personnes concernées, leur numéro ou adresse et le canal, **Profil** et **Nouvelle tâche**. En dessous se trouvent ses tâches (**Afficher les tâches terminées** pour les tâches achevées), les photos, fichiers et liens partagés dans ses messages, les personnes concernées, ainsi que toutes les organisations associées dans le Graph et leurs domaines.

Chaque élément ouvre sa propre page. Le bouton Retour vous ramène à Infos sur la conversation, là où vous en étiez, puis à la conversation. Le nom d’un expéditeur dans un fil d’e-mails ouvre aussi sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche le groupe en haut, sous son propre nom (un canal Slack sous la forme #nom), et non le nom ou la photo de la dernière personne à avoir écrit. Un groupe Telegram affiche sa propre photo. Ses infos répertorient toutes les personnes qui y ont écrit, de la plus récente à la plus ancienne, puis les autres membres venant de WhatsApp, Telegram ou Slack, par nom. Chaque message affiche la photo de son expéditeur ou ses initiales.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre.

Un chat ressemble à une application de messagerie. En haut, la photo ou les initiales de la personne s’affichent avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour consulter les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une nouvelle ligne, et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste là où vous en étiez.

Une réponse par e-mail ressemble à celle d’une application de messagerie. L’objet s’affiche en haut, puis le fil pour que vous puissiez le lire. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** en dessous pour rédiger votre message. Utilisez la flèche à côté de **À** pour afficher Cc et Cci. Pour retirer une personne, touchez son ×. Saisissez une adresse pour en ajouter une. Votre signature s’affiche sous votre texte, puis l’e-mail auquel vous répondez est cité, comme dans les applications de messagerie. Appuyez sur **•••** pour l’afficher.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou dans la barre d’outils d’un e-mail. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Dans un chat, elle s’efface lorsque vous écrivez. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le retirer. WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé sous la forme d’un nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Retirez une pièce jointe avec son ×.

Appuyez sur l’étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Un message auquel vous ne pouvez pas répondre propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, il est conservé pour la prochaine fois. Il apparaît dans l’activité comme tous les messages que vous envoyez. S’il ne peut pas être envoyé, il attend dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes dont vous êtes vous-même proche (votre épouse, votre père, par exemple), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

Utilisez **Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre du haut sur un téléphone. Indiquez son nom, et ajoutez une adresse e-mail et une organisation si vous les connaissez. Si une personne qui lui ressemble figure déjà dans votre Graph, le formulaire l’affiche d’abord pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans votre liste, même si vous n’avez pas encore échangé de messages avec elle. Son premier message la relie à sa page.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, et son classement Travail ou Perso. Le champ **Notes** permet de noter ce que vous voulez garder en mémoire. Les notes sont conservées lors des fusions. **Enregistrer** garde vos modifications, **Annuler** les abandonne.

Vos modifications sont conservées même si ses coordonnées sont de nouveau recherchées, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui de ses messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez-en une parmi celles trouvées pour cette personne, ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient n’en faire qu’une, leur page vous demande s’il s’agit de la même personne, et le haut de la page Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les associe, avec tous leurs messages, notes, rôles et projets. **Pas la même** les laisse séparées définitivement. Votre réponse s’affiche un instant pour la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, car n’importe qui peut saisir ce nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, par exemple les mêmes contacts ou un petit projet commun. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre n’est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre des domaines différents, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond entre une personne rencontrée lors d’une réunion organisée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle lui appartient, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis cette adresse. Un contact professionnel extérieur à votre entreprise et une conversation personnelle qui ont uniquement un nom en commun ne sont pas associés automatiquement. Ils sont signalés pour vérification.

**Tout fusionner** associe toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis **⋯**, **Même personne que…**, et choisissez l’autre. La page d’une personne associée indique la raison sous **Associée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯, choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et les informations que votre Machine a à son sujet : sa fiche, ses adresses, les détails trouvés, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom est retiré. Elle ne sera pas ajoutée de nouveau, y compris lors d’un import ou d’une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse est marquée **Rejeté** avec la date, et une autre de ses adresses s’affiche en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse lorsqu’une autre est connue. Si c’est sa seule adresse, un avertissement s’affiche au moment de l’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut est effacé lorsque la personne vous écrit de nouveau depuis cette adresse ou lorsqu’un e-mail envoyé à cette adresse est délivré.

## Poste et photo

Les personnes ayant une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche n’utilise que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion et la recherche Web (voir [Prête pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations, leur page affiche aussi leur texte de présentation, la date de début de leur poste actuel et les deux postes précédents. Les préparatifs les utilisent aussi. Le texte de présentation n’est utilisé que si la personne n’a pas de bio.

Vos connexions s’enrichissent avec les informations qu’elles consultent déjà : poste, téléphone et fuseau horaire depuis Slack, bio et ville depuis X, titre de profil et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en a une. Passez le curseur sur la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont importées via votre synchronisation WhatsApp et votre connexion aux chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Rien ne leur est envoyé. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Toutes ces informations restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos adresses et numéros, y compris vos alias, correspondent toujours à vous, jamais à une autre personne de votre Graph. Si vous faites une recherche sur vous-même ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore aussi votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce qu’une personne représente pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Une personne qui dit être votre comptable ou votre cliente ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur cette personne figurent sur sa page, sous **Informations connues**. Apprentissage conserve les informations générales. **Ajouter** permet d’enregistrer une autre information avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Ne concerne pas cette personne** en fait de nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie les informations que votre Machine a modifiées ou apprises à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou l’évolution d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Pour corriger une information erronée, utilisez **⋯** sur sa ligne : **Modifier**, **Retirer**, **Ne concerne pas cette personne**, ou **Annuler** pour remettre un projet à son état précédent. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis les informations à jour aujourd’hui est signalée par un petit point dans la liste Personnes. **4 personnes mises à jour aujourd’hui** s’affiche en haut de la liste et indique leurs noms. Voir [Le Graph](graph.md).

## Une tâche sur une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, permet de créer une tâche à son sujet.
