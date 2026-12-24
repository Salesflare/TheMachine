---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 77eac7638ae7410b
---
## Ce que The Machine lit

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée ou sur votre propre ordinateur. Outlook n’a pas besoin d’être connecté. Pour Google Docs, voir plus bas. The Machine récupère :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme connaissance (voir plus bas).

La première synchronisation remonte à 7 jours. Chaque élément est associé aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre attention devient une tâche.

## Ce que The Machine conserve

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle travaille sur une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, PDF, texte, Markdown et CSV de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Si elle a accès à l’ensemble de votre Drive, elle conserve aussi vos feuilles Sheets (le premier onglet) et vos présentations Slides.

The Machine les garde à jour : une modification est récupérée lorsque le document n’a pas changé depuis environ 15 minutes. Après la première synchronisation, les anciens documents sont également récupérés, quelques-uns à la fois.

The Machine conserve les documents longs en entier, en plusieurs parties, et sait où se trouve chaque partie : son titre, la page d’un PDF ou les cellules d’une feuille. Une question, le travail sur une tâche et une IA connectée avec **Messages** activé reçoivent la partie qui répond à la question, et pas seulement le début du document.

La Recherche les trouve. Le travail sur une tâche utilise uniquement les documents de son espace, Travail ou Personnel. Un document ne devient jamais une tâche à lui seul.

Lorsqu’un document est supprimé, mis à la corbeille, n’est plus partagé avec vous ou quitte votre OneDrive, son texte et ses commentaires sont supprimés de votre Machine. L’échec d’une vérification de connexion à Google ne supprime pas une copie enregistrée.

Les fichiers que d’autres personnes partagent avec vous sur OneDrive, ceux des disques partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine ne les lit que lorsqu’une tâche en a besoin.

## Fichiers que d’autres personnes partagent avec vous

À partir de novembre 2026, Microsoft cessera de répertorier ces fichiers. Les partages et les mentions dans le fichier d’une autre personne n’arriveront alors à votre Machine que sous forme d’e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails l’ouvre, et son bouton ouvre le fichier. Les partages et les mentions sans e-mail ne sont pas détectés.

## Ce que The Machine peut faire

Lorsqu’une tâche a besoin du texte d’un document, votre Machine lit ce document uniquement pendant qu’elle travaille sur la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tous les types de fichiers dans votre propre OneDrive et vous en fournit le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis une autre application, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais un fichier et ne modifie jamais un document sans votre accord.

Pour l’utiliser uniquement pour effectuer des actions, désactivez **Lire les commentaires et les partages** dans **Détails**. The Machine ne trouvera et ne lira alors que les fichiers nécessaires à vos tâches, et pourra en créer de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document concerné par une tâche :

- Elle crée immédiatement un document lorsqu’une tâche ou une compétence le demande. Le document est privé et se trouve dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare uniquement les modifications. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Une modification que vous demandez dans le chat de la tâche est appliquée immédiatement.
- The Machine écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous le signale. Demandez un nouveau brouillon.
- Dans Talk, elle lit toute la modification à voix haute et attend un oui sans équivoque.
- Si Microsoft ou Google refuse la création d’un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

The Machine peut remplacer ou ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, soulignement, liens, titres, listes à puces et numérotées, saut de page et espacement après les paragraphes. Dans un nouveau document Google, cet espacement est ajouté automatiquement. **Relire les modifications** affiche chaque changement.

Lorsqu’elle écrit dans la page d’une autre personne, par exemple pour ajouter un élément à une liste ou un article, elle lit d’abord les éléments déjà présents et respecte leurs titres, leur structure, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et ayant accès à Drive peut aussi créer de nouveaux documents Google. Si aucun compte ne convient, la tâche vous indique ce qu’il faut connecter pour Travail : Microsoft OneDrive, ou Google Docs lorsque votre Machine peut l’utiliser.

Lorsque le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous l’approuviez.

La modification est incluse lors de la connexion. Une ancienne connexion qui permet uniquement la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez une fois dessus, puis acceptez.

