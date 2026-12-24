---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 040927963beb9a14
---
## Ce que la connexion lit

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée ou sur votre propre ordinateur. Vous n’avez pas besoin de connecter Outlook. Pour Google Docs, voir ci-dessous. La connexion importe :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme source de connaissances (voir ci-dessous).

La première synchronisation remonte à 7 jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui demande votre attention devient une tâche.

## Ce qu’elle conserve

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent quand elle travaille sur une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, PDF, texte, Markdown et CSV de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Si vous lui donnez accès à l’ensemble de votre Drive, elle conserve aussi vos Sheets (le premier onglet) et vos Slides.

Elle les tient à jour : une modification est importée quand le document n’a pas changé depuis environ 15 minutes. Après la première synchronisation, les anciens documents sont également importés, quelques-uns à la fois.

Elle conserve les documents longs en entier, en plusieurs parties, et sait où se trouve chacune : son titre, la page d’un PDF ou les cellules d’une feuille de calcul. Une question, le travail sur une tâche et une IA connectée avec **Messages** activé reçoivent la partie pertinente, pas seulement le début.

Votre recherche permet de les retrouver. Le travail sur une tâche utilise uniquement les documents de son espace, Travail ou Personnel. Un document ne devient jamais une tâche de lui-même.

Quand un document est supprimé, placé dans la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires sont supprimés de votre Machine. Si la vérification de connexion à Google échoue, la copie enregistrée n’est pas supprimée.

Les fichiers que d’autres personnes partagent avec vous sur OneDrive, ceux des lecteurs partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine ne les lit que si une tâche en a besoin.

## Fichiers partagés avec vous

En novembre 2026, Microsoft cessera de les répertorier. Les partages et les mentions dans les fichiers d’autres personnes ne parviendront alors à votre Machine que dans les e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et gardez ces e-mails. Une tâche créée à partir de l’un de ces e-mails ouvre celui-ci, et son bouton ouvre le fichier. Un partage ou une mention sans e-mail ne sera pas détecté.

## Ce qu’elle peut faire

Quand une tâche a besoin du texte d’un document, votre Machine lit ce document uniquement pendant qu’elle travaille sur la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi les fichiers de tout type dans votre propre OneDrive et vous en donne le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis une autre application. Vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais de suggestion, ne résout jamais de commentaire, ne partage jamais de fichier et ne modifie jamais de document sans votre accord.

Pour utiliser la connexion uniquement pour effectuer des actions, désactivez **Lire les commentaires et les partages** dans **Détails**. Elle ne trouvera et ne lira alors que les fichiers nécessaires à vos tâches, et en créera de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document lié à une tâche :

- Elle crée immédiatement un nouveau document si la tâche ou une compétence le demande. Le document est privé et se trouve dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partager ou envoyer son lien attend votre accord.
- Pour modifier un document existant, elle prépare les modifications. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Une modification que vous demandez dans le chat de la tâche est effectuée immédiatement.
- Elle écrit uniquement dans la version du document que vous avez consultée. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous en informe. Demandez un nouveau brouillon.
- Dans Talk, elle lit à voix haute toute la modification et attend un oui explicite.
- Si Microsoft ou Google refuse de créer un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, souligné, liens, titres, listes à puces et numérotées, saut de page et espace après les paragraphes. Un nouveau document Google Docs reçoit automatiquement cet espacement. **Relire les modifications** affiche chacune d’elles.

Quand elle écrit du texte pour la page de quelqu’un d’autre, par exemple une entrée dans sa liste ou son article, elle commence par lire les entrées existantes et reprend leurs titres, leur structure, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré sur le compte de l’entreprise, jamais sur un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail avec accès à Drive peut aussi recevoir de nouveaux documents Google Docs. Si aucun compte ne convient, la tâche vous indique ce qu’il faut connecter pour le Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Si le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous l’approuviez.

La modification est incluse lors de la connexion. Une ancienne connexion qui ne permet que la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez dessus une fois et acceptez.

## Les autorisations demandées

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter la connexion

Sur une Machine hébergée, ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et choisissez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, la connexion n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft ne les autorise pas, un message vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et choisissez **Google Docs**. Google vous demande l’autorisation d’accéder aux documents que vous lui indiquez, de les modifier et d’en créer de nouveaux. Vous n’avez pas besoin de connecter Gmail et l’accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un document Google Docs lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche.
- Préparer des modifications de ce document. Chacune attend votre accord, comme indiqué ci-dessus.
- Créer de nouveaux documents privés dans votre Google Drive.

Si une tâche dispose de plusieurs connexions Google Docs dans son espace, elle lit et modifie un fichier par l’intermédiaire d’une connexion qui peut l’ouvrir et éventuellement le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué ci-dessus. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour en voir davantage, il faudrait lui donner accès à l’ensemble de votre Drive, ce qu’elle ne vous demande pas.

## Google Sheets et Slides

Si **Google Docs** dans **Connexions** affiche **Autoriser Sheets et Slides**, appuyez dessus et autorisez les deux. Google vous demande d’autoriser votre Machine à voir vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche :

