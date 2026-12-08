---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous échangez : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f40f59208092ad35
---
Toutes les personnes avec qui vous échangez, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de fiche tant que vous n’y répondez pas. Vous les trouverez sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** en ajoute une. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, chacune avec ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom propre d’un magasin) est rattachée à son organisation, pas à une personne, même si vous lui écrivez.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne sur vos échanges (« Vous échangez chaque jour · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date s’affiche. Survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (contacts Google, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son lien avec vous, son type de contact (Travail ou Perso) et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec cette personne. **Slack** ouvre sa fiche dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est clair qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle mise en copie de son adresse personnelle. C’est aussi le cas quand une personne avec qui vous échangez réserve un appel depuis le lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si le message **Impossible de charger cette page.** s’affiche, touchez **Réessayer**. S’il s’affiche encore, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous échangez vraiment, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour. En quelques heures si un sujet évolue, par exemple si une nouvelle échéance est fixée ou si une demande est retirée.

Une ligne trop vague est omise. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source. Les messages d’une même journée sont regroupés sous une date et leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion l’utilisent, mais seulement les lignes du côté de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque fiche de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Les réunions avec des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies sont privées : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une fiche, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues, en indiquant leur auteur. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. **Répondre**, en bas, crée une tâche pour y répondre, avec le message en pièce jointe, comme **Nouvelle tâche**. La réponse est rédigée ici, dans le compte et l’application où le message est arrivé. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer** dans la tâche. Pour un message que vous avez envoyé, l’option s’appelle **Relancer**.

Si une tâche contient déjà ce message, **Ouvrir**, dans la note, vous y mène sans en créer une deuxième. Les réunions, notifications et messages partagés par vos collègues n’ont pas d’option **Répondre**.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur fiche. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (votre femme, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

**Nouvelle personne**, en haut de Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez un nom, puis une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle fiche.

La personne que vous ajoutez reste dans votre Graph, même si vous n’avez pas encore échangé de messages avec elle. Son premier message lui sera associé.

## Modifier une personne

**Modifier**, en haut de sa fiche, permet de changer son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son lien avec vous et son type (Travail ou Perso). Le champ **Notes** sert à noter ce que vous voulez garder en mémoire. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos modifications. **Annuler** les annule.

Vos modifications sont conservées, même quand ses informations sont recherchées à nouveau, et après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui qui figure dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux fiches pourraient correspondre à la même personne, la page vous le signale et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** affiche les fiches sous **Même personne ?**. **Fusionner** les réunit avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées. Votre réponse s’affiche brièvement sur les deux fiches, puis elles quittent la liste. La liste disparaît quand il n’y a plus rien à vérifier.

Une personne qui utilise une adresse qui ressemble seulement à celle d’un contact connu, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme doublon. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour fusionner des personnes de deux domaines différents, car n’importe qui peut saisir ce nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des contacts en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous sera jamais proposée comme doublon. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Quand seul un prénom correspond entre deux domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul un prénom correspond entre une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat affirme que cette adresse est la sienne, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis cette adresse. Un contact professionnel hors de votre entreprise et une conversation personnelle qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils sont proposés comme doublon.

**Tout fusionner** fusionne d’un coup toutes les paires de la liste, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour fusionner vous-même deux personnes, ouvrez l’une de leurs fiches, puis **⋯**, **Même personne que…** et choisissez l’autre. La fiche fusionnée indique la raison sous **Fusionné à partir de**, avec **Annuler** pour séparer à nouveau les fiches.

## Supprimer définitivement une personne

Sur sa fiche, ouvrez le menu ⋯, choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît sur elle sont supprimées : sa fiche, ses adresses, les détails trouvés, les messages échangés uniquement entre vous, ainsi que les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris lors d’un import ou d’une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Quand un e-mail envoyé à une personne n’est pas distribué, son adresse affiche **E-mail non distribué** avec la date, et une autre de ses adresses s’affiche en premier. Si une autre adresse est connue, les nouveaux brouillons ne sont jamais envoyés à celle qui n’est pas valide. Si c’est sa seule adresse, la fenêtre d’envoi vous avertit, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme non valide quand le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. L’indication disparaît si la personne vous écrit à nouveau depuis cette adresse ou si un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse d’entreprise peuvent avoir un poste, une photo, un profil LinkedIn et une ville trouvés comme pour les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne transmet que leur nom et le domaine de leur entreprise. Pour les photos, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion et la recherche sur le Web (voir [Préparer vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve des informations, la fiche affiche aussi sa présentation, la date depuis laquelle la personne occupe son poste actuel et ses deux postes précédents. Les préparatifs les consultent aussi, mais n’utilisent sa présentation que si elle n’a pas de biographie.

Vos contacts se complètent avec les informations déjà consultées : un poste, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et une ville depuis X, un titre et une photo depuis LinkedIn, des postes depuis les contacts Google et Salesflare, et la photo d’un contact depuis Salesflare si ce service en conserve une. Survolez la ligne sous son nom pour voir la source.

Outlook ajoute les photos de vos collègues et contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées grâce à la synchronisation WhatsApp et à la connexion aux chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Rien ne leur est envoyé. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’a pas encore de photo, lorsque vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’une Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos venant des contacts Google, de WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, correspondent toujours à vous, jamais à une autre personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre lien avec cette personne

Les rôles que votre Machine repère dans vos messages s’affichent sur sa fiche, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un poste. Le fait qu’une personne se dise votre comptable ou votre client ne suffit pas : il faut aussi que vos propres échanges le confirment, par exemple vos messages ou réunions avec elle. The Machine n’attend pas votre confirmation. Une erreur ? **Modifier** sur sa fiche permet de la corriger, ou utilisez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne se trouvent sur sa fiche, sous **Informations connues**. L’apprentissage regroupe les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Ne concerne pas** cette personne la transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, dans la section repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** cette personne, ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. Le haut de la liste indique également **4 personnes mises à jour aujourd’hui**. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, crée une tâche à leur sujet.
