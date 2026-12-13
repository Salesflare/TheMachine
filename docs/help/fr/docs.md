---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 295f031ff9bbe8dd
---
## Ce que lit votre Machine

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée et sur votre propre ordinateur. Outlook n’a pas besoin d’être connecté. Pour Google Docs, voir ci-dessous. Votre Machine récupère :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme connaissances (voir ci-dessous).

La première synchronisation remonte à 7 jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui requiert votre intervention devient une tâche.

## Ce que votre Machine conserve

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle traite une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, PDF, texte, Markdown et CSV de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Si vous lui donnez accès à l’ensemble de votre Drive, elle conserve aussi vos Sheets (le premier onglet) et vos Slides.

Elle les maintient à jour : une modification est récupérée lorsque le document n’a pas changé depuis environ 15 minutes. Après la première synchronisation, les anciens documents sont aussi récupérés, quelques-uns à la fois.

La recherche les trouve. Pour traiter une tâche, votre Machine utilise uniquement les documents de l’espace correspondant, Travail ou Personnel. Un document ne devient jamais une tâche à lui seul.

Lorsqu’un document est supprimé, placé dans la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires sont supprimés de votre Machine.

Les fichiers que d’autres personnes partagent avec vous sur OneDrive, ceux des Drive partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine ne les lit que lorsqu’une tâche en a besoin.

## Fichiers partagés avec vous

Microsoft cessera de répertorier ces fichiers en novembre 2026. Les partages et les mentions dans les fichiers d’autres personnes parviendront alors à votre Machine uniquement dans les e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails ouvre celui-ci, et son bouton ouvre le fichier. Les partages et les mentions sans e-mail ne sont pas détectés.

## Ce que votre Machine peut faire

Lorsqu’une tâche a besoin du texte d’un document, votre Machine lit ce document, uniquement pendant qu’elle traite la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tout type de fichier dans votre propre OneDrive et vous en donne le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis l’extérieur, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais de fichier et ne modifie jamais un document sans votre accord.

Pour l’utiliser uniquement afin d’effectuer des actions, désactivez **Lire les commentaires et les partages** sous **Détails**. Votre Machine ne trouve et ne lit alors que les fichiers nécessaires à vos tâches, et n’en crée que de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document concerné par une tâche :

- Elle crée immédiatement un nouveau document si la tâche ou une compétence le demande. Le document est privé et se trouve dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare les changements. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Elle applique immédiatement les changements que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans la version du document que vous avez vue. Si quelqu’un l’a modifiée entre-temps, rien n’est écrit et la tâche vous en informe. Demandez un nouveau brouillon.
- Dans Talk, elle lit le changement en entier à voix haute et attend un oui clair.
- Si Microsoft ou Google refuse la création d’un document, la tâche vous en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer du texte et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, soulignement, liens, titres, listes à puces et numérotées, saut de page et espacement après les paragraphes. Un nouveau document Google Docs a automatiquement cet espacement. **Relire les modifications** affiche chaque changement.

Lorsqu’elle rédige du texte pour la page de quelqu’un d’autre, par exemple une entrée dans sa liste ou son article, elle lit d’abord les entrées déjà présentes et reprend leurs titres, sections, longueur et ton. Elle ne peut pas créer de tableaux. Les images, modifications suivies et champs restent tels quels.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et ayant accès à Drive peut aussi recevoir de nouveaux documents Google Docs. Si aucun compte ne convient, la tâche vous indique ce qu’il faut connecter pour le travail : Microsoft OneDrive, ou Google Docs si votre Machine peut l’utiliser.

Si le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous la validiez.

La modification est incluse lorsque vous vous connectez. Une ancienne connexion qui permet uniquement la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez une fois dessus, puis acceptez.

## Ce qui vous est demandé

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation plus tard, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter Microsoft OneDrive

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, la connexion n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft refuse cette autorisation, votre Machine vous le signale.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande l’autorisation de voir et de modifier les documents que vous lui indiquez, et d’en créer de nouveaux. Gmail n’a pas besoin d’être connecté et l’accès à votre compte Gmail ne change pas.

