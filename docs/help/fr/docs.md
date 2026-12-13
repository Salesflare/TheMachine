---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 4d804b8bc6d22791
---
## Ce qu’elle lit

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée et sur votre propre ordinateur. Outlook n’a pas besoin d’être connecté. Pour Google Docs, voir ci-dessous. Elle récupère :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, qu’elle conserve comme connaissances (voir ci-dessous).

La première synchronisation couvre les 7 derniers jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre attention devient une tâche.

## Ce qu’elle conserve

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle traite une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, PDF et fichiers texte, Markdown et CSV de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Si vous lui donnez accès à tout votre Drive, elle voit aussi vos Sheets (le premier onglet) et vos Slides.

Elle les garde à jour : une modification est récupérée après environ 15 minutes sans changement dans le document. Les anciens documents sont également récupérés, quelques-uns à la fois, après la première synchronisation.

Elle conserve les documents longs en entier, par parties, et sait où se trouve chacune : son titre, la page d’un PDF ou les cellules d’une feuille. Une question, le travail d’une tâche et une IA connectée avec **Messages** activé reçoivent la partie pertinente, et pas seulement le début.

Votre recherche les trouve. Le travail d’une tâche utilise uniquement les documents de son espace, Travail ou Personnel. Un document ne devient jamais une tâche de lui-même.

Quand un document est supprimé, mis à la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires disparaissent de votre Machine.

Les fichiers que d’autres personnes partagent avec vous sur OneDrive, ceux des lecteurs partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine les lit uniquement lorsqu’une tâche en a besoin.

## Fichiers partagés avec vous

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans le fichier d’une autre personne n’arriveront alors sur votre Machine que sous forme d’e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et gardez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails l’ouvre, et le bouton de l’e-mail ouvre le fichier. Les partages et les mentions sans e-mail ne sont pas détectés.

## Ce qu’elle peut faire

Lorsqu’une tâche a besoin du texte d’un document, votre Machine lit ce document, uniquement pendant qu’elle traite la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tous les types de fichiers dans votre propre OneDrive et vous fournit un lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis une autre application, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais un fichier et ne modifie jamais un document sans votre accord.

Pour l’utiliser uniquement pour effectuer des tâches, désactivez **Lire les commentaires et les partages** dans **Détails**. Elle ne trouvera et ne lira alors que les fichiers nécessaires à vos tâches, et en créera de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document concerné par une tâche :

- Elle crée immédiatement un document si la tâche ou une compétence le demande. Il est privé et enregistré dans votre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Elle prépare les modifications d’un document existant. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Une modification que vous demandez dans le chat de la tâche est effectuée immédiatement.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous l’indique. Demandez un nouveau brouillon.
- Dans Talk, elle lit toute la modification à voix haute et attend un oui explicite.
- Si Microsoft ou Google refuse de créer un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, souligné, liens, titres, listes à puces et numérotées, saut de page et espacement après les paragraphes. Un nouveau document Google Docs reçoit automatiquement cet espacement. **Relire les modifications** affiche chaque changement.

Lorsqu’elle écrit du texte sur la page de quelqu’un d’autre, par exemple une entrée dans sa liste ou son article, elle lit d’abord les entrées déjà présentes et reprend leurs titres, leur structure, leur longueur et leur ton. Elle ne peut pas créer de tableaux, et les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail avec accès à Drive peut aussi recevoir les nouveaux Google Docs. Si aucun compte ne convient, la tâche vous indique ce qu’il faut connecter pour Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Lorsque le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous puissiez la valider.

La modification est incluse lorsque vous vous connectez. Une ancienne connexion qui permet uniquement la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez une fois sur ce bouton et acceptez.

## Ce qu’elle demande

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter le service

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, le service n’est pas ajouté. Si vous appuyez sur **Autoriser les modifications** et que Microsoft ne les autorise pas, un message vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande l’autorisation d’afficher et de modifier les documents que vous lui indiquez, et d’en créer. Gmail n’a pas besoin d’être connecté, et votre accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un Google Doc lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche.
- Préparer des modifications dans ce document. Chacune attend votre accord, comme indiqué ci-dessus.
- Créer de nouveaux documents privés dans votre Google Drive.

Si une tâche dispose de plusieurs connexions Google Docs, votre Machine lit et modifie un fichier via l’une des connexions qui peut l’ouvrir et éventuellement le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué ci-dessus. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour en voir davantage, elle devrait accéder à tout votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** dans **Connexions**, appuyez sur ce bouton et autorisez les deux services. Google vous demande d’autoriser votre Machine à consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche :

- Pour une feuille, l’onglet ou les cellules liés en premier, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous forme de valeur. Les onglets masqués ne sont lus que s’ils sont liés ou demandés.
- Pour les diapositives, le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois que votre Machine les a lus, elle peut aussi modifier un fichier Sheets ou Slides lié à une tâche ou collé dans son chat, comme elle modifie un document : elle prépare uniquement la modification, **Relire les modifications** l’affiche, et rien n’est écrit tant que vous n’appuyez pas sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez sur ce bouton, sélectionnez le fichier dans la fenêtre Google, puis revenez et appuyez sur **Enregistrer**. Cette opération est nécessaire une fois pour chaque fichier.

- Dans une feuille : nouvelles valeurs pour des cellules d’un onglet, lignes ajoutées après la dernière ligne ou nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont insérées sous forme de texte. Une formule n’est insérée comme formule que si la tâche le demande.
- Dans des diapositives : texte remplacé sur une diapositive, avec l’avant et l’après, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous l’indique.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé à une autre personne, supprimé ou au format Excel ou PowerPoint, la tâche vous l’indique. Un lien Google Drive fonctionne de la même manière s’il mène à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un Google Doc dans un compte Gmail qui y est connecté et qui a déjà accès à Drive. Elle ne lit pas vos autres Google Docs ni leurs commentaires. **Documents et fichiers** l’affiche sous le nom Google Docs, pour ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit aussi un fichier Google Sheets ou Slides lié à une tâche ou collé dans son chat, si cette session Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais d’accès supplémentaire à Google et ne les modifie pas. Si Google refuse, activez l’API Google Sheets ou Slides dans le projet Google de cette session.

## À propos des personnes et des projets

Chaque document qu’elle conserve indique aussi où il se trouve :

- Sur la page de la personne qui en est propriétaire ou qui l’a modifié en dernier, et sur la page de son organisation. Votre Machine lit ces noms dans le fichier lui-même, jamais dans la liste des personnes avec qui il est partagé.
- Sur la page d’un projet, lorsque les messages du projet renvoient au Google Doc ou que le titre du document correspond au nom du projet. Les fichiers Word ne rejoignent un projet qu’en fonction de leur titre.
- Dans la préparation d’une tâche, lorsque celle-ci concerne ces personnes ou ce projet.

La page d’une fiche les répertorie sous **Documents**, avec la modification la plus récente en premier. Chaque document s’ouvre dans Google Docs ou Word.

Un document Personnel n’apparaît jamais sur une page Travail et n’est jamais transmis à une tâche Travail. De même, un document Travail n’apparaît jamais sur une page Personnel. Les documents ne figurent pas dans le Graph de votre équipe.

## Travail ou personnel

Le document reprend l’étiquette Travail ou Personnel de sa connexion, comme les e-mails. Les documents Travail peuvent figurer dans le Graph de votre équipe, selon vos [règles de partage](sharing-rules.md). Les documents Personnel n’y figurent jamais.

## Déconnecter le service

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. La lecture s’arrête. Les éléments déjà récupérés sont conservés. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où se trouve la session connectée.
