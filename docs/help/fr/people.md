---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: edd8dfe2d33fc455
---
Toutes les personnes avec qui vous êtes en contact, de la plus proche à la plus éloignée, à partir de vos messages et de vos réunions. Les newsletters, reçus et autres envois ne sont ajoutés que lorsque vous répondez. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, chacune ayant ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’une boutique) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son titre, son organisation et sa ville, puis une ligne indique vos échanges ("Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct."). Le contact récent s’affiche sous la forme "à l’instant", "il y a 3 heures", "hier" ou "il y a 3 jours". Pour les contacts plus anciens, une date s’affiche. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Sa **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : son rôle pour vous, s’il s’agit d’un contact Travail ou Perso, ainsi que votre Fleet Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec cette personne.
- Les **Personnes** et **Projets** dont elle fait partie, les **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est clair qu’ils appartiennent à la même personne, par exemple une adresse e-mail professionnelle mise en copie de son adresse personnelle. C’est aussi le cas lorsqu’une personne avec qui vous discutez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche toujours, touchez **Un problème ?** au bas de la page.

## Résumé

Quelques lignes courtes en haut de la page d’une personne : ce qui a été décidé, demandé, prévu ou promis, avec le nom de chaque personne. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou sous quelques heures si quelque chose change, comme une nouvelle échéance ou l’annulation d’une demande.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et un nombre, et s’ouvrent ensemble.

Touchez **Modifier** pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion s’en servent, mais uniquement pour les lignes liées au côté de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation en a une, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes qui y ont participé, chacune une seule fois. Une réunion accompagnée de notes ou d’une transcription affiche **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la chronologie affiche les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre dans le chat lui-même, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** s’affichent en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** remplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut, et chaque message apparaît dans une carte, le plus récent en haut de l’écran. Les messages plus anciens sont réduits à une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Les fils longs affichent le premier et le dernier message. Cliquez sur **plus de messages** pour voir le reste. Touchez **à …** sous le nom de l’expéditeur pour afficher les champs De, À, Cc et la date. Les pièces jointes apparaissent sous forme de cartes que vous pouvez ouvrir ou télécharger.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour afficher **Infos sur la conversation** : les personnes concernées, leur numéro ou adresse et le canal, **Profil** et **Nouvelle tâche**. En dessous, vous trouverez les tâches associées (**Afficher les tâches terminées** pour les tâches terminées), les photos, fichiers et liens partagés dans les messages, les personnes concernées et toutes les organisations que le Graph leur associe, avec leurs domaines.

