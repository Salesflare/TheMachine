---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05fd7d06f821e9b9
---
## Ce que la Machine lit

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée ou sur votre propre ordinateur. Il n’est pas nécessaire de connecter Outlook. Pour Google Docs, voir ci-dessous. La Machine récupère :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme connaissance (voir ci-dessous).

La première synchronisation couvre les 7 derniers jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre attention devient une tâche.

## Ce que la Machine conserve

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent quand elle travaille sur une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, PDF, texte, Markdown et CSV de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Si vous lui donnez accès à tout votre Drive, elle conserve aussi vos Sheets (le premier onglet) et vos Slides.

La Machine les garde à jour : une modification est récupérée lorsque le document n’a pas changé depuis environ 15 minutes. Les anciens documents sont aussi récupérés, quelques-uns à la fois, après la première synchronisation.

Elle conserve les documents longs en entier, par parties, et sait où se trouve chaque partie : son titre, la page d’un PDF ou les cellules d’une feuille de calcul. Une demande, le travail d’une tâche et une IA connectée avec **Messages** activé récupèrent la partie qui répond à la question, pas seulement le début.

Votre recherche permet de les trouver. Le travail d’une tâche utilise uniquement les documents de son propre espace, Travail ou Personnel. Un document ne devient jamais une tâche de lui-même.

Lorsqu’un document est supprimé, mis à la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires sont supprimés de votre Machine. Si la vérification de connexion Google échoue, la copie enregistrée n’est pas supprimée.

Les fichiers que d’autres personnes partagent avec vous sur OneDrive, ceux des lecteurs partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine ne les lit que lorsqu’une tâche en a besoin.

## Fichiers que d’autres personnes partagent avec vous

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans le fichier d’une autre personne parviendront alors à votre Machine uniquement sous forme d’e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails l’ouvre, et son bouton ouvre le fichier. Les partages ou les mentions qui ne donnent pas lieu à un e-mail ne sont pas détectés.

## Ce que la Machine peut faire

Lorsqu’une tâche a besoin du texte d’un document, votre Machine lit ce document uniquement pendant qu’elle travaille sur cette tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi les fichiers de tous types dans votre propre OneDrive et vous en donne le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis une autre application : vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais de suggestion, ne résout jamais de commentaire, ne partage jamais de fichier et ne modifie jamais de document sans votre accord.

Pour que la Machine serve uniquement à effectuer des actions, désactivez **Lire les commentaires et les partages** sous **Détails**. Elle ne trouvera et ne lira alors que les fichiers nécessaires à vos tâches, et en créera de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document concerné par une tâche :

- Elle crée immédiatement un document lorsque la tâche ou une compétence le demande. Il est privé et enregistré dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Elle prépare les modifications apportées à un document existant. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Une modification demandée dans le chat de la tâche est effectuée immédiatement.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous l’indique. Demandez un nouveau brouillon.
- Dans Talk, elle lit toute la modification à voix haute et attend un oui clair.
- Si Microsoft ou Google refuse de créer un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, souligné, liens, titres, listes à puces et numérotées, saut de page et espace après les paragraphes. Un nouveau document Google Docs ajoute automatiquement cet espace. **Relire les modifications** affiche chaque modification.

Lorsqu’elle écrit sur la page de quelqu’un d’autre, par exemple dans une liste ou un article, elle lit d’abord les entrées déjà présentes et reprend leurs titres, leur structure, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et ayant accès à Drive peut aussi recevoir les nouveaux Google Docs. Si aucun compte ne convient, la tâche vous indique ce qu’il faut connecter pour Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Quand le document n’est pas la dernière étape, par exemple lorsqu’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous la validiez.

La modification est incluse lors de la connexion. Une ancienne connexion qui permet uniquement la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez dessus une fois, puis acceptez.

## Ce que la Machine vous demande

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend tout de même votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter Microsoft OneDrive

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, la connexion n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft ne les autorise pas, la Machine vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande de l’autoriser à voir et modifier les documents que vous lui indiquez, et à en créer de nouveaux. Il n’est pas nécessaire de connecter Gmail et l’accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un document Google Docs lié dans les messages d’une tâche ou copié dans son chat, uniquement pendant qu’elle travaille sur cette tâche.
- Préparer des modifications de ce document. Chacune attend votre accord, comme indiqué ci-dessus.
- Créer de nouveaux documents privés dans votre Google Drive.

Si une tâche utilise plusieurs connexions Google Docs, la Machine lit et modifie un fichier par l’intermédiaire d’une connexion qui peut l’ouvrir et, éventuellement, le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué ci-dessus. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour accéder à davantage de documents, il lui faudrait accéder à tout votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** sous **Connexions**, appuyez dessus et autorisez les deux services. Google vous demande d’autoriser votre Machine à consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou copié dans son chat, uniquement pendant qu’elle travaille sur cette tâche :

- Dans une feuille de calcul, elle lit d’abord l’onglet ou les cellules liés, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous forme de valeur. Les onglets masqués sont lus uniquement si un lien y renvoie ou si vous le demandez.
- Dans les diapositives, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois que votre Machine peut les lire, elle peut aussi modifier un fichier Sheets ou Slides lié dans une tâche ou copié dans son chat, comme elle modifie un document : elle prépare uniquement la modification, **Relire les modifications** l’affiche et rien n’est écrit tant que vous n’appuyez pas sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez à la tâche et appuyez sur **Enregistrer**. Cette étape est nécessaire une fois par fichier.

