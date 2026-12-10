---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 04e7f82c1b2878d1
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et de vos réunions. Les newsletters, reçus et autres envois ne créent pas de personne tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, au bas de la liste. **Afficher comme une personne** en ajoute une. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, et chacune a ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et son lieu, puis une ligne sur vos échanges ("Vous vous parlez tous les jours · dernier contact hier · prochaine réunion mar. 27 oct."). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date s’affiche. Survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, contact Travail ou Perso, et votre Fleet Famille ou Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres services où vous échangez avec elle. **Slack** l’ouvre dans Slack, ou ouvre votre discussion Slack la plus récente avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (dans les deux sens, avec **Marquer comme fait** et **Abandonner**), ainsi que sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement lorsqu’il est clair qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous discutez réserve un appel depuis le lien que vous lui avez envoyé dans le chat, et que son entreprise ou son nom de famille correspond.

Si le message **Impossible de charger cette page.** s’affiche, touchez **Réessayer**. S’il continue de s’afficher, utilisez **Un problème ?** au bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne : ce qui a été décidé, demandé, planifié ou promis, avec le nom de chaque personne. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous échangez vraiment, et vérifie chaque ligne au préalable. En général, une fois par jour. En quelques heures si un sujet avec cette personne évolue, par exemple si une nouvelle échéance est fixée ou si une demande est retirée.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une seule date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. Lorsqu’il y a du nouveau, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion utilisent ce résumé, mais uniquement les lignes correspondant au contexte de la tâche, Travail ou Perso. Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation a sa chronologie, de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une seule source à la fois. **Afficher plus** charge les éléments plus anciens.

Les prochaines réunions apparaissent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Celles qui ont des notes ou une transcription affichent **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues. Chaque élément indique sa source. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie au bas de l’écran. Votre réponse est envoyée dans le chat correspondant sur LinkedIn, WhatsApp, Slack et les autres services.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec le dernier message ouvert. Les options **Répondre**, **Répondre à tous** et **Transférer** se trouvent en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Dans un fil d’e-mails, l’objet s’affiche en grand en haut et chaque message sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont réduits à une ligne. Touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Dans un long fil, le premier et le dernier message sont affichés. Cliquez sur **plus de messages** pour voir les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher les champs De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes que vous pouvez ouvrir ou télécharger.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour ouvrir **Infos sur la conversation** : avec qui vous échangez, son numéro ou son adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. En dessous se trouvent ses tâches (**Afficher les tâches terminées** pour les tâches terminées), les photos, fichiers et liens partagés dans ses messages, les personnes associées et toutes les organisations que le Graph leur associe, avec leurs domaines.

