---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 3294287640404a79
---
## Ce qu’elle lit

**Microsoft OneDrive** lit vos fichiers Word dans OneDrive, sur une Machine hébergée ou sur votre ordinateur. Outlook n’a pas besoin d’être connecté. Pour Google Docs, voir plus bas. Elle récupère :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme connaissance (voir plus bas).

La première synchronisation remonte à 7 jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre intervention devient une tâche.

## Ce qu’elle conserve

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle traite une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, PDF, texte, Markdown et CSV de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Si vous lui donnez accès à tout votre Drive, elle conserve aussi vos feuilles Sheets (le premier onglet) et vos présentations Slides.

Elle les tient à jour : une modification est récupérée lorsque le document n’a pas changé depuis environ 15 minutes. Les anciens documents sont aussi récupérés, quelques-uns à la fois, après la première synchronisation.

Elle conserve les documents longs en plusieurs parties et sait où se trouve chacune : son titre, la page d’un PDF ou les cellules d’une feuille. Une question, le traitement d’une tâche et une IA connectée avec **Messages** activé récupèrent la partie pertinente, pas seulement le début.

La recherche permet de les trouver. Le traitement d’une tâche utilise uniquement les documents de son espace, Travail ou Personnel. Un document ne devient jamais une tâche de lui-même.

Lorsqu’un document est supprimé, placé dans la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires disparaissent de votre Machine. Un échec de la vérification de connexion Google ne supprime pas une copie enregistrée.

Les fichiers que d’autres personnes partagent avec vous dans OneDrive, ceux des lecteurs partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine les lit uniquement lorsqu’une tâche en a besoin.

## Fichiers partagés avec vous

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans le fichier d’une autre personne ne parviendront alors à votre Machine que par les e-mails de Microsoft. Connectez aussi [Outlook](microsoft.md) et gardez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails ouvre celui-ci, et son bouton ouvre le fichier. Un partage ou une mention sans e-mail ne sera pas détecté.

## Ce qu’elle peut faire

Lorsqu’une tâche a besoin du texte d’un document, votre Machine lit ce document, uniquement pendant le traitement de la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi des fichiers de tout type dans votre propre OneDrive et vous en donne le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis l’extérieur, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais de fichier et ne modifie jamais de document sans votre accord.

Pour qu’elle serve uniquement à effectuer des actions, désactivez **Lire les commentaires et les partages** dans **Détails**. Elle ne trouvera et ne lira alors que les fichiers dont vos tâches ont besoin, et en créera de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document concerné par une tâche :

- Elle crée immédiatement un nouveau document lorsque la tâche ou une compétence le demande. Il est privé et enregistré dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare les changements. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Elle effectue immédiatement les modifications que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans le document tel qu’elle l’a vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous en informe. Demandez un nouveau brouillon.
- Dans Talk, elle lit à voix haute toute la modification et attend un oui clair.
- Si Microsoft ou Google refuse de créer un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, soulignement, liens, titres, listes à puces et numérotées, saut de page et espace après les paragraphes. Un nouveau document Google Docs comporte cet espacement automatiquement. **Relire les modifications** affiche chaque changement.

Lorsqu’elle rédige sur la page d’une autre personne, par exemple une entrée dans sa liste ou son article, elle lit d’abord les entrées déjà présentes et reprend leurs titres, leur structure, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et disposant d’un accès à Drive peut aussi recevoir de nouveaux documents Google Docs. Si aucun compte ne convient, la tâche vous indique quoi connecter pour Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Si le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous l’approuviez.

La modification est disponible dès la connexion. Une ancienne connexion qui permet uniquement la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez dessus une fois et acceptez.

## Ce qu’elle demande

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend tout de même votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter OneDrive

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, la connexion n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft refuse les modifications, un message vous en informe.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande l’autorisation de consulter et de modifier les documents que vous lui indiquez, et d’en créer de nouveaux. Gmail n’a pas besoin d’être connecté et votre accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un document Google Docs lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant le traitement de cette tâche.
- Préparer des modifications à ce document. Chacune attend votre accord, comme indiqué plus haut.
- Créer de nouveaux documents privés dans votre Google Drive.

Si plusieurs connexions Google Docs sont disponibles dans l’espace d’une tâche, elle lit et modifie un fichier via une connexion qui peut l’ouvrir et le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué plus haut. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour en voir davantage, il lui faudrait accéder à tout votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si **Google Docs** affiche **Autoriser Sheets et Slides** dans **Connexions**, appuyez dessus et autorisez les deux. Google vous demande d’autoriser votre Machine à consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant le traitement de cette tâche :

- Dans une feuille, elle lit d’abord l’onglet ou les cellules indiqués par le lien, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous forme de valeur. Les onglets masqués ne sont lus que si un lien y renvoie ou si vous le demandez.
- Dans une présentation Slides, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois qu’elle les a lus, votre Machine peut aussi modifier un fichier Sheets ou Slides lié à une tâche ou collé dans son chat, comme elle modifie un document : elle prépare uniquement la modification, **Relire les modifications** l’affiche et rien n’est écrit avant que vous appuyiez sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez à la tâche et appuyez sur **Enregistrer**. Cette autorisation est nécessaire une fois par fichier.

- Dans une feuille : de nouvelles valeurs pour des cellules d’un onglet, des lignes ajoutées après la dernière ligne ou un nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont insérées comme du texte. Une formule est insérée comme formule uniquement si la tâche le précise.
- Dans une présentation Slides : le texte remplacé sur une diapositive, avec le contenu avant et après, ou une nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans le fichier tel qu’elle l’a vu. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous en informe.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé et appartient à une autre personne, a été supprimé ou est un fichier Excel ou PowerPoint, la tâche vous en informe. Un lien Google Drive fonctionne de la même façon s’il mène à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un document Google Docs dans un compte Gmail connecté sur cet ordinateur et disposant déjà d’un accès à Drive. Elle ne lit pas vos autres documents Google Docs ni leurs commentaires. **Documents et fichiers** affiche Google Docs pour ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit aussi un fichier Google Sheets ou Slides lié à une tâche ou collé dans son chat, si cette connexion Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais d’accès supplémentaire à Google et ne les modifie pas. Si Google refuse, activez l’API Google Sheets ou Slides dans le projet Google associé à cette connexion.

## Personnes et projets

Chaque document conservé indique aussi à quoi il est associé :

- Sur la page de la personne qui en est propriétaire ou qui l’a modifié en dernier, et sur la page de son organisation. Votre Machine lit ces noms directement dans le fichier, jamais à partir de la liste des personnes avec qui il est partagé.
- Sur la page d’un projet, si les messages de ce projet contiennent un lien vers le document Google Docs ou si le titre du document est le nom du projet. Les fichiers Word sont associés à un projet uniquement en fonction de leur titre.
- Dans la préparation d’une tâche, si celle-ci concerne ces personnes ou ce projet.

La page d’une fiche les répertorie sous **Documents**, des modifications les plus récentes aux plus anciennes. Chaque document s’ouvre dans Google Docs ou Word.

Un document Personnel n’apparaît jamais sur une page Travail et n’est jamais transmis à une tâche Travail. De même, un document Travail n’apparaît jamais sur une page Personnel. Les documents restent en dehors du Graph de votre équipe.

## Travail ou personnel

La catégorie Travail ou Personnel de la connexion s’applique aux documents, comme pour les e-mails. Les documents Travail peuvent rejoindre le Graph de votre équipe conformément à vos [règles de partage](sharing-rules.md). Les documents personnels n’y apparaissent jamais.

## Supprimer la connexion

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà récupérées restent. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où la connexion est enregistrée.