- Dans une feuille de calcul : nouvelles valeurs dans les cellules d’un onglet, lignes ajoutées sous la dernière ligne ou nouvel onglet. Chaque cellule affiche l’avant et l’après. Les valeurs sont ajoutées sous forme de texte. Une formule n’est ajoutée comme formule que si la tâche le précise.
- Dans les diapositives : texte remplacé sur une diapositive, avec l’avant et l’après, ou nouvelle diapositive avec un titre et du texte.
- La Machine écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou les diapositives entre-temps, rien n’est écrit et la tâche vous l’indique.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si le fichier est privé et appartient à quelqu’un d’autre, s’il a été supprimé ou s’il s’agit d’un fichier Excel ou PowerPoint, la tâche vous l’indique. Un lien Google Drive fonctionne de la même façon s’il renvoie à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un nouveau document Google Docs dans un compte Gmail connecté sur cet ordinateur et ayant déjà accès à Drive. Elle ne lit pas vos autres documents Google Docs ni leurs commentaires. **Documents et fichiers** l’affiche sous le nom Google Docs, avec le compte concerné. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit aussi un fichier Google Sheets ou Slides lié dans une tâche ou copié dans son chat, si cette connexion Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais à Google d’accès supplémentaires et ne modifie pas ces fichiers sur votre ordinateur. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google associé à cette connexion.

## Personnes et projets

La page d’une personne, d’une organisation ou d’un projet répertorie ses **Documents**, du plus récent au plus ancien. Chaque document s’ouvre dans son application. Une pièce jointe ouvre le message auquel elle était jointe, et une note sans lien s’ouvre ici.

Documents provenant de vos messages, sans accès supplémentaire :

- Liens vers des fichiers Google Docs, Sheets, Slides et Drive, des fichiers OneDrive et SharePoint, ainsi que des pages Notion, Figma et Dropbox, dans les e-mails, les chats et les invitations à des réunions.
- Fichiers joints à un message : PDF, Word, Excel, PowerPoint et autres formats similaires. Les images et les logos ne sont pas répertoriés.
- Fichiers partagés avec vous par e-mail via Google ou Microsoft, sous le nom de la personne qui les a partagés.

Un document leur est associé si la personne vous l’a envoyé ou si vous le lui avez envoyé, à elle et à quatre autres personnes au maximum. Les personnes en Cc ne sont pas prises en compte, pas plus que les newsletters, les e-mails automatiques et les e-mails envoyés à plus de 20 personnes. Les fichiers d’une réunion sont associés à son organisateur et à ses participants s’ils sont cinq au maximum.

Chaque document n’apparaît qu’une fois, avec le nom de la dernière personne qui l’a partagé et la date du partage. Si vos messages n’indiquent pas son nom, vous voyez où il a été envoyé, par exemple **Dans : Q1 renewal**. Si aucun objet n’est indiqué non plus, il n’est pas répertorié.

Documents conservés par votre Machine, comme vos fichiers Word, les documents Google Docs sélectionnés, les pages [Notion](notion.md) et les notes [Obsidian](obsidian.md) :

- Sur la page de la personne qui possède un document ou l’a modifié en dernier, et sur la page de son organisation.
- Sur la page de la personne concernée par un document : son titre ou le nom du dossier la désigne, ou son texte la mentionne à plusieurs reprises. Un prénom seul ne suffit pas. Si deux personnes portent le même nom et que le document ne permet pas de savoir de laquelle il s’agit, il n’apparaît sur aucune des deux pages.
- Sur la page d’un projet si ses messages renvoient au document Google Docs, ou si le document porte le nom du projet ou le concerne.

Cette opération ne fait appel à aucune IA et ne coûte rien de plus. Après une mise à jour, vos anciens messages et notes sont lus petit à petit. Une page peut donc se remplir au fil des heures.

La préparation d’une tâche utilise les documents conservés qui appartiennent aux personnes concernées par la tâche ou qu’elles ont modifiés, ainsi que ceux associés à son projet.

Seuls les documents que vous pouvez ouvrir vous-même sont répertoriés. Un document ou une note Personnel n’apparaît jamais sur une page Travail, et un document Travail n’apparaît jamais sur une page Personnel. Les documents n’apparaissent pas dans le Graph de votre équipe et une IA connectée n’a pas accès à cette liste.

## Travail ou personnel

La Machine suit l’étiquette Travail ou Personnel de sa connexion, comme pour les e-mails. Les documents Travail peuvent apparaître dans le Graph de votre équipe, selon vos [règles de partage](sharing-rules.md). Les documents Personnel n’y apparaissent jamais.

## Déconnecter Microsoft OneDrive ou Google Docs

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. La Machine cesse de lire les documents. Ce qu’elle a déjà récupéré est conservé. Sur une Machine hébergée, **Retirer ↗** ouvre la ligne correspondante sur votre page de configuration. Appuyez sur **Retirer** sur cette page.
