---
title: Projets
area: graph
summary: Ce qui se passe, repéré dans vos messages ou ajouté manuellement, sur des tableaux avec des étapes comme les affaires dans un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: 19c0f29eb74c40db
---
Votre Machine nomme les projets d’après le contenu de vos messages. Les messages qui semblent en faire partie apparaissent comme « probablement liés ». Renommer un projet avec le nom d’un autre projet depuis sa page les regroupe. Sinon, **Modifier** indique que ce nom est déjà pris. Vous pouvez aussi les gérer manuellement, comme des affaires dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur un téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, un tableau et une étape (ou choisissez **+ Nouveau tableau** : donnez-lui un nom, vérifiez les étapes proposées par The Machine, retirez-en une ou ajoutez les vôtres. Le projet sera placé à sa première étape lorsque vous l’enregistrerez), une organisation (recherchez-la dans votre Graph ou choisissez **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà dans votre Graph dont le nom est similaire s’affichent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page d’un projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tous les éléments ci-dessus. **Enregistrer** s’active dès qu’un élément change. Un projet qui n’est sur aucun tableau affiche **Le mettre sur un tableau** sur sa page. Si vous n’avez pas encore de tableau, un nouveau tableau est créé.
- **Gagné** ou **Perdu**, avec une raison, pour une affaire : cette option est disponible pour un projet avec une valeur ou une date de clôture prévue, ou sur un tableau qui en a une. Un projet gagné passe à la dernière étape du tableau, et un projet perdu passe à « Bloqué » ou « Refusé ». Les autres projets se terminent avec **Fait**. **Rouvrir** annule cette action.
- **Archiver** retire le projet du tableau et des listes. Un nouveau message à son sujet le réactive.
- **Supprimer** le supprime définitivement. Ses messages et ses personnes sont conservés.

## Description

Une ou deux phrases sous le nom du projet pour décrire de quoi il s’agit et où il en est. Votre Machine rédige cette description à partir des messages, tâches, promesses, faits et de l’étape du projet. Elle la met à jour en cas de changement, par exemple lors d’un nouveau message, d’un changement d’étape ou d’une victoire ou d’une défaite. Si elle n’a rien de précis à dire, aucune description ne s’affiche.

Modifiez-la sous **Description** dans **Modifier** sur la page du projet. Elle vous appartient alors : la mention « Modifiée par vous » s’affiche et votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, permet de la confier à nouveau à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Pour un projet Work partagé, votre équipe ne voit la description que si tous les éléments sur lesquels elle s’appuie lui ont aussi été partagés. Vos modifications restent privées.

## Déplacer un projet

Faites-le glisser sur la colonne d’une autre étape, même tout en bas d’une longue colonne. Si vous approchez du bord d’un tableau qui défile horizontalement, celui-ci défile aussi. Sur un téléphone ou avec le clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement reste en place jusqu’à ce qu’un nouveau message le déplace.

**Étapes**, en haut d’un tableau, permet de choisir les étapes affichées, tableau par tableau. **Effacer** permet de toutes les réafficher.

Sous une étape, « 4 sans réponse depuis plus de 10 jours » : appuyez dessus pour n’afficher que ces projets sur le tableau et dans la liste. Appuyez de nouveau pour tout afficher.

## Scinder un projet

Quand un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de créer deux à quatre projets, chacun avec un nom, une phrase descriptive et la liste des fils de discussion, tâches et personnes à y placer. Rien ne change pour l’instant : renommez les projets, déplacez des éléments d’une partie à l’autre, laissez-en sur le projet ou retirez-les, puis confirmez.

Les nouveaux projets sont placés sur le même tableau et à la même étape que le projet d’origine, et partagés avec les mêmes personnes, jamais davantage. La page indique ensuite en quoi le projet a été scindé, avec **Annuler** pour tout rétablir.

## Un projet par sujet

Un projet correspond à un sujet de travail avec les mêmes personnes ou au même objectif, comme une affaire avec son partenaire et son client, ou une fête. Des messages similaires envoyés à plusieurs personnes différentes, comme des invitations, des propositions ou des candidatures, ne forment pas un seul projet. Chaque personne qui répond obtient son propre projet, et les messages sans réponse ne sont associés à aucun projet.

Votre Machine ne rattache pas une nouvelle conversation à un projet qui regroupe déjà plusieurs contacts distincts sans lien avec elle. Vos choix ont toujours priorité.

Quand un projet regroupe déjà de nombreux contacts distincts, sa page l’indique, par exemple : « Regroupe 40 contacts distincts, dont 35 sans réponse. » **Scinder…** propose alors de créer un projet par contact ayant répondu, en l’ajoutant à son propre projet s’il en a déjà un, et de retirer les messages sans réponse. Rien n’est supprimé, et **Annuler** permet de tout rétablir. **Garder ensemble** conserve le projet tel quel.

## Les tâches d’un projet

Une tâche peut être associée à un seul projet. Votre Machine choisit le projet si son fil de discussion ou les personnes concernées sont associés à un seul projet ouvert. Le nom du projet s’affiche alors sous le titre de la tâche. **Projet** sous **Détails** de la tâche, ou **Rattacher à un projet** dans le menu des commandes (Ctrl K), permet de modifier le projet associé ou de le retirer. Votre choix est conservé.

La page d’un projet répertorie ses tâches sous **Tâches**, en commençant par celles qui sont ouvertes. Le tableau indique leur nombre. Associer une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que ce qui provient de messages partagés.

Une fois par semaine, votre Machine recherche les projets sans activité récente : aucun nouvel élément depuis au moins 10 jours, aucune tâche ouverte et aucune promesse en cours. Pour trois projets au maximum, elle ajoute une tâche avec une prochaine étape précise, comme « Envoyer le bon de commande signé à Sam », liée au message correspondant. Si elle ne trouve pas de prochaine étape claire, elle n’en ajoute aucune. Si vous en écartez une, ce projet ne sera pas suggéré à nouveau pendant quatre semaines.

Si l’étape consiste à rédiger quelque chose qui vous a été demandé, comme un plan ou des réponses, la tâche est marquée **Préparée**. Rien n’est envoyé tant que vous ne l’avez pas approuvée. Les autres étapes, comme prendre une décision ou faire quelque chose en personne, restent de votre ressort.

## Organisation d’un projet

Chaque projet peut être associé à une organisation. Celle-ci apparaît sur sa page, dans la liste et sur le tableau, avec un lien.

Si personne n’en a choisi une, votre Machine la détermine à partir des personnes associées au projet et de ses messages, sans tenir compte de vos collègues. Elle ne le fait que lorsqu’une organisation correspond clairement à l’autre partie. Les adresses personnelles comme Gmail ne comptent jamais, et un projet lié à plusieurs entreprises n’a pas d’organisation associée. Le formulaire du projet indique alors « D’après ses personnes ».

Elle attend aussi que vous ayez écrit à une personne de cette organisation ou l’ayez rencontrée, afin qu’un message d’un inconnu n’associe pas son organisation au projet.

Une vérification compare ensuite l’organisation au sujet du projet. Si elle indique uniquement où travaille une personne associée au projet (l’employeur d’un ami pour un concert, par exemple), elle est retirée.

Votre choix dans **Modifier** est toujours conservé, même si vous retirez l’organisation. **Même organisation que…** regroupe les projets d’une organisation, et **Séparer** les dissocie.

## Tableaux

Des projets du même type répartis par étape, comme un pipeline d’évaluation. Dans le menu **⋯** d’un tableau : **Modifier le tableau** (nom, étapes et projets associés), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications ajoutent les projets correspondants et les placent à une étape. En cas de doute, le tableau affiche « 2 projets pourraient correspondre » : choisissez **Ajouter** ou **Exclure**. Cochez quelques projets ou choisissez **Tout sélectionner** pour les traiter ensemble. Vous pouvez choisir **Annuler** juste après si vous changez d’avis. Un projet regroupant plusieurs personnes devient un projet par personne lorsque vous l’ajoutez.

Un nouveau tableau, ou un tableau suggéré que vous enregistrez, analyse une fois tout votre historique. Il crée un projet par organisation correspondante et attribue une étape à chacun. L’en-tête indique « Analyse de votre historique… » pendant l’opération, puis le nombre de projets ajoutés et le nombre de ceux qui attendent votre intervention. Un tableau privé conserve les résultats uniquement pour vous.

**Relances…** dans le menu **⋯** d’un tableau permet d’effectuer automatiquement une relance si une personne ne répond pas. Consultez [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, sous **Modifier** dans n’importe quel projet, qu’il soit sur un tableau ou non, indique en termes simples ce qui permet de le terminer et comment le vérifier : **Une page en ligne** (The Machine ouvre le lien reçu dans son message et vérifie qu’il renvoie vers vous) ou **Leur message**. Les vérifications proposent une option pour les fiches de partenaires.

Une vérification ne déplace un projet à la dernière étape que si elle trouve la preuve indiquée, ajoutée à sa page sous forme de lien. Si le projet n’est sur aucun tableau, il est marqué comme terminé. Vous pouvez choisir **Annuler** dans son menu **⋯**, sous Modifications récentes.

Si vous modifiez **Terminé quand** plus tard et que la preuve d’un projet terminé ne correspond plus, le projet est rouvert. Sa tâche est mise à jour en conséquence. Vous pouvez toujours choisir manuellement **Fait** ou **Gagné**. La page indique aussi ce qui le bloque (aucune réponse depuis plus de 10 jours, une promesse en retard) et ajoute une tâche à ce sujet s’il n’en a pas. La vérification a lieu chaque jour ouvré, même si aucun nouveau message n’est arrivé. Rien n’est envoyé sans votre accord.

## Pipeline

**Pipeline**, en haut d’un tableau, additionne la valeur des projets ouverts à chaque étape et indique le montant total des clôtures prévues par mois, selon leurs dates de clôture. Les projets gagnés, perdus ou bloqués ne sont pas ouverts. Le montant gagné ce mois-ci est indiqué séparément.

Les montants sont en euros, sauf si votre Machine est réglée sur une autre devise. Avec **Propriétaire** dans les filtres, seuls vos projets sont comptabilisés.

## Tableau d’un collègue

Dans **Équipe**, les tableaux partagés par vos collègues s’affichent à côté des vôtres, en commençant par ceux qui regroupent le plus de vos projets. L’en-tête indique à qui appartient le tableau et qui y a accès : toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou uniquement les collègues choisis par cette personne (« Ada a partagé ce tableau avec vous »).

Chaque projet indique la dernière activité et sa date : la ligne la plus récente partagée avec l’équipe, ou son dernier déplacement si celui-ci est plus récent. Sur un tableau qui regroupe les projets de plusieurs collègues, cette ligne précise à qui elle est due (« par Ada »).

Le tableau d’un collègue peut afficher moins de projets que ce qu’il voit lui-même : un projet qu’il garde privé ou qui contient une conversation personnelle ne quitte jamais sa Machine. Une personne classée comme personnelle pour ce collègue n’apparaît pas dans les projets partagés. Sur votre propre tableau, l’en-tête indique « Partagé avec l’équipe » et le nombre de projets qui restent privés. Une icône de verrouillage s’affiche sur ces projets.

**Les miens**, **M’attend** et **Tout** déterminent ce qu’affiche un tableau partagé ainsi que la liste des projets de l’équipe. Les miens correspond aux projets auxquels vous participez : vous êtes dans un fil de discussion, vous êtes propriétaire du projet ou vous avez une tâche à faire à son sujet. M’attend correspond aux projets qui dépendent de vous : une tâche ouverte à ce sujet ou un fil dont le dernier message vous était adressé.

Chaque projet s’affiche comme sur le tableau de la personne à qui il appartient, dans le même ordre : son organisation, le nombre de jours passés à l’étape, la prochaine étape et la mention « Sans réponse depuis N jours ». La prochaine étape ou la raison fondée sur un message qui reste privé n’est pas affichée. Le reste d’une étape est regroupé sous **Afficher N de plus**. Rien de tout cela ne modifie les éléments partagés.

Sur un tableau, un projet nommé d’après son tableau s’affiche sans le nom du tableau (« Fiches : Acme » s’affiche comme « Acme » sur Fiches).
