---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: da1345c41d6b01a7
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et réunions. Les newsletters, reçus et autres envois ne font apparaître personne tant que vous ne répondez pas. Ils se trouvent sous Expéditeurs masqués, sous la liste : **Afficher comme une personne** ajoute l’expéditeur à la liste. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, chacune avec ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un commerce) compte pour son organisation, pas comme une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son poste, son organisation et sa ville, puis une ligne indique vos liens avec elle (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent s’affiche sous la forme « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours ». Pour un contact plus ancien, la date s’affiche. Survolez-la pour voir la date exacte. Plus bas :

- **Contact** : ses numéros de téléphone et adresses e-mail. Touchez-en un pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, si c’est un contact Travail ou Perso, et si elle fait partie de votre famille ou de votre Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre sa page dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle est liée, les **En cours entre vous** (les promesses dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les coordonnées et les chats d’une personne sont associés automatiquement lorsqu’il est clair qu’il s’agit de la même personne, par exemple une adresse e-mail professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous échangez réserve un appel à partir du lien que vous lui avez envoyé, et que le nom de son entreprise ou son nom de famille correspond.

Si la page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message s’affiche encore, utilisez **Un problème ?** en bas de la page.

## Résumé

Quelques lignes en haut de la page d’une personne résument ce qui a été décidé, demandé, prévu ou promis, en nommant toutes les personnes concernées. The Machine le réécrit dès qu’il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour ; sous quelques heures si la situation évolue, par exemple avec une nouvelle échéance ou une demande retirée.

Les lignes trop vagues sont omises. S’il n’y a rien de précis à dire, aucun résumé ne s’affiche. Chaque ligne renvoie à sa source : les messages d’une même journée sont regroupés sous une date, avec leur nombre, et s’ouvrent ensemble.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine affiche une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui permet de reprendre la main.

Les préparations de réunion utilisent ce résumé, mais uniquement les lignes qui concernent le côté de la tâche (Travail ou Perso). Il reste sur votre Machine et n’est jamais visible par votre équipe.

## Chronologie

Chaque page de personne et d’organisation en a une, de la plus récente à la plus ancienne : e-mails, réunions et leurs résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une seule source à la fois. **Afficher plus** charge les éléments plus anciens.

Les prochaines réunions s’affichent en haut, sous **À venir**, de la plus proche à la plus lointaine. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique ses participants, chaque personne n’apparaissant qu’une fois. Celles qui ont des notes ou une transcription sont marquées **Notes** ou **Transcription**. Cliquez dessus pour les consulter.

Vos chronologies sont privées : le Graph de l’équipe n’affiche que ce que vos règles de partage autorisent. Sur une page, **Équipe**, au-dessus de la chronologie, affiche ce que vos collègues ont partagé, avec le nom de la personne à l’origine de chaque élément. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat s’ouvre sur son message le plus récent. Faites défiler vers le haut pour voir les anciens. **Répondre**, en bas, ouvre une fenêtre de réponse au même endroit. La réponse à un e-mail est ajoutée à son fil, avec les champs **À** et **Objet** remplis. La réponse à un chat est envoyée dans la même conversation sur LinkedIn, WhatsApp, Slack et les autres services du même type. Pour votre propre message, l’option s’appelle **Relancer**.

Une réponse à un chat ressemble à une appli de chat : la personne ou le groupe s’affiche en haut, la conversation remplit la fenêtre, les messages les plus récents sont en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton d’envoi pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée passe à la ligne.

Sur un téléphone, un message s’ouvre dans un écran séparé. Touchez la flèche de retour en haut à gauche, ou utilisez le bouton Retour de votre téléphone, pour revenir à la liste où vous étiez.

Une réponse à un e-mail ressemble à une appli de messagerie. L’objet apparaît en haut, suivi du fil pour que vous puissiez le lire. Appuyez sur **Répondre** ou **Répondre à tous** sous le fil pour écrire. Utilisez la flèche à côté de **À** pour ajouter les champs Cc et Cci. Retirez une personne avec son ×, ou saisissez une adresse pour l’ajouter. Votre signature apparaît sous votre texte, puis l’e-mail auquel vous répondez est cité, comme dans les applis de messagerie. Appuyez sur **•••** pour l’afficher.

Appuyez sur l’icône en forme d’étincelles (**Rédiger un brouillon pour moi**) pour obtenir un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur le bouton d’envoi. Pour **Envoyer plus tard**, appuyez sur la flèche à côté de ce bouton. Si vous fermez la fenêtre sans envoyer, votre texte est conservé pour la prochaine fois. Il apparaît dans Activité comme n’importe quel message envoyé. Si l’envoi échoue, le message reste dans une tâche pour que vous puissiez l’envoyer depuis cet endroit.

L’option **Répondre** apparaît uniquement là où The Machine peut envoyer une réponse. Elle n’est pas disponible pour les réunions, les notifications et les messages partagés par vos collègues.

## Travail et Perso

Les onglets **Travail** et **Perso** classent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les membres de votre famille ou vos amis (votre femme, votre père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts Perso.

## Ajouter une personne

Utilisez **Nouvelle personne** en haut de la liste des personnes, ou **+** dans la barre supérieure sur un téléphone. Saisissez son nom, puis son adresse e-mail et son organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche. **Ajouter** ouvre la nouvelle page.

La personne que vous ajoutez reste dans la liste, même si aucun message n’a encore été échangé. Son premier message la relie à vos échanges.

## Modifier une personne

**Modifier**, en haut de sa page, vous permet de changer son nom, son poste, son organisation, sa ville, son profil LinkedIn, ses numéros de téléphone et adresses e-mail, ce qu’elle représente pour vous et son type Travail ou Perso. Le champ **Notes** sert à noter ce que vous souhaitez retenir. Les notes sont conservées lors des fusions. **Enregistrer** garde les modifications. **Annuler** les abandonne.

Vos modifications sont conservées même lorsque ses informations sont recherchées à nouveau, ainsi qu’après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui utilisé dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une photo trouvée pour cette personne ou choisissez **Retirer la photo**. La photo reste sur votre Machine.

## Fusionner deux personnes

Lorsque deux personnes pourraient n’en être qu’une, leur page vous demande s’il s’agit de la même personne. En haut de la liste des personnes, le nombre de doublons possibles est indiqué. **Vérifier** les ouvre sous **Même personne ?**. **Fusionner** les réunit avec tous leurs messages, notes, rôles et projets. **Pas la même** les garde séparées définitivement. Votre réponse s’affiche brièvement pour la paire, qui disparaît ensuite de la liste. La liste disparaît lorsqu’il n’y a plus de question à poser.

Une personne dont l’adresse ressemble seulement à celle d’un contact connu, comme acme-corp.example par rapport à acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais à associer deux domaines, puisque n’importe qui peut saisir ce nom. Deux adresses sur des domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Si seul le prénom correspond sur des domaines différents, comme « Sam » et « Sam Lee », ces personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Si seul le prénom correspond à celui d’une réunion créée depuis un chat, ou si l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit que c’est la sienne, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui écrivent depuis cette adresse. Un contact professionnel qui ne fait pas partie de votre entreprise et un contact Perso avec seulement un nom en commun ne sont pas associés automatiquement. Ils sont affichés sous forme de question.

**Tout fusionner** fusionne toutes les paires de la liste en une seule fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** les sépare à nouveau si vous le faites immédiatement.

Pour associer deux personnes vous-même, ouvrez l’une d’elles, puis choisissez **⋯**, **Même personne que…** et sélectionnez l’autre. La page de la personne associée indique la raison sous **Associé depuis**, avec l’option **Annuler** pour les séparer.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. La personne et les informations que votre Machine connaît à son sujet sont supprimées : sa fiche, ses coordonnées, les informations trouvées, les messages échangés uniquement entre vous deux et les notes la concernant.

Les tâches qui la concernent sont conservées, mais son nom en est retiré. Elle ne sera pas ajoutée à nouveau, même lors d’un import ou à partir d’une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mail rejeté

Lorsqu’un e-mail envoyé à une personne est rejeté, la mention **Adresse rejetée** apparaît à côté de son adresse, avec la date. Si une autre adresse est connue, elle s’affiche en premier. Les nouveaux brouillons ne sont jamais envoyés à l’adresse rejetée lorsqu’une autre adresse est connue. Si c’est sa seule adresse, un avertissement apparaît dans la fenêtre d’envoi, mais vous pouvez quand même envoyer le message.

Une adresse est considérée comme rejetée lorsque le serveur de messagerie indique qu’elle n’existe pas ou après 3 échecs temporaires sur une semaine. La mention disparaît lorsque la personne vous écrit à nouveau depuis cette adresse ou lorsqu’un e-mail lui est envoyé avec succès.

## Poste et photo

Les personnes qui ont une adresse professionnelle reçoivent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche ne reçoit que leur nom et le domaine de leur entreprise. Pour la photo, Gravatar reçoit un hachage de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette option dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive également la consultation de sites Web avant une première réunion, ainsi que la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations, la page de la personne affiche aussi sa présentation, la date de début de son poste actuel et ses deux postes précédents. Les préparations de réunion les consultent également. La présentation n’est utilisée que si la personne n’a pas sa propre bio.

Vos contacts s’enrichissent aussi des informations qu’ils ont déjà publiées : poste, téléphone et fuseau horaire depuis Slack ; bio et ville depuis X ; titre et photo depuis LinkedIn ; postes depuis Google Contacts et Salesflare ; et photo d’un contact depuis Salesflare si celui-ci en conserve une. Survolez la ligne sous son nom pour voir la source des informations.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont importées via la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Rien ne leur est envoyé. Un import d’anniversaires Facebook ajoute, lorsque vous l’enregistrez, la photo de profil d’une personne qui n’en a pas ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie de la photo professionnelle accompagne la fiche partagée d’une personne. Les photos de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, correspondent toujours à vous et jamais à une personne de votre Graph. Si vous vous recherchez ou ajoutez une personne avec l’une de vos adresses, **À propos de vous** s’ouvre. Un import ignore votre propre ligne.

La page À propos de vous répertorie vos adresses et leur source. Modifiez-les dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce qu’elle représente pour vous

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Le fait qu’une personne dise être votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec cette personne. Aucune confirmation ne vous est demandée. Une erreur ? **Modifier** sur sa page permet de la corriger, ou utilisez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations connues à son sujet figurent sur sa page, sous **Connues à propos de**. La section Apprentissage conserve les informations générales. **Ajouter** vous permet d’en ajouter une autre avec vos propres mots. Chaque information a un menu :

- **Modifier** permet de la modifier directement.
- **Pas à son sujet** la transforme à nouveau en information générale, sous **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie les informations que votre Machine a modifiées ou apprises à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou le déplacement d’un projet. Chaque ligne indique la date et la source. Touchez la source pour lire le message.

Si une ligne est incorrecte, son menu **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Pas à son sujet** ou **Annuler** pour remettre un projet à sa place. Trois lignes s’affichent. **Afficher plus** montre les autres.

Une personne dont votre Machine a mis à jour les informations aujourd’hui est signalée par un petit point dans la liste des personnes. Le message **4 personnes mises à jour aujourd’hui**, en haut de la liste, indique lesquelles. Voir [Le Graph](graph.md).

## Une tâche à propos d’une personne

**Nouvelle tâche**, dans le menu **⋯** d’une personne, d’une organisation ou d’un projet, crée une tâche à leur sujet.