Votre Machine peut alors :

- Lire un document Google Docs lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche.
- Préparer des modifications pour ce document. Chacune attend votre accord, comme indiqué ci-dessus.
- Créer de nouveaux documents privés dans votre Google Drive.

Si une tâche est associée à plusieurs connexions Google Docs, votre Machine lit et modifie un fichier par l’intermédiaire d’une connexion qui peut l’ouvrir et éventuellement le modifier.

Elle conserve le texte des documents que vous avez sélectionnés pour elle et de ceux qu’elle a créés, comme indiqué ci-dessus. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, partages et suggestions que sur les documents qu’elle a créés. Pour accéder aux autres, elle devrait avoir accès à l’ensemble de votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** sous **Connexions**, appuyez dessus et autorisez les deux. Google vous demande d’autoriser votre Machine à voir vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche :

- Dans un fichier Sheets, elle lit d’abord l’onglet ou les cellules liés, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous forme de valeur. Les onglets masqués ne sont lus que si le lien y renvoie ou si vous le demandez.
- Dans un fichier Slides, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois que votre Machine les a lus, elle peut aussi modifier un fichier Sheets ou Slides lié à une tâche ou collé dans son chat, comme elle modifie un document : elle prépare la modification, **Relire les modifications** l’affiche et rien n’est écrit avant que vous appuyiez sur **Enregistrer**.

Google lui permet de modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez à la tâche et appuyez sur **Enregistrer**. Cette étape est nécessaire une fois pour chaque fichier.

- Dans Sheets : nouvelles valeurs de cellules dans un onglet, lignes ajoutées après la dernière ligne ou nouvel onglet. Chaque cellule affiche l’avant et l’après. Les valeurs sont ajoutées sous forme de texte. Une formule n’est ajoutée comme formule que si la tâche le demande.
- Dans Slides : texte remplacé sur une diapositive, avec l’avant et l’après, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans la version du fichier que vous avez vue. Si quelqu’un a modifié les cellules ou les diapositives entre-temps, rien n’est écrit et la tâche vous en informe.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent tels quels.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé à une autre personne, a été supprimé ou est un fichier Excel ou PowerPoint, la tâche vous le signale. Un lien Google Drive fonctionne de la même manière s’il renvoie vers un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un nouveau document Google Docs dans un compte Gmail connecté à cet ordinateur et ayant déjà accès à Drive. Elle ne lit pas vos autres documents Google Docs ni leurs commentaires. **Documents et fichiers** l’affiche comme Google Docs, sur ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit aussi un fichier Google Sheets ou Slides lié à une tâche ou collé dans son chat, si cette session Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais d’accès supplémentaire à Google et ne modifie pas ces fichiers. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google associé à cette session.

## Personnes et projets

Chaque document conservé indique aussi à qui ou à quoi il est associé :

- Sur la page de la personne qui en est propriétaire ou qui l’a modifié en dernier, ainsi que sur la page de son organisation. Votre Machine lit ces noms dans le fichier lui-même, jamais dans la liste des personnes avec qui il est partagé.
- Sur la page d’un projet si les messages de ce projet renvoient vers le document Google Docs, ou si le titre du document est le nom du projet. Les fichiers Word sont associés à un projet uniquement d’après leur titre.
- Dans la préparation d’une tâche si celle-ci concerne ces personnes ou ce projet.

La page d’une fiche les répertorie sous **Documents**, du plus récemment modifié au plus ancien. Chaque document s’ouvre dans Google Docs ou Word.

Un document Personnel n’apparaît jamais sur une page Travail et n’est jamais transmis à une tâche Travail. De même, un document Travail n’apparaît jamais sur une page Personnel. Les documents ne sont pas ajoutés au Graph de votre équipe.

## Travail ou personnel

Les documents suivent l’étiquette Travail ou Personnel de leur connexion, comme les e-mails. Les documents Travail peuvent apparaître dans le Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents personnels n’y apparaissent jamais.

## Déconnecter

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails**, puis **Déconnecter**. Votre Machine cesse de lire les fichiers. Les éléments déjà récupérés restent disponibles. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où se trouve la session connectée.
