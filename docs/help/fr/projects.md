---
title: Projets
area: graph
summary: Ce qui se passe, repéré dans vos messages ou ajouté manuellement, sur des tableaux avec des étapes comme les affaires dans un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: c75d7347b2b70ced
---
Votre Machine nomme les projets d’après le sujet de vos messages. Les messages qui semblent en faire partie sont indiqués comme « probablement liés ». Renommer un projet avec le nom d’un autre projet sur sa page les regroupe. **Modifier** vous indique plutôt que ce nom est déjà utilisé. Vous pouvez aussi les créer manuellement, comme des affaires dans un CRM.

## Ajouter un projet

**Nouveau projet** en haut d’un tableau, **+ Ajouter** sous une étape, **Nouveau projet** en haut de la liste, **+** dans la barre supérieure sur un téléphone, ou depuis la page d’une personne ou d’une organisation.

Donnez-lui un nom, choisissez un tableau et une étape (ou **+ Nouveau tableau** : nommez-le, vérifiez les étapes que The Machine vous propose, retirez-en ou ajoutez-en, puis le projet sera placé à la première étape à l’enregistrement), une organisation (cherchez-la dans votre Graph ou **Ajouter** pour en créer une), une valeur, une date de clôture prévue, des personnes et des notes. Les projets déjà dans votre Graph qui ont un nom similaire s’affichent en premier.

## Modifier, gagner ou perdre un projet

- **Modifier** sur la page d’un projet, ou **Modifier** dans son menu **⋯** sur le tableau (ou appuyez sur E), permet de modifier tous les éléments ci-dessus. **Enregistrer** s’active dès qu’un élément change. Un projet sans tableau affiche **Le mettre sur un tableau** sur sa page. Si vous n’avez pas encore de tableau, vous pouvez en créer un.
- **Gagné** ou **Perdu**, avec la raison, pour une affaire : un projet avec une valeur ou une date de clôture prévue, ou sur un tableau qui en comporte une. Un projet gagné passe à la dernière étape du tableau, un projet perdu à « Bloqué ou refusé ». Les autres projets se terminent avec **Fait**. **Rouvrir** annule cette action.
- **Archiver** retire le projet du tableau et des listes. Un nouveau message à son sujet le rétablit.
- **Supprimer** le supprime définitivement. Ses messages et ses personnes sont conservés.

## Description

Une ou deux phrases sous le nom d’un projet pour préciser de quoi il s’agit et où il en est. Votre Machine la rédige à partir des messages, tâches, promesses, faits et de l’étape du projet, puis la met à jour en cas de changement, par exemple à la réception d’un nouveau message, lors d’un changement d’étape ou en cas de gain ou de perte. Si elle n’a rien de précis à dire, aucune description ne s’affiche.

Modifiez-la sous **Description** dans **Modifier** sur la page du projet. Elle vous appartient alors : la mention « Modifiée par vous » s’affiche et votre Machine n’y touche plus. **La tenir à jour**, sous la description ou dans **Modifier**, la confie à nouveau à votre Machine. Si vous l’enregistrez vide, aucune description ne s’affiche.

Sur un projet Work partagé, votre équipe ne voit la description que si tout ce sur quoi elle repose lui a aussi été transmis. Votre propre modification reste visible uniquement par vous.

## Déplacer un projet

Faites-le glisser sur n’importe quelle étape, même tout en bas d’une longue colonne. Près du bord d’un tableau qui défile horizontalement, le tableau défile aussi. Sur un téléphone ou avec le clavier, utilisez **⋯**, puis **Déplacer vers**. Votre déplacement reste en place jusqu’à ce qu’un message plus récent le modifie.

**Étapes**, en haut d’un tableau, permet de n’afficher que les étapes que vous choisissez, pour chaque tableau. **Effacer** les affiche à nouveau toutes.

« 4 sans réponse depuis plus de 10 jours » sous une étape : touchez ce texte pour n’afficher que ces projets, sur le tableau et dans la liste. Touchez-le à nouveau pour tout afficher.

Chaque fiche indique la prochaine étape, la raison du déplacement et sa date. Dans le coin, elle affiche aussi le temps écoulé depuis votre dernier contact, par exemple « 3 j » ou « aujourd’hui ». Un nom qui commence comme beaucoup d’autres, par exemple « Vente : Acme » avec Acme comme organisation, s’affiche sous la forme « Acme ».

Lorsqu’un appel pour ce projet est prévu, sa date remplace l’ancienne prochaine étape. Après l’appel, votre Machine vérifie ses notes et les messages plus récents pour trouver la prochaine étape. L’ancienne étape reste masquée pendant la vérification. Si vous déplacez vous-même un projet, l’étape que vous avez choisie est conservée, et la vérification peut tout de même mettre à jour la prochaine étape.

Le décompte des jours sans réponse commence au dernier message que vous avez envoyé au sujet du projet. Une réponse plus récente remet le décompte à zéro.

## Scinder un projet

