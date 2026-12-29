---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05cce4ed8faa4c7f
---
## Ce que l’assistante lit

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée ou sur votre propre ordinateur. Il n’est pas nécessaire de connecter Outlook. Pour Google Docs, voir plus bas. L’assistante récupère :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme connaissance (voir plus bas).

La première synchronisation remonte à 7 jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui demande votre attention devient une tâche.

## Ce qu’elle conserve

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle travaille sur une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, PDF, texte, Markdown et CSV de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Si vous lui donnez accès à l’ensemble de votre Drive, elle voit tous vos Google Docs, ainsi que vos Sheets (le premier onglet) et vos Slides. Sur votre propre ordinateur, consultez [Google Docs sur votre propre ordinateur](docs.md#google-docs-on-your-own-computer).

L’assistante les maintient à jour : une modification est récupérée lorsque le document n’a pas bougé depuis environ 15 minutes. Les documents plus anciens sont aussi récupérés, quelques-uns à la fois, après la première synchronisation.

Elle conserve les documents longs en entier, en plusieurs parties, et sait où se trouve chaque partie : son titre, la page d’un PDF ou les cellules d’une feuille de calcul. Les questions, le travail d’une tâche et une IA connectée avec **Messages** activé récupèrent la partie pertinente, pas seulement le début du document.

La recherche les trouve. Le travail d’une tâche utilise uniquement les documents de son propre espace, Travail ou Perso. Un document ne devient jamais une tâche à lui seul.

Quand un document est supprimé, mis à la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires sont retirés de votre Machine. Un échec de vérification de connexion à Google ne supprime pas une copie déjà enregistrée.

Les fichiers partagés avec vous par d’autres personnes dans OneDrive, les fichiers des Drive partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine ne les lit que lorsqu’une tâche en a besoin.

## Fichiers partagés avec vous par d’autres personnes

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans le fichier d’une autre personne ne parviendront alors à votre Machine que sous forme d’e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et gardez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails l’ouvre, et son bouton ouvre le fichier. Les partages et les mentions qui ne donnent pas lieu à un e-mail ne sont pas détectés.

## Ce qu’elle peut faire

Quand une tâche a besoin du texte d’un document, votre Machine lit ce document, uniquement pendant qu’elle travaille sur la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tous les types de fichiers dans votre propre OneDrive et vous donne un lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis une autre application, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais un fichier et ne modifie jamais un document sans votre accord.

Pour l’utiliser uniquement pour effectuer des actions, désactivez **Lire les commentaires et les partages** dans **Détails**. L’assistante ne trouve et ne lit alors que les fichiers nécessaires à vos tâches, et en crée de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document concerné par une tâche :

- Elle crée immédiatement un nouveau document lorsqu’une tâche ou une compétence en demande un. Il est privé et enregistré dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord. S’il reste une étape à effectuer, par exemple répondre avec le lien, la tâche reste en cours jusqu’à ce qu’elle soit prête elle aussi.
- Pour modifier un document existant, elle prépare les changements. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Elle effectue immédiatement les modifications que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous l’indique. Demandez un nouveau brouillon.
- Dans Parler, elle lit toute la modification à voix haute et attend un oui clair.
- Si Microsoft ou Google refuse de créer un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi mettre en forme le texte : gras, italique, souligné, liens, titres, listes à puces ou numérotées, sauts de page et espace après les paragraphes. Un nouveau Google Doc reçoit automatiquement cet espace. **Relire les modifications** affiche chaque changement.

Quand elle écrit du texte pour la page de quelqu’un d’autre, par exemple une entrée dans sa liste ou son article, elle lit d’abord les entrées existantes et en reprend les titres, les sections, la longueur et le ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail avec accès à Drive peut aussi recevoir les nouveaux Google Docs. Si aucun compte ne convient, la tâche vous indique ce qu’il faut connecter pour le travail : Microsoft OneDrive ou Google Docs, selon ce que votre Machine peut utiliser.

Si le document n’est pas la dernière étape, par exemple s’il faut répondre avec son lien, la tâche reste ouverte et prépare cette étape pour que vous puissiez l’approuver.

La modification est disponible dès la connexion. Une ancienne connexion qui ne permet que la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez dessus une fois, puis acceptez.

## Ce qu’elle demande

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter le service

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, le service n’est pas ajouté. Si vous appuyez sur **Autoriser les modifications** et que Microsoft ne les autorise pas, un message vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande l’autorisation d’accéder aux documents que vous lui indiquez et de les modifier, ainsi que d’en créer de nouveaux. Il n’est pas nécessaire de connecter Gmail, et votre accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un Google Doc lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche.
- Préparer des modifications pour ce document. Chacune attend votre accord, comme indiqué plus haut.
- Créer de nouveaux documents privés dans votre Google Drive.

Si plusieurs connexions Google Docs sont disponibles dans l’espace d’une tâche, l’assistante lit et modifie le fichier via l’une de celles qui peuvent l’ouvrir et le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué plus haut. Elle ne recherche pas dans le reste de votre Drive. Elle voit les commentaires, les partages et les suggestions uniquement sur les documents qu’elle a créés. Pour accéder à davantage de documents, elle devrait avoir accès à l’ensemble de votre Drive, mais elle ne le demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** dans **Connexions**, appuyez dessus et autorisez les deux. Google vous demande d’autoriser votre Machine à consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche :

- Pour une feuille de calcul, elle lit d’abord l’onglet ou les cellules indiqués par le lien, puis les autres onglets, dans la limite de 2 000 cellules. Une formule apparaît sous forme de valeur. Les onglets masqués ne sont lus que si le lien y renvoie ou si vous le demandez.
- Pour les diapositives, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois qu’elle peut les lire, votre Machine peut aussi modifier un fichier Sheets ou Slides lié dans une tâche ou collé dans son chat, de la même façon qu’elle modifie un document : elle prépare uniquement la modification, **Relire les modifications** l’affiche et rien n’est écrit tant que vous n’appuyez pas sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez à la tâche et appuyez sur **Enregistrer**. Cette opération est nécessaire une fois par fichier.

- Dans une feuille de calcul : nouvelles valeurs dans les cellules d’un onglet, lignes ajoutées sous la dernière ligne ou nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont ajoutées en tant que texte. Une formule n’est ajoutée comme formule que si la tâche le demande.
- Dans une présentation : remplacement de texte sur une diapositive, avec affichage du texte avant et après, ou création d’une diapositive avec un titre et du texte.
- L’assistante écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous l’indique.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, précisez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé à une autre personne, supprimé ou au format Excel ou PowerPoint, la tâche vous l’indique. Un lien Google Drive fonctionne de la même façon s’il mène à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un Google Doc dans un compte Gmail connecté à cet ordinateur qui a déjà accès à Drive. **Documents et fichiers** l’affiche comme Google Docs, sur ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Si cette session peut déjà lire votre Drive, votre Machine peut aussi lire vos Google Docs :

1. Ouvrez **Connexions**, puis **Documents et fichiers**.
2. Sous Google Docs, appuyez sur **Lire mes Google Docs** pour le compte souhaité.

Aucune deuxième connexion n’est nécessaire, et Google ne reçoit aucune nouvelle demande d’autorisation. Si le bouton n’apparaît pas, cette session ne peut pas lire votre Drive.

- Elle conserve le texte de vos Docs, Sheets (le premier onglet) et Slides, y compris ceux qui sont partagés avec vous, du plus récent au plus ancien. Pas ceux des Drive partagés.
- Elle ne fait que les lire. Elle ne récupère pas les commentaires, les mentions ni les partages, qui ne deviennent donc pas des tâches.
- Ils sont classés dans Travail ou Perso selon le compte Gmail d’origine. Si vous modifiez l’un, l’autre change aussi.
- Pour arrêter, ouvrez Google Docs sur ce compte, puis **Détails** et **Déconnecter**. Gmail reste connecté et les éléments déjà récupérés sont conservés.
- Si vous déconnectez ce compte Gmail, ses Google Docs sont aussi déconnectés. Vous en êtes averti avant de confirmer.
- Les fichiers trop volumineux pour être exportés par Google sont ignorés jusqu’à leur prochaine modification.

L’assistante lit aussi un fichier Google Sheets ou Slides lié dans une tâche ou collé dans son chat, si cette session Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais d’autorisation supplémentaire à Google et ne les modifie pas. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google de cette session.

## Personnes et projets

La page d’une personne, d’une organisation ou d’un projet répertorie ses **Documents**, du plus récent au plus ancien. Chaque document s’ouvre dans son application. Une pièce jointe ouvre le message dans lequel elle a été reçue. Une note sans lien s’ouvre ici.

Documents issus de vos messages, sans accès supplémentaire :

- Liens vers des fichiers Google Docs, Sheets, Slides et Drive, des fichiers OneDrive et SharePoint et des pages Notion, Figma et Dropbox, dans les e-mails, les chats et les invitations à des réunions.
- Fichiers joints à un message : PDF, Word, Excel, PowerPoint et autres formats similaires. Les photos et les logos ne sont pas répertoriés.
- Fichiers partagés avec vous via les e-mails de Google ou Microsoft, sous le nom de la personne qui les a partagés.

Un document est attribué à une personne si elle vous l’a envoyé ou si vous le lui avez envoyé à elle et à quatre autres personnes au maximum. Les personnes en copie ne comptent pas, pas plus que les newsletters, les e-mails automatiques ou les e-mails envoyés à plus de 20 personnes. Les fichiers d’une réunion sont attribués à son organisateur et à ses participants s’ils sont cinq au maximum.

Chaque document n’apparaît qu’une fois, avec le nom de la dernière personne qui l’a partagé et la date. Si vos messages n’indiquent pas son nom, vous voyez où il a été envoyé, par exemple **Dans : Renouvellement T1**. S’il n’a pas non plus d’objet, il n’est pas répertorié.

Documents conservés par votre Machine, comme vos fichiers Word, les Google Docs sélectionnés, les pages [Notion](notion.md) et les notes [Obsidian](obsidian.md) :

- Sur la page de la personne qui possède le document ou l’a modifié en dernier, et sur la page de son organisation.
- Sur la page de la personne concernée par le document : son titre ou les noms de ses dossiers la mentionnent, ou son texte revient souvent sur cette personne. Un prénom seul ne suffit pas. Si deux personnes portent le même nom et que le document ne permet pas de savoir laquelle est concernée, il n’apparaît sur aucune des deux pages.
- Sur la page d’un projet si ses messages renvoient au Google Doc, ou si le document porte le nom du projet ou le concerne.
- Sur la page d’un projet sans le nommer, si cette option est activée pour votre Machine : un document proche des messages du projet et qui mentionne une personne qui y participe, ou qui est lié à un document déjà répertorié, par exemple parce qu’il se trouve dans le même dossier. L’assistante indique pourquoi il apparaît. **Retirer** le retire définitivement. Cette fonction ne trouve pas tout : de nombreux documents n’y figurent pas, en particulier ceux qui ne mentionnent personne du projet.

Cette fonction n’utilise pas d’IA et ne coûte rien de plus. Après une mise à jour, les anciens messages et les anciennes notes sont lus petit à petit. Une page peut donc se remplir au fil des heures.

La préparation d’une tâche utilise les documents conservés qui appartiennent aux personnes concernées ou qu’elles ont modifiés, ainsi que ceux de son projet.

Seuls les documents que vous pouvez ouvrir vous-même sont répertoriés. Un document ou une note Perso n’apparaît jamais sur une page Travail, et inversement. Les documents ne sont pas ajoutés au Graph de votre équipe, et une IA connectée n’a pas accès à cette liste.

## Travail ou personnel

Le classement suit l’étiquette Travail ou Perso de la connexion, comme pour les e-mails. Les documents Travail peuvent être ajoutés au Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents personnels ne le sont jamais.

## Déconnecter le service

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. L’assistante cesse de lire les documents. Les éléments déjà récupérés sont conservés. Sur une Machine hébergée, **Retirer ↗** ouvre sa ligne sur votre page de configuration. Appuyez sur **Retirer** à cet endroit.
