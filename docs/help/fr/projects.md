---
title: Projets
area: graph
summary: Ce qui se passe, repéré dans vos messages ou ajouté à la main, sur des tableaux avec des étapes comme les affaires dans un CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: c7aba56e6076f28e
---
Votre Machine nomme les projets d’après le contenu de vos messages. Les messages qui semblent liés à un projet apparaissent comme « probablement associés ». Renommer un projet avec le nom d’un autre projet depuis sa page les fusionne. Dans **Modifier**, vous verrez plutôt que ce nom est déjà utilisé. Vous pouvez aussi les gérer à la main, comme des affaires dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, un tableau et une étape (ou **+ Nouveau tableau** : donnez-lui un nom, vérifiez les étapes proposées par The Machine, retirez-en une ou ajoutez les vôtres. À l’enregistrement, le projet est placé à la première étape), une organisation (cherchez dans votre Graph ou **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà présents dans votre Graph et portant un nom similaire s’affichent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page d’un projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tous les éléments ci-dessus. **Enregistrer** s’active dès qu’un élément change. Si le projet n’est associé à aucun tableau, sa page affiche **Le mettre sur un tableau**. Si vous n’avez pas encore de tableau, un nouveau tableau est créé.
- **Gagné** ou **Perdu**, avec la raison, pour une affaire : un projet avec une valeur ou une date de clôture prévue, ou sur un tableau qui en contient une. Un projet gagné passe à la dernière étape du tableau, un projet perdu à « Bloqué » ou « refusé ». Les autres projets se terminent avec **Fait**. **Rouvrir** annule cette action.
- **Archiver** retire le projet du tableau et des listes. Un nouveau message à son sujet le fait réapparaître.
- **Supprimer** le retire définitivement. Ses messages et ses personnes restent.

## Description

Une ou deux phrases sous le nom d’un projet indiquent de quoi il s’agit et où il en est. Votre Machine les rédige à partir des messages, des tâches, des promesses, des faits et de l’étape du projet. Elle les met à jour en cas de changement, comme un nouveau message, un changement d’étape, une victoire ou un échec. Si elle n’a encore rien de précis à dire, aucune description ne s’affiche.

Modifiez-la dans **Description**, dans **Modifier** sur la page du projet. Elle vous appartient alors : « Modifiée par vous », et votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, la confie de nouveau à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Sur un projet Work partagé, votre équipe ne voit la description que si tous les éléments sur lesquels elle repose lui ont aussi été transmis. Votre propre modification reste privée.

## Déplacer un projet

Faites glisser un projet dans la colonne d’une autre étape, même loin vers le bas d’une longue colonne. Près du bord d’un tableau qui défile horizontalement, le tableau défile aussi. Sur téléphone ou avec le clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement reste en place jusqu’à ce qu’un message plus récent le modifie.

**Étapes**, en haut d’un tableau, affiche uniquement les étapes que vous choisissez pour ce tableau. **Effacer** les affiche à nouveau toutes.

« 4 sans réponse depuis plus de 10 jours » sous une étape : appuyez dessus pour n’afficher que ces projets sur le tableau et dans la liste. Appuyez de nouveau pour tout afficher.

Chaque carte affiche la prochaine étape, la raison du déplacement avec sa date et, dans son coin, le temps écoulé depuis votre dernier contact, comme « 3 j » ou « aujourd’hui ». Un nom qui commence comme beaucoup d’autres, par exemple « Vente : Acme » avec Acme comme organisation, s’affiche sous la forme « Acme ».

Quand un appel concernant ce projet est prévu, sa date remplace l’ancienne prochaine étape. Après l’appel, votre Machine consulte ses notes et les messages récents pour déterminer la prochaine étape. L’ancienne étape reste masquée pendant cette vérification. Si vous déplacez vous-même un projet, l’étape que vous avez choisie reste en place, mais la vérification peut toujours mettre à jour la prochaine étape.

Le décompte des jours sans réponse commence à partir du dernier message que vous avez envoyé au sujet du projet. Une réponse plus récente remet le décompte à zéro.

## Scinder un projet

Quand un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de créer deux à quatre projets. Pour chacun, elle propose un nom, une phrase sur le sujet et les fils de discussion, tâches et personnes à y associer. Rien ne change pour l’instant : renommez-les, déplacez des éléments vers une autre partie, laissez-les dans le projet ou retirez-les, puis confirmez.

Les nouveaux projets restent sur le même tableau et à la même étape. Ils sont partagés avec les mêmes personnes que le projet d’origine, et avec personne d’autre. La page indique ensuite ce qu’il est devenu, avec **Annuler** pour tout remettre en place.

## Un projet par travail

Un projet correspond à un seul travail avec les mêmes personnes ou un seul objectif, comme une affaire avec son partenaire et son client, ou une fête. Un même type de message envoyé à plusieurs personnes distinctes, comme des invitations, des propositions ou des candidatures, ne constitue pas un seul projet : chaque personne qui répond a son propre projet, et les messages sans réponse ne sont associés à aucun projet.

Votre Machine ne rattache pas une nouvelle conversation à un projet qui regroupe déjà plusieurs contacts distincts sans personne en commun. De même, si une vérification propose un nouveau projet pour un e-mail ou un fil Slack déjà associé à un projet sur un tableau, le fil reste sur ce projet : une conversation, une carte. Vos choix priment toujours.

Quand deux projets d’un tableau semblent identiques, choisissez **Fusionner** ou **Garder les deux**. La fusion rassemble leurs messages, leurs personnes, leurs tâches et leurs déplacements. Elle conserve l’étape que vous avez choisie, le cas échéant, ainsi que la prochaine étape la plus récente. **Annuler** restaure les deux projets.

Quand un projet regroupe déjà de nombreux contacts distincts, sa page l’indique, par exemple : « Regroupe 40 contacts distincts, dont 35 n’ont jamais répondu ». **Scinder…** propose alors un projet par contact ayant répondu. Il est ajouté à son propre projet si cette personne en a déjà un, et les messages sans réponse sont retirés. Rien n’est supprimé, et **Annuler** restaure le projet. **Garder ensemble** le laisse tel quel.

## Tâches d’un projet

Une tâche peut être associée à un seul projet. Votre Machine l’associe à un projet si son fil de discussion ou les personnes concernées n’apparaissent que dans un seul projet ouvert. Le nom du projet s’affiche sous le titre de la tâche. **Projet** dans **Détails** de la tâche, ou **Rattacher à un projet** dans le menu de commandes (Ctrl K), permet de modifier cette association ou de la retirer. Votre choix reste en place.

La page d’un projet répertorie ses tâches sous **Tâches**, les tâches ouvertes en premier, et le tableau indique leur nombre. Ses **Documents** comprennent les fichiers et les liens dans ses messages, ainsi que les documents et les notes qui portent son nom ou le concernent ([Documents](docs.md#on-people-and-projects)). Associer une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que ce qui provient de messages partagés.

Une fois par semaine, votre Machine recherche les projets inactifs : aucune nouveauté depuis au moins 10 jours, aucune tâche ouverte et aucune promesse. Pour trois projets au maximum, elle ajoute une tâche avec une prochaine étape précise, comme « Envoyer à Sam le bon de commande signé », associée au message concerné. Si aucune étape claire ne se dégage, elle n’ajoute rien. Si vous écartez une suggestion, le projet ne sera pas proposé de nouveau pendant quatre semaines.

Si l’étape consiste à préparer quelque chose qu’on vous a demandé par écrit, comme un plan ou des réponses, elle est indiquée comme **Préparée**. Rien n’est envoyé tant que vous ne l’avez pas approuvé. Pour toute autre étape, comme prendre une décision ou faire quelque chose en personne, vous gardez la main.

## Organisation d’un projet

Chaque projet peut être associé à une seule organisation. Celle-ci s’affiche sur sa page, dans la liste et sur le tableau, avec un lien.

Si personne n’en a choisi, votre Machine la détermine à partir des personnes associées au projet et de ses messages, sans tenir compte de vos collègues. Elle ne le fait que si une organisation représente clairement l’autre partie : les adresses personnelles comme Gmail ne sont jamais prises en compte, et un projet avec plusieurs entreprises n’est associé à aucune organisation. Le formulaire du projet indique alors « D’après ses personnes ».

Elle attend aussi que vous ayez écrit à une personne de cette organisation ou que vous l’ayez rencontrée. Ainsi, le courrier d’un inconnu n’associe jamais son organisation à un projet.

Une vérification compare ensuite l’organisation au sujet du projet. Si elle correspond uniquement au lieu de travail d’une personne du projet, comme l’employeur d’un ami pour un concert, elle est retirée.

Votre choix dans **Modifier** reste toujours en place, même si vous retirez l’organisation. **Même organisation que…** regroupe les projets d’une organisation, et **Séparer** les dissocie.

## Tableaux

Des projets du même type, répartis en étapes, comme un pipeline d’évaluation. Le menu **⋯** d’un tableau propose **Modifier le tableau** (nom, étapes et projets associés), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications ajoutent les projets correspondants et les placent à une étape. En cas d’incertitude, le tableau affiche « 2 projets pourraient correspondre » : choisissez **Ajouter** ou **Exclure**. Cochez quelques projets, ou **Tout sélectionner**, pour traiter plusieurs projets à la fois. Vous pouvez ensuite choisir **Annuler** si vous changez d’avis. Un projet qui regroupe plusieurs interlocuteurs devient un projet par interlocuteur quand vous l’ajoutez.

Un nouveau tableau, ou un tableau suggéré que vous enregistrez, analyse une fois tout votre historique. Il crée un projet par organisation correspondante et place chacun à une étape. L’en-tête indique « Analyse de votre historique… » pendant le traitement, puis le nombre de projets ajoutés et ceux qui attendent votre intervention. Un tableau réservé à vous garde pour vous tout ce qu’il trouve.

**Relances…** dans le menu **⋯** d’un tableau effectue automatiquement des relances en cas d’absence de réponse. Consultez [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, dans **Modifier** sur un projet, avec ou sans tableau, indique en termes simples ce qui marque sa fin et la preuve correspondante : **Une page en ligne** (The Machine ouvre le lien du message de l’autre personne et vérifie qu’il renvoie vers vous) ou **Leur message**. Les vérifications proposent une option pour les offres de partenariat.

Une vérification ne déplace un projet à la dernière étape que si cette preuve est présente et associée à sa page. Si le projet n’est sur aucun tableau, il est marqué comme terminé à la place, avec **Annuler** dans son menu **⋯**, sous Modifications récentes.

Si vous modifiez ensuite **Terminé quand** et que la preuve d’un projet terminé ne correspond plus, il est rouvert. Sa tâche est adaptée à la nouvelle condition. Vous pouvez toujours le marquer **Fait** ou **Gagné** manuellement. La page indique aussi ce qui le bloque, comme une absence de réponse depuis plus de 10 jours ou une promesse en retard, et ajoute une tâche si le projet n’en a aucune. La vérification a lieu chaque jour ouvré, même si aucun nouveau message n’est arrivé. Rien n’est envoyé sans vous.

## Pipeline

**Pipeline**, en haut d’un tableau, additionne la valeur des projets ouverts à chaque étape, ainsi que la valeur des projets dont la clôture est prévue chaque mois, selon leur date de clôture. Les projets gagnés, perdus ou bloqués ne sont pas ouverts. Le total des projets gagnés ce mois-ci s’affiche à part.

Les valeurs sont en euros, sauf si votre Machine est réglée sur une autre devise. Avec **Propriétaire** dans Filtrer, le calcul ne porte que sur vos projets.

## Tableau d’un collègue

Dans **Équipe**, les tableaux partagés par vos collègues s’affichent à côté des vôtres, en commençant par ceux qui contiennent le plus de vos projets. L’en-tête indique à qui appartient le tableau et avec qui il est partagé : toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou uniquement les collègues choisis (« Ada a partagé ce tableau avec vous »).

Chaque projet indique le dernier événement et sa date : la ligne la plus récente partagée avec l’équipe, ou son dernier déplacement si celui-ci est plus récent. Sur un tableau qui contient des projets de plusieurs collègues, cette ligne indique aussi à qui appartient le projet (« par Ada »).

Un tableau de collègue peut contenir moins de projets que son propriétaire n’en voit : un projet qu’il garde privé ou qui contient une conversation personnelle ne quitte jamais sa Machine. Une personne marquée comme Personnelle dans sa Machine n’apparaît pas dans les projets partagés. Sur votre tableau, l’en-tête indique « Partagé avec l’équipe » et le nombre de projets qui restent privés. Ces projets sont marqués d’un cadenas.

**Les miens**, **M’attend** et **Tout** déterminent les projets affichés sur un tableau partagé et dans la liste Équipe. « Les miens » désigne les projets qui vous concernent : vous êtes dans un fil de discussion, vous êtes propriétaire du projet ou vous avez une tâche à faire à son sujet. « M’attend » désigne les projets qui nécessitent votre attention : une tâche ouverte vous concerne, ou le dernier message d’un fil de discussion vous a été adressé.

Chaque projet s’affiche comme sur le tableau de son propriétaire, dans le même ordre : son organisation, le temps écoulé depuis la ligne partagée la plus récente, la prochaine étape et « Sans réponse depuis N jours ». Une prochaine étape ou une raison tirée d’un message que la personne garde pour elle ne s’affiche pas. Le reste d’une étape est regroupé sous **Afficher N de plus**. Rien de tout cela ne modifie le contenu partagé.

Sur tous les tableaux, un projet nommé d’après son tableau s’affiche sans le nom du tableau (« Annonces : Acme » devient « Acme » sur Annonces).
