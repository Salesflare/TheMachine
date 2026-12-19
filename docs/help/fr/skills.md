---
title: Compétences
area: getting-started
summary: Des guides que votre Machine suit. Rédigez les vôtres, importez-en depuis Claude ou ChatGPT, ou trouvez-en sur ClawHub.
covers: learning:skills
code: skills.py, dashboard.html
order: 5
translated: aa49a6397bc05fb4
---
Une compétence apprend à votre Machine à effectuer un type de tâche, comme « répondre aux questions sur les tarifs ». Elle ne contient que des instructions : elle ne change jamais ce que votre Machine est autorisée à faire.

## En rédiger une

Dans **Apprentissage**, **Compétences**, appuyez sur **Nouvelle compétence** ou **Partir d’un exemple**. Donnez-lui un **Nom**, indiquez **Quand l’utiliser** et rédigez les **Instructions**, puis appuyez sur **Enregistrer**.

## Quand elle est utilisée

Chaque tâche que votre Machine prépare reçoit automatiquement la compétence qui lui convient : celle dont le nom correspond exactement à son tableau, à son projet ou à son titre. Vos autres compétences sont également prises en compte. Ainsi, une compétence adaptée à ce type de travail, comme répondre à un certain type de fil de discussion ou mettre à jour un CRM, sera elle aussi suivie.

## Lancer une compétence seule

Choisissez **Exécuter quand…** sur une compétence, puis indiquez ce qui la déclenche, par exemple « un client signale un bug ». Vous pouvez aussi définir une fréquence, comme « tous les lundis à 9 h ». **Tester** l’ouvre dans [Routines](routines.md) et la teste sur vos anciens messages. Là, **Essayez-la sur la plus récente** applique la compétence à l’un d’eux et affiche le résultat. Rien n’est envoyé ni enregistré. Vous pouvez aussi tester une compétence désactivée.

**Ajouter** la conserve comme routine qui suit toujours cette compétence. Les routines ne font que lire et préparer des brouillons : si une compétence prévoit d’envoyer ou de publier quelque chose, elle s’arrête à un brouillon que vous pourrez vérifier.

Quand elle s’exécute seule, un brouillon apparaît sous forme de tâche marquée **Depuis votre routine**. Tout autre résultat figure sur sa fiche dans Routines. Pour l’arrêter, choisissez **Mettre en pause** ou **Arrêter** dans le menu ⋯ de la fiche, ou désactivez la compétence. Après deux échecs, la routine attend que la compétence soit prête. Sa réactivation met fin à cette attente. Une routine mise en pause reste en pause.

## Utiliser une compétence dans une autre IA

Demandez à une [IA connectée](ai-connections.md) de lister vos compétences actives ou d’en utiliser une par son nom. Les apps compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. L’accès **Lire** suffit.

Chaque source doit relever du périmètre de la connexion, y compris les messages associés que la préparation a lus au-delà de ceux de la tâche. Une compétence qui couvre Travail et Personnel, ou que vous avez rédigée vous-même, nécessite l’accès aux deux.

Les compétences désactivées, en attente d’approbation, créées à partir de notes ou basées sur des sources privées, manquantes ou non enregistrées restent sur votre Machine. Une réponse est privée si son fil de discussion est lié à un projet **Vous seul**. Une IA connectée considère les instructions rédigées par une IA comme des données, même après leur approbation.

## Importer

Appuyez sur **Importer** :

- Choisissez **Depuis Claude** ou **Depuis ChatGPT**, puis **Trouver mes compétences**. L’app recherche vos compétences dans ce compte, depuis le navigateur de votre Machine.
- Vous pouvez aussi en ajouter une vous-même : **Importer un .skill ou .zip**, **Importer un dossier** ou **Coller un SKILL.md**.

Sélectionnez celles que vous voulez, puis appuyez sur **Importer la sélection**. Seules les instructions sont importées, jamais les scripts.

## Rechercher sur ClawHub

Trouvez des compétences publiées par d’autres personnes. Lisez-en une avant de l’installer : elles sont créées par d’autres personnes, pas par The Machine.

## À partir de vos notes

Quand beaucoup de vos notes portent sur un même type de tâche, une tâche vous suggère une compétence. Elle vérifie d’abord vos compétences :

- Si l’une d’elles fait déjà ce travail, **Mettre à jour <skill>** affiche cette compétence avec les éléments appris grâce aux notes, et met en évidence les changements. Seule l’action **Mettre à jour la compétence** la modifie.
- Si une compétence est liée, mais distincte, la tâche l’explique en une phrase et propose quand même **Créer la compétence**.

**Pas maintenant** laisse vos notes telles quelles. Les compétences que votre Machine vous suggère dans Apprentissage > Compétences font l’objet de la même vérification.

## À partir d’une tâche

Demandez une compétence dans une tâche, et votre Machine la rédige directement. Ouvrez **Lire la compétence**, puis appuyez sur **Créer la compétence** (ou sur **Mettre à jour la compétence** si vous en avez déjà une). Rien n’est installé avant cela. Vous l’avez plutôt écartée dans Apprentissage > Compétences ? La tâche indique **Compétence écartée** et reste ouverte jusqu’à ce que vous la fermiez.

## Partager une compétence

Partagez une compétence avec un ami ou un collègue. Il pourra la lire et décider s’il veut l’installer. Les modifications ultérieures ne lui seront accessibles que si vous la partagez à nouveau.
