---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 396d8f1f0ae73f3f
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de contact tant que vous ne répondez pas. Ils se trouvent sous Expéditeurs masqués, sous la liste. **Afficher comme une personne** en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, mais chaque liste a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu de résidence, puis une ligne qui résume vos échanges (« Vous parlez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : la relation avec cette personne, son statut de contact Travail ou Perso et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres plateformes où vous échangez avec elle. **Slack** ouvre son profil Slack ou votre dernier fil Slack avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est évident qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle mise en copie de son adresse personnelle. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message reste affiché, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine les reformule quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne avant de l’afficher. En général, une fois par jour ; sous quelques heures lorsqu’un sujet la concernant change, par exemple une nouvelle échéance ou le retrait d’une demande.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui redonne la main.

Les préparations de réunion s’en servent aussi, mais uniquement avec les lignes correspondant au contexte de la tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Si elle comporte des notes ou une transcription, **Notes** ou **Transcription** s’affiche. Cliquez dessus pour les lire.

Vos chronologies vous sont réservées : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre sous forme de conversation, depuis la chronologie, la recherche, la boîte de réception ou une tâche. Le champ de saisie se trouve en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres plateformes.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message ouvert, avec **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** remplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut, et chaque message apparaît sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans les longs fils, le premier et le dernier message sont affichés. Cliquez sur **messages précédents** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes apparaissent sous forme de cartes à ouvrir ou à télécharger.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour afficher **Infos sur la conversation** : les personnes concernées, leur numéro ou adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. En dessous se trouvent les tâches associées (**Afficher les tâches terminées** pour les tâches terminées), les photos, fichiers et liens partagés dans les messages, les personnes concernées et toutes les organisations associées par le Graph, avec leurs domaines.

Chaque élément ouvre sa propre page. Le bouton Retour vous ramène aux infos de la conversation, à l’endroit où vous vous trouviez, puis à la conversation. Le nom d’un expéditeur dans un fil d’e-mails ouvre aussi sa page. Les personnes que le Graph ne connaît pas encore apparaissent sans lien.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche le groupe en haut, sous son propre nom (un canal Slack sous la forme #nom), et non le nom ou la photo de la personne qui a écrit en dernier. Un groupe Telegram affiche sa propre photo à cet endroit. Ses infos répertorient les personnes qui y ont écrit, de la plus récente à la plus ancienne, puis les autres membres de WhatsApp, Telegram ou Slack, par nom. Chaque message affiche la photo de son expéditeur ou ses initiales.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée lorsqu’elle est sélectionnée, pour l’ouvrir de la même manière. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches haut et bas permettent de passer d’une conversation à l’autre. Une conversation à laquelle vous ne pouvez pas répondre depuis ici s’ouvre aussi, en lecture seule, avec une explication en bas : par exemple, votre propre publication dans un canal Slack, car les réponses envoyées ici ne peuvent être adressées qu’à une seule personne.

Un chat ressemble à une application de chat. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une ligne et le clavier ne s’ouvre que lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste, là où vous l’aviez laissée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire, le curseur étant placé dans votre texte. L’icône devant les noms permet de passer de l’une à l’autre de ces options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour voir son adresse, ou son × pour le supprimer. Votre signature et l’e-mail cité, accessibles derrière **•••**, apparaissent sous votre texte.

La flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin. Pour le supprimer, choisissez **Abandonner le brouillon** dans le menu ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’efface pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le supprimer. WhatsApp accepte un fichier par message, et votre texte est ajouté en dessous. Les e-mails acceptent jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il part dans un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’icône étincelle (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pouvez modifier. Rien n’est envoyé avant que vous appuyiez sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour les messages auxquels vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il apparaît dans l’activité comme n’importe quel message envoyé. S’il ne peut pas être envoyé, il attend dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par des collègues n’en disposent pas.

## Travail et perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes de votre famille ou vos amis (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

Utilisez **Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez un nom, et une adresse e-mail et une organisation si vous les connaissez. Si une personne correspondante figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans la liste, même sans message. Son premier message la relie aux autres informations la concernant.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu de résidence, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, votre relation avec elle et son statut Travail ou Perso. Le champ **Notes** permet d’ajouter ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les changements. **Annuler** les abandonne.

Vos modifications sont conservées même si ses informations sont recherchées à nouveau, ainsi qu’après une **Fusionner** et une **Annuler**. Videz un champ pour réutiliser la valeur recherchée. Si vous videz le champ du nom, celui indiqué dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus. Choisissez **Importer une photo**, une photo trouvée pour cette personne ou **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites-la glisser pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou le pincement pour la dézoomer jusqu’à ce que la photo entière tienne dans le cadre. Les grandes photos prises avec un téléphone sont réduites automatiquement et remises à l’endroit. **Enregistrer** affiche la nouvelle photo partout à la fois. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux fiches pourraient concerner la même personne, leur page vous demande s’il s’agit de la même personne et la page Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse s’affiche un instant sur les deux fiches, puis elles quittent la liste. La liste disparaît lorsqu’il n’y a plus de rapprochements à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’une personne connue, comme acme-corp.example par rapport à acmecorp.example, ne sera jamais proposée comme étant la même. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour fusionner des personnes de deux domaines différents, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui ne vous appartient pas ne vous sera jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond entre deux domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond entre une personne rencontrée lors d’une réunion organisée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est à elle, vous devez confirmer. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent pour écrire. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement. Ils apparaissent comme une question à vérifier.

**Tout fusionner** fusionne tous les groupes de la liste en une fois, sauf ceux que vous avez marqués **Pas la même**. **Annuler** permet de tout séparer à nouveau juste après.

Pour fusionner deux personnes vous-même, ouvrez l’une de leurs pages, puis sélectionnez **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour séparer les fiches à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les informations recherchées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même à la suite d’un import ou d’une tâche d’anniversaire Facebook comportant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse est marquée **Rejeté** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre adresse est connue. Si c’est sa seule adresse, une alerte s’affiche avant l’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. Le statut est effacé lorsque la personne vous écrit à nouveau depuis cette adresse ou lorsqu’un e-mail lui est envoyé avec succès.

## Poste et photo

Pour les personnes qui ont une adresse professionnelle, le poste, la photo, le profil LinkedIn et la ville sont recherchés comme les [informations sur l’organisation](organization-data.md). Sur une Machine hébergée, la recherche ne reçoit que son nom et le domaine de son entreprise. Pour la photo, Gravatar reçoit une empreinte de son adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation des sites Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque les informations de la personne sont trouvées, sa page affiche aussi sa présentation, depuis quand elle occupe son poste actuel et ses deux postes précédents. Les préparations les consultent également, mais n’utilisent la présentation que si la personne n’a pas de biographie.

Vos connexions sont enrichies par les informations qu’elles ont déjà consultées : poste, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées grâce à la synchronisation WhatsApp et à la connexion aux chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Aucun message ne leur est envoyé. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Toutes ces photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’une Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos adresses et numéros, y compris les alias, sont toujours associés à vous et jamais à une autre personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre relation avec cette personne

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page sous **Pour vous**, avec uniquement les mots qui indiquent ce rôle, comme un poste. Il ne suffit pas qu’une personne dise qu’elle est votre comptable ou votre client : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec elle. Votre confirmation n’est pas nécessaire. Une erreur ? **Modifier** sur sa page permet de la corriger. Vous pouvez aussi utiliser **⋯** sur sa ligne dans **Modifications récentes**. Votre Machine apprend de vos modifications.

## Ce que votre Machine sait d’une personne

Les faits concernant une personne apparaissent sur sa page, sous **Connus à propos de**, et Apprentissages conserve les faits généraux. **Ajouter** permet d’enregistrer un fait de plus avec vos propres mots. Chaque fait dispose d’un menu :

- **Modifier** permet de le modifier directement.
- **Ne concerne pas** cette personne en fait à nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** le supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou le changement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, utilisez **⋯** pour la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** cette personne ou **Annuler** pour rétablir l’emplacement précédent d’un projet. Trois lignes sont affichées. **Afficher plus** affiche les autres.

Une personne mise à jour aujourd’hui par votre Machine est marquée d’un petit point dans la liste Personnes. Le haut de la liste indique aussi **4 personnes mises à jour aujourd’hui**. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, permet de créer une tâche à son sujet.
