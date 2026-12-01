---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 0ecdab9852476639
---
## Contenu lu

**Microsoft OneDrive** lit vos fichiers Word sur OneDrive, sur une Machine hébergée ou sur votre propre ordinateur. Vous n’avez pas besoin de connecter Outlook. Pour Google Docs, consultez la section ci-dessous. Il apporte des signaux :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.

La première synchronisation remonte à 7 jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre attention devient une tâche.

## Fichiers partagés avec vous

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans le fichier d’une autre personne arriveront alors sur votre Machine uniquement par les e-mails de Microsoft. Connectez aussi [Outlook](microsoft.md) et gardez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails l’ouvre, et son bouton ouvre le fichier. Un partage ou une mention sans e-mail ne sera pas détecté.

## Ce que votre Machine peut faire

Quand une tâche nécessite le texte d’un document, votre Machine lit ce document pendant qu’elle travaille sur la tâche, et uniquement à ce moment-là. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi des fichiers de tout type dans votre propre OneDrive et vous en fournit le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis l’extérieur, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais de suggestion, ne résout aucun commentaire, ne partage aucun fichier et ne modifie aucun document sans votre accord.

Pour utiliser OneDrive uniquement pour effectuer des tâches, désactivez **Apporte des signaux** sous **Détails**. Votre Machine recherche alors uniquement les fichiers nécessaires à vos tâches, les lit et en crée de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier celui dont traite une tâche :

- Elle crée immédiatement un nouveau document si la tâche ou une compétence le demande. Le document est privé et se trouve dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare les changements. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Elle effectue immédiatement les modifications que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous l’indique. Demandez un nouveau brouillon.
- Dans Talk, elle lit à voix haute l’intégralité des modifications et attend un oui clair.
- Si Microsoft ou Google refuse de créer un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, soulignement, liens, titres, listes à puces ou numérotées, saut de page et espacement après les paragraphes. Un nouveau document Google Docs comporte automatiquement cet espacement. **Relire les modifications** affiche chaque changement.

Quand elle rédige du texte pour la page d’une autre personne, par exemple un élément de sa liste ou un article, elle lit d’abord les éléments existants et reprend leurs titres, sections, longueur et ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et disposant d’un accès à Drive peut aussi recevoir de nouveaux documents Google Docs. Si aucun compte ne convient, la tâche indique ce qu’il faut connecter pour le Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Si le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous puissiez l’approuver.

La modification est incluse avec la connexion. Une ancienne connexion qui permet uniquement la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez dessus une fois, puis acceptez.

## Autorisations demandées

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui ont été partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. L’accès à vos e-mails et à votre agenda ne change pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter OneDrive

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et choisissez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, la connexion n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft ne les autorise pas, vous en serez informé.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et choisissez **Google Docs**. Google vous demande d’autoriser l’accès aux documents que vous lui indiquez, leur modification et la création de nouveaux documents. Vous n’avez pas besoin de connecter Gmail, et l’accès à Gmail ne change pas.

Votre Machine peut ensuite :

- Lire un document Google Docs lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche.
- Préparer des modifications de ce document. Chacune attend votre accord, comme indiqué plus haut.
- Créer de nouveaux documents privés dans votre Google Drive.

Si plusieurs connexions Google Docs sont disponibles dans l’espace d’une tâche, votre Machine lit et modifie un fichier via l’une des connexions qui peut l’ouvrir et le modifier.

Elle ne recherche pas dans votre Drive. Elle voit les commentaires, les partages et les suggestions uniquement sur les documents qu’elle a créés. Pour en voir davantage, il lui faudrait accéder à l’ensemble de votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** dans **Connexions**, appuyez dessus et autorisez les deux. Google vous demande d’autoriser votre Machine à consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche :

- Dans une feuille de calcul, elle lit d’abord l’onglet ou les cellules indiqués par le lien, puis les autres onglets, jusqu’à 2 000 cellules. Une formule apparaît sous la forme de sa valeur. Les onglets masqués ne sont lus que si un lien y renvoie ou si vous le demandez.
- Dans une présentation, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois que votre Machine peut les lire, Google Docs peut aussi afficher **Autoriser la modification de Sheets et Slides**. Appuyez dessus et autorisez les deux. Votre Machine peut alors modifier un fichier Sheets ou Slides lié à une tâche ou collé dans son chat, comme elle modifie un document : elle prépare la modification, **Relire les modifications** l’affiche et rien n’est écrit tant que vous n’appuyez pas sur **Enregistrer**.

- Dans une feuille de calcul : nouvelles valeurs pour les cellules d’un onglet, lignes ajoutées sous la dernière ligne ou nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont ajoutées sous forme de texte. Une formule est ajoutée sous forme de formule uniquement si la tâche le précise.
- Dans une présentation : texte remplacé sur une diapositive, avec le contenu avant et après, ou nouvelle diapositive avec un titre et du texte.
- Votre Machine écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié les cellules ou les diapositives entre-temps, rien n’est écrit et la tâche vous l’indique.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, précisez dans le chat l’onglet, les cellules ou les diapositives concernés. Si le fichier est privé à une autre personne, a été supprimé ou est un fichier Excel ou PowerPoint, la tâche vous l’indique. Un lien Google Drive fonctionne de la même façon s’il renvoie vers un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un document Google Docs dans un compte Gmail auquel vous êtes connecté et qui dispose déjà d’un accès à Drive. Elle ne lit pas vos autres documents Google Docs ni leurs commentaires. **Documents et fichiers** l’affiche comme Google Docs, sur ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit aussi un fichier Google Sheets ou Slides lié à une tâche ou collé dans son chat, si cette connexion Google dispose déjà d’un accès à Drive, Sheets ou Slides. Elle ne demande jamais d’accès supplémentaire à Google et ne modifie pas ces fichiers. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google associé à cette connexion.

## Travail ou personnel

Votre Machine respecte le libellé Travail ou Personnel de la connexion, comme pour les e-mails. Les documents Travail peuvent être visibles par le Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents personnels ne le sont jamais.

## Déconnecter

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. La lecture s’arrête. Le contenu déjà importé reste. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où se trouve la connexion.
