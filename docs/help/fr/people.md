---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 56a6a50ed393d32e
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne font apparaître personne tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne qui résume vos échanges (« Discussion quotidienne · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en une pour appeler ou écrire, ou **Copier**. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, son type de contact, Travail ou Perso, et votre famille ou votre Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres plateformes où vous échangez avec elle. **Slack** ouvre son profil dans Slack, ou votre dernière conversation Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (les promesses de part et d’autre, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont automatiquement associés quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas quand une personne avec qui vous chattez réserve un appel à partir du lien que vous lui avez envoyé dans ce chat, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message reste affiché, touchez **Un problème ?** au bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument les décisions, demandes, projets ou promesses, en nommant toutes les personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour ; dans les quelques heures qui suivent un changement important, comme une nouvelle échéance ou le retrait d’une demande.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui redonne la main.

Les préparatifs de réunion utilisent ce résumé, mais uniquement les lignes correspondant au type de la tâche, Travail ou Perso. Il reste sur votre Machine : votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation en a une, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les puces en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Si elle contient des notes ou une transcription, **Notes** ou **Transcription** s’affiche. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues, en indiquant leur source. **Les miens** affiche uniquement les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. **Répondre**, en bas, ouvre une fenêtre de réponse à cet endroit. Une réponse par e-mail est ajoutée au fil de discussion, avec les champs **À** et **Objet** préremplis. Une réponse dans un chat est envoyée dans le même chat, sur LinkedIn, WhatsApp, Slack ou autre. Pour vos propres messages, l’option **Relancer** s’affiche.

Rédigez votre réponse dans le champ ou appuyez sur **Rédiger un brouillon pour moi** pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer maintenant** ou **Envoyer plus tard**. Le message apparaît dans Activité comme les autres messages que vous envoyez. S’il ne peut pas être envoyé, il reste dans une tâche, pour que vous puissiez l’envoyer depuis là.

**Répondre** s’affiche uniquement là où The Machine peut envoyer une réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** classent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

Touchez **Nouvelle personne** en haut de Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche d’abord, pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans votre liste, même sans messages. Son premier message lui est ensuite associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, et son type, Travail ou Perso. Le champ **Notes** vous permet d’ajouter ce que vous souhaitez retenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos changements ; **Annuler** rétablit la version précédente.

Vos modifications sont conservées, y compris lorsque ses informations sont recherchées à nouveau, et après une **Fusionner** ou une **Annuler**. Effacez un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui des messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez-en une parmi celles trouvées pour cette personne, ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient n’en former qu’une, leur page vous demande s’il s’agit de la même personne, et le haut de la page Personnes indique le nombre de doublons possibles. **Vérifier** ouvre les profils sous **Même personne ?**. **Fusionner** les rassemble, avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde définitivement séparées. Votre réponse s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, car n’importe qui peut le saisir. Deux adresses de domaines différents ne sont proposées ensemble que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines, par exemple « Sam » et « Sam Lee », les personnes sont proposées uniquement si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée à partir d’un chat, ou si l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est à elle, vous devez confirmer. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent par son intermédiaire. Un contact professionnel extérieur à votre entreprise et un contact perso avec seulement un nom en commun ne sont pas associés automatiquement : ils apparaissent comme une question à vérifier.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis **⋯**, **Même personne que…** et choisissez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris par une importation ou une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## Adresse e-mail rejetée

Quand un e-mail envoyé à une personne est rejeté, son adresse affiche **Rejetée** avec la date, et une autre de ses adresses est affichée en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est la seule, un avertissement apparaît dans la fenêtre d’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires en une semaine. L’état est effacé quand la personne vous écrit à nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes ayant une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne reçoit que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve une personne, sa page affiche aussi sa présentation, depuis quand elle occupe son poste actuel et les deux postes qu’elle a occupés avant. Les préparatifs les consultent aussi, mais n’utilisent sa présentation que si elle n’a pas de bio.

Vos contacts sont enrichis à partir des informations qu’ils ont déjà publiées : poste, téléphone et fuseau horaire depuis Slack ; bio et lieu depuis X ; titre et photo depuis LinkedIn ; postes depuis Google Contacts et Salesflare ; photo d’un contact depuis Salesflare si celui-ci en conserve une. Survolez la ligne sous son nom pour voir la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont importées par la synchronisation WhatsApp et la connexion aux chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Rien ne leur est envoyé. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas, quand vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris les alias, sont toujours associés à vous, jamais à une autre personne de votre Graph. Une recherche sur vous-même ou l’ajout d’une personne avec l’une de vos adresses ouvre **À propos de vous**. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et indique leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que cette personne représente pour vous

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un intitulé de poste. Dire qu’on est votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec cette personne. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, ou touchez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne figurent sur sa page, sous **Informations connues**. L’apprentissage conserve les informations générales. **Ajouter** permet d’enregistrer une autre information avec vos propres mots. Chaque information a son menu :

- **Modifier** la change directement.
- **Pas à propos de cette personne** la redevient générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, dans la section repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou l’avancement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Pour corriger une ligne erronée, son menu **⋯** permet de le faire directement : **Modifier**, **Retirer**, **Pas à propos de cette personne**, ou **Annuler** pour remettre un projet à son état précédent. Trois lignes sont affichées ; **Afficher plus** montre les autres.

Une personne mise à jour aujourd’hui par votre Machine est signalée par un petit point dans la liste Personnes, et **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à son sujet.
