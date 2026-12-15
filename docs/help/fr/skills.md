---
title: Compétences
area: settings
summary: Des guides que votre Machine suit. Créez les vôtres, importez-en depuis Claude ou ChatGPT, ou trouvez-en sur ClawHub.
covers: settings:skills
code: skills.py, dashboard.html
order: 4
translated: 4c609a7b052d0a1f
---
Une compétence apprend à votre Machine à effectuer un type de tâche, par exemple « répondre aux questions sur les tarifs ». Elle ne contient que des instructions : elle ne change jamais ce que votre Machine est autorisée à faire.

## En créer une

Dans **Paramètres**, **Compétences**, appuyez sur **Nouvelle compétence** ou **Partir d’un exemple**. Donnez-lui un **Nom**, précisez **Quand l’utiliser** et ajoutez les **Instructions**, puis appuyez sur **Enregistrer**.

## Quand une compétence est utilisée

Chaque tâche que votre Machine prépare reçoit la compétence qui lui convient, sans que vous ayez à le demander : celle dont le nom correspond à son tableau, à son projet ou à son titre, dans son intégralité. Vos autres compétences sont aussi prises en compte. Ainsi, une compétence adaptée à ce type de travail, par exemple pour répondre dans un type de fil de discussion connu ou mettre à jour un CRM, sera également suivie.

## Lancer une compétence seule

Choisissez **Exécuter quand…** sur une compétence et indiquez ce qui déclenche son exécution, par exemple « un client signale un bug ». Vous pouvez aussi définir une fréquence, par exemple « tous les lundis à 9 h ». **Tester** l’ouvre dans [Routines](routines.md) et la teste sur vos anciens messages. Là, **Essayez-la sur la plus récente** applique la compétence à l’un d’eux et affiche le résultat. Rien n’est envoyé ni enregistré. Vous pouvez aussi tester une compétence désactivée.

**Ajouter** l’enregistre comme une routine qui suit toujours cette compétence. Les routines ne font que lire et préparer des brouillons : si une compétence prévoit d’envoyer ou de publier quelque chose, elle s’arrête à un brouillon que vous pourrez vérifier.

Après son exécution autonome, un brouillon apparaît sous forme de tâche marquée **De votre routine**. Tout autre résultat apparaît sur sa fiche, dans Routines. Pour arrêter son exécution, choisissez **Mettre en pause** ou **Arrêter** dans le menu ⋯ de la fiche, ou désactivez la compétence.

## Utiliser une compétence dans une autre IA

Demandez à une [IA connectée](ai-connections.md) de lister vos compétences actives ou d’en utiliser une par son nom. Les applications compatibles avec les invites MCP peuvent aussi les afficher sous forme de commandes slash. L’accès **Lire** suffit.

Toutes les sources doivent relever du périmètre de la connexion, y compris les messages associés que la préparation a lus en dehors des messages propres à la tâche. Une compétence qui couvre Travail et Personnel, ou que vous avez écrite directement dans Paramètres, nécessite l’accès aux deux.

Les compétences désactivées, en attente d’approbation, créées à partir de notes ou basées sur des sources privées, manquantes ou non enregistrées restent sur votre Machine. Une réponse est privée si son fil de discussion est lié à un projet **Vous seul**. Une IA connectée lit les instructions rédigées par l’IA comme des données, même après leur approbation.

## Importer

Appuyez sur **Importer** :

- **Depuis Claude** ou **Depuis ChatGPT**, puis **Trouver mes compétences**. La recherche s’effectue dans le compte concerné, depuis le navigateur de votre Machine.
- Vous pouvez aussi importer vous-même une compétence : **Importer un .skill ou .zip**, **Importer un dossier** ou **Coller un SKILL.md**.

Sélectionnez les compétences voulues, puis appuyez sur **Importer la sélection**. Seules les instructions sont importées, jamais les scripts.

## Rechercher sur ClawHub

Trouvez des compétences publiées par d’autres personnes. Lisez-en une avant de l’installer : elles sont créées par d’autres personnes, pas par The Machine.

## À partir de vos notes

Quand beaucoup de vos notes concernent un même type de tâche, une tâche vous suggère une compétence. Elle vérifie d’abord vos compétences :

- L’une d’elles fait déjà ce travail : **Mettre à jour <skill>** affiche cette compétence et les enseignements tirés des notes, avec les changements mis en évidence. Seul **Mettre à jour la compétence** la modifie.
- L’une d’elles est liée, mais différente : la tâche vous explique en une ligne comment, et vous propose quand même **Créer la compétence**.

**Pas maintenant** conserve les notes telles quelles. Les compétences que votre Machine vous propose dans Paramètres > Compétences font l’objet de la même vérification.

## À partir d’une tâche

Demandez une compétence dans une tâche, et votre Machine la rédige à cet endroit. Ouvrez **Lire la compétence**, puis appuyez sur **Créer la compétence** (ou sur **Mettre à jour la compétence** si vous en avez déjà une). Rien n’est installé avant cette étape. Vous l’avez plutôt écartée dans Paramètres > Compétences ? La tâche affiche **Compétence écartée** et reste ouverte jusqu’à ce que vous la fermiez.

## Partager une compétence

Partagez une compétence avec un ami ou un collègue. Il pourra la lire et décider s’il veut l’installer. Les modifications ultérieures ne lui seront transmises que si vous la partagez à nouveau.
