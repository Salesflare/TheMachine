---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 21ac52a617660d7b
---
## Contenu consulté

**Microsoft OneDrive** consulte vos fichiers Word sur OneDrive, sur une Machine hébergée et sur votre ordinateur. Outlook n’a pas besoin d’être connecté. Pour Google Docs, voir ci-dessous. Il récupère :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme connaissance (voir ci-dessous).

La première synchronisation remonte à 7 jours. Chaque élément est lié aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre attention devient une tâche.

## Contenu conservé

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle traite une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive.

Elle les tient à jour : une modification est récupérée une fois que le document n’a pas changé depuis environ 15 minutes. Les anciens documents sont également récupérés, quelques-uns à la fois, après la première synchronisation.

Vous pouvez les retrouver dans la recherche. Une tâche utilise uniquement les documents de son propre espace, Travail ou Personnel. Un document ne devient jamais une tâche à lui seul.

Lorsqu’un document est supprimé, placé dans la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires sont retirés de votre Machine.

Les fichiers Word que d’autres personnes partagent avec vous, les documents des Drive partagés, les fichiers Sheets, Slides et PDF ne sont pas conservés. Votre Machine les consulte uniquement lorsqu’une tâche en a besoin.

## Fichiers partagés par d’autres personnes

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans le fichier d’une autre personne ne parviendront alors à votre Machine que sous forme d’e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails l’ouvre, et son bouton ouvre le fichier. Un partage ou une mention sans e-mail ne sera pas détecté.

## Actions possibles

Lorsqu’une tâche a besoin du texte d’un document, votre Machine consulte ce document, uniquement pendant le traitement de la tâche. Elle peut consulter les fichiers Word, PDF et texte.

Elle recherche aussi tous les types de fichiers dans votre propre OneDrive et vous fournit un lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis l’extérieur. Vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais un fichier et ne modifie jamais un document sans votre accord.

Pour l’utiliser uniquement pour effectuer des actions, désactivez **Lire les commentaires et les partages** dans **Détails**. Elle ne trouve et ne consulte alors que les fichiers dont vos tâches ont besoin, et en crée de nouveaux.

## Créer et modifier des documents

Votre Machine peut rédiger un nouveau document ou modifier un document lié à une tâche :

- Elle crée immédiatement un nouveau document lorsqu’une tâche ou une compétence le lui demande. Il est privé et enregistré dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Elle prépare uniquement les modifications d’un document existant. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Elle applique immédiatement une modification que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous l’indique. Demandez un nouveau brouillon.
- Dans Talk, elle lit toute la modification à voix haute et attend un oui clair.
- Si Microsoft ou Google refuse de créer un document, la tâche vous indique pourquoi et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, soulignement, liens, titres, listes à puces et numérotées, saut de page et espace après les paragraphes. Un nouveau document Google Docs reçoit automatiquement cet espace. **Relire les modifications** affiche chaque modification.

Lorsqu’elle rédige du texte pour la page de quelqu’un d’autre, par exemple une entrée dans sa liste ou son article, elle consulte d’abord les entrées existantes et reprend leurs titres, sections, longueur et ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et ayant accès à Drive peut aussi recevoir de nouveaux documents Google Docs. Si aucun compte ne convient, la tâche vous indique quoi connecter pour le travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Lorsque le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous l’approuviez.

La modification est incluse lorsque vous connectez le service. Une ancienne connexion qui permet uniquement la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez dessus une fois et acceptez.

## Autorisations demandées

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter le service

Sur une Machine hébergée ou votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, le service n’est pas ajouté. Si vous appuyez sur **Autoriser les modifications** et que Microsoft ne les autorise pas, un message vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande l’autorisation de consulter et modifier les documents que vous lui indiquez, et d’en créer de nouveaux. Gmail n’a pas besoin d’être connecté et l’accès à Gmail ne change pas.

Votre Machine peut alors :

- Consulter un document Google Docs lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant le traitement de cette tâche.
- Préparer des modifications de ce document. Chacune attend votre accord, comme indiqué ci-dessus.
- Créer de nouveaux documents privés dans votre Google Drive.

Si une tâche dispose de plusieurs connexions Google Docs, votre Machine consulte et modifie un fichier par l’intermédiaire d’une connexion qui peut l’ouvrir et éventuellement le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué ci-dessus. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour en voir davantage, il lui faudrait accéder à l’ensemble de votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** dans **Connexions**, appuyez dessus et autorisez les deux services. Google demande à ce que votre Machine puisse consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine consulte alors aussi un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant le traitement de cette tâche :

- Dans une feuille de calcul, elle consulte d’abord l’onglet ou les cellules liés, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous forme de valeur. Les onglets masqués ne sont consultés que si le lien y renvoie ou si la tâche le demande.
- Dans les présentations, elle consulte le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas consultés.

### Modifier Sheets et Slides

Après les avoir consultés, votre Machine peut aussi modifier un fichier Sheets ou Slides lié à une tâche ou collé dans son chat, comme elle modifie un document : elle prépare uniquement la modification, **Relire les modifications** l’affiche et rien n’est écrit tant que vous n’appuyez pas sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez et appuyez sur **Enregistrer**. Cette étape est nécessaire une fois pour chaque fichier.

- Dans une feuille de calcul : nouvelles valeurs dans des cellules d’un onglet, lignes ajoutées sous la dernière ligne ou nouvel onglet. Chaque cellule affiche l’avant et l’après. Les valeurs sont ajoutées comme du texte. Une formule est ajoutée comme formule uniquement si la tâche le précise.
- Dans une présentation : texte remplacé sur une diapositive, avec l’avant et l’après, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous l’indique.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, précisez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé et appartient à quelqu’un d’autre, s’il a été supprimé ou s’il s’agit d’un fichier Excel ou PowerPoint, la tâche vous l’indique. Un lien Google Drive fonctionne de la même manière s’il mène à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un nouveau document Google Docs dans un compte Gmail connecté à cet ordinateur et disposant déjà d’un accès à Drive. Elle ne consulte pas vos autres documents Google Docs ni leurs commentaires. **Documents et fichiers** l’affiche comme Google Docs, sur ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle consulte aussi un fichier Google Sheets ou Slides lié à une tâche ou collé dans son chat, si cette connexion Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais d’autorisations supplémentaires à Google et ne modifie pas ces fichiers. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google associé à cette connexion.

## Travail ou personnel

Comme pour les e-mails, votre Machine suit le réglage Travail ou Personnel de la connexion. Les documents Travail peuvent être accessibles au Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents personnels ne le sont jamais.

## Déconnecter le service

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. Le service cesse alors de consulter les fichiers. Les éléments déjà récupérés restent disponibles. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où les informations de connexion sont enregistrées.
