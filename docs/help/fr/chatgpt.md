---
title: ChatGPT
area: connections
summary: Connectez-vous avec ChatGPT pour utiliser votre Machine avec votre forfait ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 4fcf2949e0d3a5d2
---
## À quoi ça sert

Connectez-vous avec ChatGPT pour que votre Machine lise et rédige avec ChatGPT, avec votre propre forfait. Nous n’entraînons pas de modèles d’IA : les requêtes sont envoyées directement à OpenAI, avec votre compte et selon leurs conditions.

## Se connecter

Sur une Machine hébergée, cliquez sur **Se connecter avec ChatGPT** sur la page de configuration. Vous vous êtes déconnecté depuis ? Cliquez sur **Reconnecter ChatGPT**.

**Étape 1.** Ouvrez les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). En bas de la page, activez **Autoriser la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word**. Si l’option est déjà activée, passez à l’étape 2. Vous ne la trouvez pas ? Vous utilisez un forfait professionnel : consultez la section ci-dessous.

**Étape 2.** Cliquez sur **Copier le code et ouvrir OpenAI**, puis collez le code sur la page qui s’ouvre. Vous préférez ne pas utiliser ChatGPT ? Cliquez sur **Utiliser un autre service**.

Vous attendez toujours après environ une minute ? Vérifiez à nouveau l’option dans les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). Si le code expire, cliquez sur **Nouveau code**.

Si la page propose **Utiliser l’IA incluse**, cliquez dessus pour commencer sans vous connecter. L’IA incluse fonctionne sur Microsoft Azure OpenAI. Les requêtes peuvent aussi être traitées hors de l’UE. Le code reste accessible sous **Connecter aussi ChatGPT** : approuvez-le pour que ChatGPT prenne le relais. Si le code expire, l’IA incluse continue de fonctionner et vous pouvez en générer un nouveau.

Sur votre propre ordinateur, exécutez `openclaw models auth login` dans un terminal.

## Forfaits professionnels

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail détermine si les membres peuvent se connecter avec un code. Tant que cette option n’est pas activée, la page d’OpenAI vous demande de contacter l’administrateur de votre espace de travail, et le code sur votre page de configuration expire.

Le propriétaire ou l’administrateur de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, Autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Trouvez **Codex Local** (dans certains espaces de travail, **Codex and Work Local**).
3. Activez **Autoriser les membres à utiliser Codex en local** (ou **Autoriser les membres à utiliser Codex et Work en local**) et **Activer l’authentification par code d’appareil pour Codex CLI**.

Saisissez ensuite le code ou cliquez sur **Nouveau code** s’il a expiré. Vous n’êtes pas administrateur ? Transmettez ces étapes à la personne concernée. En attendant, **Utiliser l’IA incluse** vous permet de commencer sans vous connecter, si cette option est proposée sur votre page de configuration.

## Limites d’utilisation

Un forfait ChatGPT comporte une limite de 5 heures et une limite hebdomadaire. Dans **Paramètres**, **Modèle** indique quelle part de chaque limite a été utilisée et quand elle est réinitialisée. Les tâches en arrière-plan s’interrompent bien avant d’atteindre une limite, pour vous laisser de la marge pour vos propres chats. Lorsqu’une limite est atteinte, le haut du tableau de bord indique quand elle sera réinitialisée. Consultez [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Apprentissage**, **Compétences**, cliquez sur **Importer**, choisissez **Depuis ChatGPT**, puis cliquez sur **Trouver mes compétences**. Seules les instructions sont importées. Consultez [Compétences](skills.md).

## Supprimer la connexion

Choisissez un autre modèle sur votre page de configuration (ou, sur votre propre ordinateur, connectez-vous à un autre fournisseur de la même façon). Pour révoquer l’accès depuis OpenAI, déconnectez la session dans vos paramètres de sécurité ChatGPT.
