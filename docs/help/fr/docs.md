---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: a6b672b8138cbc52
---
## Contenu lu

**Microsoft OneDrive** lit vos fichiers Word dans OneDrive, sur une Machine hébergée et sur votre propre ordinateur. Outlook n’a pas besoin d’être connecté. Pour Google Docs, consultez la section ci-dessous. Il récupère :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre OneDrive personnel, conservé comme connaissance (voir ci-dessous).

La première synchronisation remonte à 7 jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre intervention devient une tâche.

## Contenu conservé

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle travaille sur une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, PDF, texte, Markdown et CSV de votre OneDrive personnel.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Si vous lui donnez accès à tout votre Drive, elle peut aussi accéder à vos Sheets (le premier onglet) et à vos Slides.

Elle les garde à jour : une modification est récupérée lorsque le document est resté inchangé pendant environ 15 minutes. Après la première synchronisation, les anciens documents sont aussi récupérés, quelques-uns à la fois.

Elle conserve les documents longs en entier, en plusieurs parties, et sait où se trouve chaque partie : son titre, la page d’un PDF ou les cellules d’une feuille de calcul. Une question, le travail sur une tâche et une IA connectée avec **Messages** activé récupèrent la partie qui répond à la question, pas seulement le début du document.

La Recherche les trouve. Le travail sur une tâche utilise uniquement les documents de son espace, Travail ou Personnel. Un document ne devient jamais une tâche à lui seul.

Lorsqu’un document est supprimé, placé dans la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires sont supprimés de votre Machine. Un échec de la vérification de connexion à Google ne supprime pas une copie enregistrée.

Les fichiers que d’autres personnes partagent avec vous dans OneDrive, ceux des lecteurs partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine ne les lit que lorsqu’une tâche en a besoin.

## Fichiers partagés avec vous

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans les fichiers d’autres personnes ne seront alors transmis à votre Machine que dans les e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails ouvre celui-ci, et son bouton ouvre le fichier. Un partage ou une mention sans e-mail ne sera pas détecté.

## Actions possibles

Lorsqu’une tâche a besoin du texte d’un document, votre Machine lit uniquement ce document, et seulement pendant qu’elle travaille sur cette tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tous les types de fichiers dans votre OneDrive personnel et vous donne le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis un autre endroit. Vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais un fichier et ne modifie jamais un document sans votre accord.

Pour l’utiliser uniquement pour effectuer des actions, désactivez **Lire les commentaires et les partages** dans **Détails**. Elle ne trouve et ne lit alors que les fichiers nécessaires à vos tâches, et peut en créer de nouveaux.

## Créer et modifier des documents

Votre Machine peut créer un document ou modifier un document lié à une tâche :

- Elle crée immédiatement un nouveau document si la tâche ou une compétence le demande. Il est privé et se trouve dans votre OneDrive ou Google Drive personnel. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare les changements. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Elle applique immédiatement un changement que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous en informe. Demandez un nouveau brouillon.
- Dans Talk, elle lit le changement en entier à voix haute et attend un oui clair.
- Si Microsoft ou Google refuse la création d’un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, souligné, liens, titres, listes à puces et numérotées, saut de page et espace après les paragraphes. Un nouveau document Google Docs comporte cet espace par défaut. **Relire les modifications** affiche chaque changement.

Lorsqu’elle écrit pour la page de quelqu’un d’autre, par exemple une entrée dans sa liste ou son article, elle lit d’abord les entrées déjà présentes et reprend leurs titres, leur structure, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent inchangés.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté à Gmail et ayant accès à Drive peut aussi accueillir de nouveaux documents Google Docs. Si aucun compte ne convient, la tâche vous indique ce qu’il faut connecter pour le Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Si le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous puissiez l’approuver.

La modification est incluse lors de la connexion. Une ancienne connexion en lecture seule affiche **Autoriser les modifications** dans **Connexions**. Appuyez une fois sur cette option et acceptez.

## Autorisations demandées

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend toujours votre accord dans la tâche correspondante. Vos accès aux e-mails et à l’agenda ne changent pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter Microsoft OneDrive

