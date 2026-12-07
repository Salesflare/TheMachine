---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2056ed69c6a019dd
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, d’après vos messages et vos réunions. Les newsletters, reçus et autres envois ne créent pas de contact tant que vous n’y répondez pas. Ils apparaissent sous Expéditeurs masqués, sous la liste. **Afficher comme une personne** en ajoute un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’une boutique) est rattachée à son organisation, pas à une personne, même si vous lui écrivez.

## Page d’une personne

La page commence par sa photo, son nom, son titre, son organisation et son lieu, puis une ligne indique votre relation ("Vous échangez chaque jour · dernier contact hier · prochaine réunion mar. 27 oct."). Le contact récent est indiqué par "à l’instant", "il y a 3 heures", "hier" ou "il y a 3 jours", et les contacts plus anciens par une date. Survolez cette date pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** apparaît aussi ici, avec la source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son rôle auprès de vous, contact Travail ou Perso, et votre Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre son profil dans Slack, ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), et sa **Chronologie**.

Les adresses et les chats d’une personne sont automatiquement regroupés quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle mise en copie avec son adresse personnelle. C’est aussi le cas si une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si une page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, touchez **Un problème ?** au bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument les décisions, demandes, projets ou promesses, en nommant toutes les personnes concernées. The Machine les réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour. Dans les heures qui suivent un changement important, comme une nouvelle échéance ou le retrait d’une demande.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source. Les messages d’une même journée partagent une date, indiquée avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, uniquement avec les lignes du côté correspondant à la tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les prochaines réunions apparaissent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Les réunions avec des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent. Le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute ce que vos collègues ont partagé, avec le nom de la personne à l’origine de chaque élément. **Les miens** n’affiche que les vôtres.

## Travail et Perso

Les onglets **Travail** et **Perso** affichent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les membres de leur famille ou leurs amis pour vous (une épouse, un père), sont classés comme contacts Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

Touchez **Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire existe déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans message. Son premier message la relie à ses échanges.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle auprès de vous, ainsi que son type Travail ou Perso. Le champ **Notes** permet d’ajouter ce que vous voulez garder en mémoire. Les notes sont conservées lors des fusions. **Enregistrer** garde vos modifications. **Annuler** rétablit la version précédente.

Vos modifications sont conservées, même lorsque ses informations sont recherchées de nouveau, et après **Fusionner** et **Annuler**. Effacez un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui de ses messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez-en une parmi celles trouvées pour cette personne, ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient n’en former qu’une, leur page vous demande si elles sont la même personne. En haut de la page Personnes, le nombre de doublons possibles est indiqué. **Vérifier** affiche les paires sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche un instant sur la paire, qui disparaît ensuite de la liste. La liste disparaît lorsqu’il n’y a plus de question.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example par rapport à acmecorp.example, ne sera jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, car n’importe qui peut saisir ce nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul ("Sam" et "Sam Lee"), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne sera jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines différents, comme "Sam" et "Sam Lee", les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée à partir d’un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit que cette adresse est la sienne, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas automatiquement associés : ils sont signalés pour vérification.

**Tout fusionner** regroupe toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne regroupée indique la raison sous **Regroupée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et sélectionnez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime cette personne et tout ce que votre Machine sait à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches auxquelles elle participe sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée de nouveau, y compris par une importation ou une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## Adresse rejetée

Quand un e-mail envoyé à une personne est rejeté, son adresse est marquée **Rejetée**, avec la date, et une autre de ses adresses s’affiche en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, la fenêtre d’envoi vous avertit, mais vous pouvez quand même envoyer l’e-mail.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut est effacé lorsque la personne vous écrit de nouveau depuis cette adresse, ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes ayant une adresse d’entreprise ont un titre de poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur une organisation](organization-data.md). Sur une Machine hébergée, la recherche n’envoie que leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation de sites Web avant une première réunion et la recherche sur le Web (voir [Préparer vos réunions](calendar.md#ready-for-your-meetings)).

Quand les informations sont trouvées, la page indique aussi sa présentation, depuis quand la personne occupe son poste actuel et ses deux postes précédents. Les préparations les utilisent aussi, mais la présentation uniquement si la personne n’a pas de biographie.

Vos connexions ajoutent des informations déjà disponibles : un titre, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre et une photo depuis LinkedIn, des titres de poste depuis Google Contacts et Salesflare, ainsi que la photo d’un contact depuis Salesflare si Salesflare en conserve une. Survolez la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les titres de poste et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont importées via la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Rien ne leur est envoyé. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas, quand vous enregistrez l’importation ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours les vôtres, jamais ceux d’une personne de votre Graph. Une recherche sur vous-même ou l’ajout d’une personne avec l’une de vos adresses ouvre **À propos de vous**. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, sélectionnez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre relation avec cette personne

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire que l’on est votre comptable ou votre client ne suffit pas : il faut aussi des éléments venant de vous, comme vos messages ou vos réunions avec cette personne. Aucune confirmation de votre part n’est requise. Une erreur ? **Modifier** sur sa page la corrige, ou utilisez **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que The Machine sait sur une personne

Les faits à son sujet apparaissent sur sa page, sous **Informations connues**. La section Apprentissage conserve les faits généraux. **Ajouter** permet d’en ajouter un avec vos propres mots. Chaque fait a un menu :

- **Modifier** le change directement.
- **Ne concerne pas** cette personne pour en faire de nouveau un fait général, sous **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à leur sujet : un rôle, leur lieu de travail, le lien entre deux personnes, un fait ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est erronée, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** cette personne, ou **Annuler** pour remettre un projet à sa place. Trois lignes s’affichent. **Afficher plus** donne accès aux autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. La mention **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Le Graph](graph.md).

## Une tâche à propos d’une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à leur sujet.
