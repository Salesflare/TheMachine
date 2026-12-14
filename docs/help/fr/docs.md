---
title: Microsoft OneDrive
area: connections
summary: Commentaires, mentions et modifications suivies dans vos fichiers Word sur OneDrive. Les nouveaux documents et les modifications attendent votre accord.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 5f45b6d995af478e
---
## Ce qui est lu

**Microsoft OneDrive** lit vos fichiers Word dans OneDrive, sur une Machine hébergée ou sur votre propre ordinateur. Outlook n’a pas besoin d’être connecté. Pour Google Docs, consultez la section ci-dessous. Les éléments suivants sont importés :

- Les commentaires et les réponses sur vos fichiers Word, ainsi que les commentaires qui vous mentionnent.
- Les modifications suivies dans vos fichiers Word.
- Le texte des fichiers Word de votre propre OneDrive, conservé comme connaissances (voir ci-dessous).

La première synchronisation couvre les 7 derniers jours. Chaque élément renvoie aux personnes et aux projets de votre [Graph](graph.md). Un commentaire qui nécessite votre intervention devient une tâche.

## Ce qui est conservé

Votre Machine conserve le texte de vos documents pour savoir ce qu’ils contiennent lorsqu’elle s’occupe d’une tâche. Vous n’avez rien à activer.

- Depuis Microsoft OneDrive : les fichiers Word, les PDF et les fichiers texte, Markdown et CSV de votre propre OneDrive.
- Depuis Google Docs : les documents que vous avez sélectionnés pour votre Machine et ceux qu’elle a créés. Elle ne voit pas le reste de votre Drive. Si vous lui donnez accès à l’ensemble de votre Drive, elle conserve aussi vos Sheets (le premier onglet) et Slides.

Les documents sont tenus à jour : une modification est importée lorsque le document n’a pas changé depuis environ 15 minutes. Les documents plus anciens sont également importés, quelques-uns à la fois, après la première synchronisation.

Les documents longs sont conservés en entier, par parties, et votre Machine sait où se trouve chacune d’elles : son titre, la page d’un PDF ou les cellules d’une feuille. Quand vous posez une question, que votre Machine s’occupe d’une tâche ou qu’une IA connectée utilise **Messages**, elle reçoit la partie pertinente, pas seulement le début du document.

La recherche les trouve. Pour traiter une tâche, votre Machine utilise uniquement les documents de l’espace correspondant, Travail ou Personnel. Un document ne devient jamais une tâche de lui-même.

Lorsqu’un document est supprimé, mis à la corbeille, n’est plus partagé avec vous ou est déplacé hors de votre OneDrive, son texte et ses commentaires sont supprimés de votre Machine. Un échec de la vérification de connexion à Google ne supprime pas une copie enregistrée.

Les fichiers que d’autres personnes partagent avec vous dans OneDrive, les fichiers des lecteurs partagés, les PDF numérisés et les autres types de fichiers ne sont pas conservés. Votre Machine ne les lit que lorsqu’une tâche en a besoin.

## Fichiers partagés par d’autres personnes

Microsoft cessera de les répertorier en novembre 2026. Les partages et les mentions dans les fichiers d’autres personnes ne parviendront alors à votre Machine que par les e-mails envoyés par Microsoft. Connectez aussi [Outlook](microsoft.md) et laissez ces e-mails activés. Une tâche créée à partir de l’un de ces e-mails ouvre celui-ci, et son bouton ouvre le fichier. Les partages et les mentions qui ne donnent pas lieu à un e-mail ne sont pas détectés.

## Ce que votre Machine peut faire

Lorsqu’une tâche nécessite le texte d’un document, votre Machine lit uniquement ce document, et seulement pendant qu’elle s’occupe de cette tâche. Elle peut lire les fichiers Word, PDF et texte.

Elle recherche aussi tous les types de fichiers dans votre propre OneDrive et vous en donne le lien. Elle ne recherche pas dans les sites SharePoint ni dans les fichiers partagés avec vous. Elle ne peut pas lire le texte d’un PDF numérisé.

Elle peut rédiger une réponse à un commentaire. Word ne permet pas de publier des réponses depuis l’extérieur, vous devez donc copier le brouillon dans Word.

Elle n’accepte jamais une suggestion, ne résout jamais un commentaire, ne partage jamais un fichier et ne modifie jamais un document sans votre accord.

Pour qu’elle serve uniquement à effectuer des tâches, désactivez **Lire les commentaires et les partages** sous **Détails**. Elle ne trouve et ne lit alors que les fichiers nécessaires à vos tâches, et en crée de nouveaux.

## Créer et modifier des documents

Votre Machine peut rédiger un nouveau document ou modifier un document dont parle une tâche :

