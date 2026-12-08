---
title: Projets
area: graph
summary: Ce qui se passe, repéré dans vos messages ou ajouté manuellement, sur des tableaux avec des étapes comme les affaires dans un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: c9ab2b2aeaccae70
---
Votre Machine nomme les projets d’après le sujet de vos messages. Les messages qui semblent liés à un projet apparaissent comme « probablement lié ». Renommer un projet avec le nom d’un autre projet depuis sa page les regroupe. Sinon, **Modifier** indique que ce nom est déjà pris. Vous pouvez aussi les gérer manuellement, comme des affaires dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur un téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, un tableau et une étape (ou **+ Nouveau tableau** : nommez-le, vérifiez les étapes suggérées par The Machine, supprimez-en une ou ajoutez les vôtres. Le projet sera placé à la première étape à l’enregistrement), une organisation (recherchez-la dans votre Graph ou **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà présents dans votre Graph et dont le nom est similaire s’affichent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page d’un projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tous les éléments ci-dessus. **Enregistrer** s’active dès qu’une modification est apportée. Si un projet n’est rattaché à aucun tableau, sa page affiche **Le mettre sur un tableau**. Si aucun tableau n’existe encore, un nouveau tableau est créé.
- **Gagné** ou **Perdu**, avec la raison, pour une affaire : un projet avec une valeur ou une date de clôture prévue, ou sur un tableau qui en contient une. Un projet gagné passe à la dernière étape du tableau, un projet perdu à « En suspens » ou « Refusé ». Pour les autres projets, le statut devient **Fait**. **Rouvrir** annule cette action.
- **Archiver** retire le projet du tableau et des listes. Un nouveau message à son sujet le réaffiche.
- **Supprimer** le supprime définitivement. Ses messages et les personnes associées sont conservés.

## Description

Une ou deux phrases sous le nom du projet indiquent de quoi il s’agit et où il en est. Votre Machine rédige cette description à partir des messages, tâches, promesses, informations et de l’étape du projet, puis la met à jour en cas de changement, par exemple à la réception d’un nouveau message, lors d’un changement d’étape, ou si le projet est gagné ou perdu. Tant qu’il n’y a rien de précis à dire, aucune description ne s’affiche.

Modifiez-la sous **Description** dans **Modifier** sur la page du projet. Elle vous appartient alors : la mention « Modifiée par vous » s’affiche et votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, la confie de nouveau à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Dans un projet Travail partagé, votre équipe ne voit la description que si elle a aussi accès à tous les éléments sur lesquels elle s’appuie. Vos modifications restent privées.

## Déplacer un projet

Faites glisser un projet vers la colonne d’une autre étape, même si elle se trouve loin dans une longue colonne. Si vous approchez du bord d’un tableau qui défile horizontalement, celui-ci défile aussi. Sur un téléphone ou avec le clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement reste en place jusqu’à ce qu’un message plus récent le modifie.

**Étapes**, en haut d’un tableau, n’affiche que les étapes que vous choisissez, pour ce tableau. **Effacer** permet de toutes les réafficher.

Sous une étape, « 4 sans réponse depuis plus de 10 jours » : appuyez dessus pour n’afficher que ces projets, sur le tableau et dans la liste. Appuyez de nouveau pour tout afficher.

Chaque carte indique l’étape suivante, la raison du déplacement et sa date. Dans un coin, elle indique aussi le temps écoulé depuis votre dernier contact, par exemple « 3 j » ou « aujourd’hui ». Un nom qui commence comme beaucoup d’autres, par exemple « Vente : Acme » pour l’organisation Acme, s’affiche sous la forme « Acme ».

## Scinder un projet

Si un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de créer deux à quatre projets, chacun avec un nom, une phrase descriptive et la répartition des fils de discussion, tâches et personnes. Rien ne change pour le moment : renommez les projets, déplacez les éléments d’une partie à l’autre, laissez-en sur le projet ou retirez-les, puis confirmez.

Les nouveaux projets restent sur le même tableau et à la même étape, et sont partagés avec les mêmes personnes que le projet d’origine, jamais avec davantage de personnes. La page indique alors en quoi le projet a été scindé, avec **Annuler** pour tout rétablir.

## Un projet par sujet

Un projet correspond à un seul sujet, avec les mêmes personnes ou un même objectif, comme une affaire avec son partenaire et son client, ou un événement. Un même type de message envoyé à plusieurs personnes différentes, comme des invitations, des propositions ou des candidatures, ne constitue pas un seul projet : chaque personne qui répond a son propre projet, et les messages restés sans réponse ne sont associés à aucun projet.

Votre Machine n’ajoute pas une nouvelle conversation à un projet qui regroupe déjà plusieurs contacts distincts sans lien entre eux. De même, si une vérification propose de créer un projet pour un e-mail ou un fil Slack déjà associé à un projet sur un tableau, le fil reste sur ce projet : une conversation, une carte. Vos choix prévalent toujours.

Lorsqu’un projet regroupe déjà de nombreux contacts distincts, sa page l’indique, par exemple : « Regroupe 40 contacts distincts, dont 35 sans réponse. » **Scinder…** propose alors un projet pour chaque contact qui a répondu, en l’ajoutant à son projet s’il en a déjà un, et retire les messages restés sans réponse. Rien n’est supprimé, et **Annuler** permet de tout rétablir. **Garder ensemble** conserve le projet tel quel.

## Les tâches d’un projet

Une tâche peut être associée à un seul projet. Votre Machine la choisit si son fil de discussion ou les personnes concernées sont associés à un seul projet ouvert. Le nom du projet s’affiche alors sous le titre de la tâche. **Projet** sous **Détails** de la tâche, ou **Rattacher à un projet** dans le menu de commandes (Ctrl K), permet de modifier le projet associé ou de le retirer. Votre choix est conservé.

La page d’un projet répertorie ses tâches sous **Tâches**, les tâches ouvertes en premier. Le tableau indique le nombre de tâches ouvertes. Associer une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que les éléments provenant de messages partagés.

Une fois par semaine, votre Machine recherche les projets qui n’ont plus bougé : aucune nouveauté depuis au moins 10 jours, aucune tâche ouverte et aucune promesse. Pour trois projets maximum, elle ajoute une tâche indiquant une prochaine action précise, comme « Envoyer le bon de commande signé à Sam », liée au message dont elle est tirée. Si aucune action claire ne se dégage, elle n’ajoute rien. Si vous écartez une suggestion, ce projet ne vous sera plus proposé pendant quatre semaines.

Si l’action consiste à préparer quelque chose qu’on vous a demandé par écrit, comme un plan ou des réponses, la tâche est marquée **Préparée**. Rien n’est envoyé avant votre approbation. Pour toute autre action, comme prendre une décision ou faire quelque chose en personne, c’est à vous de vous en charger.

## L’organisation d’un projet

Chaque projet peut être associé à une seule organisation. Celle-ci s’affiche sur la page du projet, dans la liste et sur le tableau, avec un lien.

Si personne n’en a choisi, votre Machine la détermine à partir des personnes associées au projet et de ses messages, sans tenir compte de vos collègues. Elle ne le fait que si une organisation représente clairement l’autre partie : les adresses personnelles comme Gmail ne comptent jamais, et un projet qui implique plusieurs entreprises n’en reçoit aucune. Le formulaire du projet indique alors « Selon les personnes ».

Elle attend aussi que vous ayez écrit à quelqu’un de cette organisation ou l’ayez rencontré. Un message d’un inconnu n’associe donc jamais son organisation au projet.

Une vérification compare ensuite l’organisation au sujet du projet : si elle correspond uniquement au lieu de travail d’une personne associée au projet, comme l’employeur d’un ami pour un concert, elle est retirée.

Votre choix dans **Modifier** est toujours conservé, même si vous retirez l’organisation. **Même organisation que…** regroupe les projets d’une organisation, et **Séparer** les dissocie.

## Tableaux

Des projets du même type répartis en étapes, comme un pipeline d’évaluation. Le menu **⋯** d’un tableau propose **Modifier le tableau** (nom, étapes, projets associés), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications continuent d’ajouter les projets correspondants et de les placer à une étape. En cas d’incertitude, le tableau affiche « 2 projets pourraient être associés ici » : **Ajouter** ou **Exclure**. Cochez quelques projets, ou **Tout sélectionner**, pour les traiter d’un coup. Vous pouvez utiliser **Annuler** juste après si vous changez d’avis. Si un projet regroupe plusieurs interlocuteurs, il devient un projet par interlocuteur lorsque vous l’ajoutez.

Un nouveau tableau, ou un tableau suggéré que vous enregistrez, parcourt une fois tout votre historique. Il crée un projet pour chaque organisation correspondante et les place à une étape. Pendant l’opération, l’en-tête affiche « Analyse de votre historique… », puis indique le nombre de projets ajoutés et le nombre de projets qui attendent votre intervention. Un tableau réservé à vous seul reste privé.

**Relances…** dans le menu **⋯** d’un tableau permet de relancer automatiquement les personnes qui ne répondent pas. Consultez [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, sous **Modifier** sur n’importe quel projet, sur un tableau ou non, indique en termes simples ce qui permet de le terminer et quelle preuve le confirme : **Une page en ligne** (The Machine ouvre le lien de leur message et vérifie que la page contient un lien vers vous) ou **Leur message**. Les vérifications peuvent proposer une option pour les annonces de partenaires.

Une vérification déplace un projet vers la dernière étape uniquement si la preuve correspondante est trouvée. Cette preuve est associée sur la page du projet. Si le projet n’est sur aucun tableau, il est plutôt marqué comme terminé, avec **Annuler** dans son menu **⋯**, sous Modifications récentes.

Si vous modifiez **Terminé quand** par la suite et que la preuve d’un projet terminé ne correspond plus, le projet est rouvert et sa tâche suit la nouvelle condition. Vous pouvez toujours le marquer manuellement **Fait** ou **Gagné**. La page indique aussi ce qui bloque le projet (aucune réponse depuis plus de 10 jours, promesse en retard) et ajoute une tâche pour y remédier si aucune n’existe déjà. La vérification a lieu chaque jour ouvré, même si aucun nouveau message n’est arrivé. Rien n’est envoyé sans votre accord.

## Pipeline

**Pipeline**, en haut d’un tableau, calcule la valeur totale des projets ouverts à chaque étape, ainsi que le montant dont la clôture est prévue chaque mois, d’après leurs dates de clôture. Les projets gagnés, perdus ou en suspens ne sont pas considérés comme ouverts. Les projets gagnés ce mois-ci sont affichés à part.

Les valeurs sont en euros, sauf si votre Machine est configurée avec une autre devise. Avec **Propriétaire** dans les filtres, seuls vos projets sont comptabilisés.

## Le tableau d’un collègue

Sous **Équipe**, les tableaux partagés par vos collègues s’affichent à côté des vôtres, en commençant par ceux qui contiennent le plus de vos projets. L’en-tête indique à qui appartient le tableau et avec qui il est partagé : toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou uniquement les collègues choisis (« Ada a partagé ce tableau avec vous »).

Chaque projet indique le dernier événement et sa date : la ligne la plus récente partagée avec l’équipe, ou le dernier déplacement du projet si celui-ci est plus récent. Sur un tableau qui contient les projets de plusieurs collègues, cette ligne précise à qui il appartient, par exemple « par Ada ».

Le tableau d’un collègue peut contenir moins de projets que ceux qu’il voit : un projet qu’il a gardé privé, ou qui comprend une conversation personnelle, ne quitte jamais sa Machine. Une personne considérée comme personnelle pour lui n’apparaît pas dans les projets partagés. Sur votre propre tableau, l’en-tête indique « Partagé avec l’équipe » et le nombre de projets qui restent privés. Ces projets affichent un cadenas.

**Les miens**, **M’attend** et **Tout** permettent de filtrer les projets affichés sur un tableau partagé et dans la liste de projets de l’équipe. **Les miens** affiche les projets auxquels vous participez : un de leurs fils de discussion, un projet dont vous êtes propriétaire ou l’une de vos tâches les concernant. **M’attend** affiche les projets qui attendent votre intervention : un projet avec une tâche ouverte qui vous concerne, ou un fil dont le dernier message vous était destiné.

Chaque projet s’affiche comme sur le tableau de son propriétaire, dans le même ordre : son organisation, le temps écoulé depuis sa dernière ligne partagée, la prochaine action et la mention « Sans réponse depuis N jours ». La prochaine action ou la raison qui provient d’un message privé ne s’affiche pas. Le reste d’une étape est regroupé sous **Afficher les N suivants**. Rien de tout cela ne change ce qui est partagé.

Sur tous les tableaux, un projet qui porte le nom de son tableau s’affiche sans celui-ci (« Annonces : Acme » devient « Acme » sur le tableau Annonces).
