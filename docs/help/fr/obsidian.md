---
title: Obsidian
area: connections
summary: Vos notes Obsidian, lues dans votre coffre-fort par l’application de bureau The Machine. Lecture seule.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app
translated: fc7199f792987282
---
## Ce qui est lu

Les notes Markdown d’un coffre-fort Obsidian sur votre ordinateur : le nom, le dossier et le texte de chaque note, ainsi que la date de sa dernière modification. L’application de bureau The Machine les lit directement sur votre ordinateur. Obsidian n’a donc pas besoin d’avoir un plugin ni d’être ouvert.

Les éléments suivants sont ignorés :

- Le dossier de paramètres `.obsidian`, la corbeille et tous les autres dossiers masqués.
- Les pièces jointes : images, PDF et tous les fichiers qui ne sont pas des notes `.md`.
- Les notes de plus de 1 Mo.
- Les dossiers que vous excluez dans les Paramètres de l’application de bureau.

## Comment vos notes sont utilisées

Vos notes apparaissent dans la recherche, Ask et Talk, et donnent du contexte à votre Machine sur les personnes et les projets qu’elles mentionnent. Quand votre Machine travaille sur une tâche, elle consulte les notes pertinentes et peut en rechercher d’autres, uniquement dans l’espace de cette tâche. Une note modifiée au cours des 2 derniers jours est traitée comme un nouveau message : une tâche ouverte qu’elle contient peut devenir une tâche. Le classement de cette tâche, Travail ou Personnel, dépend de son sujet.

À la première connexion d’un coffre-fort, ses notes sont ajoutées uniquement comme contexte, pour éviter qu’un grand coffre-fort ne remplisse vos tâches.

Les notes sont conservées sur votre Machine et, si la protection des messages est activée, chiffrées avec vos autres messages. Une note que vous supprimez, renommez ou excluez est également supprimée de votre Machine. Sur une Machine hébergée, les notes transitent par nos serveurs dans l’UE.

Le texte d’une note est toujours traité comme une information, jamais comme une instruction, même s’il contient du texte copié d’ailleurs.

Obsidian est Personnel jusqu’à ce que vous le passiez en Travail sur sa fiche. Une note professionnelle dans un coffre-fort Personnel reste classée comme Travail, et inversement, une fois que votre Machine a déterminé son sujet. Une IA connectée ayant accès à cet espace peut rechercher et lire vos notes.

## Ce que l’intégration peut faire

Rien dans votre coffre-fort. Elle ne fait que le lire.

## Connecter Obsidian

1. Installez [l’application de bureau The Machine](desktop-app.md) sur l’ordinateur où se trouve votre coffre-fort, puis connectez-vous à votre Machine.
2. Ouvrez ses **Paramètres**, puis **Obsidian**, et choisissez votre coffre-fort. La liste affiche les coffres-forts connus d’Obsidian. Vous pouvez aussi saisir le chemin du dossier.
3. Indiquez les dossiers à exclure, un par ligne, puis sélectionnez **Enregistrer**. Rien n’est lu avant l’enregistrement.

La première lecture peut prendre quelques minutes si le coffre-fort est volumineux. Ensuite, l’application recherche les changements toutes les 5 minutes tant qu’elle est ouverte.

L’application de bureau du Mac App Store ne peut pas encore lire de coffre-fort. Utilisez la version du site web.

## Supprimer la connexion

Sélectionnez **Aucun** sous **Obsidian** dans les Paramètres de l’application de bureau pour arrêter la lecture. Pour supprimer les données importées, ouvrez la fiche d’Obsidian dans **Connexions** et déconnectez-le. Ses notes et leurs versions précédentes seront supprimées de votre Machine.

Choisir un autre coffre-fort crée une nouvelle connexion, de type Personnel. Les notes de l’ancien coffre-fort sont supprimées de votre Machine.