Lorsqu’un projet regroupe plusieurs sujets, **Scinder…** dans son menu **⋯** demande à votre Machine de créer deux à quatre projets. Chacun comprend un nom, une phrase de description et la liste des fils de discussion, tâches et personnes qui lui seront attribués. Rien ne change pour le moment : renommez les projets, déplacez les éléments d’une partie à une autre, laissez-les dans le projet ou retirez-les, puis confirmez.

Les nouveaux projets sont placés sur le même tableau et à la même étape que le projet d’origine, et sont partagés avec les mêmes personnes, pas davantage. La page indique ensuite en quoi le projet a été scindé, avec **Annuler** pour tout rétablir.

## Un projet par sujet

Un projet porte sur un seul sujet, avec les mêmes personnes ou un seul objectif, comme une affaire avec son partenaire et son client, ou une fête. Des messages du même type envoyés à plusieurs personnes différentes, comme des invitations, des propositions ou des candidatures, ne forment pas un seul projet. Chaque personne qui répond a son propre projet, et les messages sans réponse ne sont associés à aucun projet.

Votre Machine n’associe pas une nouvelle conversation à un projet qui regroupe déjà plusieurs contacts distincts sans lien entre eux. De même, lorsqu’une vérification propose un nouveau projet pour un fil de discussion par e-mail ou sur Slack déjà associé à un projet sur un tableau, le fil reste associé à ce projet : une conversation, une fiche. Vos choix priment toujours.

Lorsque deux projets d’un tableau semblent être identiques, choisissez **Fusionner** ou **Garder les deux**. La fusion regroupe leurs messages, personnes, tâches et déplacements. Elle conserve l’étape que vous avez choisie, le cas échéant, et la prochaine étape la plus récente. **Annuler** rétablit les deux projets.

Lorsqu’un projet regroupe déjà de nombreux contacts distincts, sa page l’indique, par exemple : « Regroupe 40 contacts distincts, dont 35 n’ont jamais répondu. » **Scinder…** propose alors un projet par contact ayant répondu. Si ce contact a déjà son propre projet, les messages y sont ajoutés. Les messages restés sans réponse sont retirés. Rien n’est supprimé et **Annuler** rétablit la situation précédente. **Garder ensemble** conserve le projet tel quel.

## Tâches d’un projet

Une tâche peut être associée à un seul projet. Votre Machine la sélectionne si son fil de discussion ou les personnes concernées sont associés à un seul projet ouvert. Le nom du projet s’affiche sous le titre de la tâche. **Projet** sous **Détails** de la tâche, ou **Rattacher à un projet** dans le menu des commandes (Ctrl K), permet de modifier ou de retirer le projet associé. Votre choix est conservé.

