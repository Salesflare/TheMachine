---
title: Obsidian
area: connections
summary: Vos notes Obsidian, via l’application de bureau, Obsidian Sync ou un dossier. Lorsque **Modifier les notes après votre approbation** est activé, l’application de bureau écrit les notes après votre accord.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 87e22bec59304b81
---
## Ce qu’elle lit

Les notes Markdown d’un coffre Obsidian : le nom, le dossier et le texte de chaque note, ainsi que la date de sa dernière modification. Obsidian n’a pas besoin d’un plugin ni d’être ouvert.

Ne sont pas inclus :

- Le dossier de paramètres `.obsidian`, la corbeille et tous les autres dossiers masqués.
- Les pièces jointes : images, PDF et tous les fichiers qui ne sont pas des notes `.md`.
- Les notes de plus de 1 Mo.
- Les dossiers que vous excluez.

## Comment elles sont utilisées

Les notes sont ajoutées à la recherche, à Ask et à Talk, et donnent du contexte à votre Machine sur les personnes et les projets qu’elles mentionnent. Quand votre Machine travaille sur une tâche, elle lit uniquement les notes qui s’y rapportent, dans le domaine de cette tâche. Une note que vous avez modifiée au cours des 2 derniers jours est lue comme un nouveau message : une tâche ouverte qu’elle contient peut devenir une tâche à faire. La catégorie Travail ou Personnel dépend du sujet de la tâche.

Lorsqu’une tâche concerne un élément que vous avez peut-être consigné, comme une décision, un prix ou un plan, votre Machine effectue une recherche dans vos notes.

Lors de la première connexion d’un coffre, les notes servent uniquement de contexte, afin qu’un grand coffre ne remplisse pas vos tâches.

Les notes sont conservées sur votre Machine, protégées avec vos autres messages lorsque la protection des messages est activée. Une note que vous supprimez, renommez ou excluez est également supprimée de votre Machine. Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Le texte d’une note est toujours traité comme de l’information, jamais comme des instructions, même s’il contient du texte copié d’ailleurs.

Obsidian est classé Personnel jusqu’à ce que vous le passiez en Travail sur sa fiche. Une note professionnelle dans un coffre Personnel est tout de même considérée comme Travail, et inversement, une fois que votre Machine a déterminé son sujet. Une IA connectée qui a accès à ce domaine peut rechercher et lire vos notes.

## Ce qu’elle peut faire

Elle ne fait rien dans votre coffre tant que vous n’activez pas **Modifier les notes après votre approbation** dans **Détails** d’Obsidian, sous **Connexions**. Cette option est désactivée par défaut.

Une fois l’option activée, une tâche peut proposer une modification à l’une de vos notes, par exemple cocher une tâche, ou proposer une nouvelle note. Chaque proposition attend votre accord. Vous voyez la nouvelle note entière ou chaque ligne modifiée, avant et après.

- Une nouvelle note est placée dans un dossier nommé **The Machine** dans votre coffre, sans jamais remplacer une note existante.
- Une modification est appliquée uniquement si la note n’a pas changé depuis votre approbation. Si vous l’avez modifiée entre-temps, rien n’est écrit et la tâche vous l’indique.
- L’outil qui lit votre coffre y écrit lors de sa prochaine vérification : l’application de bureau, ou votre Machine pour un dossier ou Obsidian Sync. Elle ne supprime jamais de note.
- Avec Obsidian Sync, votre Machine envoie la modification à votre coffre. Cela fonctionne avec une synchronisation Obsidian Headless que vous avez configurée vous-même et que votre Machine a reprise, y compris si elle envoie aussi des fichiers (synchronisation bidirectionnelle). Une synchronisation configurée par votre Machine ne fait que télécharger : l’option **Modifier les notes après votre approbation** n’est donc pas disponible.

Une note de plus de 40 000 caractères ne peut pas être modifiée de cette façon.

## Connecter Obsidian

Dans **Connexions**, sélectionnez **+ Ajouter**, puis **Obsidian**. La page présente toutes les options : **Obsidian Sync**, l’**Application de bureau** et, sur une Machine que vous gérez vous-même, **Un dossier sur cet ordinateur**. Chaque coffre a sa propre connexion.

