---
title: ChatGPT
area: connections
summary: Connectez-vous avec ChatGPT pour utiliser votre Machine avec votre forfait ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a844a614bc968985
---
## À quoi ça sert

Connectez-vous avec ChatGPT pour que votre Machine puisse lire et rédiger avec ChatGPT, dans le cadre de votre propre forfait. Nous n’entraînons pas de modèles d’IA : les requêtes sont envoyées directement à OpenAI, sous votre compte et selon ses conditions.

## Se connecter

Sur une Machine hébergée, appuyez sur **Se connecter avec ChatGPT** sur la page de configuration.

Vous êtes déconnecté·e par la suite ? Appuyez sur **Se reconnecter** en haut de Tâches, ou dans l’e-mail ou le message Telegram correspondant. Tout se passe dans une seule fenêtre : appuyez sur **Copier le code et ouvrir OpenAI**, collez le code sur la page qui s’ouvre, puis revenez ici. Votre Machine pose alors une courte question à ChatGPT et vous indique si la connexion fonctionne. Si le code expire, appuyez sur **Obtenir un nouveau code**. Votre ancienne connexion reste active jusqu’à l’approbation de la nouvelle.

Si vous avez choisi l’IA incluse, elle continue de s’en charger. Appuyez sur **Utiliser votre ChatGPT** pour changer.

La première fois :

**Étape 1.** Ouvrez les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). Tout en bas, activez « Autoriser la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word ». Si l’option est déjà activée, passez à l’étape 2. Vous ne la voyez pas ? Vous utilisez une offre professionnelle : voir ci-dessous.

**Étape 2.** Appuyez sur **Copier le code et ouvrir OpenAI**, puis collez le code sur la page qui s’ouvre. Si OpenAI refuse le code par la suite, la section **OpenAI refuse le code ?** vous indique les mêmes options. Vous préférez ne pas utiliser ChatGPT ? Appuyez sur **Utiliser autre chose**.

Vous attendez toujours après environ une minute ? Vérifiez à nouveau l’option dans les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). Si le code expire, appuyez sur **Nouveau code**.

Si la page propose **Utiliser l’IA incluse**, appuyez dessus pour commencer sans vous connecter. L’IA incluse fonctionne avec Microsoft Azure OpenAI. Les requêtes peuvent également être traitées en dehors de l’UE. Le code reste accessible sous **Connecter également ChatGPT** : approuvez-le pour que ChatGPT prenne le relais. S’il expire, l’IA incluse continue de fonctionner et vous pouvez obtenir un nouveau code.

Sur votre propre ordinateur, appuyez sur **Continuer avec ChatGPT** sous **Paramètres**, **Modèle**. Si votre Machine fonctionne avec OpenClaw, exécutez `openclaw models auth login` dans un terminal.

## Offres professionnelles

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail détermine si les membres peuvent se connecter avec un code. Tant que cette option n’est pas autorisée, la page d’OpenAI vous demande de contacter l’admin de votre espace de travail et le code sur la page de configuration expire.

Le propriétaire ou l’admin de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, Autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Repérez « Codex Local » (dans certains espaces de travail, « Codex et Work Local »).
3. Activez « Autoriser les membres à utiliser Codex en local » (ou « Autoriser les membres à utiliser Codex et Work en local ») et « Activer l’authentification par code d’appareil pour Codex CLI ».

Saisissez ensuite le code, ou appuyez sur **Nouveau code** s’il a expiré. Vous n’êtes pas admin ? Envoyez-lui ces étapes. En attendant, **Utiliser l’IA incluse** vous permet de commencer sans vous connecter, si cette option est proposée sur votre page de configuration.

## Limites d’utilisation

Un forfait ChatGPT comporte une limite de 5 heures et une limite hebdomadaire. **Paramètres**, **Modèle** indique la part utilisée pour chacune et la date de réinitialisation. Le travail en arrière-plan se met en pause bien avant d’atteindre une limite, pour vous laisser de la marge pour vos propres chats. Lorsque vous atteignez une limite, le haut du tableau de bord indique quand elle sera réinitialisée. Voir [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Apprentissage**, **Compétences**, appuyez sur **Importer**, choisissez **Depuis ChatGPT**, puis appuyez sur **Trouver mes compétences**. Seules les instructions sont importées. Voir [Compétences](skills.md).

## Supprimer la connexion

Choisissez un autre modèle sur la page de configuration (ou, sur votre propre ordinateur, connectez-vous à un autre fournisseur de la même manière). Pour révoquer l’accès côté OpenAI, déconnectez-vous de la session dans les paramètres de sécurité de ChatGPT.
