---
title: Compétences
area: settings
summary: Des modes d’emploi que votre Machine suit. Créez les vôtres, importez-en depuis Claude ou ChatGPT, ou trouvez-en sur ClawHub.
covers: settings:skills
code: skills.py, dashboard.html
order: 4
translated: 20150e81b7e700f7
---
Une compétence apprend à votre Machine à effectuer un type de tâche, comme « répondre aux questions sur les tarifs ». Elle contient uniquement des instructions : elle ne change jamais ce que votre Machine est autorisée à faire.

## En créer une

Dans **Paramètres**, **Compétences**, appuyez sur **Nouvelle compétence** ou **Partir d’un exemple**. Donnez-lui un **Nom**, indiquez **Quand l’utiliser** et ajoutez les **Instructions**, puis appuyez sur **Enregistrer**.

## Quand une compétence est utilisée

Chaque tâche que votre Machine prépare reçoit automatiquement la compétence qui lui correspond, sans que vous ayez à le demander : une compétence portant exactement le nom de son tableau, de son projet ou de son titre. Vos autres compétences sont affichées avec elle. Une compétence liée à ce type de travail, comme répondre dans un type de fil connu ou mettre à jour un CRM, est donc également suivie.

## Utiliser une compétence dans une autre IA

Demandez à une [IA connectée](ai-connections.md) de lister vos compétences actives ou d’en utiliser une par son nom. Les applications compatibles avec les invites MCP peuvent aussi les afficher sous forme de commandes slash. L’accès **Lire** suffit.

Chaque source doit relever du périmètre de la connexion, y compris les messages associés que la préparation a consultés en dehors des messages de la tâche elle-même. Une compétence qui couvre Travail et Personnel, ou que vous avez créée directement dans Paramètres, doit avoir accès aux deux.

Les compétences désactivées, en attente d’approbation, créées à partir de notes ou basées sur des sources privées, manquantes ou non enregistrées restent sur votre Machine. Une réponse est privée si son fil est associé à un projet **Vous seul**. Une IA connectée lit les instructions écrites par une IA comme des données, même après que vous les avez approuvées.

## Importer

Appuyez sur **Importer** :

- **Depuis Claude** ou **Depuis ChatGPT**, puis **Trouver mes compétences**. L’application recherche les compétences dans ce compte, depuis le navigateur de votre Machine.
- Vous pouvez aussi en importer vous-même : **Importer un .skill ou .zip**, **Importer un dossier** ou **Coller un SKILL.md**.

Sélectionnez les compétences souhaitées, puis appuyez sur **Importer la sélection**. Seules les instructions sont importées, jamais les scripts.

## Rechercher sur ClawHub

Trouvez des compétences publiées par d’autres personnes. Lisez-en une avant de l’installer : elles sont créées par d’autres personnes, pas par The Machine.

## À partir de vos notes

Quand plusieurs de vos notes portent sur un même type de tâche, une tâche vous suggère une compétence. Vos compétences sont vérifiées en premier :

- Une compétence fait déjà ce travail : **Mettre à jour <skill>** affiche cette compétence avec ce que les notes lui apprennent, et met les modifications en évidence. Seule l’option **Mettre à jour la compétence** la modifie.
- Une compétence est liée, mais différente : la tâche explique pourquoi en une ligne et propose quand même **Créer la compétence**.

**Pas maintenant** conserve les notes telles quelles. Les compétences que votre Machine vous propose dans Paramètres > Compétences sont vérifiées de la même façon.

## À partir d’une tâche

Demandez une compétence dans une tâche : votre Machine la rédige sur place. Ouvrez **Lire la compétence**, puis appuyez sur **Créer la compétence** (ou sur **Mettre à jour la compétence** si vous en avez déjà une). Rien n’est installé avant que vous le fassiez. Vous l’avez plutôt écartée dans Paramètres > Compétences ? La tâche indique **Compétence écartée** et reste ouverte jusqu’à ce que vous la fermiez.

## Partager une compétence

Partagez une compétence avec une amie ou un collègue. Cette personne la lit et choisit si elle souhaite l’installer. Les modifications ultérieures ne lui sont transmises que si vous la partagez à nouveau.
