---
title: Compétences
area: getting-started
summary: Des guides que votre Machine suit. Créez les vôtres, importez-les depuis Claude ou ChatGPT, ou trouvez-en sur ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: 664eb2f74e585a9b
---
Une compétence apprend à votre Machine à effectuer un type de tâche, par exemple « répondre aux questions sur les tarifs ». Elle ne contient que des instructions : elle ne change jamais ce que votre Machine est autorisée à faire.

## En créer une

Dans **Apprentissage**, **Compétences**, appuyez sur **Nouvelle compétence** ou **Partir d’un exemple**. Indiquez un **Nom**, **Quand l’utiliser** et les **Instructions**, puis appuyez sur **Enregistrer**.

## Quand une compétence est utilisée

Chaque tâche que votre Machine prépare reçoit automatiquement la compétence qui lui convient, sans que vous le demandiez : celle qui porte exactement le nom de son tableau, de son projet ou de son titre. Les autres compétences apparaissent aussi à côté. Votre Machine suit donc également celles qui concernent ce type de travail, comme répondre dans un type de fil de discussion connu ou mettre à jour un CRM.

## Exécuter une compétence seule

Définissez **Exécuter quand…** pour une compétence et indiquez ce qui la déclenche, par exemple « un client signale un bug ». Vous pouvez aussi choisir une fréquence, comme « tous les lundis à 9 h ». **Tester** ouvre la compétence dans [Routines](routines.md) et la teste à partir de vos anciens messages. Là, **Essayez-la sur la plus récente** applique la compétence à l’un d’eux et vous montre le résultat. Rien n’est envoyé ni enregistré. Vous pouvez aussi tester une compétence désactivée.

**Ajouter** en fait une routine qui suit toujours cette compétence. Les routines ne font que lire et préparer des brouillons. Si une compétence prévoit un envoi ou une publication, elle s’arrête à un brouillon que vous pourrez envoyer.

Lorsqu’une routine s’exécute seule, le brouillon apparaît sous forme de tâche marquée **Issue de votre routine**. Tout autre résultat apparaît sur sa carte dans Routines. Pour l’arrêter, choisissez **Mettre en pause** ou **Arrêter** dans le menu ⋯ de la carte, ou désactivez la compétence. Après deux échecs, la routine se met en attente de la compétence. La réactiver met fin à cette attente. Une routine mise en pause reste en pause.

## Utiliser une compétence avec une autre IA

Demandez à une [IA connectée](ai-connections.md) de répertorier vos compétences actives ou d’en utiliser une par son nom. Les applications compatibles avec les invites MCP peuvent aussi les afficher sous forme de commandes slash. L’accès **Lire** suffit.

Chaque source doit relever du périmètre de la connexion, y compris les messages associés consultés pendant la préparation au-delà des messages de la tâche elle-même. Une compétence qui couvre Travail et Personnel, ou que vous avez écrite vous-même, nécessite l’accès aux deux.

Les compétences désactivées, en attente d’approbation, créées à partir de notes ou fondées sur des sources privées, manquantes ou non enregistrées restent sur votre Machine. Une réponse est privée si son fil de discussion est associé à un projet **Vous seul**. Une IA connectée lit les instructions rédigées par une IA comme des données, même après votre approbation.

## Importer

Appuyez sur **Importer** :

- **Depuis Claude** ou **Depuis ChatGPT**, puis **Trouver mes compétences**. La recherche se fait dans ce compte, dans le navigateur de votre Machine.
- Ou importez vous-même une compétence : **Importer un .skill ou .zip**, **Importer un dossier** ou **Coller un SKILL.md**.

Sélectionnez les compétences voulues, puis appuyez sur **Importer la sélection**. Seules les instructions sont importées, jamais les scripts.

## Rechercher sur ClawHub

Trouvez des compétences publiées par d’autres personnes. Lisez-en une avant de l’installer : elles sont créées par d’autres personnes, pas par The Machine.

## À partir de vos notes

Quand beaucoup de vos notes portent sur un même type de tâche, une tâche vous suggère une compétence. Elle vérifie d’abord vos compétences :

- L’une d’elles fait déjà ce travail : **Mettre à jour <skill>** affiche la compétence et ce que les notes lui apprennent, avec les modifications mises en évidence. Seule l’action **Mettre à jour la compétence** la modifie.
- L’une d’elles est liée, mais différente : la tâche explique pourquoi en une ligne et propose quand même **Créer la compétence**.

**Pas maintenant** conserve les notes telles quelles. Les compétences proposées par votre Machine dans Apprentissage > Compétences font l’objet de la même vérification.

## À partir d’une tâche

Demandez une compétence dans une tâche, et votre Machine la rédige directement dedans. Ouvrez **Lire la compétence**, puis appuyez sur **Créer la compétence** (ou **Mettre à jour la compétence** pour une compétence existante). Rien n’est installé avant votre action. Vous l’avez plutôt écartée dans Apprentissage > Compétences ? La tâche indique **Compétence écartée** et reste ouverte jusqu’à ce que vous la fermiez.

## Partager une compétence

Partagez une compétence avec un ami ou un collègue. La personne pourra la lire et décider si elle veut l’installer. Les modifications ultérieures ne lui seront accessibles que si vous la partagez à nouveau.
