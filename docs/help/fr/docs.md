---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: cf10ef848664125c
---
## Ce qui est lu

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée et sur votre propre ordinateur. Il n’est pas nécessaire de connecter Outlook. Pour Google Docs, voir ci-dessous. Les éléments suivants sont importés :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.

La première synchronisation couvre les 7 derniers jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre attention devient une tâche.

## Fichiers partagés par d’autres personnes

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans le fichier d’une autre personne arriveront alors sur votre Machine uniquement dans les e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir d’un e-mail l’ouvre, et son bouton ouvre le fichier. Les partages ou les mentions qui ne donnent pas lieu à un e-mail ne sont pas détectés.

## Ce que l’assistante peut faire

Quand une tâche nécessite le texte d’un document, votre Machine lit uniquement ce document, et seulement pendant qu’elle traite la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tous les types de fichiers dans votre propre OneDrive et vous en donne le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis l’extérieur, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais un fichier et ne modifie jamais un document sans votre accord.

Pour l’utiliser uniquement afin d’effectuer des tâches, désactivez **Lire les commentaires et les partages** dans **Détails**. Elle ne trouve et ne lit alors que les fichiers nécessaires à vos tâches, et peut en créer de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document concerné par une tâche :

- Elle crée immédiatement un document si la tâche ou une compétence le demande. Le document est privé, dans votre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare uniquement les modifications. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après la modification, puis sur **Enregistrer**. Elle effectue immédiatement les modifications que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous en informe. Demandez un nouveau brouillon.
- Dans Talk, elle lit toute la modification à voix haute et attend un oui clair.
- Si Microsoft ou Google refuse de créer un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, soulignement, liens, titres, listes à puces et numérotées, saut de page et espace après les paragraphes. Cet espace est ajouté automatiquement aux nouveaux documents Google. **Relire les modifications** affiche chaque modification.

Quand elle écrit du texte pour la page d’une autre personne, comme une entrée dans sa liste ou son article, elle lit d’abord les entrées déjà présentes et reprend leurs titres, leurs sections, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document associé à une tâche Travail est enregistré dans le compte de l’entreprise, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et ayant accès à Drive peut également recevoir les nouveaux documents Google. Si aucun compte ne convient, la tâche vous indique ce qu’il faut connecter pour Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Quand le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous puissiez l’approuver.

La modification est disponible dès la connexion. Une ancienne connexion qui permet uniquement la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez dessus une fois et acceptez.

## Autorisations demandées

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter le service

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et choisissez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, le service n’est pas ajouté. Si vous appuyez sur **Autoriser les modifications** et que Microsoft ne les autorise pas, un message vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et choisissez **Google Docs**. Google vous demande d’autoriser l’accès aux documents que vous lui indiquez, leur modification et la création de nouveaux documents. Il n’est pas nécessaire de connecter Gmail, et votre accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un document Google lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche.
- Préparer des modifications de ce document. Chacune attend votre accord, comme indiqué plus haut.
- Créer de nouveaux documents privés dans votre Google Drive.

Si une tâche est associée à plusieurs connexions Google Docs, votre Machine lit et modifie un fichier par l’intermédiaire d’une connexion qui peut l’ouvrir et éventuellement le modifier.

Elle ne recherche pas dans votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour accéder à davantage de documents, elle devrait avoir accès à l’ensemble de votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** dans **Connexions**, appuyez dessus et autorisez les deux services. Google vous demande d’autoriser votre Machine à consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche :

- Dans une feuille de calcul, elle lit d’abord l’onglet ou les cellules liés, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous forme de valeur. Les onglets masqués ne sont lus que si la tâche les mentionne ou le demande.
- Dans une présentation, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier des fichiers Sheets et Slides

Une fois qu’elle les a lus, votre Machine peut aussi modifier un fichier Sheets ou Slides lié à une tâche ou collé dans son chat, comme elle modifie un document : elle prépare uniquement la modification, **Relire les modifications** l’affiche, et rien n’est écrit tant que vous n’appuyez pas sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez à la tâche et appuyez sur **Enregistrer**. Cette opération est nécessaire une fois par fichier.

- Dans une feuille de calcul : nouvelles valeurs pour des cellules d’un onglet, lignes ajoutées sous la dernière ligne ou nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont insérées sous forme de texte. Une formule est insérée comme formule uniquement si la tâche le précise.
- Dans une présentation : texte remplacé sur une diapositive, avec le contenu avant et après, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous en informe.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé à une autre personne, a été supprimé ou est au format Excel ou PowerPoint, la tâche vous en informe. Un lien Google Drive fonctionne de la même façon s’il mène à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un nouveau document Google dans un compte Gmail connecté qui a déjà accès à Drive. Elle ne lit pas vos autres documents Google ni leurs commentaires. **Documents et fichiers** affiche Google Docs pour ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit aussi un fichier Google Sheets ou Slides lié à une tâche ou collé dans son chat, si la session Google connectée a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais d’autorisations supplémentaires à Google et ne les modifie pas. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google de cette session.

## Travail ou personnel

Comme pour les e-mails, le service suit l’étiquette Travail ou Personnel de sa connexion. Les documents professionnels peuvent être accessibles au Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents personnels ne le sont jamais.

## Déconnecter le service

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. Le service cesse de lire les documents. Les éléments déjà importés restent disponibles. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, qui contient les informations de connexion.
