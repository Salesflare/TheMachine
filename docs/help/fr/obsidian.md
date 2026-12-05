---
title: Obsidian
area: connections
summary: Vos notes Obsidian, via l’application de bureau, Obsidian Sync ou un dossier. Quand **Peut agir** est activé, l’application de bureau écrit des notes après votre accord.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 64dffe21e164027b
---
## Ce qu’elle lit

Les notes Markdown d’un coffre Obsidian : le nom, le dossier et le texte de chaque note, ainsi que la date de sa dernière modification. Obsidian n’a pas besoin d’avoir un plugin ni d’être ouvert.

Elle ignore :

- Le dossier de paramètres `.obsidian`, la corbeille et tous les autres dossiers masqués.
- Les pièces jointes : images, PDF et tous les fichiers qui ne sont pas des notes `.md`.
- Les notes de plus de 1 Mo.
- Les dossiers que vous excluez.

## Ce qu’elle en fait

Les notes apparaissent dans la recherche, les questions et les échanges, et donnent du contexte à votre Machine sur les personnes et les projets qu’elles mentionnent. Quand votre Machine travaille sur une tâche, elle lit les notes qui s’y rapportent et peut en consulter d’autres, uniquement dans l’espace de la tâche. Une note modifiée au cours des 2 derniers jours est lue comme un nouveau message : une tâche en cours qu’elle contient peut devenir une tâche. Votre Machine détermine si cette tâche relève du Travail ou du Personnel selon son sujet.

Lors de la première connexion d’un coffre, ses notes ne servent que de contexte. Ainsi, un grand coffre ne remplit pas votre liste de tâches.

Les notes sont conservées sur votre Machine et chiffrées avec vos autres messages si la protection des messages est activée. Une note que vous supprimez, renommez ou excluez disparaît aussi de votre Machine. Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Le texte d’une note est traité comme de l’information, jamais comme des instructions, même s’il contient du texte copié d’ailleurs.

Obsidian est réglé sur Personnel jusqu’à ce que vous le passiez sur Travail dans sa fiche. Une note sur le travail dans un coffre Personnel est tout de même considérée comme Travail, et inversement, une fois que votre Machine a déterminé son sujet. Une IA connectée qui a accès à cet espace peut rechercher et lire vos notes.

## Ce qu’elle peut faire

Aucune modification dans votre coffre tant que vous n’avez pas activé **Peut agir** dans **Détails** d’Obsidian, sous **Connexions**. Cette option est désactivée par défaut.

Une fois activée, une tâche peut proposer une modification à l’une de ses propres notes, par exemple cocher une tâche, ou proposer une nouvelle note. Chaque modification attend votre accord. Vous voyez la note entière si elle est nouvelle, ou chaque ligne modifiée avec son contenu avant et après.

- Toute nouvelle note est ajoutée dans un dossier appelé **The Machine** de votre coffre, sans jamais remplacer une note existante.
- Une modification est appliquée uniquement si la note n’a pas changé depuis votre approbation. Si vous l’avez modifiée entre-temps, rien n’est écrit et la tâche vous l’indique.
- C’est ce qui lit votre coffre qui y écrit lors de sa prochaine vérification : l’application de bureau, ou votre Machine si vous utilisez un dossier ou Obsidian Sync. Une note n’est jamais supprimée.
- Avec Obsidian Sync, votre Machine envoie la modification dans votre coffre. Cela fonctionne avec une synchronisation Obsidian Headless que vous avez configurée vous-même et que votre Machine a reprise, à condition qu’elle soit aussi configurée pour envoyer les modifications (bidirectionnelle). Une synchronisation configurée par votre Machine ne fait que télécharger : elle ne propose donc pas l’option **Peut agir**.

Une note de plus de 40 000 caractères ne peut pas être modifiée de cette façon.

## Connexion

Il existe trois méthodes. Chaque coffre a sa propre connexion.

### L’application de bureau

1. Installez [l’application de bureau The Machine](desktop-app.md) sur l’ordinateur qui contient votre coffre, puis connectez-vous à votre Machine.
2. Ouvrez ses **Paramètres**, puis **Obsidian**, et choisissez votre coffre. La liste affiche les coffres connus d’Obsidian. Vous pouvez aussi saisir le chemin du dossier.
3. Indiquez les dossiers à exclure, un par ligne, puis sélectionnez **Enregistrer**. Rien n’est lu avant l’enregistrement.

La première lecture peut prendre quelques minutes pour un grand coffre. Ensuite, l’application recherche les modifications toutes les 5 minutes tant qu’elle est ouverte.

L’application de bureau du Mac App Store ne peut pas encore lire de coffre. Utilisez celle du site web.

### Obsidian Sync

Avec un abonnement Obsidian Sync, votre Machine peut conserver sa propre copie d’un coffre, sans l’application de bureau. Dans **Connexions**, sélectionnez **+ Ajouter**, puis **Obsidian** et **Autres méthodes**, et choisissez **Obsidian Sync**. Connectez-vous à Obsidian, choisissez le coffre et saisissez son mot de passe de chiffrement, s’il en a un. Sur une Machine que vous hébergez vous-même, indiquez un dossier vide ou nouveau.

Votre Machine ne fait que télécharger : rien de ce qu’elle contient ne retourne dans votre coffre. Vos identifiants Obsidian restent sur votre Machine. Elle recherche les modifications toutes les 5 minutes.

### Un dossier sur cet ordinateur

Sur une Machine que vous hébergez vous-même, elle peut lire un dossier de coffre déjà présent sur son ordinateur, tenu à jour par Obsidian ou par votre propre synchronisation. Choisissez **Un dossier sur cet ordinateur** et indiquez son chemin. Elle lit le dossier sur place et ne le modifie jamais.

Si Obsidian est installé sur cet ordinateur, utilisez cette méthode plutôt qu’Obsidian Sync. Obsidian déconseille d’utiliser deux systèmes de synchronisation sur un même appareil.

## Supprimer la connexion

Dans les Paramètres de l’application de bureau, choisissez **Aucun** sous Obsidian pour arrêter la lecture. Pour supprimer les données importées, ouvrez la fiche Obsidian dans **Connexions** et déconnectez-la : les notes et leurs anciennes versions sont supprimées de votre Machine. Avec Obsidian Sync, la déconnexion met aussi fin à la synchronisation sur votre Machine. Votre coffre reste inchangé.

Choisir un autre coffre crée une nouvelle connexion, réglée sur Personnel. Les notes de l’ancien coffre sont supprimées de votre Machine.