Chaque élément ouvre sa propre page. Le bouton Retour vous ramène aux Infos sur la conversation, à l’endroit où vous en étiez, puis à la conversation. Le nom d’un expéditeur dans un fil d’e-mails ouvre aussi sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Dans un groupe, un canal ou un e-mail envoyé à plusieurs personnes, le groupe s’affiche en haut sous son propre nom (un canal Slack apparaît sous la forme #nom), et non sous le nom ou la photo de la dernière personne à avoir écrit. Un groupe Telegram affiche sa propre photo. Les infos listent d’abord les personnes dont les messages sont les plus récents, puis les autres membres de WhatsApp, Telegram ou Slack, par nom. Chaque message affiche la photo de son expéditeur ou ses initiales.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Une conversation à laquelle vous ne pouvez pas répondre ici s’ouvre aussi pour être lue, avec une ligne en bas qui en indique la raison : par exemple, votre propre publication dans un canal Slack, car les réponses envoyées ici ne peuvent aller qu’à une seule personne.

Un chat ressemble à celui d’une appli de messagerie. En haut, la photo ou les initiales de la personne apparaissent avec l’icône de l’appli, son nom et le nom de l’appli en dessous. La conversation occupe l’écran, les messages les plus récents étant en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour envoyer votre message, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste à l’endroit où vous en étiez.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message, le curseur étant placé dans le champ. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, s’affichent sous votre texte.

Sur un ordinateur, votre réponse s’ouvre dans une carte sous le dernier message, avec le fil au-dessus et votre photo à côté. Les noms tiennent sur une ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de choisir entre Répondre, Répondre à tous et Transférer. Il propose aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte comme brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur un téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin de celui-ci. Pour le supprimer, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il se décale lorsque vous saisissez du texte. Les fichiers sont envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer. WhatsApp accepte un fichier par message et le texte que vous saisissez apparaît en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il part sous la forme d’un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Touchez le × d’une pièce jointe pour la supprimer.

Appuyez sur l’étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite propose **Infos sur la conversation**, **Ouvrir dans** l’appli (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme n’importe quel message envoyé. S’il ne peut pas être envoyé, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues n’en proposent pas.

## Travail et perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes dont vous êtes un proche (votre femme, votre père, par exemple), sont classés dans Perso, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

**Nouvelle personne** en haut de Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez son nom, puis son adresse e-mail et son organisation si vous les connaissez. Si une personne correspond déjà dans votre Graph, le formulaire l’affiche en premier, pour que vous puissiez ouvrir sa page plutôt que d’en créer une nouvelle. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans votre Graph, même si vous n’avez pas encore échangé avec elle. Son premier message l’associe à vos échanges.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle pour vous, et son classement Travail ou Perso. Le champ **Notes** permet d’ajouter tout ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos modifications, **Annuler** les abandonne.

Vos modifications sont conservées, même lorsque ses informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Effacez un champ pour réutiliser la valeur trouvée. Si vous effacez le nom, celui qui apparaît dans ses messages est rétabli.

Pour modifier sa photo, cliquez dessus : **Importer une photo**, choisir une photo trouvée pour cette personne ou **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites-la glisser pour la déplacer dans le cercle, puis utilisez le curseur, la molette de la souris ou le pincement pour zoomer ou dézoomer jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites automatiquement et remises à l’endroit. **Enregistrer** affiche la nouvelle photo partout en même temps. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient n’en être qu’une, leur page vous demande s’il s’agit de la même personne. En haut de Personnes, un compteur indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche un moment sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble seulement à une adresse connue, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes appartenant à des domaines différents, car n’importe qui peut saisir ce nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes identiques ou un petit projet. Pour un simple prénom ("Sam" et "Sam Lee"), il faut un élément supplémentaire : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, [Vos adresses](settings.md#your-addresses).

Lorsque seul un prénom correspond entre des domaines différents, comme "Sam" et "Sam Lee", les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Lorsque seul un prénom correspond à une réunion créée depuis un chat, ou que l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle lui appartient, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et une conversation personnelle qui n’ont qu’un nom en commun ne sont pas associés automatiquement : ils sont proposés sous forme de question.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne fusionnée indique la raison sous **Associé à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et toutes les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les détails trouvés, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même après une importation ou une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## Adresse e-mail invalide

Lorsqu’un e-mail envoyé à une personne nous revient, son adresse affiche **Adresse invalide** avec la date, et une autre de ses adresses est affichée en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, une alerte s’affiche dans l’écran d’envoi, mais vous pouvez quand même envoyer l’e-mail.

Une adresse est considérée comme invalide lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après trois échecs temporaires en une semaine. L’alerte disparaît lorsque la personne écrit de nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Fonction et photo

Les personnes qui ont une adresse professionnelle obtiennent un titre, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne transmet que leur nom et le domaine de leur entreprise. Pour la photo, Gravatar reçoit le hachage de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation des sites Web avant une première réunion et la recherche Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque ces informations sont trouvées, leur page affiche aussi leur présentation, la date de début de leur fonction actuelle et leurs deux fonctions précédentes. Les préparatifs les consultent aussi, mais n’utilisent leur présentation que si la personne n’a pas de biographie.

Vos contacts se complètent aussi avec des informations déjà consultées : un titre, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et une ville depuis X, un titre et une photo depuis LinkedIn, des fonctions depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare lorsqu’il en conserve une. Survolez la ligne sous son nom pour connaître la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les fonctions et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées grâce à la synchronisation WhatsApp et à la connexion aux chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Rien ne leur est envoyé. Une importation d’anniversaires Facebook ajoute, lorsque vous l’enregistrez, la photo de profil d’une personne qui n’en a pas ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos issues de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos adresses et numéros, y compris vos alias, sont toujours les vôtres et ne sont jamais ceux d’une personne dans votre Graph. Si vous faites une recherche sur vous-même ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre rôle pour cette personne

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire qu’on est votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos messages ou vos réunions avec cette personne. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou **⋯** sur la ligne correspondante dans **Modifications récentes**. La Machine apprend de vos modifications.

## Ce que la Machine sait sur une personne

Les faits à son sujet se trouvent sur sa page, sous **Informations connues**. Apprentissage contient les faits généraux. **Ajouter** permet d’en ajouter un avec vos propres mots. Chaque fait a un menu :

- **Modifier** le modifie directement.
- **Ne concerne pas cette personne** en fait de nouveau un fait général, sous **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou un changement de projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne**, ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** montre le reste.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. Le haut de la liste indique également **4 personnes mises à jour aujourd’hui** et affiche leurs noms. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à son sujet.
