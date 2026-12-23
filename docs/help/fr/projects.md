---
title: Projets
area: graph
summary: Ce qui se passe, repéré dans vos messages ou ajouté manuellement, dans des tableaux avec des étapes comme les transactions dans un CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 15f12f6a021257ba
---
Votre Machine nomme les projets en fonction du contenu de vos messages. Les messages qui semblent en faire partie sont indiqués comme « probablement liés ». Si vous renommez un projet avec le nom d’un autre projet sur sa page, les deux fusionnent. **Modifier** vous indique plutôt que ce nom est déjà utilisé. Vous pouvez aussi les créer manuellement, comme des transactions dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, choisissez un tableau et une étape (ou **+ Nouveau tableau** : nommez-le, vérifiez les étapes que The Machine vous propose, retirez-en ou ajoutez-en, et le projet sera placé sur sa première étape à l’enregistrement), une organisation (recherchez-la dans votre Graph ou **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà présents dans votre Graph dont le nom est similaire s’affichent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page d’un projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tous les éléments ci-dessus. **Enregistrer** s’active dès qu’un élément est modifié. Un projet sans tableau propose **Le mettre sur un tableau** sur sa page. Si aucun tableau n’existe, un nouveau tableau est créé.
- **Gagné** ou **Perdu**, avec la raison, pour une transaction : un projet avec une valeur ou une date de clôture prévue, ou sur un tableau qui en comporte une. Gagné déplace le projet vers la dernière étape du tableau, Perdu vers Bloqué ou refusé. Les autres projets se terminent avec **Fait**. **Rouvrir** annule cette action.
- **Archiver** retire le projet du tableau et des listes. Un nouveau message à son sujet le rétablit.
- **Supprimer** le supprime définitivement. Ses messages et les personnes associées sont conservés.

## Description

Une ou deux phrases sous le nom d’un projet : ce qu’il représente et où il en est. Votre Machine la rédige à partir des messages, des tâches, des promesses, des faits et de l’étape du projet, puis la met à jour dès qu’un élément change, par exemple à la réception d’un nouveau message, lors d’un changement d’étape ou quand le projet est gagné ou perdu. Si elle n’a encore rien de précis à dire, aucune description ne s’affiche.

Modifiez-la sous **Description** dans **Modifier** sur la page du projet. Elle vous appartient alors : « Modifiée par vous », et votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, la confie à nouveau à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Pour un projet partagé dans Fleet Travail, votre équipe ne voit la description que si tout ce sur quoi elle s’appuie lui a aussi été partagé. Votre modification personnelle reste visible uniquement par vous.

## Déplacer un projet

Faites-le glisser sur la colonne d’une autre étape, même si elle est loin dans une longue liste. Si vous approchez du bord d’un tableau qui défile horizontalement, le tableau défile aussi. Sur téléphone ou avec le clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement reste en place jusqu’à ce qu’un message plus récent le modifie.

**Étapes**, en haut d’un tableau, affiche uniquement les étapes choisies pour ce tableau. **Effacer** les affiche à nouveau toutes.

« 4 sans réponse depuis plus de 10 jours » sous une étape : touchez ce texte pour n’afficher que ces projets, sur le tableau et dans la liste. Touchez-le à nouveau pour tout afficher.

Chaque carte indique la prochaine étape, la raison du déplacement et sa date, ainsi que, dans son coin, le temps écoulé depuis votre dernier contact, par exemple « 3 j » ou « aujourd’hui ». Un nom qui commence comme beaucoup d’autres, comme « Vente : Acme » avec Acme comme organisation, s’affiche sous la forme « Acme ».

Lorsqu’un appel concernant ce projet est planifié, sa date remplace la prochaine étape précédente. Après l’appel, votre Machine vérifie ses notes et les messages plus récents pour trouver la prochaine étape. L’ancienne étape reste masquée pendant la vérification. Si vous déplacez vous-même un projet, l’étape que vous avez choisie est conservée, et la vérification peut quand même mettre à jour la prochaine étape.

Le décompte des jours sans réponse commence au dernier message que vous avez envoyé au sujet du projet. Une réponse plus récente remet le compteur à zéro.

## Scinder un projet

Lorsqu’un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de créer deux à quatre nouveaux projets, chacun avec un nom, une description de son contenu et la liste des fils de discussion, tâches et personnes qui lui sont associés. Rien ne change tout de suite : renommez les projets, déplacez des éléments vers un autre projet, laissez-les dans le projet initial ou retirez-les, puis confirmez.

Les nouveaux projets restent sur le même tableau et à la même étape, et sont partagés avec les mêmes personnes que le projet d’origine, jamais avec d’autres. La page indique ensuite en quoi le projet a été scindé, avec **Annuler** pour tout rétablir.

## Un projet par sujet

Un projet correspond à un seul sujet avec les mêmes personnes, ou à un seul objectif, comme une transaction avec son partenaire et son client, ou une fête. Un même type de message envoyé à plusieurs personnes différentes, comme des invitations, des propositions ou des candidatures, ne constitue pas un seul projet : chaque personne qui répond a son propre projet, et les messages sans réponse ne sont associés à aucun projet.

Votre Machine n’ajoute pas de nouvelle conversation à un projet qui regroupe déjà plusieurs contacts distincts sans lien entre eux. De même, lorsqu’une vérification propose un nouveau projet pour un e-mail ou un fil Slack qu’un projet sur un tableau contient déjà, le fil reste dans ce projet : une conversation, une carte. Vos choix ont toujours la priorité.

Lorsque deux projets sur un tableau semblent identiques, choisissez **Fusionner** ou **Garder les deux**. La fusion rassemble leurs messages, personnes, tâches et déplacements. Elle conserve l’étape que vous avez choisie, le cas échéant, ainsi que la prochaine étape la plus récente. **Annuler** rétablit les deux projets.

Lorsqu’un projet regroupe déjà de nombreux contacts distincts, sa page l’indique, par exemple : « Regroupe 40 contacts distincts, dont 35 n’ont jamais répondu. » **Scinder…** propose alors un projet par contact ayant répondu, ajouté à son propre projet s’il en a déjà un, et retire les messages sans réponse. Rien n’est supprimé, et **Annuler** rétablit le tout. **Garder ensemble** le conserve tel quel.

## Tâches d’un projet

Une tâche peut être associée à un seul projet. Votre Machine l’associe à un projet lorsque son fil de discussion ou les personnes concernées se trouvent dans un seul projet ouvert. Le nom du projet s’affiche alors sous le titre de la tâche. **Projet** sous **Détails** de la tâche, ou **Rattacher à un projet** dans le menu de commandes (Ctrl K), permet de modifier ou de retirer cette association. Votre choix est conservé.

La page d’un projet répertorie ses tâches sous **Tâches**, en commençant par celles qui ne sont pas terminées, et le tableau indique le nombre de tâches en cours. Ses **Documents** sont les documents liés dans ses messages ou qui portent son nom ([Documents](docs.md#on-people-and-projects)). Associer une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que ce qui provient de messages partagés.

Une fois par semaine, votre Machine recherche les projets sans activité récente : rien de nouveau depuis au moins 10 jours, aucune tâche en cours, aucune promesse. Pour trois projets maximum, elle ajoute une tâche avec une prochaine étape précise, comme « Envoyer à Sam le bon de commande signé », liée au message dont elle est tirée. Si aucune étape claire ne se dégage, elle n’ajoute rien. Écartez une suggestion et ce projet ne sera plus proposé pendant quatre semaines.

Si l’étape correspond à quelque chose qu’on vous a demandé par écrit, comme un plan ou des réponses, elle est marquée **Préparée**. Rien n’est envoyé avant votre approbation. Pour tout le reste, comme une décision ou une action à effectuer en personne, vous vous en occupez.

## Organisation d’un projet

Chaque projet peut être lié à une organisation. Son nom et un lien vers sa page s’affichent sur la page du projet, dans la liste et sur le tableau.

Si personne n’en a choisi une, votre Machine la détermine à partir des personnes associées au projet et de ses messages, sans tenir compte de vos collègues. Elle ne le fait que si l’autre partie est clairement une seule organisation : les adresses e-mail personnelles comme Gmail ne comptent jamais, et un projet impliquant plusieurs entreprises reste sans organisation. Le formulaire du projet indique alors « D’après les personnes associées ».

Elle attend également que vous ayez écrit à une personne de cette organisation ou l’ayez rencontrée, afin qu’un e-mail d’un inconnu ne suffise jamais à associer son organisation à un projet.

Une vérification compare ensuite l’organisation au sujet du projet : si elle correspond uniquement au lieu de travail d’une personne associée, comme l’employeur d’un ami pour un concert, elle est retirée.

Votre choix dans **Modifier** est toujours conservé, y compris si vous retirez l’organisation. **Même organisation que…** associe plusieurs projets à une organisation, et **Séparer** les dissocie.

## Tableaux

Des projets du même type organisés en étapes, comme un pipeline d’évaluation. Le menu **⋯** d’un tableau propose **Modifier le tableau** (nom, étapes et projets associés), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications ajoutent les projets correspondants et les placent à une étape. En cas de doute, le tableau affiche « 2 projets pourraient être associés ici » : **Ajouter** ou **Exclure**. Cochez quelques projets ou **Tout sélectionner** pour les traiter en une seule fois. Si vous changez d’avis, utilisez **Annuler** juste après. Lorsqu’un projet regroupe plusieurs interlocuteurs, il est divisé en un projet par interlocuteur lorsque vous l’ajoutez.

Un nouveau tableau, ou un tableau suggéré que vous enregistrez, analyse une fois tout votre historique. Il crée un projet pour chaque organisation correspondante et place chacun à une étape. L’en-tête affiche « Analyse de votre historique… » pendant l’opération, puis indique le nombre de projets ajoutés et ceux qui attendent votre intervention. Un tableau réservé à vous garde les résultats pour vous.

**Relances…** dans le menu **⋯** d’un tableau permet de relancer automatiquement une personne qui ne répond pas. Consultez [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, dans **Modifier** sur n’importe quel projet, avec ou sans tableau, indique en termes simples ce qui permet de le terminer et la preuve requise : **Une page en ligne** (The Machine ouvre le lien de leur message et vérifie qu’il mène à vous) ou **Leur message**. Les vérifications proposent une option pour les annonces de partenaires.

Une vérification ne déplace un projet à la dernière étape qu’avec la preuve correspondante, qui est liée sur sa page. Si le projet n’est sur aucun tableau, il est plutôt marqué comme terminé, avec **Annuler** dans son menu **⋯**, sous Modifications récentes.

Si vous modifiez **Terminé quand** par la suite et que la preuve d’un projet terminé ne correspond plus, le projet est rouvert. Sa tâche suit le nouveau critère. Vous pouvez toujours utiliser **Fait** ou **Gagné** manuellement. La page indique également ce qui le bloque, comme l’absence de réponse depuis plus de 10 jours ou une promesse en retard, et ajoute une tâche correspondante s’il n’en a pas déjà une. La vérification a lieu chaque jour ouvré, même si aucun nouveau message n’est arrivé. Rien n’est envoyé sans votre accord.

## Pipeline

**Pipeline**, en haut d’un tableau, totalise la valeur des projets en cours par étape et les clôtures prévues pour chaque mois, d’après leurs dates de clôture. Les projets gagnés, perdus ou bloqués ne sont pas en cours. Le total des projets gagnés ce mois-ci s’affiche séparément.

Les valeurs sont en euros, sauf si votre Machine est configurée dans une autre devise. Avec **Propriétaire** dans les filtres, seuls vos projets sont comptabilisés.

## Tableau d’un collègue

Dans **Équipe**, les tableaux que vos collègues partagent s’affichent à côté des vôtres. Ceux qui contiennent le plus de vos projets apparaissent en premier. L’en-tête indique à qui appartient le tableau et avec qui il est partagé : toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou uniquement les collègues choisis par cette personne (« Ada a partagé ce tableau avec vous »).

Chaque projet indique le dernier événement et sa date : la ligne la plus récente partagée avec l’équipe, ou son dernier déplacement si celui-ci est plus récent. Sur un tableau qui contient les projets de plusieurs collègues, cette ligne indique aussi à qui il appartient (« par Ada »).

Le tableau d’un collègue peut comporter moins de projets que ce qu’il voit : un projet qu’il garde privé ou qui contient une conversation personnelle ne quitte jamais sa Machine. Une personne marquée comme personnelle pour ce collègue n’apparaît pas dans les projets partagés. Sur votre propre tableau, l’en-tête indique « Partagé avec l’équipe » et le nombre de projets qui restent privés. Ces projets sont signalés par un cadenas.

**Les miens**, **M’attend** et **Tout** permettent de choisir ce qu’affiche un tableau partagé et la liste des projets de l’équipe. Les miens regroupe les projets auxquels vous participez : un fil de discussion associé, un projet dont vous êtes propriétaire ou une tâche à vous qui les concerne. M’attend regroupe les projets qui nécessitent votre intervention : une tâche en cours à leur sujet ou un fil dont le dernier message vous était destiné.

Chaque projet apparaît comme sur le tableau de son propriétaire, dans le même ordre : son organisation, le temps écoulé depuis la dernière ligne partagée, la prochaine étape et « Sans réponse depuis N jours ». Une prochaine étape ou une raison tirée d’un message qui reste privé ne s’affiche pas. Le reste d’une étape est regroupé sous **Afficher N de plus**. Rien de tout cela ne modifie ce qui est partagé.

Sur tous les tableaux, un projet qui porte le nom du tableau s’affiche sans ce nom (« Annonces : Acme » apparaît sous la forme « Acme » sur le tableau Annonces).
