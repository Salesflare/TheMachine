---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous échangez : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: b01faf8b8c158399
---
Toutes les personnes avec qui vous échangez, des plus proches aux moins proches, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de personne tant que vous ne répondez pas. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste : l’option Afficher comme une personne permet d’en ajouter une. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : consultez [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est rattachée à son organisation, pas à une personne, même si vous lui écrivez.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu de résidence, puis une ligne sur vos échanges (« Vous échangez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). La date du dernier contact s’affiche sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date s’affiche. Survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : consultez [Le Graph](graph.md#birthday).
- **Avec vous** : ce que cette personne représente pour vous, son type de contact, Travail ou Perso, et votre Fleet Famille ou Fleet Travail, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre sa page dans Slack, ou votre dernière conversation Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les conversations d’une personne sont automatiquement associées quand il est clair qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel via le lien que vous lui avez envoyé, et que le nom de son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message persiste, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne : ce qui a été décidé, demandé, prévu ou promis, avec le nom de toutes les personnes concernées. The Machine le réécrit en cas de nouveauté, uniquement pour les personnes avec qui vous échangez vraiment, et vérifie chaque ligne au préalable. En général, une fois par jour ; en quelques heures si un sujet la concernant évolue, par exemple une nouvelle échéance ou une demande retirée.

Les lignes trop vagues sont ignorées. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparations de réunion l’utilisent, mais uniquement les lignes du côté correspondant à la tâche, Travail ou Perso. Le résumé reste sur votre Machine : votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation en a une, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), conversations WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les prochaines réunions apparaissent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Les réunions avec des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les consulter.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la chronologie ajoute les informations partagées par vos collègues, avec le nom de la personne qui les a partagées. **Les miens** affiche uniquement les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Une conversation à laquelle vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche ou la boîte de réception, avec le champ de réponse en bas. Une réponse à une conversation est envoyée dans cette même conversation sur LinkedIn, WhatsApp, Slack et les autres services du même type. Un e-mail auquel vous pouvez répondre s’ouvre dans le fil correspondant. Les options **Répondre** et **Répondre à tous** se trouvent sous le dernier message. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** remplis.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée quand elle est sélectionnée, pour l’ouvrir de la même manière.

Une conversation s’affiche comme dans une appli de messagerie. En haut, vous voyez la photo ou les initiales de la personne, avec l’icône de l’appli, son nom et le nom de l’appli en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne, et le clavier s’ouvre uniquement quand vous touchez le champ.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour du téléphone, pour revenir à la liste où vous étiez.

Une réponse par e-mail s’affiche comme dans une appli de messagerie. L’objet apparaît en haut, puis le fil pour que vous puissiez le lire. Appuyez sur **Répondre** ou **Répondre à tous** sous le fil pour écrire. Utilisez la flèche à côté de **À** pour afficher les champs Cc et Cci. Supprimez une personne avec son ×, ou saisissez une adresse pour l’ajouter. Votre signature apparaît sous votre texte, puis l’e-mail auquel vous répondez est cité, comme dans les applis de messagerie. Appuyez sur **•••** pour l’afficher.

Appuyez sur l’icône étincelle (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pourrez modifier. Rien n’est envoyé avant que vous appuyiez sur Envoyer. Le menu **⋮** en haut à droite contient **Ouvrir dans** l’appli (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour les messages auxquels vous ne pouvez pas répondre, il contient aussi **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il s’affiche dans Activité comme les autres messages que vous envoyez. Si le message ne peut pas être envoyé, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement quand The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues ne permettent pas d’y répondre.

## Travail et Perso

Les onglets **Travail** et **Perso** affichent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou vos amies (votre épouse, votre père, par exemple), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

**Nouvelle personne**, en haut de la liste Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez un nom, puis une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire se trouve déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez est conservée, même si vous n’avez pas encore échangé de messages avec elle. Son premier message lui est associé.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu de résidence, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, ainsi que son type, Travail ou Perso. Le champ **Notes** vous permet d’ajouter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve vos modifications. **Annuler** rétablit la version précédente.

Vos modifications sont conservées, même lorsque les informations de la personne sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui qui apparaît dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux fiches pourraient correspondre à la même personne, l’une de leurs pages vous demande si c’est bien le cas. En haut de la liste Personnes, un compteur indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus rien à vérifier.

Une personne dont l’adresse ressemble simplement à celle d’un contact connu, comme acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux personnes de domaines différents, car n’importe qui peut le saisir. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond pour des personnes de domaines différents, comme « Sam » et « Sam Lee », elles ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond entre une réunion créée depuis une conversation, ou si l’adresse appartient à quelqu’un que vous connaissiez déjà et que seule la personne dans la conversation affirme que c’est son adresse, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et une conversation personnelle qui n’ont qu’un nom en commun ne sont pas associés automatiquement : ils apparaissent comme une question à vérifier.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et toutes les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même par un import ou par une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## Échec de distribution

Quand un e-mail envoyé à une personne n’est pas distribué, son adresse affiche **Échec de distribution** avec la date, et une autre de ses adresses s’affiche en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. S’il s’agit de sa seule adresse, une alerte apparaît au moment de l’envoi, mais vous pouvez quand même envoyer le message.

L’échec est enregistré quand le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. Il est effacé quand la personne vous écrit à nouveau depuis cette adresse, ou quand un e-mail envoyé à cette adresse est distribué.

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne reçoit que leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit un hachage de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation du site Web avant une première réunion, ainsi que la recherche sur le Web (consultez [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Quand la recherche trouve des informations sur une personne, sa page affiche aussi sa présentation, depuis quand elle occupe son poste actuel et les deux postes qu’elle a occupés avant. Les préparations de réunion les utilisent aussi, mais n’affichent la présentation que si la personne n’a pas sa propre biographie.

Vos connexions se complètent grâce aux informations déjà consultées : poste, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre professionnel et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont importées via la synchronisation WhatsApp et la connexion à vos conversations Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Aucun message ne leur est envoyé. Un import d’anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas, lorsque vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’une Fleet Travail, une petite copie de la photo professionnelle est jointe à la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours les vôtres et ne correspondent jamais à une autre personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Les imports ignorent votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Consultez [Partager un contact](share-contact.md).

## Ce que vous représentez pour cette personne

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne se dise votre comptable ou votre cliente ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur la ligne correspondante dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce que votre Machine sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas cette personne** redevient une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à leur sujet : un rôle, le lieu où une personne travaille, le lien entre deux personnes, une information ou un changement de projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas cette personne**, ou **Annuler** pour rétablir la position précédente d’un projet. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste Personnes. Le message **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Consultez [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