Sur une Machine hébergée ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, la connexion n’est pas ajoutée. Si vous appuyez sur **Autoriser les modifications** et que Microsoft ne les autorise pas, un message vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande de l’autoriser à consulter et modifier les documents que vous lui indiquez, ainsi qu’à en créer de nouveaux. Gmail n’a pas besoin d’être connecté et votre accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un document Google Docs dont le lien figure dans les messages d’une tâche ou que vous avez collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche.
- Préparer des modifications de ce document. Chacune attend votre accord, comme indiqué ci-dessus.
- Créer de nouveaux documents privés dans votre Google Drive.

Si une tâche comporte plusieurs connexions Google Docs, votre Machine lit et modifie un fichier via une connexion qui peut l’ouvrir et le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué ci-dessus. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour accéder à davantage de documents, elle devrait avoir accès à tout votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** dans **Connexions**, appuyez sur cette option et autorisez les deux services. Google vous demande d’autoriser votre Machine à consulter vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides dont le lien figure dans les messages d’une tâche ou que vous avez collé dans son chat, uniquement pendant qu’elle travaille sur cette tâche :

- Pour une feuille de calcul, elle lit d’abord l’onglet ou les cellules liés, puis les autres onglets, jusqu’à 2 000 cellules. Une formule s’affiche sous la forme de sa valeur. Les onglets masqués ne sont lus que si le lien y renvoie ou si vous le demandez.
- Pour les diapositives, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois qu’elle les a lus, votre Machine peut aussi modifier un fichier Sheets ou Slides lié à une tâche ou collé dans son chat, comme elle modifie un document : elle prépare uniquement le changement, **Relire les modifications** l’affiche et rien n’est écrit avant que vous appuyiez sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre Google, puis revenez à la tâche et appuyez sur **Enregistrer**. Cette opération est nécessaire une fois pour chaque fichier.

- Dans une feuille de calcul : nouvelles valeurs dans des cellules, lignes ajoutées sous la dernière ligne ou nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont ajoutées comme du texte. Une formule n’est ajoutée comme formule que si la tâche le demande.
- Dans des diapositives : texte remplacé sur une diapositive, avec le contenu avant et après, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou ces diapositives entre-temps, rien n’est écrit et la tâche vous en informe.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent inchangés.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si un fichier est privé à quelqu’un d’autre, supprimé ou au format Excel ou PowerPoint, la tâche vous en informe. Un lien Google Drive fonctionne de la même façon s’il mène à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un document Google Docs dans un compte Gmail connecté qui a déjà accès à Drive. Elle ne lit pas vos autres documents Google Docs ni leurs commentaires. **Documents et fichiers** l’affiche comme Google Docs, sur ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle peut aussi lire un fichier Google Sheets ou Slides lié à une tâche ou collé dans son chat, si cette connexion Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais d’autorisation supplémentaire à Google et ne modifie pas ces fichiers. Si Google refuse l’accès, activez l’API Google Sheets ou Slides dans le projet Google associé à cette connexion.

## Personnes et projets

Chaque document conservé indique aussi à quoi il est associé :

- À la page de la personne qui en est propriétaire ou qui l’a modifié en dernier, ainsi qu’à la page de son organisation. Votre Machine lit ces noms dans le fichier lui-même, jamais dans la liste des personnes avec qui il est partagé.
- À la page d’un projet si les messages du projet contiennent un lien vers le document Google Docs, ou si le titre du document est le nom du projet. Les fichiers Word sont associés à un projet uniquement d’après leur titre.
- À la préparation d’une tâche si celle-ci concerne ces personnes ou ce projet.

La page d’une fiche les répertorie sous **Documents**, en commençant par les modifications les plus récentes. Chaque document s’ouvre dans Google Docs ou Word.

Un document Personnel n’apparaît jamais sur une page Travail et n’est jamais transmis à une tâche Travail. De même, un document Travail n’apparaît jamais sur une page Personnel. Les documents ne sont pas ajoutés au Graph de votre équipe.

## Travail ou personnel

La connexion détermine s’il est classé Travail ou Personnel, comme pour les e-mails. Les documents Travail peuvent être ajoutés au Graph de votre équipe, selon vos [règles de partage](sharing-rules.md). Les documents Personnel ne le sont jamais.

## Déconnecter

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. La lecture s’arrête, mais les éléments déjà récupérés restent. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où se trouve la connexion.
