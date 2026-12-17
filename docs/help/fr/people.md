---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: cb95b832ecb1b1a3
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de contact tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, en dessous de la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, mais chacune a ses propres filtres : voir [Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

Utilisez **‹ Boîte de réception** pour revenir à la conversation depuis laquelle vous avez ouvert la page. Sinon, **‹ Personnes** mène à la liste des personnes. Le même lien apparaît sur ordinateur et sur téléphone.

La page commence par sa photo, son nom, son titre, son organisation et sa ville, puis une ligne sur vos échanges (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Survolez-la pour voir la date exacte. Viennent ensuite :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier**. Son **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Graph](graph.md#birthday).
- **Avec vous** : son rôle auprès de vous, contact Travail ou Perso, ainsi que votre famille ou votre Fleet, avec **Voir dans Fleet**.
- **Network** (sous **Avec vous**) : si aucune Machine n’est trouvée, **Inviter sur The Machine** vous permet de rédiger une invitation. Sur téléphone, le bouton d’invitation se trouve sous le statut.
- **Documents** : les fichiers Google Docs et Word dont la personne est propriétaire ou qu’elle a modifiés en dernier, du plus récent au plus ancien. Voir [Documents](docs.md#on-people-and-projects).
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack, ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, **En cours entre vous** (promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement lorsqu’il est évident qu’il s’agit de la même personne, par exemple une adresse professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé et que son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message réapparaît, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou en quelques heures lorsqu’un sujet évolue, par exemple à l’approche d’une nouvelle échéance ou après le retrait d’une demande.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

La préparation des réunions utilise ce résumé, mais uniquement les lignes du contexte de cette tâche (Travail ou Perso). Il reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation en a une, du plus récent au plus ancien : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique les personnes présentes, chacune une seule fois. Si elle comporte des notes ou une transcription, elle affiche **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies restent personnelles : le Graph de l’équipe n’affiche que les éléments autorisés par vos règles de partage. Sur une page, **Équipe**, au-dessus de la chronologie, ajoute les éléments partagés par vos collègues, avec le nom de la personne qui les a partagés. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre directement, depuis la chronologie, la recherche, la boîte de réception ou une tâche, avec le champ de saisie en bas. Une réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même type.

Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, le dernier message étant déplié, avec **Répondre**, **Répondre à tous** et **Transférer** en dessous. Votre réponse est envoyée dans ce fil, avec les champs **À** et **Objet** préremplis.

Le sujet d’un fil d’e-mails s’affiche en grand en haut et chaque message apparaît sous forme de carte, le plus récent en haut de l’écran. Les anciens messages sont repliés sur une ligne : touchez-en un pour l’ouvrir. Les messages non lus restent ouverts. Un fil long affiche ses premier et dernier messages. Cliquez sur **plus de messages** pour afficher les autres. Touchez **à …** sous le nom de l’expéditeur pour afficher De, À, Cc et la date. Les pièces jointes s’affichent sous forme de cartes à ouvrir ou à télécharger.

Touchez le nom, la photo ou l’espace vide dans l’en-tête d’un chat ou d’un e-mail pour ouvrir **Infos sur la conversation**. Vous pouvez aussi y accéder dans **Plus d’options** (⋮). Sur un écran tactile, seule la commande touchée est brièvement mise en évidence.

Dans la boîte de réception sur grand écran, les infos sur la conversation s’ouvrent à côté de celle-ci. Sur téléphone, elles s’ouvrent sur un écran à part. Faites défiler pour voir les sections suivantes.

Les infos sur la conversation indiquent avec qui vous échangez, son numéro ou son adresse et le canal, ainsi que **Profil** et **Nouvelle tâche**. En dessous figurent ses tâches (**Afficher les tâches terminées**), ses photos, fichiers, liens, personnes et organisations avec leurs domaines.

Les entrées associées à un profil Graph ouvrent leur propre page. Le bouton de retour vous ramène à la conversation et aux infos que vous aviez ouvertes.

Un groupe, un canal ou un e-mail adressé à plusieurs personnes affiche son propre nom en haut (un canal Slack apparaît sous la forme #nom). Les groupes WhatsApp et Telegram affichent leur propre photo si elle est disponible. Les infos sur la conversation indiquent les personnes qui ont écrit, de la plus récente à la plus ancienne, puis les autres membres répertoriés par le service, par nom. Chaque message affiche la photo ou les initiales de son expéditeur.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée, pour l’ouvrir de la même façon. Sur grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Utilisez les flèches haut et bas pour passer d’une conversation à l’autre. Si vous ne pouvez pas répondre, une ligne en bas indique pourquoi.

Dans un [canal Slack ou un message privé de groupe](slack.md#what-it-can-send), écrivez dans le champ pour publier dans la conversation, ou choisissez **Répondre dans le fil** sur un message. Fermez la réponse dans le fil avec **×** pour revenir au canal. Votre message apparaît en bas après avoir appuyé sur **Envoyer**.

Les messages WhatsApp affichent des [coches à côté de l’heure](whatsapp.md#what-it-reads) lorsque leur statut est connu. Les autres applications n’affichent pas ces coches.

Dans la boîte de réception côte à côte, le fil d’e-mails et la réponse sont centrés dans le panneau de conversation. Lorsqu’il y a assez de place pour trois colonnes, **Infos sur la conversation** reste visible à droite et n’apparaît donc pas dans le menu **⋮**. Une conversation ouverte dans sa propre fenêtre affiche toujours **Infos sur la conversation** dans son menu.

Si le seul nom connu vient de la partie d’une adresse e-mail avant le @, la boîte de réception, l’en-tête de la conversation et **Infos sur la conversation** affichent l’adresse complète. Un nom d’affichage provenant de la source ou un nom connu dans le Graph s’affiche toujours comme un nom.

Cliquez sur le nom ou la photo d’un expéditeur au-dessus d’un message de chat, sur un nom dans l’en-tête d’un e-mail ou dans **Infos sur la conversation**, ou sur une mention @ reconnue par The Machine. Si un profil existe, il s’ouvre dans le Graph. Revenez en arrière pour reprendre votre lecture là où vous l’aviez laissée.

Si aucun profil n’existe, le nom ouvre un menu qui affiche l’adresse ou le numéro, si disponible. **Message** ouvre une conversation individuelle existante depuis le même compte, même si elle ne figure pas dans la liste actuelle de la boîte de réception. **Nouvelle tâche** crée une tâche associée à cette personne. Appuyez sur Entrée ou Espace lorsque le nom est sélectionné pour placer le curseur sur la première action. Appuyez sur Échap pour fermer le menu.

Si votre Machine est lente ou redémarre, le nom de la conversation s’affiche immédiatement avec Chargement…, puis **Réessayer** si elle reste inaccessible.

Un chat ressemble à une application de messagerie. En haut figurent la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, les messages les plus récents étant en bas. Faites défiler vers le haut pour voir les anciens messages. Écrivez dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi rond pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur téléphone, la touche Entrée ajoute une ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Les chats restent positionnés sur le message le plus récent pendant le chargement des photos. Si vous lisez d’anciens messages lorsqu’un nouveau arrive, sélectionnez **Nouveaux messages** pour aller en bas.

Sur téléphone, un message s’ouvre sur un écran à part. Touchez la flèche de retour en haut à gauche ou utilisez le bouton de retour de votre téléphone pour revenir à la liste, à l’endroit où vous l’aviez laissée.

Une réponse par e-mail ressemble à celle de Gmail. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** pour rédiger votre message, le curseur étant placé dans le texte. L’icône avant les noms permet de passer de l’une à l’autre de ces trois options. Choisissez **De** si vous avez plusieurs adresses. La flèche à côté de **À** affiche Cci et l’objet. Touchez un nom pour afficher son adresse, ou son × pour le retirer. Votre signature et l’e-mail cité, derrière **•••**, apparaissent sous votre texte.

Sur ordinateur, la réponse s’ouvre sous forme de carte après le dernier message, le fil restant au-dessus, avec votre photo à côté. Les noms tiennent sur une ligne : cliquez dessus pour modifier les champs À, Cc et Cci.

Le menu au début permet de choisir entre Répondre, Répondre à tous et Transférer. Il contient également **Modifier l’objet** et **Ouvrir dans une fenêtre**, qui ouvre la réponse dans toute la fenêtre.

Appuyez sur Ctrl+Entrée ou ⌘Entrée pour envoyer. Échap ferme la carte et conserve votre texte comme brouillon. L’icône de corbeille le supprime, avec la possibilité d’**Annuler** pendant quelques secondes.

Sur téléphone, ou après avoir choisi **Ouvrir dans une fenêtre**, la flèche de retour vous ramène au fil et conserve votre texte comme brouillon à la fin. Pour l’abandonner, choisissez **Abandonner le brouillon** dans ⋮.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou Intercom, ou en haut d’une réponse par e-mail. Sur téléphone, l’appareil photo à côté du trombone prend une photo. Dans un chat, le champ se décale pendant que vous écrivez. Les fichiers peuvent être envoyés par WhatsApp, Intercom et e-mail. Les autres chats n’envoient que du texte. Chaque fichier apparaît au-dessus du champ, avec un × pour le retirer.

WhatsApp accepte un fichier par message, et votre texte s’affiche en dessous. Un e-mail ou une réponse Intercom accepte jusqu’à cinq fichiers et doit contenir du texte.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, pas dans le fil d’origine, avec l’e-mail et ses pièces jointes sous votre texte. Retirez une pièce jointe avec son ×.

Appuyez sur l’étincelle (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé avant que vous appuyiez sur le bouton d’envoi. Le menu **⋮** en haut à droite contient **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il contient aussi **Infos sur la conversation** et **Ouvrir dans**.

Dans la boîte de réception et dans une fenêtre de conversation, **Infos sur la conversation** est signalé par un i entouré. En dehors de la boîte de réception, le menu **⋮** propose aussi **Ouvrir dans la boîte de réception** si la conversation s’y trouve. Le même message s’ouvre alors dans la boîte de réception. Le bouton de retour de votre navigateur vous ramène à la page d’où venait la conversation.

Si vous ouvrez le profil d’une personne depuis cette conversation, le bouton de retour vous ramène à la même conversation et conserve votre position de lecture.

Le bouton affiche **Envoi…** dès que vous appuyez dessus. La conversation reste ouverte et votre message apparaît en bas. Choisissez **Annuler** à côté de **En attente d’envoi** pour [interrompre l’envoi](inbox.md#open-and-reply). En cas d’échec, le message affiche **Non envoyé** : appuyez sur **Réessayer**. Une réponse envoyée reste dans la conversation même avant la synchronisation de l’application elle-même.

Lorsque vous ouvrez la conversation depuis une [tâche](cards.md), la réponse envoyée compte pour cette tâche. Une relance la fait repasser à **En attente des autres**. Une réponse que vous deviez envoyer peut terminer la tâche si elle permet de faire le nécessaire.

Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Si la réponse n’a pas pu être enregistrée après que vous avez changé de conversation, un avis vous indique qu’elle n’a pas été envoyée. Ouvrez la conversation d’origine pour retrouver votre brouillon.

Une réponse envoyée apparaît dans Activité comme tous les messages que vous envoyez. Si **Envoyer plus tard** ou un transfert a été enregistré sans pouvoir être mis en attente, il reste dans une tâche afin que vous puissiez l’envoyer depuis celle-ci.

**Répondre** n’apparaît que lorsque The Machine peut envoyer une réponse. Les réunions, notifications et messages partagés par vos collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, les membres de votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou vos amies (une épouse, un père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais les contacts Perso.

## Ajouter une personne

**Nouvelle personne** en haut de la liste des personnes, ou **+** dans la barre supérieure sur téléphone. Saisissez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne semblable figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche plutôt que d’en créer une autre. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans la liste même si vous n’avez pas encore échangé avec elle. Son premier message permet de l’associer à votre fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, son rôle auprès de vous, ainsi que Travail ou Perso. Le champ **Notes** sert à noter ce que vous souhaitez retenir. Les notes sont conservées après une fusion. **Enregistrer** conserve vos modifications, **Annuler** les abandonne.

Sur ordinateur, si le nom est trop long pour l’en-tête de modification, il se termine par des points de suspension. Survolez-le ou consultez le champ **Nom** pour le voir en entier.

Les champs de modification occupent toute la largeur du contenu de la page. Les lignes de téléphone et d’adresse e-mail laissent de la place pour un bouton de suppression.

Dans **Contact**, le lien LinkedIn affiche son identifiant public, s’il est disponible. Sinon, il indique **Profil LinkedIn**. Les deux ouvrent le profil enregistré.

Vos modifications sont conservées, même lorsque les informations sont de nouveau recherchées, et après **Fusionner** et **Annuler**. Videz un champ pour utiliser à nouveau la valeur trouvée. Si vous effacez le nom, celui qui figure dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour la personne ou choisissez **Retirer la photo**. Avant de l’enregistrer, recadrez-la : faites glisser la photo pour la déplacer dans le cercle et utilisez le curseur, la molette de la souris ou un pincement pour dézoomer jusqu’à ce que toute la photo soit visible. Les grandes photos de téléphone sont automatiquement réduites et remises à l’endroit. **Enregistrer** affiche immédiatement la nouvelle photo partout. Elle reste sur votre Machine.

## Fusionner deux personnes

Si deux personnes sont peut-être la même, leur page vous demande si c’est le cas, et le haut de la liste des personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les associe, avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre choix s’affiche brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il ne reste plus de paire à vérifier.

Une personne dont l’adresse ressemble seulement à une adresse connue, par exemple acme-corp.example et acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom ne suffit jamais à établir une correspondance entre deux domaines, car n’importe qui peut en saisir un. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme les mêmes personnes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée comme correspondant. Ajoutez plutôt vos autres adresses dans Paramètres, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond dans des domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à une réunion créée à partir d’un chat, ou si l’adresse est celle d’une personne que vous connaissiez déjà et que seule la personne dans le chat affirme qu’elle lui appartient, vous devez confirmer. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent à cette adresse. Un contact professionnel extérieur à votre entreprise et un chat personnel qui n’ont qu’un nom en commun ne sont pas associés automatiquement : ils vous sont proposés pour vérification.

**Tout fusionner** associe toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare toutes à nouveau, juste après la fusion.

Pour associer vous-même deux personnes, ouvrez l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses adresses, les détails recherchés, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée de nouveau, même par une importation ou une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## Adresse rejetée

Lorsqu’un e-mail envoyé à une personne est rejeté, son adresse porte la mention **Rejetée** avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse lorsqu’une autre est connue. Si c’est sa seule adresse, une alerte s’affiche dans la fenêtre d’envoi, mais vous pouvez tout de même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas, ou après 3 échecs temporaires sur une semaine. La mention disparaît lorsque la personne vous écrit à nouveau depuis cette adresse ou qu’un e-mail envoyé à celle-ci est distribué.

## Poste et photo

Les personnes qui ont une adresse professionnelle obtiennent un titre, une photo, un profil LinkedIn et une ville, recherchés comme pour les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations sur une personne, sa page affiche aussi sa présentation, la date à laquelle elle a commencé son poste actuel et ses deux postes précédents. Les préparations les utilisent également, mais n’incluent la présentation que si la personne n’a pas sa propre biographie.

Vos contacts s’enrichissent aussi d’informations qu’ils ont déjà lues : un titre, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et une ville depuis X, un titre et une photo depuis LinkedIn, des titres de poste depuis Google Contacts et Salesflare, ainsi que la photo d’un contact depuis Salesflare lorsque ce service en conserve une. Survolez la ligne sous son nom pour voir d’où viennent les informations.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les titres et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram des personnes sont récupérées par la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 recherches par jour pour chaque service, uniquement pour les personnes déjà dans votre Graph. Les groupes WhatsApp partagent cette limite quotidienne. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Les photos restent sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou retirées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours les vôtres et ne correspondent jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Lors d’une importation, votre propre ligne est ignorée.

À propos de vous répertorie vos adresses et leur provenance. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Votre rôle auprès d’une personne

Les rôles que votre Machine lit dans vos messages s’affichent sur la page de la personne, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec elle. Rien ne dépend de votre confirmation. Une erreur ? **Modifier** sur sa page permet de la corriger, tout comme **⋯** sur la ligne correspondante dans **Modifications récentes**. Votre Machine apprend de vos modifications.

## Ce qu’elle sait d’une personne

Les informations sur une personne figurent sur sa page, sous **Informations connues**. Apprentissage regroupe les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information possède un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas** cette personne la redevient une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a changé ou appris à son sujet : un rôle, son lieu de travail, un lien entre deux personnes, une information ou l’avancement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** cette personne, ou **Annuler** pour rétablir l’emplacement précédent d’un projet. Trois lignes sont affichées. **Afficher plus** donne accès aux autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste des personnes. **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Graph](graph.md).

## Une tâche à propos d’une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet crée une tâche à leur sujet.
