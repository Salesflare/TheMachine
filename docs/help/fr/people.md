---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment les ajouter, les modifier, les fusionner ou les supprimer.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f78ab9daf196f6fe
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de fiche tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste. **Afficher comme une personne** en ajoute un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, qui ont chacune leurs propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne sur vos échanges (« Parlez chaque jour · dernier contact hier · prochaine réunion mar. 27 oct. »). Le dernier contact est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date s’affiche. Survolez-la pour voir la date exacte. Viennent ensuite :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Sa **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, son type de contact, Travail ou Perso, et votre Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres plateformes où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**), ainsi que sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle qui apparaît en copie avec son adresse personnelle. C’est aussi le cas si une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le problème persiste, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine les reformule quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour ; sous quelques heures si un sujet avec cette personne évolue, par exemple en cas de nouvelle échéance ou de retrait d’une demande.

Les lignes trop vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source. Les messages d’une même journée sont regroupés sous une date et accompagnés de leur nombre. Touchez la date pour les ouvrir.

Utilisez **Modifier** pour le reformuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, que vous pouvez **L’utiliser** ou **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion utilisent ce résumé, uniquement les lignes liées au côté de la tâche concernée, Travail ou Perso. Il reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Chaque réunion indique ses participants, chacun une seule fois. Une réunion avec des notes ou une transcription porte le libellé **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous sont réservées : le Graph de l’équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, **Équipe** au-dessus de la chronologie affiche les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre dans le chat lui-même, depuis la chronologie, la recherche ou la boîte de réception, avec le champ de saisie en bas. Une réponse à un chat est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres plateformes. Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec **Répondre**, **Répondre à tous** et **Transférer** sous le dernier message. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Un long fil d’e-mails s’ouvre avec le dernier message en haut et affiche le premier et le dernier message. Cliquez sur **messages précédents** entre les deux pour voir les autres.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour afficher **Infos sur la conversation** : les personnes concernées, leur numéro ou leur adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. En dessous se trouvent les tâches associées (**Afficher les tâches terminées** pour les tâches terminées), les photos, fichiers et liens partagés dans les messages, les personnes concernées et chaque organisation associée dans le Graph, avec ses domaines.

Chaque élément ouvre sa propre page. Revenez à la conversation avec le bouton Retour. Le nom d’un expéditeur dans un fil d’e-mails ouvre aussi sa page. Les personnes que le Graph ne connaît pas encore apparaissent sans lien.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche le groupe en haut, pas la photo d’un seul membre. Les infos indiquent toutes les personnes qui ont écrit dans le groupe. La photo de l’expéditeur, ou ses initiales, apparaît sur chaque message.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Utilisez les flèches Haut et Bas pour passer d’une conversation à l’autre.

Un chat s’affiche comme dans une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne, l’icône de l’application, son nom et l’application en dessous. La conversation occupe l’écran, le message le plus récent étant en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail s’affiche comme dans une application de messagerie. L’objet apparaît en haut et le fil est affiché en premier pour que vous puissiez le lire. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** sous le fil pour rédiger votre message. Utilisez la flèche à côté de **À** pour ajouter des destinataires en copie ou en copie cachée. Supprimez une personne avec son × ou saisissez une adresse pour l’ajouter. Votre signature apparaît sous votre texte, et l’e-mail auquel vous répondez est cité en dessous, comme dans les applications de messagerie. Appuyez sur **•••** pour l’afficher.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou dans la barre d’outils d’un e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’efface lorsque vous écrivez. Les fichiers sont envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le retirer. WhatsApp accepte un fichier par message. Votre texte s’affiche en dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à une autre personne. Il est envoyé comme un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Retirez une pièce jointe avec son ×.

Appuyez sur l’icône d’étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Le menu **⋮** en haut à droite propose **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, il est conservé pour la prochaine fois. Il apparaît dans l’activité comme n’importe quel message envoyé. S’il ne peut pas être envoyé, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement quand The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

Utilisez **Nouvelle personne** en haut de la liste Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez un nom, puis une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans message. Son premier message lui est ensuite associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, ainsi que son type, Travail ou Perso. Le champ **Notes** vous permet d’ajouter tout ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** garde les modifications. **Annuler** les abandonne.