Chaque personne ou organisation s’ouvre sur sa propre page. Le bouton Retour vous ramène aux infos sur la conversation, à l’endroit où vous les avez quittées, puis à la conversation. Cliquez sur le nom d’un expéditeur dans un fil d’e-mails pour ouvrir sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Un groupe, un canal ou un e-mail envoyé à plusieurs personnes affiche son propre nom en haut (un canal Slack sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo lorsqu’elle est disponible. Les infos sur la conversation listent les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres recensés par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée lorsqu’elle est sélectionnée, pour l’ouvrir de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre. Une conversation à laquelle vous ne pouvez pas répondre depuis ici s’ouvre également pour que vous puissiez la lire. Une ligne au bas de l’écran indique pourquoi : par exemple, votre propre publication dans un canal Slack, car les réponses envoyées ici ne peuvent être adressées qu’à une seule personne.

Si le seul nom vient de la partie d’une adresse e-mail qui précède le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage fourni par la source ou un nom connu dans le Graph s’affiche tout de même comme un nom.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche tout de suite avec « Chargement… », puis **Réessayer** si elle est inaccessible.

Un chat ressemble à celui d’une application de messagerie. En haut se trouvent la photo ou les initiales de la personne, l’icône de l’application, son nom et le nom de l’application en dessous. La conversation remplit l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour consulter les anciens messages. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée ajoute une nouvelle ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent sur le message le plus récent pendant le chargement des photos. Si vous consultez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour revenir en bas.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste où vous l’aviez laissée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour écrire. Le curseur se trouve dans le champ de texte. L’icône devant les noms permet de passer d’une option à l’autre. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche les champs Cci et Objet. Touchez un nom pour afficher son adresse, ou touchez son × pour le supprimer. Votre signature et l’e-mail cité, derrière **•••**, s’affichent sous votre texte.

Sur un ordinateur, la réponse s’ouvre sous forme de carte sous le dernier message. Le fil reste au-dessus et votre photo s’affiche à côté. Les noms tiennent sur une ligne. Cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de passer de Répondre à Répondre à tous ou Transférer. Il contient aussi **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et enregistre votre texte comme brouillon. L’icône de corbeille le supprime, avec **Annuler** pendant quelques secondes.

Sur un téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin du fil. Pour l’abandonner, choisissez **Abandonner le brouillon** sous ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou en haut d’une réponse par e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il s’écarte lorsque vous écrivez. Les fichiers sont envoyés par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le retirer. WhatsApp permet d’envoyer un seul fichier par message, et votre texte s’affiche en dessous. Vous pouvez joindre jusqu’à cinq fichiers à un e-mail.

Appuyez sur **Transférer** sous un fil d’e-mails pour l’envoyer à quelqu’un d’autre. Il est envoyé comme un nouvel e-mail, pas dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Touchez le × d’une pièce jointe pour la retirer.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pouvez modifier. Rien n’est envoyé avant que vous n’appuyiez sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Après l’envoi, la conversation reste ouverte et votre message s’affiche tout de suite en bas, avec la mention « Envoi en cours… » jusqu’à son envoi. S’il ne part pas, la mention **Non envoyé** s’affiche. Appuyez sur **Réessayer** pour le renvoyer. Il reste dans la conversation lorsque vous l’ouvrez plus tard, avant même que l’application ne l’ait synchronisé.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il s’affiche dans Activité comme tous les messages que vous envoyez. Si l’envoi différé ou le transfert ne peut pas être configuré, le message reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues ne proposent pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** listent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de la famille ou des amis pour vous (votre épouse, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

Choisissez **Nouvelle personne** en haut de la page Personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez son nom, ainsi que son adresse e-mail et son organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans votre Graph, même sans messages. Son premier message sera associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, ainsi que son classement Travail ou Perso. Le champ **Notes** sert à noter ce que vous voulez retenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les changements. **Annuler** rétablit la version précédente.

Vos modifications sont conservées, même lorsque ses informations sont recherchées à nouveau, et après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui qui figure dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou **Retirer la photo**. Avant l’enregistrement, recadrez-la : faites-la glisser pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou un pincement pour zoomer jusqu’à ce que la photo entière soit visible. Les grandes photos prises avec un téléphone sont réduites et remises à l’endroit automatiquement. **Enregistrer** affiche la nouvelle photo partout immédiatement. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient être la même, leur page vous demande si c’est le cas. En haut de la page Personnes, le nombre de doublons possibles s’affiche. **Vérifier** les ouvre sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre choix s’affiche brièvement pour la paire, puis elle disparaît de la liste. La liste disparaît lorsqu’il n’y a plus de paire à vérifier.

Une personne dont l’adresse ressemble à une adresse connue, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour fusionner des personnes de deux domaines différents, car n’importe qui peut utiliser ce nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans Paramètres, sous [Vos adresses](settings.md#your-addresses).

Lorsque seul un prénom correspond entre deux domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul un prénom correspond à celui d’une personne dans une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que la personne dans le chat est la seule à dire qu’elle est à elle, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent par son intermédiaire. Un contact professionnel extérieur à votre entreprise et un contact perso avec un nom en commun ne sont pas associés automatiquement. Ils sont proposés pour vérification.

**Tout fusionner** regroupe toutes les paires de la liste d’un coup, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare toutes à nouveau.

Pour fusionner deux personnes vous-même, ouvrez l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée depuis**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les détails recherchés, les messages échangés uniquement entre vous deux et les notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris lors d’un import ou dans une tâche d’anniversaire Facebook contenant son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Lorsqu’un e-mail qui lui est destiné n’est pas distribué, son adresse affiche la mention **Non distribué** avec la date, et une autre de ses adresses est affichée en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse lorsqu’une autre adresse est connue. Si c’est sa seule adresse, une alerte s’affiche dans l’écran d’envoi, mais vous pouvez tout de même envoyer le message.

Une adresse est considérée comme non distribuable lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. La mention disparaît lorsque la personne vous écrit à nouveau depuis cette adresse, ou lorsqu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes dont l’adresse est associée à une entreprise ont un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur l’organisation](organization-data.md). Sur une Machine hébergée, la recherche ne récupère que leur nom et le domaine de l’entreprise. Pour obtenir une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation du site Web avant une première réunion et la recherche Web (voir [Prête pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve une personne, sa page affiche aussi sa présentation, depuis quand elle occupe son poste actuel et les deux postes précédents. Les préparatifs de réunion utilisent également ces informations. La présentation n’est utilisée que si la personne n’a pas de biographie.

Vos contacts s’enrichissent aussi des informations qu’ils ont déjà renseignées : poste, téléphone et fuseau horaire depuis Slack, biographie et lieu depuis X, titre et photo depuis LinkedIn, postes depuis Google Contacts et Salesflare, et photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir d’où vient l’information.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées par la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 recherches par jour pour chacun de ces services, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Un import des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’une Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos venant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, correspondent toujours à vous et jamais à une autre personne dans votre Graph. Lorsque vous vous recherchez ou que vous ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et indique d’où vient chacune. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que cette personne représente pour vous

Les rôles que votre Machine repère dans vos messages s’affichent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un poste. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas. Il faut aussi des éléments venant de vous, comme vos propres messages ou réunions avec elle. Rien n’attend votre confirmation. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, tout comme **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne se trouvent sur sa page, sous **Informations connues**. Apprentissage regroupe les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Pas à propos de cette personne** la transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a changé ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, une information ou le changement d’étape d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Lorsqu’une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Pas à propos de cette personne**, ou **Annuler** pour replacer un projet à son étape précédente. Trois lignes s’affichent. **Afficher plus** affiche les autres.

Une personne mise à jour aujourd’hui par votre Machine est signalée par un petit point dans la liste Personnes. La mention **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Le Graph](graph.md).

## Une tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
