---
title: ChatGPT
area: connections
summary: Connectez-vous avec ChatGPT pour utiliser votre Machine avec votre forfait ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a56db07b587304f6
---
## À quoi ça sert

Connectez-vous avec ChatGPT pour que votre Machine lise et rédige avec lui, avec votre propre forfait ChatGPT. Nous n’entraînons pas de modèles d’IA : les requêtes sont envoyées directement à OpenAI, avec votre compte et selon leurs conditions.

## Se connecter

Sur une Machine hébergée, cliquez sur **Se connecter avec ChatGPT** dans la page de configuration. Vous vous êtes déconnecté depuis ? Cliquez sur **Reconnecter ChatGPT**.

**Étape 1.** Ouvrez les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). En bas de la page, activez « Autoriser la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word ». Si l’option est déjà activée, passez à l’étape 2. Vous ne la voyez pas ? Vous utilisez un forfait professionnel. Consultez la section ci-dessous.

**Étape 2.** Cliquez sur **Copier le code et ouvrir OpenAI**, puis collez le code sur la page qui s’ouvre. Vous préférez ne pas utiliser ChatGPT ? Cliquez sur **Utiliser un autre service**.

Vous attendez toujours après environ une minute ? Vérifiez à nouveau l’interrupteur dans les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). Si le code expire, cliquez sur **Nouveau code**.

Si la page propose **Utiliser l’IA incluse**, cliquez dessus pour commencer sans vous connecter. L’IA incluse fonctionne sur Microsoft Azure OpenAI dans l’UE. Le code reste disponible sous **Connecter aussi ChatGPT** : approuvez-le et ChatGPT prend le relais. S’il expire, l’IA incluse continue de fonctionner et vous pouvez générer un nouveau code.

Sur votre propre ordinateur, exécutez `openclaw models auth login` dans un terminal.

## Forfaits professionnels

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail détermine si ses membres peuvent se connecter avec un code. Tant que cette option n’est pas autorisée, la page d’OpenAI vous demande de contacter l’administrateur de votre espace de travail et le code de votre page de configuration expire.

Le propriétaire ou l’administrateur de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, Autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Trouvez « Codex Local » (dans certains espaces de travail, « Codex and Work Local »).
3. Activez « Autoriser les membres à utiliser Codex en local » (ou « Autoriser les membres à utiliser Codex et Work en local ») et « Activer l’authentification par code d’appareil pour Codex CLI ».

Saisissez ensuite le code, ou cliquez sur **Nouveau code** s’il a expiré. Vous n’êtes pas administrateur ? Envoyez-lui ces étapes. En attendant, **Utiliser l’IA incluse** vous permet de commencer sans vous connecter, si cette option apparaît sur votre page de configuration.

## Limites d’utilisation

Un forfait ChatGPT comporte une limite de 5 heures et une limite hebdomadaire. Dans **Paramètres**, **Modèle** indique la part utilisée pour chacune et la date de leur réinitialisation. Les tâches en arrière-plan s’interrompent bien avant d’atteindre une limite, pour laisser de la marge à vos propres chats. Lorsqu’une limite est atteinte, le haut du tableau de bord indique quand elle sera réinitialisée. Consultez [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Apprentissage**, **Compétences**, cliquez sur **Importer**, choisissez **Depuis ChatGPT**, puis cliquez sur **Trouver mes compétences**. Seules les instructions sont importées. Consultez [Compétences](skills.md).

## Le supprimer

Choisissez un autre modèle sur votre page de configuration (ou, sur votre propre ordinateur, connectez-vous de la même façon auprès d’un autre fournisseur). Pour révoquer son accès du côté d’OpenAI, déconnectez-vous de la session dans les paramètres de sécurité de ChatGPT.
