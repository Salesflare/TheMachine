---
title: Compétences
area: getting-started
summary: Des guides que votre Machine suit. Rédigez les vôtres, importez-en depuis Claude ou ChatGPT, ou trouvez-en sur ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: d166c1f34fb0baf5
---
Une compétence apprend à votre Machine à effectuer un type de tâche, comme « répondre aux questions sur les tarifs ». Elle ne contient que des instructions : elle ne change jamais ce que votre Machine est autorisée à faire.

## En rédiger une

Dans **Apprentissage**, **Compétences**, appuyez sur **Nouvelle compétence** ou **Partir d’un exemple**. Donnez-lui un **Nom**, indiquez **Quand l’utiliser** et rédigez les **Instructions**, puis appuyez sur **Enregistrer**.

## Quand elle est utilisée

Chaque tâche que votre Machine prépare reçoit la compétence qui lui correspond, sans que vous ayez à le demander : une compétence portant exactement le nom de son tableau, de son projet ou de son titre. Les autres compétences sont aussi prises en compte. Ainsi, une compétence adaptée à ce type de travail, comme une réponse dans un type de fil de discussion connu ou une mise à jour du CRM, sera également suivie.

## Lancer une compétence seule

Choisissez **Exécuter quand…** sur une compétence et indiquez ce qui la déclenche, par exemple « un client signale un bug ». Vous pouvez aussi définir une fréquence, comme « tous les lundis à 9 h ». **Tester** l’ouvre dans [Routines](routines.md) et la teste sur vos anciens messages. Vous pouvez alors choisir **Essayez-la sur la plus récente** pour appliquer la compétence à l’un d’eux et voir le résultat. Rien n’est envoyé ni enregistré. Vous pouvez aussi tester une compétence désactivée.

**Ajouter** en fait une routine qui suit toujours cette compétence. Les routines ne font que lire et préparer des brouillons : si une compétence prévoit d’envoyer ou de publier quelque chose, elle s’arrête à un brouillon que vous pourrez vérifier.

Après une exécution automatique, un brouillon apparaît sous forme de tâche, avec la mention **De votre routine**. Tout autre résultat se trouve sur la carte correspondante dans Routines. Pour l’arrêter, choisissez **Mettre en pause** ou **Arrêter** dans le menu ⋯ de la carte, ou désactivez la compétence. Après deux échecs, la routine se met en attente de la compétence. La réactiver met fin à cette attente. Une routine que vous avez mise en pause reste en pause.

## Utiliser une compétence dans une autre IA

Demandez à une [IA connectée](ai-connections.md) de répertorier vos compétences actives ou d’en utiliser une par son nom. Les applications compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. L’accès **Lire** suffit.

Chaque source doit être accessible via la connexion, y compris les messages associés que la préparation a consultés en dehors des messages de la tâche. Une compétence qui couvre Travail et Personnel, ou que vous avez rédigée vous-même, nécessite l’accès aux deux.

Les compétences désactivées, en attente d’approbation, créées à partir de notes ou reposant sur des sources privées, manquantes ou non enregistrées restent sur votre Machine. Une réponse est privée si son fil de discussion est associé à un projet **Vous seul**. Une IA connectée traite les instructions rédigées par l’IA comme des données, même après leur approbation.

## Importer

Appuyez sur **Importer** :

- **Depuis Claude** ou **Depuis ChatGPT**, puis **Trouver mes compétences**. La recherche s’effectue dans ce compte, depuis le navigateur de votre Machine.
- Vous pouvez aussi importer vous-même une compétence : **Importer un .skill ou .zip**, **Importer un dossier** ou **Coller un SKILL.md**.

Sélectionnez les compétences voulues, puis appuyez sur **Importer la sélection**. Seules les instructions sont importées, jamais les scripts.

## Rechercher sur ClawHub

Trouvez des compétences publiées par d’autres personnes. Lisez-en une avant de l’installer : elles sont créées par d’autres personnes, pas par The Machine.

## Quand une compétence attend votre accord

Un message en haut de **Tâches** vous indique qu’une compétence a été rédigée par votre Machine, partagée par quelqu’un ou mise à jour. S’il y en a plusieurs, le message indique leur nombre et nomme la première.

**Lire** l’ouvre directement : vous pouvez voir son utilité, sa provenance et ses instructions. **Vérifier** affiche les versions avant et après une mise à jour. Activez-la avec **Approuver**, **Installer** ou **Mettre à jour la compétence**, ou refusez-la avec **Écarter** ou **Refuser**. Le message disparaît ensuite. Rien ne change tant que vous n’avez pas pris de décision. Les mêmes compétences vous attendent en haut de **Apprentissage**, **Compétences**.

## À partir de vos notes

Si beaucoup de vos notes portent sur un même type de tâche, une tâche vous suggère une compétence. Elle vérifie d’abord vos compétences :

- L’une d’elles fait déjà ce travail : **Mettre à jour <skill>** affiche cette compétence avec les éléments que les notes apportent, en mettant les changements en évidence. Seul **Mettre à jour la compétence** la modifie.
- Une compétence est liée, mais différente : la tâche vous l’indique en une ligne et propose quand même **Créer la compétence**.

**Pas maintenant** conserve les notes telles quelles. Les compétences proposées par votre Machine dans Apprentissage > Compétences sont soumises à la même vérification.

## À partir d’une tâche

Demandez une compétence dans une tâche et votre Machine la rédige directement. Ouvrez **Lire la compétence**, puis appuyez sur **Créer la compétence** (ou sur **Mettre à jour la compétence** si vous en avez déjà une). Rien n’est installé avant cette étape. Vous l’avez plutôt écartée dans Apprentissage > Compétences ? La tâche affiche **Compétence écartée** et reste ouverte jusqu’à ce que vous la fermiez.

## Partager une compétence

Partagez une compétence avec un ami ou un collègue. Cette personne peut la lire et choisir de l’installer ou non. Les modifications ultérieures ne lui parviendront que si vous la partagez à nouveau.