Vos modifications sont conservées, même lorsque ses informations sont recherchées à nouveau, et après une **Fusionner** ou une **Annuler**. Videz un champ pour réutiliser la valeur trouvée automatiquement. Si vous videz le nom, celui qui figure dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus : choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou **Retirer la photo**. La photo reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient n’en être qu’une, leur page vous demande s’il s’agit de la même personne et le haut de la liste Personnes indique le nombre de doublons possibles. **Vérifier** affiche les fiches sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse apparaît momentanément sur les deux fiches, puis elles disparaissent de la liste. La liste disparaît quand il n’y a plus de question.

Une personne dont l’adresse ressemble seulement à celle d’une personne que vous connaissez, par exemple acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à fusionner des personnes de domaines différents, car n’importe qui peut saisir ce nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, par exemple des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Quand seul le prénom correspond entre deux domaines différents, par exemple « Sam » et « Sam Lee », la fusion est proposée uniquement si le numéro de téléphone ou le profil LinkedIn est le même.

Quand seul le prénom correspond entre une personne présente dans une réunion créée à partir d’un chat, ou que l’adresse est celle d’une personne que vous connaissiez déjà et que seule la personne dans le chat indique qu’elle lui appartient, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils sont signalés pour vérification.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. Utilisez **Annuler** juste après pour toutes les séparer à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis sélectionnez **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne fusionnée indique la raison sous **Associée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et tout ce que votre Machine sait à son sujet sont supprimés : sa fiche, ses adresses, les informations trouvées automatiquement, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom est retiré. Elle ne sera pas ajoutée à nouveau, même après une importation ou la création d’une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mails non distribués

Quand un e-mail envoyé à une personne n’est pas distribué, son adresse porte la mention **Non distribué**, avec la date. Une autre de ses adresses apparaît en premier. Si une autre adresse est connue, les nouveaux brouillons ne sont jamais envoyés à celle-ci. Si c’est sa seule adresse, une alerte s’affiche avant l’envoi, mais vous pouvez quand même envoyer l’e-mail.

Une adresse est considérée comme non valide lorsque le serveur de messagerie indique qu’elle n’existe pas ou après 3 échecs temporaires sur une semaine. Le statut est effacé quand la personne écrit à nouveau depuis cette adresse ou qu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse d’entreprise obtiennent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne transmet que leur nom et le domaine de leur entreprise. Pour trouver une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce paramètre désactive également la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêts pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve des informations, la page affiche aussi sa présentation, la date depuis laquelle la personne occupe son poste actuel et ses deux postes précédents. Les préparations les consultent également. La présentation n’est utilisée que si la personne n’a pas de biographie.

Vos connexions sont complétées à partir des informations déjà consultées : poste, téléphone et fuseau horaire depuis Slack ; biographie et lieu depuis X ; titre et photo depuis LinkedIn ; postes depuis Google Contacts et Salesflare ; et photo d’un contact depuis Salesflare si Salesflare en conserve une. Survolez la ligne sous son nom pour voir d’où viennent ces informations.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées via la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Rien ne leur est envoyé. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas, lorsque vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours associés à vous et jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne en utilisant l’une de vos adresses, **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La section À propos de vous répertorie vos adresses et leur source. Vous pouvez les modifier dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que cette personne représente pour vous

Les rôles que votre Machine repère dans vos messages apparaissent sur la page de la personne, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Dire qu’on est votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, par exemple vos propres messages ou réunions avec cette personne. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, tout comme **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos corrections.

## Ce qu’elle sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. Utilisez **Ajouter** pour en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Ne concerne pas** cette personne la redevient une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, repliées juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie les changements ou les informations que votre Machine a appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** cette personne, ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes s’affichent. **Afficher plus** donne accès aux autres.

Une personne dont votre Machine a mis à jour la fiche aujourd’hui est signalée par un petit point dans la liste Personnes. Le haut de la liste indique aussi **4 personnes mises à jour aujourd’hui**. Voir [Le Graph](graph.md).

## Tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à son sujet.
