---
title: Projets
area: graph
summary: Ce qui se passe, repéré dans vos messages ou ajouté à la main, sur des tableaux avec des étapes comme les affaires dans un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: d78493b1b8a2e6e0
---
Votre Machine nomme les projets en fonction du contenu de vos messages. Les messages qui semblent en faire partie s’affichent comme « probablement lié à ce projet ». Renommer un projet avec le nom d’un autre projet les regroupe. Vous pouvez aussi les gérer à la main, comme des affaires dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, un tableau et une étape (ou **+ Nouveau tableau** : donnez-lui un nom, vérifiez les étapes suggérées par The Machine, retirez-en une ou ajoutez les vôtres. Le projet sera placé à sa première étape quand vous l’enregistrerez), une organisation (recherchez-la dans votre Graph ou **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà présents dans votre Graph avec un nom similaire s’affichent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page du projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tous les éléments ci-dessus. **Enregistrer** s’active dès qu’un élément change. Un projet qui n’est sur aucun tableau propose **Le mettre sur un tableau** sur sa page. Si vous n’avez pas encore de tableau, cela en crée un.
- **Gagné** ou **Perdu**, avec la raison, pour une affaire : un projet avec une valeur ou une date de clôture prévue, ou sur un tableau qui en comporte une. « Gagné » le déplace à la dernière étape du tableau, « Perdu » à « Bloqué » ou « Refusé ». Les autres projets se terminent avec **Fait**. **Rouvrir** annule cette action.
- **Archiver** retire le projet du tableau et des listes. Un nouveau message à son sujet le réactive.
- **Supprimer** le supprime définitivement. Ses messages et ses personnes sont conservés.

## Description

Une ou deux phrases sous le nom d’un projet pour indiquer de quoi il s’agit et où il en est. Votre Machine la rédige à partir des messages, tâches, promesses, faits et de l’étape du projet, puis la met à jour quand quelque chose change, par exemple à la réception d’un nouveau message, au changement d’étape ou en cas de gain ou de perte. Si elle n’a encore rien de précis à dire, aucune description ne s’affiche.

Modifiez-la sous **Description**, dans **Modifier** sur la page du projet. Elle vous appartient alors : « Modifié par vous ». Votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, la confie à nouveau à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Sur un projet Work partagé, votre équipe ne voit la description que si tous les éléments sur lesquels elle s’appuie lui ont aussi été partagés. La description que vous avez modifiée reste privée.

## Déplacer un projet

Faites-le glisser vers la colonne d’une autre étape, même si elle se trouve loin dans une longue colonne. Près du bord d’un tableau qui défile horizontalement, le tableau défile avec le projet. Sur téléphone ou au clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement reste en place jusqu’à ce qu’un message plus récent le déplace.

**Étapes**, en haut d’un tableau, affiche uniquement les étapes que vous choisissez pour ce tableau. **Effacer** les affiche toutes à nouveau.

« 4 sans réponse depuis plus de 10 jours » sous une étape : touchez cette indication pour afficher uniquement ces projets sur le tableau et dans la liste. Touchez-la à nouveau pour tout afficher.

## Scinder un projet

Quand un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de créer deux à quatre projets. Pour chacun, elle propose un nom, une phrase de description et les fils de discussion, tâches et personnes à y placer. Rien ne change pour le moment : renommez les projets, déplacez les éléments vers une autre partie, laissez-les dans le projet ou retirez-les, puis confirmez.

Les nouveaux projets restent sur le même tableau et à la même étape, et sont partagés avec les mêmes personnes que le projet initial, jamais avec davantage de personnes. La page indique ensuite en quoi le projet a été scindé, avec **Annuler** pour tout rétablir.

## Un projet par activité

Un projet correspond à une activité avec les mêmes personnes ou un même objectif, comme une affaire avec un partenaire et un client, ou une fête. Un même type de message envoyé à plusieurs personnes distinctes, comme des invitations, des propositions ou des candidatures, ne constitue pas un seul projet : chaque personne qui répond a son propre projet, et les messages sans réponse ne sont associés à aucun projet.

Votre Machine ne rattache pas une nouvelle conversation à un projet qui comprend déjà plusieurs contacts distincts sans contact commun. Vos propres choix restent toujours prioritaires.

Quand un projet regroupe déjà de nombreux contacts distincts, sa page l’indique, par exemple : « Regroupe 40 contacts distincts, dont 35 n’ont jamais répondu. » **Scinder…** propose alors de créer un projet pour chaque contact qui a répondu, et de l’ajouter à son projet existant, le cas échéant. Les messages sans réponse sont retirés. Rien n’est supprimé, et **Annuler** permet de tout rétablir. **Garder ensemble** conserve le projet tel quel.

## Les tâches d’un projet

Une tâche peut être associée à un projet. Votre Machine l’y rattache si son fil de discussion ou les personnes concernées sont associés à un seul projet ouvert. Le nom du projet s’affiche alors sous le titre de la tâche. **Projet** sous **Détails** de la tâche, ou **Rattacher à un projet** dans le menu des commandes (Ctrl K), permet de modifier le projet associé ou de le retirer. Votre choix est conservé.

La page d’un projet affiche ses tâches sous **Tâches**, en commençant par celles qui sont ouvertes. Le tableau indique leur nombre. Associer une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que les éléments provenant de messages partagés.

Une fois par semaine, votre Machine recherche les projets inactifs : aucune nouveauté depuis au moins 10 jours, aucune tâche ouverte et aucune promesse en cours. Pour trois projets au maximum, elle ajoute une tâche avec une prochaine étape précise, par exemple « Envoyer à Sam le bon de commande signé », associée au message d’origine. Si aucune étape claire ne se dégage, elle n’ajoute rien. Si vous écartez une suggestion, le projet ne sera pas proposé à nouveau pendant quatre semaines.

Si l’étape consiste à rédiger quelque chose qu’on vous a demandé, comme un plan ou des réponses, la tâche est marquée **Préparée**. Rien n’est envoyé avant votre approbation. Les autres tâches, comme prendre une décision ou faire quelque chose en personne, restent à votre charge.

## L’organisation d’un projet

Chaque projet peut être associé à une seule organisation. Celle-ci apparaît sur sa page, dans la liste et sur le tableau, avec un lien.

Si personne n’en a choisi une, votre Machine l’identifie à partir des personnes et des messages du projet, sans tenir compte de vos collègues. Elle le fait uniquement si une organisation correspond clairement à l’autre partie : une adresse personnelle comme Gmail ne compte jamais, et un projet qui concerne plusieurs entreprises n’est associé à aucune organisation. Le formulaire du projet indique alors « Déduite des personnes ».

Elle attend aussi que vous ayez écrit à quelqu’un de cette organisation ou que vous l’ayez rencontré. Un e-mail d’un inconnu n’associe donc jamais son organisation à un projet.

Une vérification compare ensuite l’organisation au sujet du projet : si elle correspond uniquement au lieu de travail d’une personne concernée, comme l’employeur d’un ami pour un concert, elle est retirée.

Votre choix dans **Modifier** est toujours conservé, même si vous retirez l’organisation. **Même organisation que…** déplace les projets d’une organisation, et **Séparer** les déplace à nouveau.

## Tableaux

Des projets du même type organisés en étapes, comme un pipeline d’évaluation. Le menu **⋯** d’un tableau propose **Modifier le tableau** (nom, étapes et projets associés), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications ajoutent les projets correspondants et les placent dans une étape. En cas d’incertitude, le tableau affiche « 2 projets pourraient être associés ici » : **Ajouter** ou **Exclure**. Cochez quelques projets ou utilisez **Tout sélectionner** pour les traiter ensemble. Si vous changez d’avis, utilisez **Annuler** juste après. Si un projet regroupe plusieurs contreparties, l’ajout le divise en un projet par contrepartie.

Un nouveau tableau, ou un tableau suggéré que vous enregistrez, passe une fois en revue tout votre historique. Il crée un projet pour chaque organisation correspondante et le place dans une étape. L’en-tête affiche « Parcours de votre historique… » pendant l’opération, puis indique le nombre de projets ajoutés et le nombre de projets qui attendent votre intervention. Un tableau privé reste visible uniquement par vous.

**Relances…** dans le menu **⋯** d’un tableau permet de relancer automatiquement les personnes qui ne répondent pas. Consultez [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, sous **Modifier** sur n’importe quel projet, avec ou sans tableau, indique en termes simples ce qui permet de le terminer et la preuve à utiliser : **Une page en ligne** (The Machine ouvre le lien contenu dans leur message et vérifie qu’il renvoie vers vous) ou **Leur message**. Les vérifications en proposent une pour les inscriptions de partenaires.

Une vérification ne déplace un projet à la dernière étape que si elle trouve la preuve indiquée, qui est associée à sa page. Un projet qui n’est sur aucun tableau est plutôt marqué comme terminé. Pour annuler, utilisez **Annuler** dans son menu **⋯**, sous Modifications récentes.

Si vous modifiez **Terminé quand** par la suite et que la preuve associée à un projet terminé ne correspond plus, le projet est rouvert et sa tâche est mise à jour. Vous pouvez toujours utiliser **Fait** ou **Gagné** manuellement. La page indique aussi ce qui bloque le projet (aucune réponse depuis plus de 10 jours, promesse en retard) et ajoute une tâche si aucune n’est encore associée. La vérification a lieu chaque jour ouvré, même si aucun nouveau message n’est arrivé. Rien n’est envoyé sans votre accord.

## Pipeline

**Pipeline**, en haut d’un tableau, additionne la valeur des projets ouverts à chaque étape et indique ceux dont la clôture est prévue chaque mois, d’après leur date de clôture. Les projets gagnés, perdus ou bloqués ne sont pas ouverts. Les gains du mois s’affichent à part.

Les valeurs sont en euros, sauf si votre Machine est configurée dans une autre devise. Avec **Propriétaire** dans les filtres, seuls vos projets sont pris en compte.

## Le tableau d’un collègue

Dans **Équipe**, les tableaux partagés par vos collègues s’affichent à côté des vôtres, en commençant par ceux qui contiennent le plus de vos projets. L’en-tête indique à qui appartient le tableau et avec qui il est partagé : toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou uniquement les collègues choisis (« Ada a partagé ce tableau avec vous »).

Chaque projet indique le dernier événement et sa date : la ligne la plus récente partagée avec l’équipe, ou le dernier déplacement s’il est plus récent. Sur un tableau qui contient des projets de plusieurs collègues, la ligne indique aussi qui en est à l’origine (« par Ada »).

Un tableau de collègue peut contenir moins de projets que ce qu’il voit : un projet qu’il garde privé ou qui contient une conversation personnelle ne quitte jamais sa Machine. Les personnes qu’il considère comme personnelles ne sont pas associées aux projets partagés. Sur votre tableau, l’en-tête indique « Partagé avec l’équipe » et le nombre de projets qui restent privés. Ces projets sont signalés par un cadenas.

**Les miens**, **M’attend** et **Tout** permettent de choisir les projets affichés sur un tableau partagé et dans la liste des projets de l’équipe. « Les miens » affiche les projets qui vous concernent : un fil de discussion associé, un projet dont vous êtes propriétaire ou une tâche à vous qui le concerne. « M’attend » affiche ceux qui nécessitent votre intervention : une tâche ouverte à votre sujet ou un fil dont le dernier message vous a été adressé.

Chaque projet s’affiche comme sur le tableau de son propriétaire, dans le même ordre : organisation, nombre de jours à l’étape, prochaine étape et « Sans réponse depuis N jours ». Les prochaines étapes et les raisons provenant de messages qui restent privés ne s’affichent pas. Le reste d’une étape est masqué sous **Afficher N de plus**. Rien de tout cela ne change les éléments partagés.

Sur un tableau, un projet portant le même nom que son tableau s’affiche sans le nom du tableau (« Inscriptions : Acme » apparaît comme « Acme » dans Inscriptions).
