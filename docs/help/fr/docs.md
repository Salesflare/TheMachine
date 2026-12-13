---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: f737759347b1c7d6
---
## Ce que la connexion lit

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée ou sur votre propre ordinateur. Il n’est pas nécessaire de connecter Outlook. Pour Google Docs, consultez la section ci-dessous. La connexion récupère :

- Les commentaires et les réponses dans vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme connaissance (voir ci-dessous).

La première synchronisation remonte à 7 jours. Chaque élément renvoie vers les personnes et les projets de votre [Graph](graph.md). Un commentaire qui nécessite votre attention devient une tâche.

## Ce qu’elle conserve

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle travaille sur une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive.

Elle les garde à jour : une modification est récupérée lorsque le document n’a pas changé depuis environ 15 minutes. Après la première synchronisation, les anciens documents sont aussi récupérés, quelques-uns à la fois.

La Recherche permet de les trouver. Le traitement d’une tâche n’utilise que les documents de son espace, Travail ou Personnel. Un document ne devient jamais une tâche à lui seul.

Quand un document est supprimé, placé dans la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires sont supprimés de votre Machine.

Les fichiers Word que d’autres personnes partagent avec vous, les documents des disques partagés, Sheets, Slides et les PDF ne sont pas conservés. Votre Machine ne les lit que lorsqu’une tâche en a besoin.

## Fichiers que d’autres personnes partagent avec vous

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans les fichiers d’autres personnes ne parviendront alors à votre Machine que sous forme d’e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails l’ouvre, et son bouton ouvre le fichier. Un partage ou une mention sans e-mail ne sera pas détecté.

## Ce qu’elle peut faire

Lorsqu’une tâche a besoin du texte d’un document, votre Machine lit ce document uniquement pendant qu’elle travaille sur la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tout type de fichier dans votre propre OneDrive et vous en fournit le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis l’extérieur. Vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais de suggestion, ne résout jamais de commentaire, ne partage jamais de fichier et ne modifie jamais de document sans votre accord.

Pour l’utiliser uniquement pour effectuer des actions, désactivez **Lire les commentaires et les partages** sous **Détails**. Elle ne recherche et ne lit alors que les fichiers nécessaires à vos tâches, et en crée de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document concerné par une tâche :

- Elle crée immédiatement un nouveau document si la tâche ou une compétence le demande. Le document est privé et se trouve dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare la modification. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Elle effectue immédiatement une modification que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous le signale. Demandez un nouveau brouillon.
- Dans Talk, elle lit toute la modification à voix haute et attend un oui explicite.
- Si Microsoft ou Google refuse la création d’un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer du texte et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, souligné, liens, titres, listes à puces et numérotées, saut de page et espace après les paragraphes. Les nouveaux documents Google Docs ont automatiquement cet espace. **Relire les modifications** affiche chaque modification.

Quand elle écrit pour une page appartenant à quelqu’un d’autre, par exemple une entrée dans sa liste ou son article, elle commence par lire les entrées existantes et reprend leurs titres, leurs sections, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et ayant accès à Drive peut aussi recevoir de nouveaux documents Google Docs. Si aucun compte ne convient, la tâche vous indique quoi connecter pour Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Quand le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous puissiez l’approuver.

La modification est incluse avec la connexion. Une ancienne connexion en lecture seule affiche **Autoriser les modifications** dans **Connexions**. Appuyez une fois sur ce bouton, puis acceptez.

## Ce qu’elle demande

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter le service

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft**, puis autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, la connexion n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft refuse les modifications, elle vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande d’autoriser l’accès aux documents que vous lui indiquez, leur modification et la création de nouveaux documents. Il n’est pas nécessaire de connecter Gmail, et l’accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un document Google Docs lié dans les messages d’une tâche ou copié dans son chat, uniquement pendant qu’elle travaille sur cette tâche.
- Préparer des modifications pour ce document. Chacune attend votre accord, comme indiqué ci-dessus.
- Créer de nouveaux documents privés dans votre Google Drive.

