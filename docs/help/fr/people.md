---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, ainsi que la façon d’ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: a9643c6e67018300
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de personne tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** en ajoute une. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est rattachée à son organisation, pas à une personne, même si vous lui écrivez.

## Page d’une personne

La page commence par sa photo, son nom, son titre, son organisation et son lieu, puis une ligne résume vos échanges (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Survolez-la pour afficher la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Sa **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son lien avec vous, son type de contact, Travail ou Perso, et votre Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** l’ouvre dans Slack, ou affiche votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les éléments **En cours entre vous** (les promesses de part et d’autre, avec **Marquer comme fait** et **Abandonner**), ainsi que sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas si une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message revient, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument les décisions, demandes, projets ou promesses, en nommant toutes les personnes concernées. The Machine le réécrit en cas de nouveauté, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les quelques heures qui suivent un changement, comme une nouvelle échéance ou le retrait d’une demande.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et indiquent leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, uniquement pour les lignes du côté de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine : votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Pour chaque réunion, les personnes présentes sont indiquées, chacune une seule fois. Les réunions avec des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont personnelles : le Graph de l’équipe n’affiche que ce qu’autorisent vos règles de partage. Sur une page, **Équipe** au-dessus de la chronologie affiche aussi les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. **Répondre** en bas ouvre une fenêtre de réponse à cet endroit. Une réponse par e-mail est ajoutée au fil correspondant, avec les champs **À** et **Objet** préremplis. Une réponse par chat est envoyée dans la même conversation, sur LinkedIn, WhatsApp, Slack et les autres services. Sur votre propre message, l’option **Relancer** s’affiche. La conversation apparaît au-dessus du champ, la plus récente en bas. Faites défiler vers le haut pour voir les anciens messages.

Rédigez votre réponse dans le champ, ou appuyez sur **Rédiger un brouillon pour moi** pour obtenir un brouillon que vous pourrez modifier. Rien n’est envoyé avant que vous appuyiez sur **Envoyer maintenant** ou **Envoyer plus tard**. La réponse apparaît dans Activité, comme tous les messages que vous envoyez. Si elle ne peut pas être envoyée, elle reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement là où The Machine peut envoyer une réponse. Les réunions, les notifications et les messages partagés par vos collègues ne permettent pas de répondre.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les personnes de votre famille et vos amis, ainsi que les membres de la famille ou les amis de votre côté (votre femme, votre père, par exemple), sont classés comme personnels, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la section Personnes, ou **+** dans la barre du haut sur un téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire existe déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste même si vous n’avez pas encore échangé avec elle. Son premier message lui est associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son lien avec vous, ainsi que son type, Travail ou Perso. Le champ **Notes** sert à noter ce que vous souhaitez garder en mémoire. Les notes sont conservées lors des fusions. **Enregistrer** garde vos modifications ; **Annuler** les abandonne.

Vos modifications sont conservées même lorsque ses informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée lors de la recherche. Si vous effacez le nom, celui de ses messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne, ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient n’en faire qu’une, leur page vous demande s’il s’agit de la même personne, et le haut de la section Personnes indique le nombre de doublons possibles. **Vérifier** affiche les personnes sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît quand il n’y a plus de cas à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à faire correspondre deux personnes de domaines différents, car n’importe qui peut saisir ce nom. Deux adresses de domaines différents ne sont proposées ensemble que si un autre élément les relie, comme des contacts communs ou un petit projet. Un prénom seul (« Sam » et « Sam Lee ») ne suffit pas non plus : il faut aussi la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Quand seul le prénom correspond entre deux domaines différents, comme « Sam » et « Sam Lee », ces personnes ne sont proposées ensemble que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Quand seul le prénom correspond à une réunion créée à partir d’un chat, ou que l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat affirme qu’elle est à elle, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un contact personnel avec seulement un nom en commun ne sont pas associés automatiquement : ils sont proposés sous forme de question.

**Tout fusionner** fusionne toutes les paires de la liste en même temps, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez la page de l’une d’elles, puis **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne fusionnée indique la raison sous **Associée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et les informations que votre Machine détient à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris par une importation ou une tâche d’anniversaires Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mails rejetés

Quand un e-mail envoyé à une personne n’est pas distribué, son adresse affiche **E-mail rejeté** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, la fenêtre d’envoi vous avertit, mais vous pouvez quand même envoyer l’e-mail.

Un rejet est pris en compte quand le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. Il est effacé lorsque la personne vous écrit à nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse professionnelle obtiennent un titre de poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prête pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve des informations sur la personne, sa page affiche aussi sa présentation, depuis quand elle occupe son poste actuel et ses deux postes précédents. Les préparations les utilisent aussi, mais n’utilisent la présentation que si la personne n’a pas de bio.

Les informations de vos contacts sont enrichies à partir de ce qu’ils ont déjà consulté : un titre, un numéro de téléphone et un fuseau horaire depuis Slack, une bio et un lieu depuis X, un titre et une photo depuis LinkedIn, des titres de poste depuis Google Contacts et Salesflare, ainsi que la photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir d’où viennent ces informations.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les titres de poste et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées via votre synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 par jour pour chaque service, et uniquement pour les personnes déjà présentes dans votre Graph. Rien ne leur est envoyé. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’a pas de photo, lorsque vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos venant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos adresses et numéros, y compris vos alias, sont toujours associés à vous, jamais à une autre personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Leur rôle auprès de vous

Les rôles que votre Machine repère dans vos messages s’affichent sur leur page, sous **Pour vous**, avec uniquement les mots qui indiquent ce rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou vos réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur la ligne correspondante dans **Modifications récentes**. L’apprentissage tient compte de vos modifications.

## Ce que The Machine sait sur une personne

Les informations sur cette personne se trouvent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une autre avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne les concerne pas** en fait à nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à leur sujet : un rôle, leur lieu de travail, le lien entre deux personnes, une information ou le changement d’étape d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne les concerne pas**, ou **Annuler** pour remettre un projet à son étape précédente. Trois lignes s’affichent ; **Afficher plus** affiche les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. Le texte **4 personnes mises à jour aujourd’hui** en haut de la liste indique leur nombre. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à leur sujet.
