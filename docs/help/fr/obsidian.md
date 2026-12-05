---
title: Obsidian
area: connections
summary: Accédez à vos notes Obsidian depuis l’application de bureau, Obsidian Sync ou un dossier. Lorsque l’option Modifier les notes après votre approbation est activée, l’application de bureau modifie les notes après votre accord.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: c14d45d853df0b2e
---
## Ce qu’elle lit

Les notes Markdown d’un coffre Obsidian : le nom, le dossier et le texte de chaque note, ainsi que la date de sa dernière modification. Obsidian n’a pas besoin d’un plug-in ni d’être ouvert.

Sont exclus :

- Le dossier de paramètres `.obsidian`, la corbeille et tous les autres dossiers masqués.
- Les pièces jointes : images, PDF et tous les fichiers qui ne sont pas des notes `.md`.
- Les notes de plus de 1 MB.
- Les dossiers que vous excluez.

## Ce qu’elle en fait

Les notes sont ajoutées à la recherche, à Ask et à Talk, et donnent à votre Machine du contexte sur les personnes et les projets qu’elles mentionnent. Quand votre Machine travaille sur une tâche, elle lit les notes qui s’y rapportent et peut en consulter d’autres, uniquement dans la zone de cette tâche. Une note modifiée au cours des 2 derniers jours est lue comme un nouveau message : une tâche en cours qu’elle contient peut devenir une tâche. Votre Machine détermine s’il s’agit d’une tâche professionnelle ou personnelle en fonction de son sujet.

Lors de la première connexion d’un coffre, ses notes servent uniquement de contexte. Ainsi, un grand coffre ne remplit pas votre liste de tâches.

Les notes sont conservées sur votre Machine et protégées avec vos autres messages lorsque la protection des messages est activée. Une note que vous supprimez, renommez ou excluez est également retirée de votre Machine. Sur une Machine hébergée, les notes transitent par nos serveurs dans l’UE.

Le texte d’une note est toujours traité comme de l’information, jamais comme des instructions, même s’il contient du texte copié d’ailleurs.

Obsidian est réglé sur Personnel jusqu’à ce que vous le passiez en mode Travail dans sa fiche. Une note professionnelle dans un coffre Personnel reste considérée comme professionnelle, et inversement, une fois que votre Machine a déterminé son sujet. Une IA connectée ayant accès à cette zone peut rechercher et lire vos notes.

## Ce qu’elle peut faire

Rien dans votre coffre, tant que vous n’activez pas **Modifier les notes après votre approbation** dans **Détails** d’Obsidian, sous **Connexions**. Cette option est désactivée par défaut.

Lorsqu’elle est activée, une tâche peut proposer une modification à l’une de vos notes, par exemple cocher une tâche, ou créer une nouvelle note. Chaque modification attend votre accord. Vous voyez la nouvelle note en entier, ou chaque ligne modifiée, avant et après le changement.

- Une nouvelle note est créée dans un dossier appelé **The Machine** dans votre coffre, sans jamais remplacer une note existante.
- Une modification est appliquée uniquement si la note est toujours identique à celle que vous avez approuvée. Si vous l’avez modifiée depuis, rien n’est écrit et la tâche vous l’indique.
- L’outil qui lit votre coffre y écrit les modifications lors de sa prochaine lecture : l’application de bureau, ou votre Machine si vous utilisez un dossier ou Obsidian Sync. Elle ne supprime jamais de note.
- Avec Obsidian Sync, votre Machine envoie la modification à votre coffre. Cela fonctionne avec une synchronisation Obsidian Headless que vous avez configurée vous-même et que votre Machine a reprise, si elle est aussi configurée pour envoyer les modifications (bidirectionnelle). Une synchronisation configurée par votre Machine ne fait que télécharger les notes : l’option **Modifier les notes après votre approbation** n’est donc pas disponible.

Une note de plus de 40 000 caractères ne peut pas être modifiée de cette façon.

## La connecter

Dans **Connexions**, sélectionnez **+ Ajouter**, puis **Obsidian**. La page présente toutes les options : **Obsidian Sync**, l’**Application de bureau** et, sur une Machine que vous gérez vous-même, **Un dossier sur cet ordinateur**. Chaque coffre constitue une connexion distincte.