Si plusieurs connexions Google Docs sont disponibles dans l’espace d’une tâche, votre Machine lit et modifie un fichier avec une connexion qui peut l’ouvrir et éventuellement le modifier.

Elle conserve le texte des documents que vous avez sélectionnés pour elle et de ceux qu’elle a créés, comme indiqué ci-dessus. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, partages et suggestions que dans les documents qu’elle a créés. Pour accéder aux autres, elle devrait avoir accès à l’ensemble de votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** sous **Connexions**, appuyez sur ce bouton et autorisez les deux services. Google vous demande d’autoriser votre Machine à consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou copié dans son chat, uniquement pendant qu’elle travaille sur cette tâche :

- Dans une feuille de calcul, elle lit d’abord l’onglet ou les cellules indiqués par le lien, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous forme de valeur. Elle ne lit les onglets masqués que si le lien les indique ou si vous le lui demandez.
- Dans les présentations, elle lit le texte et les notes du présentateur, dans l’ordre. Elle ne lit pas les images et les graphiques.

### Modifier Sheets et Slides

Après les avoir lus, votre Machine peut aussi modifier un fichier Sheets ou Slides lié à une tâche ou copié dans son chat, comme elle modifie un document : elle prépare la modification, **Relire les modifications** l’affiche, et rien n’est écrit avant que vous appuyiez sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez sur ce bouton, sélectionnez le fichier dans la fenêtre Google, puis revenez à la tâche et appuyez sur **Enregistrer**. Cette étape est nécessaire une fois par fichier.

- Dans une feuille de calcul : nouvelles valeurs pour des cellules d’un onglet, lignes ajoutées après la dernière ligne ou nouvel onglet. Chaque cellule affiche l’ancienne et la nouvelle valeur. Les valeurs sont ajoutées en texte. Une formule est ajoutée en tant que formule uniquement si la tâche le demande.
- Dans une présentation : texte remplacé sur une diapositive, avec l’ancien et le nouveau texte, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous le signale.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé et appartient à quelqu’un d’autre, a été supprimé ou est un fichier Excel ou PowerPoint, la tâche vous le signale. Un lien Google Drive fonctionne de la même façon s’il mène à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un nouveau document Google Docs dans un compte Gmail déjà connecté et disposant d’un accès à Drive. Elle ne lit pas vos autres documents Google Docs ni leurs commentaires. **Documents et fichiers** l’affiche sous le nom Google Docs, sur ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit aussi un fichier Google Sheets ou Slides lié à une tâche ou copié dans son chat, si cette session Google dispose déjà d’un accès à Drive, Sheets ou Slides. Elle ne demande jamais d’accès supplémentaire à Google et ne modifie pas ces fichiers. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google associé à cette session.

## Personnes et projets

Chaque document conservé indique aussi à qui il se rattache :

- Sur la page de la personne qui en est propriétaire ou qui l’a modifié en dernier, et sur la page de son organisation. Votre Machine lit ces noms dans le fichier lui-même, jamais à partir des personnes avec qui le fichier est partagé.
- Sur la page d’un projet, lorsque les messages du projet contiennent un lien vers le document Google Docs ou que le titre du document est le nom du projet. Les fichiers Word sont associés à un projet uniquement d’après leur titre.
- Dans la préparation d’une tâche, si elle concerne ces personnes ou ce projet.

La page d’une fiche les répertorie sous **Documents**, de la modification la plus récente à la plus ancienne. Chaque document s’ouvre dans Google Docs ou Word.

Un document Personnel n’apparaît jamais sur une page Travail et n’est jamais transmis à une tâche Travail. Un document Travail n’apparaît jamais sur une page Personnel. Les documents ne sont pas ajoutés au Graph de votre équipe.

## Travail ou personnel

La connexion suit son étiquette Travail ou Personnel, comme pour les e-mails. Les documents Travail peuvent apparaître dans le Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents personnels n’y apparaissent jamais.

## Déconnecter le service

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. La connexion cesse alors de lire les documents. Ce qu’elle a déjà récupéré est conservé. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où se trouve la session connectée.
