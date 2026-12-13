---
title: Projets
area: graph
summary: Ce qui se passe, repéré dans vos messages ou ajouté manuellement, sur des tableaux avec des étapes comme les affaires dans un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: 8a8e10b9688ac34c
---
Votre Machine nomme les projets en fonction du contenu de vos messages. Les messages qui semblent en faire partie sont indiqués comme « probablement lié ». Renommer un projet en lui donnant le nom d’un autre projet depuis sa page les regroupe. **Modifier** indique alors que ce nom est déjà utilisé. Vous pouvez aussi les gérer manuellement, comme des affaires dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur un téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, un tableau et une étape (ou **+ Nouveau tableau** : donnez-lui un nom, vérifiez les étapes suggérées par The Machine, supprimez-en une ou ajoutez les vôtres. Le projet sera placé à la première étape à l’enregistrement), une organisation (recherchez-la dans votre Graph ou **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà présents dans votre Graph et dont le nom est similaire apparaissent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page d’un projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tous les éléments ci-dessus. **Enregistrer** s’active dès qu’un élément change. Un projet sans tableau propose **Le mettre sur un tableau** sur sa page. Si vous n’avez pas encore de tableau, un nouveau tableau est créé.
- **Gagné** ou **Perdu**, avec la raison, pour une affaire : pour un projet avec une valeur ou une date de clôture prévue, ou placé sur un tableau qui en a une. « Gagné » le déplace à la dernière étape du tableau, et « Perdu » à « En attente » ou « Refusé ». Les autres projets se terminent avec **Fait**. **Rouvrir** annule cette action.
- **Archiver** retire le projet du tableau et des listes. Un nouveau message à son sujet le rétablit.
- **Supprimer** le supprime définitivement. Ses messages et ses personnes restent.

## Description

Une ou deux phrases sous le nom du projet indiquent de quoi il s’agit et où il en est. Votre Machine rédige cette description à partir des messages, tâches, promesses, faits et étapes du projet, puis la met à jour en cas de changement, par exemple à l’arrivée d’un nouveau message, lors d’un changement d’étape ou si le projet est gagné ou perdu. Si rien de précis n’est encore à dire, aucune description ne s’affiche.

Modifiez-la dans **Description**, sous **Modifier** sur la page du projet. Elle vous appartient alors : la mention « Modifiée par vous » s’affiche et votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, redonne la main à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Sur un projet Travail partagé, votre équipe ne voit la description que si tous les éléments sur lesquels elle repose lui ont également été partagés. Votre propre modification reste visible uniquement par vous.

## Déplacer un projet

Faites-le glisser vers une autre colonne d’étape, même tout en bas d’une longue colonne. Si le bord du tableau défile horizontalement, le tableau défile aussi. Sur un téléphone ou avec le clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement reste en place jusqu’à ce qu’un message plus récent le déplace.

**Étapes**, en haut d’un tableau, n’affiche que les étapes que vous choisissez, pour chaque tableau. **Effacer** les affiche toutes à nouveau.

Sous une étape, « 4 sans réponse depuis plus de 10 jours » : touchez ce texte pour n’afficher que ces projets, sur le tableau et dans la liste. Touchez-le à nouveau pour tout afficher.

Chaque carte indique la prochaine étape, la raison du déplacement et sa date, ainsi que le temps écoulé depuis votre dernier contact dans le coin, par exemple « 3 j » ou « aujourd’hui ». Un nom qui commence comme beaucoup d’autres, par exemple « Vente : Acme » avec Acme comme organisation, s’affiche sous la forme « Acme ».

## Scinder un projet

Quand un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de créer de deux à quatre nouveaux projets. Chacun comprend un nom, une description et l’indication des fils de discussion, tâches et personnes qui lui correspondent. Rien ne change pour le moment : renommez-les, déplacez les éléments vers une autre partie, laissez-les dans le projet ou retirez-les, puis confirmez.

Les nouveaux projets restent sur le même tableau et à la même étape, et sont partagés avec les mêmes personnes que le projet d’origine, jamais avec davantage de personnes. La page indique ensuite en quoi le projet a été scindé, avec **Annuler**, qui rétablit tous les éléments.

## Un projet par sujet

Un projet correspond à un seul sujet, avec les mêmes personnes ou un seul objectif, comme une affaire avec son partenaire et son client, ou une fête. Des messages similaires envoyés à plusieurs personnes distinctes, comme des invitations, des propositions ou des candidatures, ne forment pas un seul projet : chaque personne qui répond a son propre projet, et les messages sans réponse ne sont associés à aucun projet.

Votre Machine n’ajoute pas une nouvelle conversation à un projet qui regroupe déjà plusieurs contacts distincts sans personne en commun. Et lorsqu’une vérification propose un nouveau projet pour un e-mail ou un fil Slack déjà associé à un projet sur un tableau, le fil reste dans ce projet : une conversation, une carte. Vos propres choix ont toujours priorité.

Quand un projet regroupe déjà de nombreux contacts distincts, sa page l’indique, par exemple : « Regroupe 40 contacts distincts, dont 35 n’ont jamais répondu. » **Scinder…** propose alors de créer un projet par contact ayant répondu, à ajouter à son projet s’il en a déjà un, et de retirer les messages sans réponse. Rien n’est supprimé et **Annuler** rétablit la situation précédente. **Garder ensemble** conserve le projet tel quel.

## Les tâches d’un projet

Une tâche peut être associée à un seul projet. Votre Machine sélectionne un projet lorsque le fil de discussion ou les personnes concernées ne figurent que dans un seul projet ouvert. Le nom du projet apparaît alors sous le titre de la tâche. **Projet**, sous **Détails** de la tâche, ou **Rattacher à un projet** dans le menu de commandes (Ctrl K), permet de modifier le projet ou de retirer l’association. Votre choix est conservé.

La page d’un projet répertorie ses tâches sous **Tâches**, les tâches ouvertes en premier, et le tableau indique leur nombre. Ses **Documents** sont les documents liés dans ses messages ou portant son nom ([Docs](docs.md#on-people-and-projects)). Associer une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que ce qui provient de messages partagés.

Une fois par semaine, votre Machine recherche les projets devenus inactifs : rien de nouveau depuis au moins 10 jours, aucune tâche ouverte, aucune promesse. Pour trois projets au maximum, elle ajoute une tâche avec une prochaine étape précise, par exemple « Envoyer à Sam le bon de commande signé », liée au message dont elle est issue. Si aucune étape claire ne se dégage, elle n’ajoute rien. Si vous en écartez une, le projet correspondant ne sera plus suggéré pendant quatre semaines.

Si la tâche consiste à rédiger quelque chose qu’on vous a demandé, comme un plan ou des réponses, elle est marquée **Préparée**. Rien n’est envoyé tant que vous ne l’avez pas approuvée. Tout le reste, comme un choix ou une action à faire en personne, reste de votre ressort.

## L’organisation d’un projet

Chaque projet peut être associé à une organisation. Celle-ci apparaît sur sa page, dans la liste et sur le tableau, avec un lien.

Si personne n’en a choisi une, votre Machine la détermine à partir des personnes associées au projet et de ses messages, sans tenir compte de vos collègues. Elle ne le fait que lorsqu’une organisation est clairement l’autre partie. Une adresse e-mail personnelle comme Gmail ne compte jamais, et un projet lié à plusieurs entreprises n’aura pas d’organisation. Le formulaire du projet indique alors « Selon ses personnes ».

Elle attend aussi que vous ayez écrit à quelqu’un de cette organisation ou l’ayez rencontré. Ainsi, un e-mail provenant d’un inconnu n’associe jamais son organisation à un projet.

Une vérification compare ensuite l’organisation au sujet du projet. Si elle est uniquement liée au lieu de travail d’une personne associée au projet (l’employeur d’un ami pour un concert, par exemple), elle est retirée.

Votre choix dans **Modifier** est toujours conservé, même lorsque vous retirez l’organisation. **Même organisation que…** associe les projets d’une organisation à celle-ci, et **Séparer** annule l’association.

## Tableaux

Des projets du même type, organisés en étapes, comme un pipeline d’évaluation. Le menu **⋯** d’un tableau propose **Modifier le tableau** (nom, étapes, projets associés), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications ajoutent les projets correspondants et les placent à une étape. En cas d’incertitude, le tableau indique « 2 projets pourraient correspondre » : **Ajouter** ou **Exclure**. Cochez quelques projets, ou **Tout sélectionner** pour traiter tous les projets en même temps. Vous pouvez utiliser **Annuler** juste après si vous changez d’avis. Si un projet regroupe plusieurs partenaires, son ajout crée un projet par partenaire.

Un nouveau tableau, ou un tableau suggéré que vous enregistrez, passe une fois en revue tout votre historique. Il crée un projet pour chaque organisation correspondante et place chacun à une étape. L’en-tête indique « Recherche dans votre historique… » pendant l’opération, puis affiche le nombre de projets ajoutés et le nombre de ceux qui attendent votre intervention. Un tableau personnel ne montre qu’à vous ce qu’il trouve.

**Relances…** dans le menu **⋯** d’un tableau permet d’envoyer automatiquement une relance si quelqu’un ne répond pas. Consultez [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, sous **Modifier** sur n’importe quel projet, avec ou sans tableau, indique en termes simples ce qui marquera la fin du projet et quelle preuve la confirmera : **Une page en ligne** (The Machine ouvre le lien contenu dans le message de l’autre personne et vérifie que la page contient un lien vers vous) ou **Leur message**. Les vérifications suggèrent une option pour les annonces de partenaires.

Une vérification ne déplace un projet à la dernière étape qu’avec la preuve correspondante, indiquée sur sa page. Si le projet n’est sur aucun tableau, il est plutôt marqué comme terminé. **Annuler** est disponible dans son menu **⋯**, sous « Modifications récentes ».

Si vous modifiez **Terminé quand** plus tard et que la preuve d’un projet terminé ne correspond plus, le projet est rouvert et sa tâche suit le nouveau critère. Les actions manuelles **Fait** ou **Gagné** restent possibles. La page indique aussi ce qui bloque le projet (aucune réponse depuis plus de 10 jours, promesse en retard) et ajoute une tâche pour y remédier s’il n’en a pas déjà une. La vérification a lieu chaque jour ouvré, même sans nouveaux messages. Rien n’est envoyé sans votre accord.

## Pipeline

**Pipeline**, en haut d’un tableau, calcule la valeur totale des projets ouverts à chaque étape et la valeur dont la clôture est prévue par mois, selon leur date de clôture. Les projets gagnés, perdus ou en attente ne sont pas ouverts. Le total des projets gagnés ce mois-ci est affiché séparément.

Les valeurs sont en euros, sauf si votre Machine est réglée sur une autre devise. Avec **Propriétaire** dans le filtre, seuls vos projets sont comptabilisés.

## Le tableau d’un collègue

Dans **Équipe**, les tableaux partagés par vos collègues apparaissent à côté des vôtres, en commençant par ceux qui contiennent le plus de vos projets. L’en-tête indique à qui appartient le tableau et avec qui il est partagé : avec toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou uniquement avec les collègues choisis (« Ada a partagé ce tableau avec vous »).

Chaque projet indique le dernier événement et sa date : la dernière ligne partagée avec l’équipe, ou son dernier déplacement si celui-ci est plus récent. Sur un tableau contenant des projets de plusieurs collègues, cette ligne indique à qui appartient le projet (« par Ada »).

Le tableau d’un collègue peut contenir moins de projets que ce qu’il voit : un projet qu’il garde privé ou associé à une conversation personnelle ne quitte jamais sa Machine. Une personne qu’il a classée comme personnelle n’apparaît pas dans les projets partagés. Sur votre propre tableau, l’en-tête indique « Partagé avec l’équipe » et le nombre de projets qui restent visibles uniquement par vous. Ces projets sont marqués d’un cadenas.

**Les miens**, **M’attend** et **Tout** déterminent ce qu’affiche un tableau partagé, ainsi que la liste des projets de l’équipe. « Les miens » correspond aux projets auxquels vous participez : un de leurs fils de discussion, un projet dont vous êtes propriétaire ou l’une de vos tâches à leur sujet. « M’attend » regroupe les projets qui dépendent de vous : ceux avec une tâche ouverte à leur sujet ou un fil dont le dernier message vous était destiné.

Chaque projet apparaît comme sur le tableau de la personne à qui il appartient, dans le même ordre : son organisation, le temps écoulé depuis la dernière ligne partagée, la prochaine étape et « Sans réponse depuis N jours ». La prochaine étape ou la raison provenant d’un message qui reste privé n’apparaît pas. Le reste d’une étape est regroupé sous **Afficher N éléments de plus**. Rien de tout cela ne modifie ce qui est partagé.

Sur n’importe quel tableau, un projet portant le nom de son tableau s’affiche sans ce nom (« Annonces : Acme » devient « Acme » sur Annonces).