- Elle crée immédiatement un nouveau document lorsqu’une tâche ou une compétence le lui demande. Le document est privé et se trouve dans votre propre OneDrive ou Google Drive. La tâche affiche **Ouvrir le document**. Le partage du document ou l’envoi de son lien attend votre accord.
- Pour modifier un document existant, elle prépare d’abord les changements. Appuyez sur **Relire les modifications** pour voir chaque paragraphe avant et après, puis sur **Enregistrer**. Elle applique immédiatement une modification que vous demandez dans le chat de la tâche.
- Elle écrit uniquement dans le document tel que vous l’avez vu. Si quelqu’un l’a modifié entre-temps, rien n’est écrit et la tâche vous l’indique. Demandez un nouveau brouillon.
- Dans Talk, elle lit à voix haute l’intégralité de la modification et attend une confirmation claire.
- Si Microsoft ou Google refuse de créer un document, la tâche en indique la raison et affiche **Relire et créer** pour réessayer.

Elle peut remplacer et ajouter du texte, des paragraphes et des titres. Dans Google Docs, elle peut aussi appliquer une mise en forme : gras, italique, soulignement, liens, titres, listes à puces et numérotées, saut de page et espace après les paragraphes. Un nouvel Google Doc reçoit automatiquement cet espace. **Relire les modifications** affiche chaque changement.

Lorsqu’elle rédige du texte pour la page de quelqu’un d’autre, par exemple une entrée dans sa liste ou son article, elle lit d’abord les entrées déjà présentes et reprend leurs titres, leurs sections, leur longueur et leur ton. Elle ne peut pas créer de tableaux. Les images, les modifications suivies et les champs restent tels quels.

Le document d’une tâche Travail est enregistré dans le compte de l’entreprise concernée, jamais dans un compte personnel. Sur votre propre ordinateur, un compte Google connecté pour Gmail et ayant accès à Drive peut aussi recevoir de nouveaux Google Docs. Si aucun compte ne convient, la tâche vous indique quoi connecter pour Travail : Microsoft OneDrive ou Google Docs, si votre Machine peut l’utiliser.

Lorsque le document n’est pas la dernière étape, par exemple s’il faut envoyer une réponse avec son lien, la tâche reste ouverte et prépare cette étape pour que vous puissiez l’approuver.

La modification est incluse lorsque vous connectez le service. Une ancienne connexion qui permet uniquement la lecture affiche **Autoriser les modifications** dans **Connexions**. Appuyez dessus une fois et acceptez.

## Autorisations demandées

Microsoft vous demande une seule autorisation : lire et modifier vos fichiers, y compris ceux qui sont partagés avec vous. Chaque modification attend tout de même votre accord dans la tâche correspondante. Vos accès aux e-mails et à l’agenda ne changent pas.

Si vous retirez cette autorisation par la suite, Microsoft OneDrive affiche **En attente de votre accord pour lire les documents** dans **Connexions**.

## Connecter le service

Sur une Machine hébergée, ou sur votre propre ordinateur associé à votre compte :

- Ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Microsoft OneDrive**.
- Appuyez sur **Se connecter avec Microsoft** et autorisez la lecture et la modification de vos fichiers.

Si Microsoft n’autorise pas la lecture, le service n’est pas ajouté. Si vous appuyez sur **Autoriser les modifications** et que Microsoft ne les autorise pas, un message vous l’indique.

## Google Docs

Sur une Machine hébergée, ouvrez **Connexions**, puis **Documents et fichiers**, et sélectionnez **Google Docs**. Google vous demande l’autorisation d’accéder aux documents que vous lui indiquez, de les modifier et d’en créer de nouveaux. Gmail n’a pas besoin d’être connecté et votre accès à Gmail ne change pas.

Votre Machine peut alors :

- Lire un Google Doc lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle s’occupe de cette tâche.
- Préparer des modifications de ce document. Chacune attend votre accord, comme indiqué ci-dessus.
- Créer de nouveaux documents privés dans votre Google Drive.

Si une tâche est associée à plusieurs connexions Google Docs, votre Machine lit et modifie un fichier par l’intermédiaire d’une connexion qui peut l’ouvrir et éventuellement le modifier.

Elle conserve le texte des documents que vous avez sélectionnés et de ceux qu’elle a créés, comme indiqué ci-dessus. Elle ne recherche pas dans le reste de votre Drive. Elle ne voit les commentaires, les partages et les suggestions que sur les documents qu’elle a créés. Pour accéder à davantage de documents, elle devrait avoir accès à l’ensemble de votre Drive, ce qu’elle ne demande pas.

## Google Sheets et Slides

Si Google Docs affiche **Autoriser Sheets et Slides** sous **Connexions**, appuyez dessus et autorisez les deux services. Google vous demande d’autoriser votre Machine à voir vos fichiers Sheets et Slides. Elle ne peut pas les modifier.