La page d’un projet répertorie ses tâches sous **Tâches**, en commençant par celles qui sont ouvertes. Le tableau indique leur nombre. Ses **Documents** sont les documents liés depuis ses messages ou portant son nom ([Documents](docs.md#on-people-and-projects)). Associer une tâche à un projet partagé ne partage rien de plus : votre équipe ne voit toujours que ce qui provient de messages partagés.

Une fois par semaine, votre Machine recherche les projets inactifs : rien de nouveau depuis au moins 10 jours, aucune tâche ouverte et aucune promesse. Pour trois projets au maximum, elle ajoute une tâche avec une prochaine étape précise, par exemple « Envoyer le bon de commande signé à Sam », liée au message dont elle est tirée. Si aucune étape claire ne se dégage, elle n’ajoute rien. Si vous écartez une suggestion, ce projet ne vous sera pas proposé à nouveau pendant quatre semaines.

Si l’étape consiste à préparer quelque chose qu’on vous a demandé par écrit, comme un plan ou des réponses, elle est **Préparée**. Rien n’est envoyé avant votre approbation. Pour toute autre étape, comme prendre une décision ou faire quelque chose en personne, vous vous en chargez vous-même.

## Organisation d’un projet

Chaque projet peut être associé à une organisation. Celle-ci s’affiche sur sa page, dans la liste et sur le tableau, avec un lien.

Si personne n’en a choisi une, votre Machine la détermine à partir des personnes associées au projet et de ses messages, sans tenir compte de vos collègues. Elle ne le fait que si l’autre partie est clairement une seule organisation : les adresses personnelles comme Gmail ne comptent jamais, et un projet avec plusieurs entreprises n’en a aucune. Le formulaire du projet indique alors « D’après les personnes associées ».

Elle attend aussi que vous ayez écrit à une personne de cette organisation ou que vous l’ayez rencontrée, pour qu’un message d’un inconnu ne suffise jamais à associer son organisation à un projet.

Une vérification compare ensuite l’organisation au sujet du projet. Si elle correspond uniquement au lieu de travail d’une personne associée au projet, comme l’employeur d’un ami pour un concert, elle est retirée.

Votre choix dans **Modifier** est toujours conservé, même si vous retirez l’organisation. **Même organisation que…** associe les projets d’une organisation, et **Séparer** les dissocie.

## Tableaux

Des projets d’un même type, organisés par étapes, comme un pipeline d’évaluation. **⋯** sur un tableau : **Modifier le tableau** (nom, étapes et projets associés), **Ouvrir sur ce tableau** et **Nouveau tableau**.

Les vérifications ajoutent les projets qui correspondent et les placent à une étape. En cas d’incertitude, le tableau affiche « 2 projets pourraient être associés ici » : choisissez **Ajouter** ou **Exclure**. Cochez quelques projets, ou **Tout sélectionner**, pour traiter plusieurs projets à la fois. Vous pouvez aussi choisir **Annuler** tout de suite si vous changez d’avis. Si un projet regroupe plusieurs interlocuteurs, un projet par interlocuteur est créé lorsque vous l’ajoutez.

Un nouveau tableau, ou un tableau proposé que vous enregistrez, examine tout votre historique une fois. Il crée un projet par organisation correspondant aux critères et place chaque projet à une étape. L’en-tête affiche « Analyse de votre historique… » pendant la recherche, puis indique le nombre de projets ajoutés et le nombre de projets à examiner. Un tableau réservé à vous ne montre que les éléments trouvés par vous.

**Relances…** dans le menu **⋯** d’un tableau permet d’envoyer automatiquement une relance si quelqu’un ne répond pas. Consultez [Relances](follow-ups.md).

## Terminé quand

**Terminé quand**, sous **Modifier** dans n’importe quel projet, sur un tableau ou non, précise en termes simples ce qui marque la fin du projet et la preuve correspondante : **Une page en ligne** (The Machine ouvre le lien du message de la personne et vérifie qu’il renvoie vers vous) ou **Leur message**. Les vérifications proposent un critère pour les inscriptions de partenaires.

Une vérification ne déplace un projet à la dernière étape que si elle trouve cette preuve, liée sur sa page. Un projet sans tableau est marqué comme terminé. **Annuler** est disponible dans son menu **⋯**, sous Modifications récentes.

Si vous modifiez **Terminé quand** plus tard et que la preuve d’un projet terminé ne correspond plus, le projet est rouvert. Sa tâche suit le nouveau critère. Vous pouvez toujours le marquer **Fait** ou **Gagné** manuellement. La page indique aussi ce qui bloque le projet (aucune réponse depuis plus de 10 jours, promesse en retard) et ajoute une tâche à ce sujet s’il n’en a pas. La vérification a lieu chaque jour ouvré, même si aucun nouveau message n’est arrivé. Rien n’est envoyé sans votre accord.

## Pipeline

**Pipeline**, en haut d’un tableau, additionne la valeur des projets ouverts à chaque étape et indique ceux dont la clôture est prévue chaque mois, d’après leur date de clôture. Les projets gagnés, perdus ou bloqués ne sont pas ouverts. Le total des projets gagnés ce mois-ci s’affiche à part.

Les valeurs sont en euros, sauf si votre Machine est réglée sur une autre devise. Avec **Propriétaire** dans le filtre, seuls vos projets sont comptabilisés.

## Tableau d’un collègue

Dans **Équipe**, les tableaux partagés par vos collègues s’affichent à côté des vôtres, en commençant par ceux qui ont le plus de projets associés à vous. L’en-tête indique à qui appartient le tableau et avec qui il est partagé : toute l’équipe (« Tableau d’Ada, partagé avec l’équipe ») ou seulement les collègues choisis (« Ada a partagé ce tableau avec vous »).

Chaque projet indique le dernier événement et sa date : le dernier élément partagé avec l’équipe ou, si c’est plus récent, le dernier déplacement du projet. Sur un tableau qui contient des projets de plusieurs collègues, la ligne se termine par le nom de la personne concernée (« par Ada »).

Le tableau d’un collègue peut contenir moins de projets que ce qu’il voit lui-même : un projet qu’il a gardé privé ou qui contient une conversation personnelle reste toujours dans sa Machine. Les personnes qu’il a définies comme personnelles ne sont pas associées aux projets partagés. Sur votre propre tableau, l’en-tête indique « Partagé avec l’équipe » et précise combien de projets restent visibles uniquement par vous. Un cadenas s’affiche sur ces projets.

**Les miens**, **M’attend** et **Tout** permettent de choisir ce qu’un tableau partagé affiche, ainsi que les projets associés dans la liste Équipe. « Les miens » regroupe les projets auxquels vous participez : un fil de discussion associé, un projet dont vous êtes propriétaire ou une tâche à vous qui le concerne. « M’attend » regroupe les projets qui nécessitent votre intervention : une tâche ouverte à leur sujet ou un fil de discussion dont le dernier message vous était adressé.

Chaque projet s’affiche comme sur le tableau de son propriétaire et dans le même ordre : son organisation, le temps écoulé depuis le dernier élément partagé, la prochaine étape et « Sans réponse depuis N jours ». Une prochaine étape ou une raison provenant d’un message que le propriétaire garde pour lui ne s’affiche pas. Le reste d’une étape est masqué sous **Afficher N autres**. Rien de tout cela ne modifie les éléments partagés.

Sur tous les tableaux, le nom d’un projet identique à celui du tableau n’inclut pas le nom du tableau (« Annonces : Acme » s’affiche sous la forme « Acme » sur Annonces).