## Ce que The Machine vous demande

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend tout de même votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter Microsoft OneDrive

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft**, puis autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, la connexion n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft refuse cette autorisation, un message vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande l’autorisation d’afficher et de modifier les documents que vous lui indiquez, ainsi que d’en créer de nouveaux. Gmail n’a pas besoin d’être connecté, et votre accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un document Google dont le lien figure dans les messages d’une tâche ou que vous avez collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche.
- Préparer des modifications de ce document. Chacune attend votre accord, comme indiqué plus haut.
- Créer de nouveaux documents privés dans votre Google Drive.

Si plusieurs connexions Google Docs sont disponibles dans l’espace d’une tâche, The Machine lit et modifie un fichier avec l’une de celles qui peuvent l’ouvrir et le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué plus haut. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour accéder aux autres documents, elle aurait besoin d’accéder à l’ensemble de votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** dans **Connexions**, appuyez dessus et autorisez l’accès aux deux. Google vous demande l’autorisation pour que votre Machine puisse consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire une feuille Sheets ou un fichier Slides dont le lien figure dans les messages d’une tâche ou que vous avez collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche :

- Dans une feuille, elle lit d’abord l’onglet ou les cellules indiqués, puis les autres onglets, jusqu’à 2 000 cellules. Une formule s’affiche sous forme de valeur. Les onglets masqués sont lus uniquement si un lien les désigne ou si vous le demandez.
- Dans une présentation, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois que votre Machine les a lus, elle peut aussi modifier une feuille Sheets ou un fichier Slides dont le lien figure dans une tâche ou que vous avez collé dans son chat. Elle procède comme pour un document : elle prépare uniquement la modification, **Relire les modifications** l’affiche, et rien n’est écrit avant que vous appuyiez sur **Enregistrer**.

Google ne lui permet de modifier que les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez à la tâche et appuyez sur **Enregistrer**. Cette étape est nécessaire une fois pour chaque fichier.

- Dans une feuille : nouvelles valeurs pour les cellules d’un onglet, lignes ajoutées après la dernière ligne ou nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont ajoutées sous forme de texte. Une formule est ajoutée comme formule uniquement si la tâche le demande.
- Dans une présentation : texte remplacé sur une diapositive, avec l’avant et l’après, ou nouvelle diapositive avec un titre et du texte.
- The Machine écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous le signale.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé et appartient à quelqu’un d’autre, a été supprimé ou est un fichier Excel ou PowerPoint, la tâche vous le signale. Un lien Google Drive fonctionne de la même façon s’il mène à un document Google, une feuille Sheets ou un fichier Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un nouveau document Google dans un compte Gmail qui y est connecté et qui a déjà accès à Drive. Elle ne lit pas vos autres documents Google ni leurs commentaires. **Documents et fichiers** l’affiche comme Google Docs, sur ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit également une feuille Sheets ou un fichier Slides dont le lien figure dans une tâche ou que vous avez collé dans son chat, si cette connexion Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais d’accès supplémentaire à Google et ne les modifie pas. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google associé à cette connexion.

## Personnes et projets

Chaque document conservé indique aussi où il se trouve :

- Sur la page de la personne qui en est propriétaire ou qui l’a modifié en dernier, et sur la page de son organisation. Votre Machine lit ces noms dans le fichier lui-même, jamais dans la liste des personnes avec qui il est partagé.
- Sur la page d’un projet si les messages de ce projet contiennent un lien vers le document Google, ou si le titre du document correspond au nom du projet. Les fichiers Word sont associés à un projet uniquement d’après leur titre.
- Dans la préparation d’une tâche si elle concerne ces personnes ou ce projet.

La page d’une fiche les répertorie sous **Documents**, en commençant par la modification la plus récente. Chaque document s’ouvre dans Google Docs ou Word.

Un document Personnel n’apparaît jamais sur une page Travail et n’est jamais transmis à une tâche Travail. De même, un document Travail n’apparaît jamais sur une page Personnel. Les documents n’apparaissent pas dans le Graph de votre équipe.

## Travail ou personnel

The Machine suit l’étiquette Travail ou Personnel de sa connexion, comme pour les e-mails. Les documents Travail peuvent apparaître dans le Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents Personnel n’y apparaissent jamais.

## Déconnecter Microsoft OneDrive ou Google Docs

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. The Machine cesse de lire les documents. Les éléments déjà récupérés restent disponibles. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où la connexion est enregistrée.
