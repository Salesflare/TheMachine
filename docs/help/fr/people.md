---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1844115a2493243c
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de personne tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme une personne** permet d’en ajouter une. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne sur vos échanges (« Vous échangez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Survolez cette date pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en une pour appeler ou écrire, ou **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son lien avec vous, son type de contact, Travail ou Perso, et votre Fleet Travail ou Fleet Famille, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre sa fiche dans Slack, ou votre dernier fil Slack avec elle.
- Les **Personnes** et les **Projets** auxquels elle participe, les éléments **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle accompagnée de son adresse personnelle en copie. C’est aussi le cas si une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé dans le chat, et que son entreprise ou son nom de famille correspond.

Si une page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche encore, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne : ce qui a été décidé, demandé, prévu ou promis, avec le nom de chaque personne concernée. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les heures qui suivent un changement important, comme une nouvelle échéance ou une demande retirée.

Les lignes vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une seule date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui confie de nouveau le résumé.

Les préparatifs de réunion l’utilisent aussi, mais uniquement les lignes correspondant au type de la tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent tout en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres réunions. Une réunion indique qui y a participé, chaque personne n’apparaissant qu’une fois. Les réunions avec des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont personnelles : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute ce que vos collègues ont partagé, avec le nom de la personne à l’origine de chaque élément. **Les miens** n’affiche que vos éléments.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme le chat lui-même, depuis la chronologie, la recherche ou la boîte de réception, avec le champ de saisie en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même type. Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec **Répondre**, **Répondre à tous** et **Transférer** sous le dernier message. Votre réponse est ajoutée au fil, et les champs **À** et **Objet** sont déjà remplis.

Un long fil d’e-mails s’ouvre avec le dernier message en haut et affiche son premier et son dernier message. Cliquez sur **messages précédents** entre les deux pour afficher le reste.

Cliquez sur la photo ou le nom d’une personne dans un chat pour ouvrir sa fiche dans le Graph. Cliquez sur la ligne sous son nom, ou sous l’objet d’un e-mail, pour afficher les **Infos sur la conversation** : les personnes, les organisations, les projets et les tâches concernés. Chaque élément ouvre sa propre page, et le bouton de retour vous ramène à la conversation. Dans un fil d’e-mails, le nom de l’expéditeur ouvre aussi sa fiche. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée quand elle est sélectionnée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre.

Un chat ressemble à celui d’une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom, puis le nom de l’application. La conversation occupe l’écran, les messages les plus récents étant en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer le message, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton de retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle d’une application de messagerie. L’objet s’affiche en haut et le fil vient en premier, pour que vous puissiez le lire. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** sous le fil pour écrire. Utilisez la flèche à côté de **À** pour ajouter des champs Cc et Cci. Retirez une personne avec son ×, ou saisissez une adresse pour l’ajouter. Votre signature s’affiche sous votre texte et l’e-mail auquel vous répondez est cité en dessous, comme dans les applications de messagerie. Appuyez sur **•••** pour l’afficher.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou dans la barre d’outils d’un e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Chaque fichier s’affiche au-dessus du champ, avec un × pour le retirer. WhatsApp permet d’envoyer un fichier par message. Votre texte s’affiche en dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Le message est envoyé sous forme de nouvel e-mail, hors du fil, avec l’e-mail et ses pièces jointes sous votre texte. Retirez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite propose **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, **Ouvrir dans** est également disponible.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il s’affiche dans l’activité comme n’importe quel message envoyé. S’il ne peut pas être envoyé, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes dont vous êtes le proche (votre femme, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

Utilisez **Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle fiche.

Une personne que vous ajoutez reste dans votre liste, même si vous n’avez pas encore échangé de messages avec elle. Son premier message lui est associé.

## Modifier une personne

L’option **Modifier**, en haut de sa page, permet de modifier son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son lien avec vous et son type, Travail ou Perso. Le champ **Notes** permet d’ajouter ce que vous voulez garder en mémoire. Les notes sont conservées après une fusion. **Enregistrer** conserve les modifications, et **Annuler** rétablit les informations précédentes.

Vos modifications sont conservées, même lorsque ses informations sont recherchées de nouveau, ainsi qu’après une **Fusionner** ou une **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui indiqué dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus et choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. La photo reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux fiches pourraient correspondre à la même personne, la page le signale et le haut de la page Personnes indique le nombre de doublons possibles. **Vérifier** affiche ces fiches sous **Même personne ?**. **Fusionner** les regroupe en conservant tous leurs messages, notes, rôles et projets. **Pas la même** les laisse séparées définitivement. Votre choix s’affiche un instant sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus de paires à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour fusionner deux personnes ayant des domaines différents, car n’importe qui peut saisir ce nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à celui d’une personne rencontrée lors d’une réunion organisée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est à elle, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour vous écrire. Un contact professionnel extérieur à votre entreprise et une conversation personnelle qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils sont proposés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après permet de toutes les séparer de nouveau.

Pour fusionner vous-même deux personnes, ouvrez l’une de leurs pages, puis sélectionnez **⋯**, **Même personne que…** et choisissez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionné à partir de**, avec **Annuler** pour les séparer de nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯, sélectionnez **Supprimer définitivement…**, puis **Supprimer**. Cette action supprime la personne et les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée de nouveau, y compris par un import ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mails rejetés

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse affiche **Adresse rejetée** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse lorsqu’une autre est connue. Si c’est sa seule adresse, un avertissement s’affiche avant l’envoi, mais vous pouvez tout de même envoyer l’e-mail.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires en une semaine. Le rejet est effacé lorsque la personne vous écrit de nouveau depuis cette adresse ou lorsqu’un e-mail lui est envoyé avec succès.

## Poste et photo

Pour les personnes ayant une adresse professionnelle, le poste, la photo, le profil LinkedIn et la ville sont recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce paramètre désactive également la consultation de sites Web avant une première réunion et la recherche Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque des informations sont trouvées, leur page affiche aussi leur présentation, la date de début de leur poste actuel et leurs deux postes précédents. Les préparatifs les consultent également, mais n’utilisent leur présentation que lorsqu’ils n’ont pas de biographie.

Vos contacts sont enrichis avec les informations qu’ils ont déjà consultées : un poste, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre professionnel et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, ainsi que la photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour connaître la source de ces informations.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont importées via votre synchronisation WhatsApp et votre connexion aux chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Rien ne leur est envoyé. Un import d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que vous représentez pour eux

Les rôles que votre Machine repère dans vos messages s’affichent sur leur page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire que quelqu’un est votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec cette personne. Rien n’attend votre confirmation. Si une information est erronée, **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur la ligne correspondante sous **Modifications récentes**. Votre Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. La section Apprentissage contient les informations générales. **Ajouter** permet d’en ajouter une autre avec vos propres mots. Chaque information a son propre menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas cette personne** la requalifie en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est erronée, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne** ou **Annuler** pour rétablir la position précédente d’un projet. Trois lignes s’affichent. **Afficher plus** affiche le reste.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un point dans la liste Personnes. En haut de la liste, **4 personnes mises à jour aujourd’hui** indique lesquelles. Voir [Le Graph](graph.md).

## Une tâche au sujet d’une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, permet de créer une tâche à son sujet.
