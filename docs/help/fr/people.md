---
title: Personnes
area: graph
summary: Toutes les personnes avec qui vous êtes en contact : leur page, leur résumé et leur chronologie, et comment ajouter, modifier, fusionner ou supprimer quelqu’un.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f5ae2d1e6843f557
---
Toutes les personnes avec qui vous êtes en contact, des plus proches aux autres, à partir de vos messages et de vos réunions. Les newsletters, reçus et autres envois ne créent pas de contact tant que vous n’y répondez pas. Ils se trouvent sous Expéditeurs masqués, après la liste : **Afficher comme une personne** en ajoute un. Les champs, tags et imports fonctionnent de la même façon dans les trois listes, chacune ayant ses propres filtres : voir [Le Graph](graph.md).

Une boîte de réception partagée (info@, service client, nom d’un magasin) est associée à son organisation, et non à une personne, même après que vous lui avez écrit.

## Page d’une personne

La page commence par sa photo, son nom, son titre, son organisation et son lieu de résidence, puis une ligne sur vos échanges (« Échanges quotidiens · dernier contact hier · prochaine réunion mar. 27 oct. »). Le contact récent est indiqué par « à l’instant », « il y a 3 heures », « hier » ou « il y a 3 jours », et les contacts plus anciens par une date. Survolez-la pour voir la date exacte. En dessous :