### L’application de bureau

1. Installez [l’application de bureau The Machine](desktop-app.md) sur l’ordinateur où se trouve votre coffre, puis connectez-vous à votre Machine.
2. Ouvrez ses **Paramètres**, puis **Obsidian**, et choisissez votre coffre. La liste affiche les coffres connus d’Obsidian. Vous pouvez aussi saisir le chemin du dossier.
3. Indiquez les dossiers à exclure, un par ligne, puis sélectionnez **Enregistrer**. Rien n’est lu avant l’enregistrement.

La première lecture peut prendre quelques minutes pour un grand coffre. Ensuite, l’application recherche les modifications toutes les 5 minutes pendant qu’elle est en cours d’exécution.

L’application de bureau de la Mac App Store ne peut pas encore lire de coffre. Utilisez celle du site web.

### Obsidian Sync

Avec un abonnement à Obsidian Sync, votre Machine peut conserver sa propre copie d’un coffre, sans l’application de bureau. Sélectionnez **Configurer** sous **Obsidian Sync**. Connectez-vous à Obsidian, choisissez le coffre et saisissez son mot de passe de chiffrement, s’il en a un. Sur une Machine que vous gérez vous-même, indiquez un dossier vide ou nouveau.

Votre Machine ne fait que télécharger : rien de ce qu’elle récupère ne retourne dans votre coffre. Une note supprimée de votre coffre peut encore apparaître sur votre Machine jusqu’à sa prochaine lecture. Vos identifiants Obsidian restent sur votre Machine. Une nouvelle connexion se synchronise toutes les minutes à partir du démarrage de votre Machine et réessaie automatiquement en cas d’échec. Les erreurs s’affichent sur la fiche Obsidian.

Vous synchronisez déjà un coffre avec Obsidian Headless sur cet ordinateur ? Votre Machine utilise ce dossier et reprend la synchronisation telle quelle, y compris l’envoi de fichiers. La configuration indique si elle détecte votre propre synchronisation. Vous devez l’arrêter et la désactiver vous-même afin qu’une seule synchronisation soit active dans le dossier.

Votre Machine vérifie que l’ancienne synchronisation est arrêtée, mais vous devez aussi désactiver tout ce qui pourrait la relancer.

Elle ne reprend jamais un dossier vide de notes, ni un dossier situé dans le dossier d’une autre synchronisation ou qui en contient un. Lorsque cette synchronisation envoie des fichiers, votre Machine ne la lancera pas tant que des fichiers présents dans l’ancienne synchronisation manqueront dans le dossier, par exemple après une restauration partielle. Plus tard, elle s’arrête si de nombreux fichiers manquent en même temps. Votre fiche vous l’indique. Elle ne configure jamais à nouveau ce coffre dans un autre dossier.

### Un dossier sur cet ordinateur

Sur une Machine que vous gérez vous-même, elle peut lire un dossier de coffre déjà présent sur son ordinateur, tenu à jour par Obsidian ou par votre propre synchronisation. Sélectionnez **Configurer** sous **Un dossier sur cet ordinateur** et indiquez son chemin. Elle lit le dossier à son emplacement actuel et ne le modifie que si **Modifier les notes après votre approbation** est activé.

Si Obsidian est installé sur cet ordinateur, utilisez cette méthode plutôt qu’Obsidian Sync. Obsidian déconseille d’utiliser deux synchronisations sur un même appareil.

## Supprimer la connexion

Dans les **Paramètres** de l’application de bureau, sélectionnez **Aucun** sous **Obsidian** pour arrêter la lecture. Pour supprimer les données importées, ouvrez la fiche Obsidian dans **Connexions**, puis déconnectez-la : ses notes et leurs versions précédentes sont supprimées de votre Machine. Pour Obsidian Sync, la déconnexion met également fin à la synchronisation sur votre Machine. Votre coffre reste inchangé.

Si vous choisissez un autre coffre, une nouvelle connexion est créée, classée Personnel par défaut. Les notes de l’ancien coffre sont supprimées de votre Machine.
