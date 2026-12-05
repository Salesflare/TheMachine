---
title: Obsidian
area: connections
summary: Vos notes Obsidian, via l’application de bureau, Obsidian Sync ou un dossier. Lorsque **Peut agir** est activé, l’application de bureau modifie les notes après votre accord.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: dadb696468da9335
---
## Ce que l’application lit

Les notes Markdown d’un coffre Obsidian : le nom et le dossier de chaque note, son texte et la date de sa dernière modification. Obsidian n’a pas besoin d’un plug-in ni d’être ouvert.

L’application ignore :

- Le dossier de paramètres `.obsidian`, la corbeille et tous les autres dossiers masqués.
- Les pièces jointes : images, PDF et tous les fichiers qui ne sont pas des notes `.md`.
- Les notes de plus de 1 Mo.
- Les dossiers que vous excluez.

## Ce qu’elle en fait

Les notes apparaissent dans la recherche, Ask et Talk, et donnent du contexte à votre Machine sur les personnes et les projets qu’elles mentionnent. Quand votre Machine travaille sur une tâche, elle lit les notes qui s’y rapportent et peut en consulter d’autres, uniquement dans la zone de la tâche. Une note que vous avez modifiée au cours des 2 derniers jours est traitée comme un nouveau message : une tâche encore ouverte qu’elle contient peut devenir une tâche à faire. La catégorie de cette tâche, Travail ou Personnel, dépend de son sujet.

Quand vous connectez un coffre pour la première fois, ses notes sont ajoutées uniquement comme contexte. Ainsi, un grand coffre ne remplit pas vos tâches à faire.

Les notes sont conservées sur votre Machine et protégées avec vos autres messages lorsque la protection des messages est activée. Une note que vous supprimez, renommez ou excluez est aussi retirée de votre Machine. Sur une Machine hébergée, les notes transitent par nos serveurs dans l’UE.

Le texte d’une note est toujours traité comme de l’information, jamais comme des instructions, même s’il contient du texte copié ailleurs.

Obsidian est Personnel jusqu’à ce que vous le passiez en Travail sur sa fiche. Une note sur le travail dans un coffre Personnel est tout de même considérée comme Travail, et inversement, une fois que votre Machine a déterminé son sujet. Une IA connectée qui a accès à cette zone peut rechercher et lire vos notes.

## Ce qu’elle peut faire

Rien dans votre coffre tant que vous n’activez pas **Peut agir** dans **Détails**, sous Obsidian dans **Connexions**. Cette option est désactivée par défaut.

Une fois activée, une tâche à faire peut proposer de modifier l’une de ses propres notes, par exemple en cochant une tâche, ou de créer une note. Chaque modification attend votre accord. Vous voyez la nouvelle note dans son intégralité ou chaque ligne modifiée, avant et après.

- Une nouvelle note est placée dans un dossier appelé **The Machine** de votre coffre. Elle ne remplace jamais une note existante.
- Une modification est appliquée uniquement si la note n’a pas changé depuis votre approbation. Si vous l’avez modifiée entre-temps, rien n’est écrit et la tâche à faire vous l’indique.
- Le logiciel qui lit votre coffre y écrit lors de sa prochaine vérification : l’application de bureau, ou votre Machine si vous utilisez un dossier ou Obsidian Sync. Aucune note n’est jamais supprimée.
- Avec Obsidian Sync, votre Machine envoie la modification à votre coffre. Cela fonctionne avec une synchronisation Obsidian Headless que vous avez configurée vous-même et que votre Machine a reprise, avec l’envoi également activé (synchronisation bidirectionnelle). Une synchronisation configurée par votre Machine ne fait que télécharger les notes : elle ne permet donc pas d’activer **Peut agir**.

Une note de plus de 40 000 caractères ne peut pas être modifiée de cette façon.

## Connecter Obsidian

Dans **Connexions**, sélectionnez **+ Ajouter**, puis **Obsidian**. La page affiche toutes les options : **Obsidian Sync**, l’**Application de bureau** et, sur une Machine que vous gérez vous-même, **Un dossier sur cet ordinateur**. Chaque coffre constitue une connexion distincte.

### L’application de bureau

1. Installez [l’application de bureau The Machine](desktop-app.md) sur l’ordinateur où se trouve votre coffre, puis connectez-vous à votre Machine.
2. Ouvrez **Paramètres**, puis **Obsidian**, et choisissez votre coffre. La liste affiche les coffres qu’Obsidian connaît, mais vous pouvez aussi saisir le chemin du dossier.
3. Indiquez les dossiers que vous voulez garder privés, à raison d’un par ligne, puis sélectionnez **Enregistrer**. Rien n’est lu avant l’enregistrement.

La première lecture peut prendre quelques minutes pour un grand coffre. Ensuite, l’application vérifie les modifications toutes les 5 minutes tant qu’elle est en cours d’exécution.

L’application de bureau de l’App Store de macOS ne peut pas encore lire de coffre. Utilisez la version disponible sur le site Web.

### Obsidian Sync

Avec un abonnement Obsidian Sync, votre Machine peut conserver sa propre copie d’un coffre, sans l’application de bureau. Sélectionnez **Configurer** sous **Obsidian Sync**. Connectez-vous à Obsidian, choisissez le coffre et saisissez son mot de passe de chiffrement, s’il en a un. Sur une Machine que vous gérez vous-même, indiquez un dossier vide ou nouveau.

Votre Machine ne fait que télécharger les notes : rien de ce qu’elle contient n’est renvoyé à votre coffre. Vos identifiants Obsidian restent sur votre Machine. Celle-ci vérifie les modifications toutes les 5 minutes.

### Un dossier sur cet ordinateur

Sur une Machine que vous gérez vous-même, elle peut lire un dossier de coffre déjà présent sur son ordinateur et tenu à jour par Obsidian ou par votre propre système de synchronisation. Sélectionnez **Configurer** sous **Un dossier sur cet ordinateur**, puis indiquez son chemin. La Machine lit le dossier sur place et ne le modifie que si **Peut agir** est activé.

Si Obsidian est installé sur cet ordinateur, choisissez cette méthode plutôt qu’Obsidian Sync. Obsidian déconseille d’utiliser deux systèmes de synchronisation sur le même appareil.

## Supprimer la connexion

Dans les paramètres de l’application de bureau, sélectionnez **Aucun** sous Obsidian pour arrêter la lecture. Pour supprimer les données importées, ouvrez la fiche Obsidian dans **Connexions** et déconnectez-le : ses notes et leurs versions précédentes sont alors supprimées de votre Machine. Avec Obsidian Sync, la déconnexion met également fin à la synchronisation sur votre Machine. Votre coffre lui-même reste intact.

Choisir un autre coffre crée une nouvelle connexion, classée Personnel par défaut. Les notes de l’ancien coffre sont supprimées de votre Machine.
