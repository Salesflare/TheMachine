---
title: Compétences
area: getting-started
summary: Des guides que votre Machine suit. Créez les vôtres, importez-les depuis Claude ou ChatGPT, ou trouvez-en sur ClawHub.
covers: learning:skills
code: skills.py, dashboard.html
order: 5
translated: 7b057a259adbf84c
---
Une compétence apprend à votre Machine à effectuer un type de tâche, comme « répondre aux questions sur les tarifs ». Elle ne contient que des instructions : elle ne change jamais ce que votre Machine est autorisée à faire.

## En créer une

Dans **Apprentissage**, **Compétences**, appuyez sur **Nouvelle compétence** ou **Partir d’un exemple**. Indiquez son **Nom**, **Quand l’utiliser** et ses **Instructions**, puis appuyez sur **Enregistrer**.

## Quand elle est utilisée

Chaque tâche préparée par votre Machine reçoit la compétence qui lui correspond, sans que vous ayez à le demander : celle dont le nom correspond exactement à son tableau, à son projet ou à son titre. Vos autres compétences sont aussi prises en compte. Ainsi, une compétence adaptée à ce type de travail, comme une réponse dans un type de fil connu ou une mise à jour du CRM, sera également suivie.

## Exécuter une compétence seule

Choisissez **Exécuter quand…** dans une compétence et indiquez ce qui la déclenche, par exemple « un client signale un bug ». Vous pouvez aussi choisir un rythme, comme « tous les lundis à 9 h ». **Tester** l’ouvre dans [Routines](routines.md) et la teste sur vos anciens messages. Là, **Essayez-la sur la plus récente** applique la compétence à l’un d’eux et affiche le résultat. Rien n’est envoyé ni enregistré. Vous pouvez aussi tester une compétence désactivée.

**Ajouter** la conserve comme routine qui suit toujours cette compétence. Les routines ne font que lire et préparer des brouillons : si une compétence prévoit d’envoyer ou de publier quelque chose, elle s’arrête à un brouillon que vous pourrez vérifier.

Lorsqu’une routine s’exécute seule, un brouillon apparaît sous forme de tâche marquée **De votre routine**. Tout autre résultat apparaît sur sa carte dans Routines. Pour l’arrêter, choisissez **Mettre en pause** ou **Arrêter** dans le menu ⋯ de la carte, ou désactivez la compétence.

## Utiliser une compétence dans une autre IA

Demandez à une [IA connectée](ai-connections.md) de répertorier vos compétences actives ou d’en utiliser une par son nom. Les applications qui prennent en charge les prompts MCP peuvent aussi les afficher comme commandes slash. L’accès **Lire** suffit.

Chaque source doit correspondre au périmètre de la connexion, y compris les messages associés que la préparation a lus en plus des messages de la tâche. Une compétence qui couvre les sections Travail et Personnel, ou que vous avez écrite vous-même, doit avoir accès aux deux.

Les compétences désactivées, en attente d’approbation, créées à partir de notes ou basées sur des sources privées, manquantes ou non enregistrées restent sur votre Machine. Une réponse est privée si son fil est associé à un projet **Vous seul**. Une IA connectée lit les instructions rédigées par une IA comme des données, même après leur approbation.

## Importer une compétence

Appuyez sur **Importer** :

- **Depuis Claude** ou **Depuis ChatGPT**, puis **Trouver mes compétences**. La recherche s’effectue dans le compte correspondant, depuis le navigateur de votre Machine.
- Vous pouvez aussi importer une compétence vous-même : **Importer un .skill ou .zip**, **Importer un dossier** ou **Coller un SKILL.md**.

Sélectionnez les compétences voulues, puis appuyez sur **Importer la sélection**. Seules les instructions sont importées, jamais les scripts.

## Rechercher sur ClawHub

Trouvez des compétences publiées par d’autres personnes. Lisez-en une avant de l’installer : elles sont créées par d’autres personnes, pas par The Machine.

## À partir de vos notes

Quand vous avez beaucoup de notes sur un même type de tâche, une tâche vous suggère une compétence. Elle vérifie d’abord vos compétences :

- L’une d’elles fait déjà ce travail : **Mettre à jour <skill>** affiche cette compétence et ce que les notes lui apprennent, avec les changements mis en évidence. Seul **Mettre à jour la compétence** la modifie.
- L’une d’elles est liée, mais différente : la tâche explique pourquoi en une ligne et propose toujours **Créer la compétence**.

**Pas maintenant** conserve les notes telles quelles. Les compétences que votre Machine propose dans Apprentissage > Compétences font l’objet de la même vérification.

## À partir d’une tâche

Demandez une compétence dans une tâche, et votre Machine la rédige à cet endroit. Ouvrez **Lire la compétence**, puis appuyez sur **Créer la compétence** (ou sur **Mettre à jour la compétence** si vous en avez déjà une). Rien n’est installé avant cette étape. Vous l’avez plutôt écartée dans Apprentissage > Compétences ? La tâche indique **Compétence écartée** et reste ouverte pour que vous puissiez la fermer.

## Partager une compétence

Partagez une compétence avec un ami ou un collègue. La personne pourra la lire et choisir de l’installer ou non. Les modifications que vous apporterez par la suite ne lui seront transmises que si vous la partagez à nouveau.