- **Contact** : ses numéros de téléphone et ses adresses e-mail. Touchez l’un d’eux pour appeler ou écrire, ou **Copier** pour le copier. Son **Anniversaire** apparaît aussi ici, avec sa source (Google Contacts, Google Agenda, Facebook, vos notes ou vous-même) : voir [Le Graph](graph.md#birthday).
- **Avec vous** : ce qu’elle représente pour vous, contact Travail ou Perso, et votre Fleet Famille ou votre Fleet, avec **Voir dans Fleet**.
- **Aussi sur** : les autres endroits où vous échangez avec elle. **Slack** ouvre son profil dans Slack ou votre fil Slack le plus récent avec elle.
- Les **Personnes** et **Projets** auxquels elle est liée, les **En cours entre vous** (dans les deux sens, avec **Marquer comme fait** et **Abandonner**) et sa **Chronologie**.

Les adresses et les chats d’une personne sont associés automatiquement quand il est clair qu’il s’agit de la même personne, par exemple une adresse professionnelle avec sa propre adresse en copie. C’est aussi le cas lorsqu’une personne avec qui vous discutez réserve un appel à partir du lien que vous lui avez envoyé, et que son entreprise ou son nom de famille correspond.

Si une page affiche **Impossible de charger cette page.**, touchez **Réessayer**. Si le message reste affiché, utilisez **Un problème ?** au bas de la page.

## Résumé

Quelques courtes lignes en haut de la page d’une personne : ce qui a été décidé, demandé, prévu ou promis, avec le nom des personnes concernées. The Machine le réécrit quand il y a du nouveau, uniquement pour les personnes avec qui vous êtes vraiment en contact, et vérifie chaque ligne au préalable. En général, une fois par jour, ou en quelques heures si quelque chose change, comme une nouvelle échéance ou une demande retirée.

Les lignes trop vagues sont omises. S’il n’y a rien de précis à dire, le résumé n’apparaît pas. Chaque ligne renvoie à sa source : les messages d’une même journée partagent une date et indiquent leur nombre. Touchez la date pour les ouvrir.

**Modifier** le résumé pour le formuler à votre façon. En cas de nouveauté, The Machine propose une **Mise à jour suggérée**, avec **L’utiliser** et **Garder la mienne**. **Laisser The Machine l’écrire** lui rend la main.

Les préparatifs de réunion utilisent le résumé, mais uniquement les lignes correspondant au contexte de cette tâche (Travail ou Perso). Le résumé reste sur votre Machine : votre équipe ne le voit jamais.

## Chronologie

Chaque page de personne et d’organisation a une chronologie, de la plus récente à la plus ancienne : e-mails, réunions et résumés Zoom, conversations Intercom (avec **Ouvrir dans Intercom**), chats WhatsApp, Telegram, Slack, LinkedIn et X, tâches, promesses et changements de projet. Les filtres en haut affichent une source à la fois. **Afficher plus** charge les éléments plus anciens.

Les réunions à venir apparaissent en haut, dans **À venir**, de la plus proche à la plus éloignée. **Afficher tout ce qui est à venir** affiche les autres. Une réunion indique qui y a participé, chaque personne une seule fois. Celle qui contient des notes ou une transcription affiche **Notes** ou **Transcription**. Cliquez dessus pour les lire.

Vos chronologies vous appartiennent : le Graph de l’équipe n’affiche que les informations autorisées par vos règles de partage. Sur une page, **Équipe** au-dessus de la chronologie affiche les éléments partagés par vos collègues, avec le nom de la personne à l’origine de chacun. **Les miens** n’affiche que les vôtres.

### Répondre depuis la chronologie

Cliquez sur un message pour le lire. Un chat auquel vous pouvez répondre s’ouvre dans le chat lui-même, depuis la chronologie, la recherche ou la boîte de réception, avec le champ de saisie en bas. La réponse est envoyée dans le même chat sur LinkedIn, WhatsApp, Slack et les autres services. Un e-mail auquel vous pouvez répondre s’ouvre dans son fil, avec **Répondre** et **Répondre à tous** sous le dernier message. Votre réponse est ajoutée au fil, avec les champs **À** et **Objet** préremplis.

Dans la boîte de réception, cliquez ou touchez une ligne, ou appuyez sur Entrée après l’avoir sélectionnée, pour l’ouvrir de la même façon.

Un chat s’affiche comme dans une application de messagerie. En haut figurent la photo ou les initiales de la personne, l’icône de l’application, son nom et l’application juste en dessous. La conversation occupe l’écran, les messages les plus récents en bas. Faites défiler vers le haut pour voir les anciens messages. Saisissez votre texte dans le champ en bas. Appuyez sur Entrée ou sur le bouton rond d’envoi pour envoyer, ou sur Maj+Entrée pour passer à la ligne. Sur un téléphone, Entrée passe à la ligne et le clavier s’ouvre uniquement lorsque vous touchez le champ.

Sur un téléphone, un message s’ouvre sur son propre écran. Touchez la flèche de retour en haut à gauche ou utilisez le bouton Retour de votre téléphone pour revenir à la liste où vous étiez.

Une réponse par e-mail s’affiche comme dans une application de messagerie. L’objet apparaît en haut, puis le fil, pour que vous puissiez le lire. Appuyez sur **Répondre**, **Répondre à tous** ou **Transférer** sous le fil pour écrire. Utilisez la flèche à côté de **À** pour afficher les champs Cc et Cci. Retirez une personne en touchant son ×, ou saisissez une adresse pour l’ajouter. Votre signature apparaît sous votre texte et l’e-mail auquel vous répondez est cité en dessous, comme dans les applications de messagerie. Appuyez sur **•••** pour l’afficher.

Pour envoyer un fichier, appuyez sur le trombone : dans le champ WhatsApp ou dans la barre d’outils d’un e-mail. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Chaque fichier apparaît au-dessus du champ, avec un × pour le retirer. WhatsApp accepte un fichier par message, et votre texte apparaît dessous. Un e-mail accepte jusqu’à cinq fichiers.

Appuyez sur **Transférer** sous le fil d’un e-mail pour l’envoyer à quelqu’un d’autre. Il est envoyé dans un nouvel e-mail, et non dans le fil, avec l’e-mail et ses pièces jointes sous votre texte. Retirez une pièce jointe avec son ×.

Appuyez sur l’icône scintillante (**Rédiger un brouillon pour moi**) pour créer un brouillon que vous pouvez modifier. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Le menu **⋮** en haut à droite contient **Ouvrir dans** l’application (WhatsApp, Gmail, etc.) et **Envoyer plus tard**. Pour un message auquel vous ne pouvez pas répondre, **Ouvrir dans** est également disponible.

Si vous fermez la fenêtre sans envoyer votre message, votre texte est conservé pour la prochaine fois. Il apparaît dans l’activité comme tout message envoyé. S’il ne peut pas être envoyé, il reste dans une tâche, pour que vous puissiez l’envoyer depuis là.

**Répondre** apparaît uniquement lorsque The Machine peut envoyer la réponse. Les réunions, les notifications et les messages partagés par vos collègues ne permettent pas de répondre.

## Travail et Perso

Les onglets **Travail** et **Perso** classent les personnes selon leur type, indiqué sur leur page. Votre choix (**Modifier**) est prioritaire. Sinon, votre famille et vos amis, ainsi que les personnes qui sont de votre famille ou de vos amis (une épouse, un père), sont classés dans Perso, quelle que soit l’adresse utilisée pour vous écrire. Votre équipe ne voit jamais vos contacts personnels.

## Ajouter une personne

**Nouvelle personne** en haut de la section Personnes, ou **+** dans la barre supérieure sur un téléphone. Indiquez un nom, ainsi qu’une adresse e-mail et une organisation si vous les connaissez. Si une personne similaire figure déjà dans votre Graph, le formulaire vous la propose d’abord pour que vous puissiez ouvrir sa page. **Ajouter** ouvre la nouvelle page.

Une personne que vous ajoutez reste dans votre liste, même sans message. Son premier message sera associé à sa fiche.

## Modifier une personne

**Modifier**, en haut de sa page, permet de changer son nom, son titre, son organisation, son lieu de résidence, son profil LinkedIn, ses numéros de téléphone et ses adresses e-mail, ce qu’elle représente pour vous, ainsi que Travail ou Perso. Le champ **Notes** sert à noter ce que vous voulez retenir. Les notes sont conservées lors des fusions. **Enregistrer** applique les modifications, **Annuler** les abandonne.

Vos modifications sont conservées, même lorsque ses informations sont consultées à nouveau, et après **Fusionner** et **Annuler**. Videz un champ pour réutiliser la valeur trouvée. Si vous videz le nom, celui qui figure dans ses messages réapparaît.

Pour changer sa photo, cliquez dessus : **Importer une photo**, choisissez une photo trouvée pour cette personne, ou **Retirer la photo**. Elle reste sur votre Machine.

## Fusionner deux personnes

Quand deux personnes pourraient n’en former qu’une, leur page vous demande s’il s’agit de la même personne. En haut de la section Personnes, le nombre de doublons possibles est indiqué. **Vérifier** affiche les profils sous **Même personne ?**. **Fusionner** les regroupe avec tous leurs messages, notes, rôles et projets. **Pas la même** les sépare définitivement. Votre réponse apparaît brièvement sur la paire, puis celle-ci disparaît de la liste. La liste disparaît lorsqu’il n’y a plus de doublons à vérifier.

Une personne dont l’adresse ressemble seulement à celle d’une personne connue, comme acme-corp.example pour acmecorp.example, n’est jamais proposée comme étant la même personne. Vous seul pouvez lui attribuer un rôle.

Un nom seul ne suffit jamais pour établir un lien entre deux domaines, car n’importe qui peut le saisir. Deux adresses de domaines différents ne sont proposées que si un autre élément les relie, comme des personnes en commun ou un petit projet. Pour un prénom seul (« Sam » et « Sam Lee »), il faut davantage d’éléments : la même entreprise, le même numéro de téléphone ou le même profil LinkedIn.

Une personne qui utilise votre nom à une adresse qui n’est pas la vôtre ne vous est jamais proposée. Ajoutez plutôt vos autres adresses dans **Paramètres**, sous [Vos adresses](settings.md#your-addresses).

Quand seul un prénom correspond entre deux domaines, comme « Sam » et « Sam Lee », les personnes ne sont proposées que si elles ont le même numéro de téléphone ou le même profil LinkedIn.

Quand seul un prénom correspond à une réunion créée depuis un chat, ou que l’adresse appartient à une personne que vous connaissiez déjà et que seule la personne dans le chat dit qu’elle est à elle, The Machine vous demande confirmation. The Machine n’ouvre jamais de lien pour vérifier.

Une adresse partagée, comme info@ ou une liste de diffusion, n’est jamais associée aux personnes qui l’utilisent. Un contact professionnel extérieur à votre entreprise et un chat personnel ayant seulement un nom en commun ne sont pas associés automatiquement : ils apparaissent sous forme de question.

**Tout fusionner** fusionne toutes les paires de la liste à la fois, sauf celles que vous avez marquées **Pas la même**. **Annuler** juste après les sépare de nouveau.

Pour associer vous-même deux personnes, ouvrez l’une de leurs pages, puis **⋯**, **Même personne que…** et choisissez l’autre. La page d’une personne fusionnée indique la raison sous **Fusionnée à partir de**, avec **Annuler** pour les séparer de nouveau.

## Supprimer définitivement une personne

Sur sa page, ouvrez le menu ⋯ et choisissez **Supprimer définitivement…**, puis **Supprimer**. Cela supprime la personne et les informations que votre Machine connaît à son sujet : sa fiche, ses adresses, les informations trouvées, les messages échangés uniquement entre vous deux et vos notes à son sujet.

Les tâches qui la concernent sont conservées, mais son nom est retiré. Elle ne sera pas ajoutée de nouveau, même lors d’un import ou d’une tâche d’anniversaire Facebook portant son nom ou son adresse. Cette action est irréversible.

## E-mails non remis

Lorsqu’un e-mail envoyé à une personne n’est pas remis, son adresse est marquée **Non remis**, avec la date, et une autre de ses adresses apparaît en premier. Les nouveaux brouillons ne sont jamais envoyés à cette adresse si une autre est connue. Si c’est sa seule adresse, un avertissement s’affiche avant l’envoi, mais vous pouvez quand même envoyer le message.

Un échec de remise est signalé lorsque le serveur de messagerie indique que l’adresse n’existe pas, ou après 3 échecs temporaires sur une semaine. Il est effacé lorsque la personne vous écrit de nouveau depuis cette adresse ou lorsqu’un e-mail lui est remis.

## Poste et photo

Les personnes ayant une adresse professionnelle obtiennent un poste, une photo, un profil LinkedIn et une ville, recherchés comme les [informations sur les organisations](organization-data.md). Sur une Machine hébergée, la recherche utilise uniquement leur nom et le domaine de leur entreprise. Pour une photo, Gravatar reçoit une empreinte de leur adresse professionnelle, jamais l’adresse elle-même. Désactivez cette fonction dans **Paramètres**, sous Sécurité : **Rechercher les contacts pro**.

Cela désactive aussi la [recherche sur le Web avant une première réunion](calendar.md#ready-for-your-meetings).

Ce réglage désactive aussi la consultation du site Web avant une première réunion et la recherche sur le Web (voir [Prêt pour vos réunions](calendar.md#ready-for-your-meetings)).

Lorsque la recherche trouve des informations, la page affiche aussi leur texte de présentation, depuis quand la personne occupe son poste actuel et ses deux postes précédents. Les préparatifs les consultent aussi. Le texte de présentation n’est utilisé que si la personne n’a pas de biographie.

Vos connexions s’enrichissent aussi des informations déjà consultées : un titre, un numéro de téléphone et un fuseau horaire depuis Slack, une biographie et un lieu depuis X, un titre et une photo depuis LinkedIn, des postes depuis Google Contacts et Salesflare, et la photo d’un contact depuis Salesflare si le service en conserve une. Survolez la ligne sous son nom pour voir la source.

Outlook ajoute les photos des collègues de votre organisation et de vos contacts Outlook, ainsi que les postes et les entreprises de vos contacts ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Les photos WhatsApp et Telegram sont récupérées via la synchronisation WhatsApp et la connexion à vos chats Telegram : jusqu’à 50 par jour pour chaque service, uniquement pour les personnes déjà présentes dans votre Graph. Aucun message ne leur est envoyé. Un import d’anniversaires Facebook ajoute la photo de profil des personnes qui n’en ont pas, lorsque vous l’enregistrez ([Routines](routines.md)). Tout reste sur votre Machine.

Dans le [Graph d’équipe](team-graph.md) d’un Fleet Travail, une petite copie d’une photo professionnelle accompagne la fiche partagée d’une personne. Les photos venant de Google Contacts, WhatsApp, Telegram ou Facebook, ainsi que celles que vous avez modifiées ou supprimées, ne sont jamais partagées.

## À propos de vous

Vos propres adresses et numéros, y compris vos alias, sont toujours les vôtres et ne correspondent jamais à une personne dans votre Graph. Si vous vous recherchez ou ajoutez une personne à l’aide de l’une de vos adresses, la page **À propos de vous** s’ouvre. Lors d’un import, votre propre ligne est ignorée.

La page À propos de vous répertorie vos adresses et leur source. Pour les modifier, allez dans **Paramètres**, sous Compte. Pour envoyer vos coordonnées à un collègue ou à un ami, choisissez **Partager mes coordonnées**. Voir [Partager un contact](share-contact.md).

## Ce que cette personne représente pour vous

Les rôles que votre Machine repère dans vos messages apparaissent sur sa page, sous **Pour vous**, avec uniquement les mots qui indiquent le rôle, comme un titre. Une personne qui se dit votre comptable ou votre client ne suffit pas : il faut aussi des éléments de votre côté, comme vos propres messages ou réunions avec elle. Aucune confirmation de votre part n’est nécessaire. Une erreur ? **Modifier** sur sa page permet de corriger le rôle, ou utilisez **⋯** sur sa ligne dans **Modifications récentes**. The Machine apprend de vos modifications.

## Ce qu’elle sait sur une personne

Les informations sur une personne figurent sur sa page, sous **Informations connues**. La section Apprentissage contient les informations générales. **Ajouter** permet d’en ajouter une avec vos propres mots. Chaque information a un menu :

- **Modifier** la change directement.
- **Ne concerne pas** cette personne en fait de nouveau une information générale, dans **Apprentissage**, **Faits**.
- **Retirer** la supprime partout.

## Modifications récentes

**Modifications récentes**, replié juste au-dessus de la chronologie d’une personne, d’une organisation ou d’un projet, répertorie ce que votre Machine a modifié ou appris à son sujet : un rôle, son lieu de travail, le lien entre deux personnes, un fait ou l’évolution d’un projet. Chaque ligne indique sa date et sa source. Touchez la source pour lire le message.

Si une ligne est incorrecte, **⋯** permet de la corriger directement : **Modifier**, **Retirer**, **Ne concerne pas** cette personne ou **Annuler** pour remettre un projet à son emplacement précédent. Trois lignes sont affichées. **Afficher plus** affiche les autres.

Une personne dont votre Machine a modifié les informations aujourd’hui est marquée d’un petit point dans la liste Personnes. Le nombre **4 personnes mises à jour aujourd’hui** en haut de la liste indique lesquelles. Voir [Le Graph](graph.md).

## Tâche concernant une personne

**Nouvelle tâche** dans le menu **⋯** d’une personne, d’une organisation ou d’un projet permet de créer une tâche à son sujet.
