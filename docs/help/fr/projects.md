---
title: Projets
area: graph
summary: Ce qui se passe, repéré dans vos messages ou ajouté manuellement, sur des tableaux avec des étapes comme les affaires dans un CRM.
code: machine/graph/core.py, crm.py, dashboard.html
order: 4
translated: 7f7b295697e98605
---
Votre Machine nomme les projets d’après le sujet de vos messages. Les messages qui semblent en faire partie apparaissent comme « probablement liés ». Renommer un projet avec le nom d’un autre projet depuis sa page les fusionne ; **Modifier** indique alors que ce nom est déjà pris. Vous pouvez aussi les créer manuellement, comme des affaires dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur un téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, choisissez un tableau et une étape (ou **+ Nouveau tableau** : nommez-le, vérifiez les étapes suggérées par The Machine, supprimez-en une ou ajoutez les vôtres. Le projet sera placé dans la première étape à l’enregistrement), une organisation (recherchez-la dans votre Graph ou **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà présents dans votre Graph avec un nom similaire s’affichent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page d’un projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tous les éléments ci-dessus. **Enregistrer** s’active dès qu’un élément change. Un projet qui n’est sur aucun tableau propose **Le mettre sur un tableau** sur sa page ; si aucun tableau n’existe encore, un nouveau tableau est créé.
- **Gagné** ou **Perdu**, avec la raison, pour une affaire : un projet avec une valeur ou une date de clôture prévue, ou sur un tableau qui en contient une. Un projet gagné passe à la dernière étape du tableau ; un projet perdu passe à l’étape Bloqué ou Refusé. Les autres projets se terminent avec **Fait**. **Rouvrir** annule cette action.
- **Archiver** le retire du tableau et des listes ; un nouveau message à son sujet le fait réapparaître.
- **Supprimer** le supprime définitivement ; ses messages et ses personnes sont conservés.

## Description

Une ou deux phrases sous le nom d’un projet : ce qu’il est et où il en est. Votre Machine la rédige à partir des messages, tâches, promesses, faits et de l’étape du projet, puis la met à jour en cas de changement, par exemple un nouveau message, un changement d’étape, une victoire ou une défaite. Si rien de précis n’est encore à dire, aucune description ne s’affiche.

Modifiez-la dans **Description**, sous **Modifier** sur la page du projet. Elle vous appartient alors : « Modifiée par vous », et votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, la confie à nouveau à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Pour un projet Work partagé, votre équipe ne voit la description que si tout ce sur quoi elle s’appuie lui a aussi été partagé. Votre propre modification reste visible uniquement par vous.

## Déplacer un projet

Faites-le glisser sur n’importe quelle étape, même tout en bas d’une longue colonne. Près du bord d’un tableau qui défile horizontalement, le tableau défile aussi. Sur un téléphone ou avec le clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement reste en place jusqu’à ce qu’un message plus récent le déplace.

**Étapes**, en haut d’un tableau, permet de choisir les étapes à afficher, tableau par tableau. **Effacer** les affiche toutes à nouveau.

« 4 sans réponse depuis plus de 10 jours » sous une étape : touchez ce texte pour n’afficher que ces projets, sur le tableau et dans la liste. Touchez-le à nouveau pour tout afficher.

Chaque carte indique la prochaine étape, la raison du déplacement avec sa date et, dans son coin, le temps écoulé depuis votre dernier contact, par exemple « 3 j » ou « aujourd’hui ». Un nom qui commence comme beaucoup d’autres, comme « Vente : Acme » avec Acme comme organisation, s’affiche sous la forme « Acme ».

Lorsqu’un appel est prévu pour ce projet, sa date remplace la prochaine étape précédente. Après l’appel, votre Machine vérifie ses notes et les messages plus récents pour déterminer la prochaine étape. L’ancienne étape reste masquée pendant cette vérification. Si vous déplacez vous-même un projet, l’étape que vous avez choisie est conservée, et la vérification peut quand même mettre à jour la prochaine étape.

Le décompte des messages sans réponse commence à partir du dernier message que vous avez envoyé au sujet du projet. Une réponse plus récente remet le décompte à zéro.

## Scinder un projet

Lorsqu’un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de créer deux à quatre nouveaux projets, chacun avec un nom, une description de son sujet et la liste des fils de discussion, tâches et personnes qui lui sont associés. Rien ne change pour l’instant : renommez les projets, déplacez les éléments d’une partie à l’autre, laissez-les sur le projet ou retirez-les, puis confirmez.

Les nouveaux projets sont placés sur le même tableau et à la même étape, et partagés avec les mêmes personnes que le projet d’origine, jamais avec davantage de personnes. La page indique ensuite en quels projets il a été scindé, avec **Annuler** pour tout remettre en place.

## Un projet par activité

Un projet correspond à une activité avec les mêmes personnes ou un même objectif, comme une affaire avec son partenaire et son client, ou un événement. Des messages similaires envoyés à plusieurs personnes différentes, comme des invitations, des propositions ou des candidatures, ne forment pas un seul projet : chaque personne qui répond a son propre projet, et un message sans réponse reste en dehors des projets.

Votre Machine ne rattache pas une nouvelle conversation à un projet qui regroupe déjà plusieurs contacts distincts avec lesquels elle n’a personne en commun. De même, quand une vérification propose un nouveau projet pour un e-mail ou un fil Slack déjà associé à un projet sur un tableau, le fil reste sur ce projet : une conversation, une carte. Vos choix priment toujours.

Lorsque deux projets d’un tableau semblent identiques, choisissez **Fusionner** ou **Garder les deux**. La fusion regroupe leurs messages, personnes, tâches et déplacements. Elle conserve l’étape que vous avez choisie, le cas échéant, ainsi que la prochaine étape la plus récente. **Annuler** rétablit les deux projets.

Lorsqu’un projet regroupe déjà beaucoup de contacts distincts, sa page l’indique, par exemple : « Regroupe 40 contacts distincts, dont 35 n’ont jamais répondu. » **Scinder…** propose alors un projet par contact ayant répondu, en l’ajoutant à son propre projet s’il en a déjà un, et retire les messages restés sans réponse. Rien n’est supprimé, et **Annuler** rétablit la situation précédente. **Garder ensemble** conserve le projet tel quel.

## Les tâches d’un projet

Une tâche peut être associée à un projet. Votre Machine choisit le projet lorsque son fil de discussion ou les personnes concernées ne figurent que sur un seul projet ouvert. Le nom du projet apparaît alors sous le titre de la tâche. **Projet**, sous **Détails** de la tâche, ou **Rattacher à un projet** dans le menu des commandes (Ctrl K), permet de le modifier ou de le retirer. Votre choix est conservé.

La page d’un projet répertorie ses tâches sous **Tâches**, en commençant par celles qui sont ouvertes. Le tableau indique le nombre de tâches ouvertes. Ses **Documents** sont les documents liés dans ses messages ou qui portent son nom ([Documents](docs.md#on-people-and-projects)). Lier une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que ce qui provient de messages partagés.

Une fois par semaine, votre Machine recherche les projets inactifs : rien de nouveau depuis au moins 10 jours, aucune tâche ouverte, aucune promesse. Pour trois projets au maximum, elle ajoute une tâche avec une prochaine étape précise, comme « Envoyer le bon de commande signé à Sam », liée au message dont elle est tirée. Si aucune étape claire ne se dégage, elle n’en ajoute pas. Si vous écartez une suggestion, ce projet ne sera pas proposé à nouveau pendant quatre semaines.

Si l’étape consiste à rédiger quelque chose qu’on vous a demandé, comme un plan ou des réponses, elle est marquée **Préparée** ; rien n’est envoyé avant votre approbation. Toute autre étape, comme faire un choix ou accomplir quelque chose en personne, reste à votre charge.

## Organisation d’un projet

Chaque projet peut être associé à une organisation. Son nom et un lien vers celle-ci apparaissent sur la page du projet, dans la liste et sur le tableau.

Si personne n’en a choisi, votre Machine la détermine à partir des personnes associées au projet et de ses messages, en excluant vos collègues. Elle ne le fait que lorsqu’une organisation est clairement l’autre partie : une adresse e-mail personnelle comme Gmail ne compte jamais, et un projet qui concerne plusieurs entreprises n’est associé à aucune organisation. Le formulaire du projet indique alors « D’après ses personnes ».

Elle attend aussi que vous ayez écrit à une personne de cette organisation ou que vous l’ayez rencontrée. Un e-mail d’un inconnu ne suffit donc jamais à associer son organisation à un projet.

Une vérification s’assure ensuite que l’organisation correspond bien au sujet du projet : si elle correspond uniquement au lieu de travail d’une personne du projet (l’employeur d’un ami pour un concert, par exemple), elle est retirée.

Votre choix dans **Modifier** est toujours conservé, même si vous retirez l’organisation. **Même organisation que…** déplace ensemble les projets d’une organisation, et **Séparer** les dissocie à nouveau.

## Tableaux

Des projets du même type, organisés en étapes, comme un pipeline de ventes. Le menu **⋯** d’un tableau propose **Modifier le tableau** (nom, étapes et projets qui y figurent), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications continuent d’ajouter les projets correspondants et de les placer à une étape. En cas de doute, le tableau indique « 2 projets pourraient correspondre » : choisissez **Ajouter** ou **Exclure**. Cochez quelques projets, ou **Tout sélectionner**, pour les traiter en une fois. Si vous changez d’avis, utilisez **Annuler** juste après. Un projet regroupant plusieurs interlocuteurs devient un projet par interlocuteur lorsque vous l’ajoutez.

Un nouveau tableau, ou un tableau suggéré que vous enregistrez, parcourt une fois l’ensemble de votre historique. Il crée un projet par organisation correspondante et place chacun à une étape. L’en-tête indique « Analyse de votre historique… » pendant l’opération, puis affiche le nombre de projets ajoutés et le nombre de ceux qui attendent votre intervention. Un tableau privé reste visible uniquement par vous, y compris les projets qui y sont trouvés.

**Relances…** dans le menu **⋯** d’un tableau permet d’envoyer automatiquement une relance si quelqu’un ne répond pas. Consultez l’article [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, sous **Modifier** sur n’importe quel projet, qu’il soit sur un tableau ou non, indique en termes simples ce qui permet de le terminer et la preuve à fournir : **Une page en ligne** (The Machine ouvre le lien du message de la personne et vérifie que la page contient un lien vers vous) ou **Leur message**. Les vérifications suggèrent une option pour les annonces de partenaires.

Une vérification ne déplace un projet vers la dernière étape que si la preuve est présente et liée sur sa page. Si le projet n’est sur aucun tableau, il est marqué comme terminé. Vous pouvez alors utiliser **Annuler** dans son menu **⋯**, sous **Modifications récentes**.

Si vous modifiez ensuite **Terminé quand** et que la preuve d’un projet terminé ne correspond plus, le projet est rouvert ; sa tâche est adaptée à la nouvelle condition. Vous pouvez toujours le marquer **Fait** ou **Gagné** manuellement. La page indique aussi ce qui bloque le projet (aucune réponse depuis plus de 10 jours, une promesse en retard) et ajoute une tâche pour y remédier s’il n’en a pas déjà une. La vérification a lieu chaque jour ouvré, même si aucun nouveau message n’est arrivé. Rien n’est envoyé sans votre accord.

## Pipeline

**Pipeline**, en haut d’un tableau, additionne la valeur des projets ouverts à chaque étape, ainsi que la valeur des clôtures prévues chaque mois d’après leurs dates de clôture. Les projets gagnés, perdus ou bloqués ne sont pas considérés comme ouverts ; la valeur des projets gagnés ce mois-ci est affichée séparément.

Les valeurs sont exprimées en euros, sauf si votre Machine utilise une autre devise. Avec **Propriétaire** dans le filtre, seuls vos projets sont pris en compte.

## Tableau d’un collègue

Dans **Équipe**, les tableaux partagés par vos collègues s’affichent à côté des vôtres, en commençant par ceux qui contiennent le plus de vos projets. L’en-tête indique à qui appartient le tableau et avec qui il est partagé : avec toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou uniquement avec les collègues qu’elle a choisis (« Ada a partagé ce tableau avec vous »).

Chaque projet indique le dernier événement et sa date : la dernière ligne partagée avec l’équipe, ou son dernier déplacement si celui-ci est plus récent. Sur un tableau contenant des projets de plusieurs collègues, la ligne indique aussi à qui appartient le projet (« par Ada »).

Un tableau de collègue peut contenir moins de projets que ce qu’il voit : un projet gardé privé, ou comprenant une conversation personnelle, ne quitte jamais sa Machine. Une personne marquée comme personnelle pour ce collègue n’apparaît pas dans les projets partagés. Sur votre propre tableau, l’en-tête indique « Partagé avec l’équipe » et le nombre de projets qui restent visibles uniquement par vous. Ces projets sont marqués d’un cadenas.

**Les miens**, **M’attend** et **Tout** filtrent le contenu d’un tableau partagé et la liste des projets de l’équipe. « Les miens » affiche les projets auxquels vous participez : un fil de discussion associé, un projet dont vous êtes propriétaire ou une tâche à vous qui le concerne. « M’attend » affiche ce qui dépend de vous : une tâche ouverte à ce sujet ou un fil dont le dernier message vous était adressé.

Chaque projet est présenté comme sur le tableau de son propriétaire, dans le même ordre : son organisation, le temps écoulé depuis sa dernière ligne partagée, la prochaine étape et « Sans réponse depuis N jours ». Une prochaine étape ou une raison provenant d’un message qui reste privé n’apparaît pas. Le reste des étapes est replié sous **Afficher N de plus**. Rien de tout cela ne modifie les éléments partagés.

Sur tous les tableaux, un projet portant le nom de son tableau s’affiche sans ce nom (« Annonces : Acme » devient « Acme » sur le tableau Annonces).