- Dans une feuille de calcul, elle lit d’abord l’onglet ou les cellules liés, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous forme de valeur. Les onglets masqués ne sont lus que s’ils sont liés ou si vous le demandez.
- Dans une présentation, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois que votre Machine les a lus, elle peut aussi modifier un fichier Sheets ou Slides lié à une tâche ou collé dans son chat, comme elle modifie un document : elle prépare la modification, **Relire les modifications** l’affiche et rien n’est écrit avant que vous appuyiez sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez et appuyez sur **Enregistrer**. Cette autorisation est nécessaire une fois par fichier.

- Dans une feuille de calcul : nouvelles valeurs dans des cellules d’un onglet, lignes ajoutées après la dernière ligne ou nouvel onglet. Chaque cellule affiche l’état avant et après. Les valeurs sont insérées sous forme de texte. Une formule est insérée comme formule uniquement si la tâche le précise.
- Dans une présentation : texte remplacé sur une diapositive, avec l’état avant et après, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans la version du fichier que vous avez consultée. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous en informe.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé à quelqu’un d’autre, supprimé ou au format Excel ou PowerPoint, la tâche vous en informe. Un lien Google Drive fonctionne de la même façon s’il mène à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un document Google Docs dans un compte Gmail qui y est connecté et dispose déjà d’un accès à Drive. Elle ne lit pas vos autres documents Google Docs ni leurs commentaires. **Documents et fichiers** affiche Google Docs pour ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit également un fichier Google Sheets ou Slides lié à une tâche ou collé dans son chat si cette connexion Google dispose déjà d’un accès à Drive, Sheets ou Slides. Elle ne demande jamais d’accès supplémentaire à Google et ne les modifie pas. Si Google refuse, activez l’API Google Sheets ou Slides dans le projet Google associé à cette connexion.

## Personnes et projets

La page d’une personne, d’une organisation ou d’un projet répertorie ses **Documents**, du plus récent au plus ancien. Chaque document s’ouvre dans l’application correspondante. Une pièce jointe ouvre le message qui la contenait, et une note sans lien s’ouvre ici même.

Documents provenant de vos messages, sans accès supplémentaire :

- Liens vers des fichiers Google Docs, Sheets, Slides et Drive, des fichiers OneDrive et SharePoint, ainsi que des pages Notion, Figma et Dropbox, dans les e-mails, les chats et les invitations aux réunions.
- Fichiers joints à un message : PDF, Word, Excel, PowerPoint et autres formats similaires. Les images et les logos ne sont pas répertoriés.
- Fichiers partagés avec vous dans les e-mails envoyés par Google ou Microsoft, sous le nom de la personne qui les a partagés.

Un document est associé à une personne si elle vous l’a envoyé ou si vous le lui avez envoyé à elle et à quatre autres personnes au maximum. Les personnes en copie ne comptent pas, pas plus que les newsletters, les e-mails automatiques ou les messages envoyés à plus de 20 personnes. Les fichiers d’une réunion sont associés à son organisateur et à ses participants si leur nombre ne dépasse pas cinq.

Chaque document n’apparaît qu’une fois, avec le nom de la dernière personne qui l’a partagé et la date. Si vos messages n’indiquent pas son nom, vous voyez où il a été envoyé, par exemple **Dans : Renouvellement T1**. S’il n’a pas non plus d’objet, il n’est pas répertorié.

Documents conservés par votre Machine, comme vos fichiers Word, les documents Google Docs sélectionnés, les pages [Notion](notion.md) et les notes [Obsidian](obsidian.md) :

- Sur la page de la personne qui possède un document ou l’a modifié en dernier, et sur la page de son organisation.
- Sur la page de la personne dont parle un document : son titre ou le nom de ses dossiers la désigne, ou son texte fait régulièrement référence à elle. Un prénom seul ne suffit pas. Si deux personnes portent le même nom et que le document ne précise pas de laquelle il s’agit, il n’apparaît sur aucune de leurs pages.
- Sur la page d’un projet si les messages de ce projet renvoient au document Google Docs, ou si le document porte le nom du projet ou parle de celui-ci.

Cette opération n’utilise pas d’IA et ne coûte rien de plus. Après une mise à jour, vos anciens messages et vos notes sont lus progressivement. Une page peut donc se remplir au fil des heures.

La préparation d’une tâche utilise les documents conservés appartenant aux personnes concernées ou modifiés par elles, ainsi que ceux associés au projet.

Seuls les documents que vous pouvez ouvrir vous-même sont répertoriés. Un document ou une note Personnel n’apparaît jamais sur une page Travail, et inversement. Les documents ne figurent pas dans le Graph de votre équipe, et une IA connectée ne reçoit pas cette liste.

## Travail ou personnel

La connexion reprend l’étiquette Travail ou Personnel qui lui est attribuée, comme pour les e-mails. Les documents Travail peuvent apparaître dans le Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents Personnel n’y apparaissent jamais.

## Déconnecter la connexion

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. La connexion cesse de lire vos documents. Ce qu’elle a déjà importé est conservé. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où la connexion est enregistrée.
