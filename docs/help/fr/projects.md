---
title: Projets
area: graph
summary: Ce qui se passe, repéré dans vos messages ou ajouté manuellement, sur des tableaux avec des étapes comme les ventes dans un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: 293734f3a5118b88
---
Votre Machine nomme les projets selon le sujet de vos messages. Les messages qui semblent s’y rapporter sont indiqués comme « probablement liés ». Renommer un projet avec le nom d’un autre projet les regroupe. Vous pouvez aussi les gérer manuellement, comme des ventes dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur un téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, un tableau et une étape (ou **+ Nouveau tableau** : nommez-le, et le projet sera placé sur sa première étape à l’enregistrement), une organisation (cherchez dans votre Graph, ou **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà présents dans votre Graph et portant un nom similaire s’affichent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page d’un projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tous les éléments ci-dessus. **Enregistrer** s’active dès qu’un élément change. Un projet qui n’est sur aucun tableau propose **Le mettre sur un tableau** sur sa page. Si vous n’avez pas encore de tableau, un nouveau tableau est créé.
- **Gagné** ou **Perdu**, avec le motif, pour une vente : un projet avec une valeur ou une date de clôture prévue, ou sur un tableau qui en contient un. Gagné le déplace vers la dernière étape du tableau, et Perdu vers « Bloqué » ou « refusé ». Les autres projets se terminent avec **Fait**. **Rouvrir** annule cette action.
- **Archiver** le retire du tableau et des listes. Un nouveau message à son sujet le rétablit.
- **Supprimer** le retire définitivement. Ses messages et ses personnes restent.

## Description

Une ou deux phrases sous le nom du projet : de quoi il s’agit et où il en est. Votre Machine rédige la description à partir des messages, tâches, promesses, faits et de l’étape du projet, puis la met à jour en cas de changement, par exemple à la réception d’un nouveau message, lors d’un changement d’étape ou quand le projet est gagné ou perdu. Tant qu’il n’y a rien de précis à dire, aucune description ne s’affiche.

Modifiez-la sous **Description**, dans **Modifier** pour le projet. Elle vous appartient alors : la mention « Modifié par vous » s’affiche, et votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, permet de la confier à nouveau à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Sur un projet Travail partagé, votre équipe ne voit la description que si tous les éléments qui la composent lui ont également été partagés. La modification que vous avez faite reste privée.

## Déplacer un projet

Faites-le glisser vers la colonne d’une autre étape, même tout en bas d’une longue colonne. Près du bord d’un tableau qui défile horizontalement, le tableau défile aussi. Sur un téléphone ou avec le clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement reste en place jusqu’à ce qu’un message plus récent le modifie.

**Étapes**, en haut d’un tableau, affiche uniquement les étapes que vous choisissez, pour chaque tableau. **Effacer** les affiche toutes à nouveau.

« 4 sans réponse depuis 10 jours ou plus » sous une étape : touchez cette mention pour n’afficher que ces projets sur le tableau et dans la liste. Touchez-la à nouveau pour tout afficher.

## Scinder un projet

Quand un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de créer deux à quatre nouveaux projets. Chacun comprend un nom, une description et la répartition des fils de discussion, tâches et personnes. Rien ne change pour le moment : renommez les projets, déplacez des éléments vers une autre partie, laissez-les dans le projet ou retirez-les, puis confirmez.

Les nouveaux projets restent sur le même tableau et à la même étape, et sont partagés avec les mêmes personnes que le projet d’origine, jamais avec plus de personnes. La page indique ensuite en quoi le projet a été scindé, avec **Annuler** pour tout rétablir.

## Un projet par sujet de travail

Un projet porte sur un seul sujet de travail avec les mêmes personnes ou un même objectif, comme une vente avec son partenaire et son client, ou une fête. Des messages du même type envoyés à plusieurs personnes différentes, comme des invitations, des propositions ou des candidatures, ne forment pas un seul projet : chaque personne qui répond a son propre projet, et les messages restés sans réponse ne sont pas associés à des projets.

Votre Machine n’associe pas une nouvelle conversation à un projet qui regroupe déjà plusieurs contacts distincts sans contact commun. Vos choix ont toujours la priorité.

Quand un projet regroupe déjà de nombreux contacts distincts, sa page l’indique, par exemple : « Regroupe 40 contacts distincts, dont 35 n’ont jamais répondu. » **Scinder…** propose alors de créer un projet par contact ayant répondu, de l’ajouter à son propre projet s’il en a déjà un, et de retirer les messages restés sans réponse. Rien n’est supprimé, et **Annuler** rétablit le projet. **Garder ensemble** le conserve tel quel.

## Les tâches d’un projet

Une tâche peut être associée à un seul projet. Votre Machine la sélectionne lorsque son fil de discussion ou les personnes concernées sont associés à un seul projet ouvert. Le nom du projet apparaît alors sous le titre de la tâche. **Projet** sous **Détails** de la tâche, ou **Rattacher à un projet** dans le menu des commandes (Ctrl K), permet de le modifier ou de retirer le projet. Votre choix est conservé.

La page d’un projet répertorie ses tâches sous **Tâches**, en commençant par celles qui sont ouvertes, et le tableau indique leur nombre. Associer une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que les éléments provenant de messages partagés.

Une fois par semaine, votre Machine recherche les projets inactifs : rien de nouveau depuis 10 jours ou plus, aucune tâche ouverte et aucune promesse. Pour trois projets au maximum, elle ajoute une tâche indiquant une prochaine étape précise, par exemple « Envoyer le bon de commande signé à Sam », associée au message correspondant. Si aucune étape claire ne se dégage, elle n’ajoute rien. Si vous écartez une suggestion, ce projet ne vous sera pas proposé à nouveau pendant quatre semaines.

Quand l’étape consiste à préparer quelque chose qu’on vous a demandé par écrit, comme un plan ou des réponses, la tâche est **Préparée**. Rien n’est envoyé tant que vous ne l’avez pas approuvé. Pour le reste, comme une décision ou une action à faire en personne, vous gardez la main.

## L’organisation d’un projet

Chaque projet peut être associé à une organisation. Celle-ci apparaît avec un lien sur la page du projet, dans la liste et sur le tableau.

Si personne n’en a choisi une, votre Machine la détermine à partir des personnes associées au projet et de ses messages, sans tenir compte de vos collègues. Elle ne le fait que si une organisation correspond clairement à l’autre partie : une adresse e-mail personnelle comme Gmail ne compte jamais, et un projet impliquant plusieurs entreprises reste sans organisation. Le formulaire du projet indique alors « D’après les personnes ».

Votre Machine attend aussi que vous ayez écrit à quelqu’un de cette organisation ou l’ayez rencontré. Ainsi, un message reçu d’un inconnu n’associe jamais son organisation au projet.

Une vérification compare ensuite l’organisation au sujet du projet. Si elle n’est que l’employeur d’une personne associée au projet, par exemple l’employeur d’un ami qui organise un concert, elle est retirée.

Votre choix dans **Modifier** est toujours conservé, même si vous retirez l’organisation. **Même organisation que…** regroupe les projets d’une organisation, et **Séparer** les dissocie à nouveau.

## Tableaux

Des projets du même type, organisés par étape, comme un pipeline d’évaluation. Menu **⋯** d’un tableau : **Modifier le tableau** (nom, étapes et projets associés), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications ajoutent les projets correspondants et les placent à une étape. En cas d’incertitude, le tableau indique « 2 projets pourraient être associés ici » : **Ajouter** ou **Exclure**. Cochez quelques projets ou **Tout sélectionner** pour les traiter en une seule fois. Vous pouvez ensuite utiliser **Annuler** immédiatement si vous changez d’avis. Si un projet regroupe plusieurs interlocuteurs, il est transformé en un projet par interlocuteur lorsque vous l’ajoutez.

Un nouveau tableau, ou un tableau suggéré que vous enregistrez, parcourt une fois tout votre historique. Il crée un projet par organisation correspondante et place chacun à une étape. L’en-tête indique « Parcours de votre historique… » pendant l’opération, puis le nombre de projets ajoutés et ceux qui attendent votre décision. Un tableau privé reste visible uniquement par vous.

**Relances…** dans le menu **⋯** d’un tableau permet d’envoyer automatiquement des relances si quelqu’un ne répond pas. Consultez [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, sous **Modifier** dans n’importe quel projet, sur un tableau ou non, indique en termes simples ce qui marquera la fin du projet, ainsi que la preuve correspondante : **Une page en ligne** (The Machine ouvre le lien reçu dans un message et vérifie que la page contient un lien vers vous) ou **Leur message**. Les vérifications proposent cette option pour les annonces de partenaires.

Une vérification ne déplace un projet à la dernière étape que lorsque la preuve correspondante est présente et liée sur sa page. Si le projet n’est sur aucun tableau, il est marqué comme terminé. Vous pouvez utiliser **Annuler** dans son menu **⋯**, sous Modifications récentes.

Si vous modifiez **Terminé quand** plus tard et que la preuve d’un projet terminé ne correspond plus, le projet est rouvert. Sa tâche est mise à jour en conséquence. Vous pouvez toujours le marquer manuellement **Fait** ou **Gagné**. La page indique aussi ce qui le bloque (aucune réponse depuis 10 jours ou plus, une promesse en retard) et ajoute une tâche pour y remédier si le projet n’en a pas. La vérification a lieu chaque jour ouvré, même si aucun nouveau message n’est arrivé. Rien n’est envoyé sans votre accord.

## Pipeline

**Pipeline**, en haut d’un tableau, additionne la valeur des projets ouverts pour chaque étape, ainsi que la valeur des projets dont la clôture est prévue chaque mois, d’après leur date de clôture. Les projets gagnés, perdus ou bloqués ne sont pas considérés comme ouverts. Le montant remporté ce mois-ci est affiché à part.

Les valeurs sont en euros, sauf si votre Machine est configurée dans une autre devise. Lorsque vous sélectionnez **Propriétaire** dans Filtrer, seuls vos projets sont pris en compte.

## Le tableau d’un collègue

Dans **Équipe**, les tableaux partagés par vos collègues apparaissent à côté des vôtres, en commençant par ceux qui contiennent le plus de vos projets. L’en-tête indique à qui appartient le tableau et avec qui il est partagé : avec toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou uniquement avec les collègues choisis (« Ada a partagé ce tableau avec vous »).

Chaque projet indique le dernier événement et sa date : la dernière ligne partagée avec l’équipe, ou le dernier déplacement du projet si celui-ci est plus récent. Sur un tableau qui contient les projets de plusieurs collègues, la ligne se termine par le nom de la personne concernée (« par Ada »).

Le tableau d’un collègue peut contenir moins de projets que son propre tableau : un projet qu’il a gardé privé, ou qui contient une conversation personnelle, ne quitte jamais sa Machine. Les personnes qu’il a marquées comme personnelles ne sont pas associées aux projets partagés. Sur votre propre tableau, l’en-tête indique « Partagé avec l’équipe » et le nombre de projets qui restent privés. Ces projets sont marqués d’un cadenas.

**Les miens**, **M’attend** et **Tout** permettent de filtrer le contenu d’un tableau partagé et la liste des projets de l’équipe qui l’accompagne. « Les miens » affiche les projets qui vous concernent : vous participez à un fil de discussion, vous êtes responsable du projet ou l’une de vos tâches y est associée. « M’attend » affiche les projets qui nécessitent votre intervention : une tâche ouverte vous concerne, ou le dernier message d’un fil de discussion vous était destiné.

Chaque projet s’affiche comme sur le tableau de son propriétaire, dans le même ordre : son organisation, le nombre de jours passés à l’étape, la prochaine étape et « Aucune réponse depuis N jours ». Les prochaines étapes et les motifs provenant d’un message qui reste privé ne s’affichent pas. Le reste d’une étape est regroupé sous **Afficher N de plus**. Rien de tout cela ne modifie les éléments partagés.

Sur n’importe quel tableau, si un projet porte le nom de son tableau, ce nom n’est pas répété (« Annonces : Acme » s’affiche sous le nom « Acme » sur le tableau Annonces).
