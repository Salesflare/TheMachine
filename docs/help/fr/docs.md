---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 1ea856aa8e3cc6af
---
## Contenu consulté

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée ou sur votre propre ordinateur. Outlook n’a pas besoin d’être connecté. Pour Google Docs, consultez la section ci-dessous. L’intégration récupère :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme connaissance (voir ci-dessous).

La première synchronisation couvre les 7 derniers jours. Chaque élément est associé aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre attention devient une tâche.

## Contenu conservé

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle traite une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, PDF, texte, Markdown et CSV de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Avec l’accès à l’ensemble de votre Drive, elle peut consulter tous vos Google Docs, ainsi que vos Sheets (le premier onglet) et Slides. Sur votre propre ordinateur, consultez [Google Docs sur votre propre ordinateur](docs.md#google-docs-on-your-own-computer).

Les documents sont tenus à jour : une modification est récupérée après environ 15 minutes d’inactivité du document. Les anciens documents sont aussi récupérés, quelques-uns à la fois, après la première synchronisation.

Les longs documents sont conservés en entier, en plusieurs parties, et votre Machine sait où se trouve chacune d’elles : son titre, la page d’un PDF ou les cellules d’une feuille de calcul. Les demandes, le travail d’une tâche et une IA connectée avec **Messages** activé récupèrent la partie pertinente, pas seulement le début.

La recherche les trouve. Le travail d’une tâche utilise uniquement les documents de son propre espace, Travail ou Personnel. Un document ne devient jamais une tâche à lui seul.

Lorsqu’un document est supprimé, placé dans la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires sont supprimés de votre Machine. L’échec d’une vérification de connexion Google ne supprime pas une copie déjà enregistrée.

Les fichiers que d’autres personnes partagent avec vous dans OneDrive, ceux des lecteurs partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine ne les lit que lorsqu’une tâche en a besoin.

## Fichiers partagés par d’autres personnes

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans le fichier d’une autre personne ne parviendront alors à votre Machine que par les e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails l’ouvre, et son bouton permet d’ouvrir le fichier. Un partage ou une mention sans e-mail ne sera pas détecté.

## Actions possibles

Lorsqu’une tâche a besoin du texte d’un document, votre Machine lit uniquement ce document, et seulement pendant qu’elle traite la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tous les types de fichiers dans votre propre OneDrive et vous en fournit le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis l’extérieur, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais un fichier et ne modifie jamais un document sans votre accord.

Pour utiliser l’intégration uniquement pour effectuer des tâches, désactivez **Lire les commentaires et les partages** dans **Détails**. Elle ne trouvera et ne lira alors que les fichiers nécessaires à vos tâches, et pourra en créer de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document concerné par une tâche :

- Elle crée immédiatement un document si la tâche ou une compétence le demande. Le document est privé et se trouve dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare la modification. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Une modification demandée dans le chat de la tâche est effectuée immédiatement.
- Elle écrit uniquement dans le document tel que vous l’avez consulté. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous l’indique. Demandez un nouveau brouillon.
- En mode vocal, elle lit toute la modification à voix haute et attend une réponse claire.
- Si Microsoft ou Google refuse de créer un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, souligné, liens, titres, listes à puces et numérotées, saut de page et espacement après les paragraphes. Un nouveau Google Doc est automatiquement configuré avec cet espacement. **Relire les modifications** affiche chaque changement.

Lorsqu’elle rédige du texte pour la page de quelqu’un d’autre, par exemple une entrée dans sa liste ou son article, elle consulte d’abord les entrées déjà présentes et reprend leurs titres, leur structure, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et disposant d’un accès à Drive peut aussi recevoir de nouveaux Google Docs. Si aucun compte ne convient, la tâche vous indique ce qu’il faut connecter pour le Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Si le document n’est pas la dernière étape, par exemple s’il faut répondre en incluant son lien, la tâche reste ouverte et prépare cette étape pour que vous la validiez.

La modification est incluse lorsque vous vous connectez. Si une ancienne connexion permet uniquement la lecture, **Autoriser les modifications** apparaît dans **Connexions**. Appuyez dessus une fois, puis acceptez.

## Autorisations demandées

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend tout de même votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter l’intégration

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et choisissez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, l’intégration n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft refuse les modifications, un message vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et choisissez **Google Docs**. Google vous demande d’autoriser l’accès aux documents que vous lui indiquez, leur modification et la création de nouveaux documents. Gmail n’a pas besoin d’être connecté et votre accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un Google Doc associé aux messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche.
- Préparer des modifications dans ce document. Chacune attend votre accord, comme indiqué plus haut.
- Créer de nouveaux documents privés dans votre Google Drive.

Si plusieurs connexions Google Docs sont disponibles dans l’espace d’une tâche, votre Machine lit et modifie un fichier à l’aide d’une connexion qui peut l’ouvrir et le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué plus haut. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour accéder à davantage de contenu, il lui faudrait l’accès à l’ensemble de votre Drive, qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** dans **Connexions**, appuyez dessus et autorisez les deux. Google vous demande d’autoriser votre Machine à consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides associé aux messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche :

- Pour une feuille de calcul : l’onglet ou les cellules liés d’abord, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous la forme de sa valeur. Les onglets masqués ne sont lus que si un lien y renvoie ou si la tâche le demande.
- Pour une présentation : le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois que votre Machine les a lus, elle peut aussi modifier un fichier Sheets ou Slides associé à une tâche ou collé dans son chat, de la même manière qu’elle modifie un document : elle prépare uniquement la modification, **Relire les modifications** l’affiche et rien n’est écrit avant que vous appuyiez sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous avez sélectionnés. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez à la tâche et appuyez sur **Enregistrer**. Cette étape est nécessaire une fois pour chaque fichier.

- Dans une feuille de calcul : nouvelles valeurs pour des cellules d’un onglet, lignes ajoutées sous la dernière ligne ou nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont insérées comme du texte. Une formule est insérée comme formule uniquement si la tâche le demande.
- Dans une présentation : texte remplacé sur une diapositive, avec le contenu avant et après, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans le fichier tel que vous l’avez consulté. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous l’indique.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si le fichier est privé à une autre personne, a été supprimé ou est un fichier Excel ou PowerPoint, la tâche vous l’indique. Un lien Google Drive fonctionne de la même façon s’il renvoie vers un fichier Google Doc, Sheet ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un Google Doc dans un compte Gmail qui y est connecté et qui dispose déjà d’un accès à Drive. **Documents et fichiers** l’affiche comme Google Docs, associé à ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Si cette connexion peut déjà consulter votre Drive, votre Machine peut aussi lire vos Google Docs :

1. Ouvrez **Connexions**, puis **Documents et fichiers**.
2. Sous Google Docs, appuyez sur **Lire mes Google Docs** pour le compte souhaité.

Aucune deuxième connexion n’est nécessaire et aucune nouvelle autorisation n’est demandée à Google. Si le bouton n’apparaît pas, cette connexion ne peut pas consulter votre Drive.

- Elle conserve le texte de vos Docs, Sheets (le premier onglet) et Slides, y compris ceux qui sont partagés avec vous, du plus récent au plus ancien. Les fichiers des lecteurs partagés sont exclus.
- Elle ne fait que les lire. Elle ne récupère pas les commentaires, les mentions ni les partages, qui ne peuvent donc pas devenir des tâches.
- Ils sont classés dans Travail ou Personnel selon le compte Gmail associé. Modifiez l’un et l’autre change aussi.
- Pour arrêter, ouvrez Google Docs avec ce compte, puis **Détails** et **Déconnecter**. Gmail reste connecté et le contenu déjà récupéré est conservé.
- Si vous déconnectez ce compte Gmail, ses Google Docs sont aussi déconnectés. Vous en êtes averti avant de confirmer.
- Les fichiers trop volumineux pour être exportés par Google sont ignorés jusqu’à leur prochaine modification.

Votre Machine peut aussi lire un fichier Google Sheets ou Slides associé à une tâche ou collé dans son chat, si cette connexion Google dispose déjà d’un accès à Drive, Sheets ou Slides. Elle ne demande jamais d’autorisation supplémentaire à Google et ne les modifie pas. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google associé à cette connexion.

## Personnes et projets

La page d’une personne, d’une organisation ou d’un projet répertorie ses **Documents**, du plus récent au plus ancien. Chaque document s’ouvre dans son application. Une pièce jointe ouvre le message qui la contenait et une note sans lien s’ouvre ici même.

Documents issus de vos messages, sans autorisation supplémentaire :

- Liens vers des fichiers Google Docs, Sheets, Slides et Drive, des fichiers OneDrive et SharePoint, ainsi que des pages Notion, Figma et Dropbox, dans les e-mails, les chats et les invitations à des réunions.
- Fichiers joints à un message : PDF, Word, Excel, PowerPoint et autres formats similaires. Les photos et les logos ne sont pas répertoriés.
- Fichiers partagés avec vous par e-mail via Google ou Microsoft, sous le nom de la personne qui les a partagés.

Un document est associé à une personne si elle vous l’a envoyé, ou si vous le lui avez envoyé à elle et à quatre autres personnes au maximum. Les personnes en Cc ne sont pas prises en compte, pas plus que les newsletters, les e-mails automatiques ou les messages envoyés à plus de 20 personnes. Les fichiers d’une réunion sont associés à son organisateur et à ses participants si leur nombre ne dépasse pas cinq.

Chaque document n’apparaît qu’une seule fois, avec le nom de la dernière personne qui l’a partagé et la date du partage. Si vos messages n’indiquent pas son nom, vous voyez où il a été envoyé, par exemple **Dans : Renouvellement T1**. S’il n’a pas non plus d’objet, il n’est pas répertorié.

Documents conservés par votre Machine, comme vos fichiers Word, les Google Docs sélectionnés, les pages [Notion](notion.md) et les notes [Obsidian](obsidian.md) :

- Sur la page de la personne qui possède le document ou l’a modifié en dernier, ainsi que sur la page de son organisation.
- Sur la page de la personne concernée par le document : son titre ou le nom de ses dossiers la désigne, ou son texte revient souvent sur elle. Un prénom seul ne suffit pas. Si deux personnes portent le même nom et que le document ne permet pas de savoir de laquelle il s’agit, il n’apparaît sur aucune de leurs pages.
- Sur la page d’un projet si ses messages renvoient vers le Google Doc, ou si le document porte le nom du projet ou le concerne.

Aucune IA n’est utilisée et cela n’entraîne aucun coût supplémentaire. Après une mise à jour, vos anciens messages et notes sont analysés petit à petit. Une page peut donc se remplir au fil de plusieurs heures.

La préparation d’une tâche utilise les documents conservés appartenant aux personnes associées à la tâche ou modifiés par elles, ainsi que ceux associés à son projet.

Seuls les documents que vous pouvez ouvrir vous-même sont répertoriés. Un document ou une note Personnel n’apparaît jamais sur une page Travail, et un document Travail n’apparaît jamais sur une page Personnel. Les documents ne sont pas ajoutés au Graph de votre équipe et une IA connectée n’a pas accès à cette liste.

## Travail ou Personnel

L’intégration suit l’étiquette Travail ou Personnel de sa connexion, comme pour les e-mails. Les documents Travail peuvent apparaître dans le Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents Personnel n’y apparaissent jamais.

## Déconnecter l’intégration

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. L’intégration cesse de lire les fichiers. Le contenu déjà récupéré est conservé. Sur une Machine hébergée, **Retirer ↗** ouvre la ligne correspondante sur votre page de configuration. Appuyez ensuite sur **Retirer**.
