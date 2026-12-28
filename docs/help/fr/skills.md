---
title: Compétences
area: getting-started
summary: Des guides que votre Machine suit. Créez les vôtres, importez-les depuis Claude ou ChatGPT, ou trouvez-en sur ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: abcea988767e59ea
---
Une compétence apprend à votre Machine à effectuer un type de tâche, comme « répondre aux questions sur les tarifs ». Elle ne contient que des instructions : elle ne change jamais ce que votre Machine est autorisée à faire.

## En créer une

Dans **Apprentissage**, **Compétences**, appuyez sur **Nouvelle compétence** ou **Partir d’un exemple**. Indiquez un **Nom**, **Quand l’utiliser** et les **Instructions**, puis appuyez sur **Enregistrer**.

## Quand elle est utilisée

Chaque tâche préparée par votre Machine reçoit la compétence qui lui correspond, sans que vous ayez à le demander : celle dont le nom correspond exactement à son tableau, à son projet ou à son titre. Vos autres compétences sont aussi prises en compte. Une compétence adaptée à ce type de travail, comme une réponse dans un type de fil de discussion connu ou une mise à jour CRM, sera donc également suivie.

## Lancer une compétence seule

Choisissez **Exécuter quand…** sur une compétence et indiquez ce qui déclenche son exécution, par exemple « un client signale un bug ». Vous pouvez aussi choisir une fréquence, comme « tous les lundis à 9 h ». **Tester** l’ouvre dans [Routines](routines.md) et la teste sur vos anciens messages. Là, **Essayer sur le cas le plus récent** applique la compétence à l’un d’eux et affiche le résultat. Rien n’est envoyé ni enregistré. Vous pouvez aussi tester une compétence désactivée.

**Ajouter** la conserve comme routine qui suit toujours cette compétence. Les routines ne font que lire et préparer des brouillons : si une compétence prévoit d’envoyer ou de publier quelque chose, elle s’arrête à un brouillon.

Lorsqu’une routine s’exécute seule, le brouillon apparaît sous forme de tâche marquée **De votre routine**. Tout autre résultat figure sur sa carte dans Routines. Pour l’arrêter, choisissez **Mettre en pause** ou **Arrêter** dans le menu ⋯ de la carte, ou désactivez la compétence. Après deux échecs, la routine attend que la compétence soit de nouveau disponible. La réactiver met fin à cette attente. Une routine mise en pause le reste.

## Utiliser une compétence dans une autre IA

Demandez à une [IA connectée](ai-connections.md) de lister vos compétences actives ou d’en utiliser une par son nom. Les applications compatibles avec les prompts MCP peuvent aussi les afficher sous forme de commandes slash. L’accès **Lire** suffit.

Chaque source doit respecter le périmètre de la connexion, y compris les messages associés que l’assistante a lus pendant la préparation, au-delà des messages propres à la tâche. Une compétence qui couvre à la fois le travail et la vie personnelle, ou que vous avez écrite vous-même, nécessite l’accès aux deux.

Les compétences désactivées, en attente d’approbation, créées à partir de notes ou fondées sur des sources privées, manquantes ou non enregistrées restent sur votre Machine. Une réponse est privée si son fil de discussion est associé à un projet **Vous seul**. Une IA connectée traite les instructions rédigées par une IA comme des données, même après que vous les avez approuvées.

## Importer

Appuyez sur **Importer** :

- **Depuis Claude** ou **Depuis ChatGPT**, puis **Trouver mes compétences**. L’application recherche les compétences dans ce compte, depuis le navigateur de votre Machine.
- Vous pouvez aussi en importer une vous-même : **Importer un .skill ou .zip**, **Importer un dossier** ou **Coller un SKILL.md**.

Sélectionnez celles que vous voulez, puis appuyez sur **Importer la sélection**. Seules les instructions sont importées, jamais les scripts.

## Rechercher sur ClawHub

Recherchez les compétences publiées par d’autres personnes. Lisez-en une avant de l’installer : elles sont créées par d’autres personnes, pas par The Machine. Sans OpenClaw, seules les instructions d’une compétence sont importées, jamais ses scripts. Elle rejoint vos compétences, où vous pouvez la modifier.

## Quand une compétence attend votre accord

Une ligne en haut de **Tâches** vous l’indique : votre Machine a écrit une compétence, quelqu’un en a partagé une ou l’une des vôtres a été mise à jour. Si plusieurs compétences sont en attente, la ligne en indique le nombre et donne le nom de la première.

**Lire** l’ouvre directement : vous pouvez voir son objectif, sa provenance et ses instructions. **Vérifier** affiche les différences entre la version précédente et la nouvelle. Activez-la avec **Approuver**, **Installer** ou **Mettre à jour la compétence**, ou refusez-la avec **Écarter** ou **Refuser**. La ligne disparaît ensuite. Rien ne change avant que vous preniez une décision. Les mêmes compétences apparaissent aussi en haut de **Apprentissage**, **Compétences**.

## À partir de vos notes

Lorsque plusieurs de vos notes portent sur un même type de tâche, une tâche suggère une compétence. Elle vérifie d’abord vos compétences :

- L’une d’elles fait déjà ce travail : **Mettre à jour <skill>** affiche cette compétence avec les éléments tirés des notes et met en évidence les changements. Seule l’action **Mettre à jour la compétence** la modifie.
- L’une d’elles est liée, mais concerne autre chose : la tâche vous l’explique en une ligne et propose quand même **Créer la compétence**.

**Pas maintenant** conserve les notes telles quelles. Les compétences proposées par votre Machine dans Apprentissage > Compétences font l’objet de la même vérification.

## À partir d’une tâche

Demandez une compétence dans une tâche et votre Machine l’écrira directement dedans. Ouvrez **Lire la compétence**, puis appuyez sur **Créer la compétence** (ou sur **Mettre à jour la compétence** si vous en avez déjà une). Rien n’est installé avant cette étape. La tâche est ensuite marquée comme terminée, sauf si un autre élément est encore en attente, comme une réponse à envoyer : elle reste alors ouverte.

Vous l’avez plutôt écartée dans Apprentissage > Compétences ? La tâche affiche **Compétence écartée** et reste ouverte jusqu’à ce que vous la fermiez.

## Partager une compétence

Partagez une compétence avec un ami ou un collègue. Il pourra la lire et décider de l’installer ou non. Les modifications ultérieures ne lui parviendront que si vous la partagez de nouveau.
