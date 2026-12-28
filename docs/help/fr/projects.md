---
title: Projets
area: graph
summary: Ce que vous avez en cours, repéré dans vos messages ou ajouté manuellement, sur des tableaux avec des étapes comme les affaires dans un CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 896b0887ab069929
---
Votre Machine nomme les projets d’après le sujet de vos messages. Les messages qui semblent s’y rapporter apparaissent comme « probablement lié ». Renommer un projet avec le nom d’un autre projet depuis sa page les fusionne. **Modifier** indique alors que ce nom est déjà pris. Vous pouvez aussi les gérer manuellement, comme des affaires dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, choisissez un tableau et une étape (ou **+ Nouveau tableau** : nommez-le, vérifiez les étapes que The Machine vous propose, supprimez-en une ou ajoutez les vôtres. Le projet sera placé à la première étape quand vous l’enregistrerez), une organisation (cherchez-la dans votre Graph ou **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà présents dans votre Graph avec un nom similaire s’affichent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page d’un projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tout ce qui précède. **Enregistrer** s’active dès que vous apportez une modification. Un projet qui ne figure sur aucun tableau affiche **Le mettre sur un tableau** sur sa page. Si vous n’avez encore aucun tableau, cela en crée un.
- **Gagné** ou **Perdu**, avec le motif, pour une affaire : un projet avec une valeur ou une date de clôture prévue, ou sur un tableau qui en contient un. Un projet gagné passe à la dernière étape du tableau, un projet perdu à « Au point mort ou refusé ». Les autres projets se terminent avec **Fait**. **Rouvrir** annule cette action.
- **Archiver** retire le projet du tableau et des listes. Un nouveau message à son sujet le fait réapparaître.
- **Supprimer** le supprime définitivement. Ses messages et ses personnes sont conservés.

## Description

Une ou deux phrases sous le nom du projet : ce qu’il est et où il en est. Votre Machine les rédige à partir des messages, des tâches, des promesses, des faits et de l’étape du projet, puis les met à jour en cas de changement, par exemple à la réception d’un nouveau message, quand le projet change d’étape, ou quand il est gagné ou perdu. Si elle n’a rien de précis à dire, aucune description ne s’affiche.

Modifiez-la sous **Description** dans **Modifier**, sur la page du projet. Elle vous appartient alors : la mention « Modifiée par vous » s’affiche et votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, la confie de nouveau à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Sur un projet Travail partagé, votre équipe ne voit la description que si tout ce sur quoi elle s’appuie lui a aussi été partagé. La modification que vous faites reste visible uniquement par vous.

## Déplacer un projet

Faites glisser le projet vers la colonne d’une autre étape, même tout en bas d’une longue colonne. Près du bord d’un tableau qui défile horizontalement, le tableau défile aussi. Sur téléphone ou avec le clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement est conservé jusqu’à ce qu’un message plus récent le déplace.

**Étapes**, en haut d’un tableau, affiche uniquement les étapes que vous choisissez, pour chaque tableau. **Effacer** les affiche toutes de nouveau.

Sous une étape, « 4 sans réponse depuis 10 jours ou plus » : touchez cette mention pour n’afficher que ces projets, sur le tableau et dans la liste. Touchez-la de nouveau pour tout afficher.

Chaque carte affiche la prochaine étape, le motif du déplacement avec la date et, dans un coin, le temps écoulé depuis votre dernier contact, par exemple « 3 j » ou « aujourd’hui ». Un nom qui commence comme beaucoup d’autres, comme « Vente : Acme » avec Acme comme organisation, s’affiche sous la forme « Acme ».

Lorsqu’un appel concernant ce projet est prévu, sa date remplace la prochaine étape précédente. Après l’appel, votre Machine consulte ses notes et les messages plus récents pour trouver la prochaine étape. L’ancienne étape reste masquée pendant cette vérification. Si vous déplacez vous-même un projet, l’étape que vous avez choisie est conservée, et la vérification peut quand même mettre à jour la prochaine étape.

Le décompte des messages sans réponse commence au dernier message que vous avez envoyé au sujet du projet. Une réponse plus récente remet le décompte à zéro.

## Scinder un projet

Quand un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de proposer deux à quatre nouveaux projets, chacun avec un nom, une brève description et la liste des fils de discussion, des tâches et des personnes qui lui reviennent. Rien ne change pour le moment : renommez les projets, déplacez des éléments vers une autre partie, laissez-les dans le projet ou retirez-les, puis confirmez.

Les nouveaux projets sont placés sur le même tableau et à la même étape, et partagés avec les mêmes personnes que le projet d’origine, jamais avec davantage de personnes. La page indique ensuite en quoi le projet a été scindé, avec **Annuler** pour tout remettre en place. Les deux projets s’affichent immédiatement. Tant que votre Machine cherche d’autres messages qui leur correspondent, le projet indique « toujours en cours d’ajout à votre Graph ». Cette mention disparaît automatiquement.

## Un projet par travail

Un projet correspond à un travail avec les mêmes personnes ou à un seul objectif, comme une affaire avec son partenaire et son client, ou une fête. Un même type de message envoyé à plusieurs personnes différentes, comme des invitations, des propositions ou des candidatures, ne constitue pas un seul projet : chaque personne qui répond a son propre projet, et les messages sans réponse ne sont associés à aucun projet.

Votre Machine ne rattache pas une nouvelle conversation à un projet qui regroupe déjà plusieurs contacts distincts sans personne en commun. De plus, quand une vérification associe un e-mail ou un fil Slack à un nouveau projet alors qu’un projet sur un tableau contient déjà ce fil, celui-ci reste dans le projet existant : une conversation, une carte. Vos choix ont toujours priorité.

Quand deux projets d’un tableau semblent identiques, choisissez **Fusionner** ou **Garder les deux**. La fusion rassemble leurs messages, leurs personnes, leurs tâches et leurs déplacements. Elle conserve l’étape que vous avez choisie, le cas échéant, et la prochaine étape la plus récente. **Annuler** rétablit les deux projets.

Quand un projet regroupe déjà de nombreux contacts distincts, sa page l’indique, par exemple « Regroupe 40 contacts distincts, dont 35 sans réponse ». **Scinder…** propose alors un projet par contact ayant répondu. Si ce contact a déjà son propre projet, les messages y sont ajoutés. Les messages restés sans réponse sont retirés. Rien n’est supprimé et **Annuler** rétablit la situation précédente. **Garder ensemble** conserve le projet tel quel.

## Tâches d’un projet

Une tâche peut être associée à un seul projet. Votre Machine choisit le projet lorsque son fil de discussion ou les personnes concernées figurent dans un seul projet ouvert. Le nom du projet apparaît alors sous le titre de la tâche. **Projet** sous **Détails** de la tâche, ou **Rattacher à un projet** dans le menu de commandes (Ctrl+K), permet de modifier le projet ou de retirer la tâche. Votre choix est conservé.

La page d’un projet répertorie ses tâches sous **Tâches**, les tâches en cours en premier, et le tableau indique le nombre de tâches en cours. Ses **Documents** comprennent les fichiers et les liens présents dans ses messages, ainsi que les documents et les notes nommés d’après lui ou qui le concernent ([Documents](docs.md#on-people-and-projects)). Associer une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que ce qui provient des messages partagés.

Une fois par semaine, votre Machine recherche les projets inactifs : aucun nouvel élément depuis au moins 10 jours, aucune tâche en cours et aucune promesse. Pour trois projets maximum, elle ajoute une tâche avec une prochaine étape précise, par exemple « Envoyer le bon de commande signé à Sam », liée au message concerné. Si elle ne trouve aucune étape claire, elle n’en ajoute pas. Si vous écartez une suggestion, ce projet ne sera pas proposé de nouveau pendant quatre semaines.

Quand l’étape consiste en un document qu’on vous a demandé, comme un plan ou des réponses, la tâche est marquée **Préparée**. Rien n’est envoyé tant que vous ne l’avez pas approuvé. Les autres étapes, comme prendre une décision ou faire quelque chose en personne, restent à votre charge.

## Organisation d’un projet

Chaque projet peut être associé à une organisation. Un lien vers celle-ci s’affiche sur la page du projet, dans la liste et sur le tableau.

Si personne n’en a choisi, votre Machine la détermine à partir des personnes associées au projet et de ses messages, sans tenir compte de vos collègues. Elle ne le fait que lorsqu’une organisation représente clairement l’autre partie : les adresses e-mail personnelles, comme Gmail, ne comptent jamais, et un projet qui concerne plusieurs entreprises reste sans organisation. Le formulaire du projet affiche alors « D’après les personnes ».

Elle attend aussi que vous ayez écrit à quelqu’un de cette organisation ou que vous l’ayez rencontré, pour qu’un e-mail reçu d’un inconnu n’associe pas son organisation au projet.

Une vérification compare ensuite l’organisation au sujet du projet : si elle correspond uniquement au lieu de travail d’une personne associée au projet (l’employeur d’un ami pour un concert, par exemple), elle est retirée.

Votre sélection dans **Modifier** est toujours conservée, même si vous retirez l’organisation. **Même organisation que…** déplace les projets d’une organisation avec celle-ci, et **Séparer** les déplace à nouveau.

## Tableaux

Des projets du même type répartis en étapes, comme un pipeline d’évaluation. Dans le menu **⋯** d’un tableau : **Modifier le tableau** (nom, étapes et projets à inclure), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications continuent d’ajouter les projets correspondants et de les placer dans une étape. En cas de doute, le tableau affiche « 2 projets pourraient aller ici » : **Ajouter** ou **Exclure**. Cochez-en plusieurs ou **Tout sélectionner** pour les traiter en une fois. Si vous changez d’avis, utilisez tout de suite **Annuler**. Lorsqu’un projet regroupe plusieurs interlocuteurs, l’ajouter crée un projet par interlocuteur.

Un nouveau tableau, ou un tableau suggéré que vous enregistrez, passe une fois en revue tout votre historique. Il crée un projet par organisation correspondante et place chacun dans une étape. L’en-tête affiche « Analyse de votre historique… » pendant le traitement, puis indique le nombre de projets ajoutés et le nombre de projets en attente. Un tableau réservé à vous garde les projets trouvés pour vous seul.

**Relances…** dans le menu **⋯** d’un tableau permet de relancer automatiquement une personne qui ne répond pas. Consultez [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, sous **Modifier** dans n’importe quel projet, sur un tableau ou non, indique en termes simples ce qui marque son achèvement et la preuve attendue : **Une page en ligne** (The Machine ouvre le lien contenu dans leur message et vérifie que cette page contient un lien vers vous) ou **Leur message**. Les vérifications proposent une option pour les annonces de partenaires.

Une vérification ne déplace le projet vers la dernière étape que si elle trouve la preuve, avec un lien vers celle-ci sur la page du projet. Pour un projet qui ne figure sur aucun tableau, elle le marque comme terminé. Vous pouvez alors utiliser **Annuler** dans son menu **⋯**, sous Modifications récentes.

Si vous modifiez ensuite **Terminé quand** et que la preuve d’un projet terminé ne correspond plus, le projet est rouvert. Sa tâche suit le nouveau critère. **Fait** ou **Gagné** reste disponible manuellement. La page indique aussi ce qui bloque le projet (aucune réponse depuis au moins 10 jours, promesse en retard) et ajoute une tâche pour y remédier s’il n’en a aucune. La vérification a lieu chaque jour ouvré, même si aucun nouveau message n’est arrivé. Rien n’est envoyé sans votre accord.

## Pipeline

**Pipeline**, en haut d’un tableau, affiche la valeur totale de ses projets en cours pour chaque étape, ainsi que les clôtures prévues par mois, selon les dates de clôture. Les projets gagnés, perdus ou bloqués ne sont pas en cours. La valeur des projets gagnés ce mois-ci est affichée à part.

Les valeurs sont en euros, sauf si votre Machine utilise une autre devise. Avec **Propriétaire** dans les filtres, seuls vos projets sont comptabilisés.

## Tableau d’un collègue

Dans **Équipe**, les tableaux partagés par vos collègues s’affichent à côté des vôtres, en commençant par ceux qui contiennent le plus de vos projets. L’en-tête indique à qui appartient le tableau et avec qui il est partagé : avec toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou uniquement avec les collègues choisis par son propriétaire (« Ada a partagé ce tableau avec vous »).

Chaque projet indique le dernier événement et sa date : la dernière ligne partagée avec l’équipe, ou son dernier déplacement si celui-ci est plus récent. Sur un tableau contenant les projets de plusieurs collègues, cette ligne précise à qui appartient le projet (« par Ada »).

Le tableau d’un collègue peut afficher moins de projets que ce qu’il voit : un projet qu’il garde privé ou qui contient une conversation personnelle ne quitte jamais sa Machine. Une personne qu’il a définie comme personnelle n’apparaît pas dans les projets partagés. Sur votre propre tableau, l’en-tête indique « Partagé avec l’équipe » et le nombre de projets qui restent visibles uniquement par vous. Ces projets portent un cadenas.

**Les miens**, **M’attend** et **Tout** filtrent les projets affichés sur un tableau partagé, ainsi que la liste des projets dans Équipe. **Les miens** affiche les projets auxquels vous participez : un fil de discussion, un projet dont vous êtes propriétaire ou une de vos tâches qui les concerne. **M’attend** affiche les projets qui attendent une action de votre part : une tâche en cours qui les concerne ou un fil dont le dernier message vous a été adressé.

Chaque projet s’affiche comme sur le tableau de son propriétaire et dans le même ordre : organisation, temps écoulé depuis la dernière ligne partagée, prochaine étape et « Sans réponse depuis N jours ». La prochaine étape ou le motif provenant d’un message qui reste privé n’apparaît pas. Le reste d’une étape est regroupé sous **Afficher N de plus**. Rien de tout cela ne modifie les éléments partagés.

Sur tous les tableaux, le nom d’un projet qui reprend celui de son tableau s’affiche sans le nom du tableau (« Annonces : Acme » devient « Acme » sur le tableau Annonces).
