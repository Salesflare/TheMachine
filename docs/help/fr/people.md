---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer une personne.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 73bc8ee4eb32d589
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne créent pas de personne tant que vous n’avez pas répondu. Ils se trouvent sous Expéditeurs masqués, au bas de la liste : **Afficher comme une personne** en ajoute une. Les champs, tags et importations fonctionnent de la même façon dans les trois listes, chacune avec ses propres filtres : consultez [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, pas à une personne, même après que vous lui avez écrit.

## Page d’une personne

En haut de la page figurent sa photo, son nom, son poste, son organisation et son lieu, puis une ligne indiquant comment vous êtes en contact (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par des mentions comme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour les contacts plus anciens, une date s’affiche. Survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Sa **Anniversaire** s’affiche aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : consultez [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, son type de contact Travail ou Perso, et votre Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle participe, les **En cours entre vous** (les promesses de part et d’autre, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et chats d’une personne sont associés automatiquement lorsqu’il est évident qu’ils correspondent à la même personne, par exemple une adresse professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé dans le chat, et que son entreprise ou son nom de famille correspond.

Si une page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche encore, sélectionnez **Un problème ?** au bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine le réécrit lorsqu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou dans les quelques heures qui suivent un changement important, comme une nouvelle échéance ou une demande retirée.

Les lignes vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour qu’il vous ressemble. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec les options **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui redonne la main.

La préparation des réunions l’utilise, mais seulement les lignes concernant le volet de la tâche (Travail ou Perso). Le résumé reste sur votre Machine. Votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne ou d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir s’affichent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres réunions. Une réunion indique qui y a participé, chaque personne n’apparaissant qu’une fois. Celles qui ont des notes ou une transcription portent la mention **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe** au-dessus de la chronologie ajoute les éléments partagés par vos collègues, en indiquant leur source. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre comme chat, depuis la chronologie, la recherche ou la boîte de réception, avec le champ de saisie en bas. Votre réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services du même type. Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec **Répondre**, **Répondre à tous** et **Transférer** sous le dernier message. Votre réponse est ajoutée au fil, et les champs **À** et **Objet** sont préremplis.

Un long fil d’e-mails s’ouvre avec le message le plus récent en haut et affiche le premier et le dernier message. Cliquez sur **messages précédents** entre les deux pour afficher le reste.

Touchez le haut d’un chat ou d’un e-mail, comme dans WhatsApp, pour afficher les **Infos sur la conversation** : les personnes concernées, leur numéro ou adresse et le canal, leur **Profil** et l’option **Nouvelle tâche**. En dessous, vous trouverez ses tâches (**Afficher les tâches terminées** pour les tâches terminées), les photos, fichiers et liens partagés dans les messages, les personnes concernées et toutes les organisations associées dans le Graph, avec leurs domaines.

Chaque élément ouvre sa propre page. Le bouton Retour vous ramène aux Infos sur la conversation, à l’endroit où vous les avez laissées, puis à la conversation. Le nom de l’expéditeur dans un fil d’e-mails ouvre aussi sa page. Les personnes que le Graph ne connaît pas encore s’affichent sans lien.

Pour un groupe, un canal ou un e-mail envoyé à plusieurs personnes, le groupe s’affiche en haut, et non la photo d’un de ses membres. Un groupe Telegram affiche sa propre photo. Les infos du groupe répertorient d’abord, de la plus récente à la plus ancienne, toutes les personnes qui y ont écrit, puis les autres membres WhatsApp, Telegram ou Slack, par nom. Chaque message affiche la photo de son expéditeur ou ses initiales.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée dessus, pour ouvrir la conversation de la même façon. Sur un grand écran, la liste reste à gauche et la conversation s’ouvre à côté. Les flèches Haut et Bas permettent de passer d’une conversation à l’autre.

Un chat ressemble à celui d’une application de messagerie. En haut, vous voyez la photo ou les initiales de la personne avec l’icône de l’application, son nom et le nom de l’application en dessous. La conversation occupe l’écran, avec le message le plus récent en bas. Faites défiler vers le haut pour voir les messages plus anciens. Saisissez votre message dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour l’envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée crée une nouvelle ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail ressemble à celle d’une application de messagerie. L’objet s’affiche en haut et le fil apparaît d’abord, pour vous permettre de le lire. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** sous le fil pour rédiger votre message. Utilisez la flèche à côté de **À** pour ajouter les champs Cc et Cci. Supprimez une personne avec son ×, ou saisissez une adresse pour l’ajouter. Votre signature s’affiche sous votre texte, et l’e-mail auquel vous répondez est cité en dessous, comme dans les applications de messagerie. Appuyez sur **•••** pour l’afficher.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou dans la barre d’outils d’un e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Dans un chat, il se met de côté pendant que vous écrivez. Vous pouvez envoyer des fichiers par WhatsApp et par e-mail. Les autres chats n’envoient que du texte. Chaque fichier s’affiche au-dessus du champ, avec un × pour le supprimer. WhatsApp accepte un fichier par message, et votre texte s’affiche dessous. Un e-mail peut contenir jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Le message est envoyé dans un nouvel e-mail, pas dans le fil d’origine, avec l’e-mail et ses pièces jointes sous votre texte. Supprimez une pièce jointe avec son ×.

Appuyez sur l’étincelle (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Le menu **⋮** en haut à droite propose **Infos sur la conversation**, **Ouvrir dans** l’application (WhatsApp, Gmail et autres) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, il propose aussi **Infos sur la conversation** et **Ouvrir dans**.

Si vous fermez la fenêtre sans envoyer votre message, il est conservé pour la prochaine fois. Il apparaît dans Activité, comme n’importe quel message envoyé. S’il ne peut pas être envoyé, il reste dans une tâche pour que vous puissiez l’envoyer depuis celle-ci.

**Répondre** s’affiche uniquement lorsque The Machine peut envoyer la réponse. Les réunions, notifications et messages partagés par vos collègues n’ont pas cette option.

## Travail et Perso

Les onglets **Travail** et **Perso** répertorient les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les membres de votre famille ou vos amis (une épouse, un père), sont classés dans Perso, quelle que soit l’adresse utilisée. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

Appuyez sur **Nouvelle personne** en haut de la page Personnes ou sur **+** dans la barre supérieure sur un téléphone. Saisissez un nom, ainsi qu’une adresse e-mail et une organisation, si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche d’abord pour vous permettre d’ouvrir sa page. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez est conservée, même si elle n’a pas encore de messages. Son premier message est associé à sa page.

## Modifier une personne

L’option **Modifier**, en haut de sa page, permet de changer son nom, son poste, son organisation, son lieu, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, ce qu’elle représente pour vous, ainsi que son type Travail ou Perso. Le champ **Notes** vous permet de noter tout ce dont vous voulez vous souvenir. Les notes sont conservées lors des fusions. **Enregistrer** conserve les modifications et **Annuler** les abandonne.

Vos modifications sont conservées, même lorsque ses informations sont recherchées à nouveau, et après une **Fusionner** ou une **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si le nom est vide, le nom figurant dans ses messages est rétabli.

Pour changer sa photo, cliquez dessus : choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient n’en former qu’une, leur page vous demande si elles sont la même personne, et le haut de la page Personnes indique le nombre de doublons possibles. **Vérifier** les affiche sous **Même personne ?**. **Fusionner** les rassemble avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées. Votre réponse s’affiche brièvement pour la paire, qui quitte ensuite la liste. La liste disparaît lorsqu’il n’y a plus de question à poser.

Une personne dont l’adresse ressemble seulement à celle d’une personne connue, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à établir une correspondance entre deux domaines, puisque n’importe qui peut saisir ce nom. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes communes ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Lorsque seul un prénom correspond pour des domaines différents, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul un prénom correspond à une réunion créée à partir d’un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est la sienne, une confirmation vous est demandée. The Machine n’ouvre jamais de lien pour le vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent par son intermédiaire. Un contact professionnel extérieur à votre entreprise et une conversation personnelle qui n’ont qu’un nom en commun ne sont pas associés automatiquement : ils sont affichés comme une question.

**Tout fusionner** fusionne toutes les paires de la liste en une fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare à nouveau.

Pour fusionner vous-même deux personnes, ouvrez la page de l’une d’elles, puis sélectionnez **⋯**, **Même personne que…** et choisissez l’autre. La page de la personne fusionnée indique la raison sous **Fusionnée à partir de**, avec l’option **Annuler** pour les séparer à nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯, sélectionnez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et tout ce que votre Machine sait à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, y compris lors d’une importation ou d’une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail non distribué

Lorsqu’un e-mail envoyé à une personne n’est pas distribué, son adresse est marquée **Non distribué**, avec la date. Une autre de ses adresses s’affiche en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse lorsqu’une autre est connue. Si c’est sa seule adresse, la fenêtre d’envoi vous en avertit, mais vous pouvez quand même envoyer le message.

Un échec de distribution est pris en compte lorsque le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. La mention disparaît lorsque la personne écrit de nouveau depuis cette adresse ou qu’un e-mail lui est distribué.

## Poste et photo

Les personnes qui ont une adresse professionnelle obtiennent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche n’utilise que leur nom et le domaine de leur entreprise. Pour les photos, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Cette option désactive également la consultation de sites Web avant une première réunion et la recherche sur le Web (consultez [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque les informations sont trouvées, la page de la personne affiche aussi sa présentation, la date à laquelle elle a commencé son poste actuel et ses deux postes précédents. Les préparations les utilisent également, mais n’utilisent la présentation que si la personne n’a pas de biographie.

Vos contacts s’enrichissent aussi des informations qu’ils ont déjà partagées : un poste, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre de profil et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour connaître la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées grâce à votre synchronisation WhatsApp et à votre connexion aux chats Telegram : jusqu’à 50 par jour pour chacun, uniquement pour les personnes déjà présentes dans votre Graph. Rien ne leur est envoyé. Une importation des anniversaires Facebook ajoute la photo de profil d’une personne qui n’en a pas lorsque vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos issues de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que les photos que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, correspondent toujours à vous et jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, la page **À propos de vous** s’ouvre. Une importation ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, sélectionnez **Partager mes coordonnées**. Consultez [Partager un contact](share-contact.md).

## Ce que vous représentez pour eux

Les rôles que votre Machine repère dans vos messages s’affichent sur leur page, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Il ne suffit pas qu’une personne dise qu’elle est votre comptable ou votre cliente : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec elle. Rien n’attend votre validation. Une erreur ? **Modifier** sur sa page permet de la corriger, ou sélectionnez **⋯** sur la ligne correspondante dans **Modifications récentes**. Votre Machine apprend de vos modifications.

## Ce que votre Machine sait sur une personne

Les informations sur une personne figurent sur sa page, sous **Informations connues**. La section Apprentissage conserve les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information dispose d’un menu :

- **Modifier** permet de la modifier directement.
- **Ne concerne pas** permet d’en faire de nouveau une information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

La section **Modifications récentes**, repliée juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou l’avancement d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** ou **Annuler** pour rétablir l’état précédent d’un projet. Trois lignes s’affichent. **Afficher plus** affiche les autres.

Une personne mise à jour aujourd’hui par votre Machine est signalée par un petit point dans la liste Personnes, et la mention **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Consultez [Le Graph](graph.md).

## Une tâche concernant une personne

L’option **Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