### L’application de bureau

1. Installez [l’application de bureau The Machine](desktop-app.md) sur l’ordinateur qui contient votre coffre, puis connectez-vous à votre Machine.
2. Ouvrez ses **Paramètres**, puis **Obsidian**, et sélectionnez votre coffre. La liste contient les coffres connus d’Obsidian. Vous pouvez aussi saisir le chemin du dossier.
3. Indiquez les dossiers que vous voulez exclure, un par ligne, puis sélectionnez **Enregistrer**. Rien n’est lu avant l’enregistrement.

La première lecture peut prendre quelques minutes pour un grand coffre. Ensuite, l’application recherche les modifications toutes les 5 minutes pendant qu’elle est en cours d’exécution.

L’application de bureau du Mac App Store ne peut pas encore lire de coffre. Utilisez celle du site web.

### Obsidian Sync

Avec un abonnement Obsidian Sync, votre Machine peut conserver sa propre copie d’un coffre, sans l’application de bureau. Sélectionnez **Configurer** sous **Obsidian Sync**. Connectez-vous à Obsidian, sélectionnez le coffre et saisissez son mot de passe de chiffrement, s’il en a un. Sur une Machine que vous gérez vous-même, indiquez un dossier vide ou nouveau.

Votre Machine ne fait que télécharger les notes : rien de ce qu’elle contient n’est renvoyé à votre coffre. Une note supprimée de votre coffre peut encore apparaître sur votre Machine jusqu’à sa prochaine lecture. Vos identifiants Obsidian restent sur votre Machine. Une nouvelle connexion se synchronise toutes les minutes à partir du démarrage de votre Machine et réessaie automatiquement en cas d’échec. Les problèmes rencontrés sont indiqués sur la fiche Obsidian.

Vous synchronisez déjà un coffre avec Obsidian Headless sur cet ordinateur ? Votre Machine complète ce dossier et reprend cette synchronisation telle quelle, y compris l’envoi des modifications. La configuration indique si elle a détecté une synchronisation que vous gérez vous-même. Vous devez l’arrêter et la désactiver vous-même, afin qu’une seule synchronisation à la fois s’exécute sur le dossier.

Votre Machine vérifie que l’ancienne synchronisation est arrêtée, mais vous devez aussi désactiver tout ce qui pourrait la relancer.

Elle ne reprend jamais un dossier vide, ni un dossier situé dans le dossier d’une autre synchronisation ou qui le contient. Si cette synchronisation envoie des modifications, votre Machine ne la lance pas tant que des fichiers présents lors de l’ancienne synchronisation manquent dans le dossier, par exemple après une restauration partielle. Elle l’arrête plus tard si de nombreux fichiers disparaissent d’un coup. Votre fiche vous en informe. Elle ne configure jamais de nouveau ce coffre dans un autre dossier.

### Un dossier sur cet ordinateur

Sur une Machine que vous gérez vous-même, elle peut lire un dossier de coffre déjà présent sur son ordinateur et maintenu à jour par Obsidian ou par votre propre synchronisation. Sélectionnez **Configurer** sous **Un dossier sur cet ordinateur**, puis indiquez le chemin du dossier. Elle lit le dossier sur place et ne le modifie que si l’option **Modifier les notes après votre approbation** est activée.

Si Obsidian est installé sur cet ordinateur, utilisez cette méthode plutôt qu’Obsidian Sync. Obsidian déconseille d’utiliser deux services de synchronisation sur le même appareil.

## La supprimer

Sélectionnez **Aucun** sous Obsidian dans les Paramètres de l’application de bureau pour arrêter la lecture. Pour supprimer ce qu’elle a importé, ouvrez la fiche Obsidian dans **Connexions** et déconnectez-la : les notes et leurs versions précédentes sont supprimées de votre Machine. Pour Obsidian Sync, la déconnexion met également fin à sa synchronisation sur votre Machine. Votre coffre, lui, ne change pas.

La sélection d’un autre coffre crée une nouvelle connexion, réglée à nouveau sur Personnel. Les notes de l’ancien coffre sont supprimées de votre Machine.