Votre Machine peut alors aussi lire un fichier Google Sheets ou Slides lié dans les messages d’une tâche ou collé dans son chat, uniquement pendant qu’elle s’occupe de cette tâche :

- Pour une feuille de calcul, elle lit d’abord l’onglet ou les cellules liés, puis les autres onglets, dans la limite de 2,000 cellules. Une formule est affichée sous la forme de sa valeur. Les onglets masqués ne sont lus que s’ils sont liés ou si vous le demandez.
- Pour les diapositives, elle lit le texte et les notes du présentateur, dans l’ordre. Les images et les graphiques ne sont pas lus.

### Modifier Sheets et Slides

Une fois qu’elle les a lus, votre Machine peut aussi modifier un fichier Sheets ou Slides lié à une tâche ou collé dans son chat, comme elle modifie un document : elle prépare la modification, **Relire les modifications** l’affiche et rien n’est écrit avant que vous appuyiez sur **Enregistrer**.

Google l’autorise à modifier uniquement les fichiers que vous sélectionnez. La première fois, la tâche affiche **Accorder l’accès**. Appuyez dessus, sélectionnez le fichier dans la fenêtre de Google, puis revenez et appuyez sur **Enregistrer**. Cette opération est nécessaire une fois pour chaque fichier.

- Dans une feuille de calcul : nouvelles valeurs pour des cellules d’un onglet, lignes ajoutées après la dernière ligne ou nouvel onglet. Chaque cellule affiche son contenu avant et après. Les valeurs sont ajoutées comme texte. Une formule n’est ajoutée comme formule que si la tâche le demande.
- Dans les diapositives : texte remplacé sur une diapositive, avec le contenu avant et après, ou nouvelle diapositive avec un titre et du texte.
- Elle écrit uniquement dans le fichier tel que vous l’avez vu. Si quelqu’un a modifié ces cellules ou les diapositives entre-temps, rien n’est écrit et la tâche vous l’indique.

La mise en forme, les graphiques, les images et les fichiers Excel ou PowerPoint restent tels quels.

Pour un fichier volumineux, indiquez dans le chat l’onglet, les cellules ou les diapositives concernés. Si le fichier est privé pour quelqu’un d’autre, supprimé, ou au format Excel ou PowerPoint, la tâche vous l’indique. Un lien Google Drive fonctionne de la même façon s’il mène à un fichier Google Docs, Sheets ou Slides.

## Google Docs sur votre propre ordinateur

Sur votre propre ordinateur, votre Machine peut créer un Google Doc dans un compte Gmail connecté qui a déjà accès à Drive. Elle ne lit pas vos autres Google Docs ni leurs commentaires. **Documents et fichiers** l’affiche comme Google Docs, sur ce compte. Elle peut aussi modifier un document qu’elle y a créé pour une tâche.

Elle lit aussi un fichier Google Sheets ou Slides lié à une tâche ou collé dans son chat si cette connexion Google a déjà accès à Drive, Sheets ou Slides. Elle ne demande jamais d’accès supplémentaire à Google et ne les modifie pas. Si Google refuse, activez l’API Google Sheets ou Slides dans le projet Google associé à cette connexion.

## Personnes et projets

Chaque document conservé indique aussi à qui ou à quoi il est associé :

- Sur la page de la personne qui en est propriétaire ou qui l’a modifié en dernier, et sur la page de son organisation. Votre Machine lit ces noms directement dans le fichier, jamais dans la liste des personnes avec qui il est partagé.
- Sur la page d’un projet lorsque les messages de celui-ci renvoient au Google Doc, ou lorsque le titre du document est le nom du projet. Les fichiers Word sont associés à un projet uniquement en fonction de leur titre.
- Dans la préparation d’une tâche lorsqu’elle concerne ces personnes ou ce projet.

La page d’une fiche les répertorie sous **Documents**, avec les modifications les plus récentes en premier. Chaque document s’ouvre dans Google Docs ou Word.

Un document Personnel n’apparaît jamais sur une page Travail et n’est jamais transmis à une tâche Travail. De même, un document Travail n’apparaît jamais sur une page Personnel. Les documents ne figurent pas dans le Graph de votre équipe.

## Travail ou personnel

Comme pour les e-mails, le document suit le libellé Travail ou Personnel de sa connexion. Les documents Travail peuvent être ajoutés au Graph de votre équipe selon vos [règles de partage](sharing-rules.md). Les documents personnels ne le sont jamais.

## Déconnecter le service

Ouvrez **Connexions**, puis Microsoft OneDrive ou Google Docs, **Détails** et **Déconnecter**. Le service cesse alors de lire les documents. Les données déjà importées restent. Sur une Machine hébergée, **Déconnecter ↗** ouvre votre page de configuration, où les identifiants de connexion sont enregistrés.
