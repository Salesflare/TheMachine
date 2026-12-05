---
title: Obsidian
area: connections
summary: Les notes Obsidian, lues dans votre coffre-fort par l’application de bureau The Machine, via Obsidian Sync ou depuis un dossier sur l’ordinateur de votre Machine. En lecture seule.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: b81df815a7f7de61
---
## Ce qu’elle lit

Les notes Markdown d’un coffre-fort Obsidian : le nom, le dossier et le texte de chaque note, ainsi que la date de sa dernière modification. Obsidian n’a pas besoin d’avoir un plug-in ni d’être ouvert.

Elle ignore :

- Le dossier de paramètres `.obsidian`, la corbeille et tous les autres dossiers masqués.
- Les pièces jointes : images, PDF et tout fichier qui n’est pas une note `.md`.
- Les notes de plus de 1 Mo.
- Les dossiers que vous excluez.

## Ce qu’elle en fait

Les notes sont accessibles dans la recherche, Ask et Talk, et donnent du contexte à votre Machine sur les personnes et les projets qu’elles mentionnent. Quand votre Machine travaille sur une tâche, elle lit les notes qui s’y rapportent et peut en consulter d’autres, uniquement dans l’espace de cette tâche. Une note que vous avez modifiée au cours des 2 derniers jours est traitée comme un nouveau message : une tâche ouverte qu’elle contient peut devenir une tâche. Votre Machine détermine si cette tâche relève du Travail ou du Personnel selon son sujet.

Lors de la première connexion d’un coffre-fort, ses notes sont ajoutées uniquement comme contexte, pour éviter qu’un grand coffre-fort ne remplisse vos tâches.

Les notes sont conservées sur votre Machine et protégées avec vos autres messages lorsque la protection des messages est activée. Une note que vous supprimez ou renommez, ou que vous excluez, disparaît aussi de votre Machine. Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Le texte d’une note est traité comme de l’information, jamais comme des instructions, même s’il contient du texte copié d’ailleurs.

Obsidian est de type Personnel jusqu’à ce que vous le passiez en Travail sur sa fiche. Une note sur le travail dans un coffre-fort Personnel est tout de même considérée comme relevant du Travail, et inversement, selon ce que votre Machine détermine à son sujet. Une IA connectée ayant accès à cet espace peut rechercher et lire vos notes.

## Ce qu’elle peut faire

Rien dans votre coffre-fort. Elle le lit seulement.

## La connecter

Il y a trois façons de procéder. Chaque coffre-fort constitue sa propre connexion.

### L’application de bureau

1. Installez [l’application de bureau The Machine](desktop-app.md) sur l’ordinateur où se trouve votre coffre-fort, puis connectez-vous à votre Machine.
2. Ouvrez ses **Paramètres**, puis **Obsidian**, et choisissez votre coffre-fort. La liste affiche les coffres-forts connus d’Obsidian. Vous pouvez aussi saisir le chemin du dossier.
3. Excluez les dossiers que vous souhaitez garder privés, un par ligne, puis sélectionnez **Enregistrer**. Rien n’est lu avant l’enregistrement.

La première lecture peut prendre quelques minutes pour un grand coffre-fort. Ensuite, l’application recherche les modifications toutes les 5 minutes pendant qu’elle fonctionne.

L’application de bureau de la Mac App Store ne peut pas encore lire de coffre-fort. Utilisez celle du site Web.

### Obsidian Sync

Avec un abonnement Obsidian Sync, votre Machine peut conserver sa propre copie d’un coffre-fort, sans l’application de bureau. Dans **Connexions**, sélectionnez **+ Ajouter**, **Obsidian**, puis **Autres méthodes**, et choisissez **Obsidian Sync**. Connectez-vous à Obsidian, choisissez le coffre-fort et indiquez son mot de passe de chiffrement, s’il en a un. Sur une Machine que vous gérez vous-même, indiquez un dossier vide ou nouveau.

Votre Machine ne fait que télécharger : rien de ce qu’elle contient n’est renvoyé dans votre coffre-fort. Vos identifiants Obsidian restent sur votre Machine. Elle recherche les modifications toutes les 5 minutes.

### Un dossier sur cet ordinateur

Sur une Machine que vous gérez vous-même, elle peut lire un dossier de coffre-fort déjà présent sur son ordinateur, tenu à jour par Obsidian ou par votre propre système de synchronisation. Choisissez **Un dossier sur cet ordinateur** et indiquez son chemin. Elle lit le dossier sur place et ne le modifie jamais.

Si Obsidian fonctionne sur cet ordinateur, utilisez cette méthode plutôt qu’Obsidian Sync. Obsidian déconseille d’utiliser deux systèmes de synchronisation sur un même appareil.

## La supprimer

Dans les Paramètres de l’application de bureau, choisissez **Aucun** sous Obsidian pour arrêter la lecture. Pour supprimer ce qu’elle a importé, ouvrez la fiche Obsidian dans **Connexions** et déconnectez-la : ses notes et leurs versions antérieures disparaissent de votre Machine. Avec Obsidian Sync, la déconnexion met aussi fin à la synchronisation sur votre Machine. Votre coffre-fort, lui, ne change pas.

Choisir un autre coffre-fort crée une nouvelle connexion, de type Personnel. Les notes de l’ancien coffre-fort disparaissent de votre Machine.
