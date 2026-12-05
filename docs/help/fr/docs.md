---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 2b9015c35aff0818
---
## Ce que la connexion lit

**Microsoft OneDrive** lit vos fichiers Word dans OneDrive, sur une Machine hébergée et sur votre propre ordinateur. Outlook n’a pas besoin d’être connecté. Pour Google Docs, voir plus bas. La connexion récupère :

- Les commentaires et les réponses dans vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.

La première synchronisation remonte à 7 jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre attention devient une tâche.

## Fichiers partagés avec vous

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans le fichier d’une autre personne arriveront alors sur votre Machine uniquement sous forme d’e-mails de Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails l’ouvre, et le bouton de l’e-mail ouvre le fichier. Les partages et les mentions sans e-mail ne sont pas détectés.

## Ce que la connexion peut faire

Quand une tâche nécessite le texte d’un document, votre Machine lit uniquement ce document, et seulement pendant qu’elle traite la tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tous les types de fichiers dans votre propre OneDrive et vous fournit leur lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis une autre application, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais de fichier et ne modifie jamais de document sans votre accord.

Pour utiliser la connexion uniquement pour effectuer des actions, désactivez **Lire les commentaires et les partages** sous **Détails**. Elle ne trouve et ne lit alors que les fichiers nécessaires à vos tâches, et en crée de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier celui dont parle une tâche :

- Elle crée immédiatement un nouveau document si la tâche ou une compétence le demande. Il est privé, dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare uniquement les changements. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Elle effectue immédiatement les modifications que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous l’indique. Demandez un nouveau brouillon.
- Dans Talk, elle lit à voix haute l’intégralité des changements et attend une réponse claire de votre part.
- Si Microsoft ou Google refuse de créer un document, la tâche vous en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer des mises en forme : gras, italique, soulignement, liens, titres, listes à puces et numérotées, saut de page et espacement après les paragraphes. Cet espacement est ajouté automatiquement dans un nouveau Google Doc. **Relire les modifications** affiche chaque changement.

Quand elle rédige du texte destiné à la page d’une autre personne, par exemple une entrée dans sa liste ou son article, elle lit d’abord les entrées existantes et reprend leurs titres, leur structure, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté à Gmail et ayant accès à Drive peut aussi recevoir de nouveaux Google Docs. Si aucun compte ne convient, la tâche vous indique quoi connecter pour le Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Si le document n’est pas la dernière étape, par exemple s’il s’agit d’une réponse accompagnée de son lien, la tâche reste ouverte et prépare cette étape pour que vous la validiez.

La modification est incluse avec la connexion. Une ancienne connexion qui ne permet que la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez dessus une fois et acceptez.

## Les autorisations demandées

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter la connexion

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft**, puis autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, la connexion n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft refuse les modifications, la connexion vous le signale.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande l’autorisation de consulter et de modifier les documents que vous lui indiquez, et d’en créer de nouveaux. Gmail n’a pas besoin d’être connecté et l’accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un Google Doc lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche.
- Préparer des modifications dans ce document. Chacune attend votre accord, comme indiqué plus haut.
- Créer de nouveaux documents privés dans votre Google Drive.

Si plusieurs connexions Google Docs sont disponibles dans l’espace d’une tâche, elle lit et modifie un fichier par l’intermédiaire d’une connexion qui peut l’ouvrir et éventuellement le modifier.

Elle ne recherche pas dans votre Drive. Elle ne voit les commentaires, les partages et les suggestions que dans les documents qu’elle a créés. Pour en voir davantage, il faudrait accéder à l’ensemble de votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** sous **Connexions**, appuyez dessus et autorisez les deux. Google demande l’autorisation de laisser votre Machine consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheet ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle traite cette tâche :

- Dans une feuille de calcul, elle lit d’abord l’onglet ou les cellules du lien, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous la forme de sa valeur. Les onglets masqués ne sont lus que si le lien y renvoie ou si la tâche le demande.
- Dans une présentation, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois que votre Machine peut les lire, Google Docs peut aussi afficher **Autoriser la modification de Sheets et Slides**. Appuyez dessus et autorisez les deux. Votre Machine pourra alors modifier un fichier Sheet ou Slides lié dans une tâche ou collé dans son chat, comme elle modifie un document : elle prépare uniquement les changements, **Relire les modifications** les affiche, et rien n’est écrit avant que vous appuyiez sur **Enregistrer**.

- Dans une feuille de calcul : nouvelles valeurs pour des cellules d’un onglet, lignes ajoutées sous la dernière ligne ou nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont ajoutées sous forme de texte ; une formule n’est ajoutée comme formule que si la tâche le demande.
- Dans une présentation : texte remplacé sur une diapositive, avec le contenu avant et après, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous l’indique.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si le fichier est privé pour une autre personne, a été supprimé ou est un fichier Excel ou PowerPoint, la tâche vous l’indique. Un lien Google Drive fonctionne de la même manière s’il mène à un fichier Google Doc, Sheet ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un Google Doc dans un compte Gmail qui y est connecté et qui a déjà accès à Drive. Elle ne lit pas vos autres Google Docs ni leurs commentaires. **Documents et fichiers** l’affiche comme Google Docs, sur ce compte. Elle peut aussi modifier un document qu’elle a créé dans ce compte pour une tâche.

Elle lit aussi un fichier Google Sheet ou Slides lié dans une tâche ou collé dans son chat, si ce compte Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais à Google d’autorisations supplémentaires et ne les modifie pas. Si Google refuse, activez l’API Google Sheets ou Slides dans le projet Google de ce compte.

## Travail ou personnel

La connexion suit son étiquette Travail ou Personnel, comme pour les e-mails. Les documents Travail peuvent être accessibles au Graph de votre équipe, selon vos [règles de partage](sharing-rules.md). Les documents personnels ne le sont jamais.

## Supprimer la connexion

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. La connexion cesse de lire les fichiers. Les éléments déjà récupérés sont conservés. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où sont enregistrés vos identifiants de connexion.
