---
title: ChatGPT
area: connections
summary: Connectez-vous avec ChatGPT pour utiliser votre Machine avec votre forfait ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 93a2ee5fe628f599
---
## À quoi ça sert

Connectez-vous avec ChatGPT pour que votre Machine puisse lire et rédiger avec votre propre forfait ChatGPT. Nous n’entraînons pas de modèles d’IA : les requêtes sont envoyées directement à OpenAI, via votre compte et selon ses conditions.

## Se connecter

Sur une Machine hébergée, appuyez sur **Se connecter avec ChatGPT** sur la page de configuration. Vous vous êtes déconnecté entre-temps ? Appuyez sur **Reconnecter ChatGPT**.

**Étape 1.** Ouvrez les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). En bas de la page, activez « Autoriser la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word ». Si l’option est déjà activée, passez à l’étape 2. Vous ne la voyez pas ? Vous utilisez un forfait professionnel : voir ci-dessous.

**Étape 2.** Appuyez sur **Copier le code et ouvrir OpenAI**, puis collez le code sur la page qui s’ouvre. Vous préférez ne pas utiliser ChatGPT ? Appuyez sur **Utiliser autre chose**.

Vous attendez toujours après environ une minute ? Vérifiez à nouveau l’option dans les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). Si le code expire, appuyez sur **Nouveau code**.

Si la page propose **Utiliser l’IA incluse**, appuyez dessus pour commencer sans vous connecter. L’IA incluse fonctionne avec Microsoft Azure OpenAI. Les requêtes peuvent aussi être traitées en dehors de l’UE. Le code reste disponible sous **Connecter aussi ChatGPT** : approuvez-le et ChatGPT prend le relais. Si le code expire, l’IA incluse continue de fonctionner et vous pouvez en obtenir un nouveau.

Sur votre ordinateur, appuyez sur **Continuer avec ChatGPT** dans **Paramètres**, **Modèle**. Si votre Machine fonctionne avec OpenClaw, exécutez `openclaw models auth login` dans un terminal.

## Forfaits professionnels

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail détermine si ses membres peuvent se connecter avec un code. Tant que cette option n’est pas autorisée, la page d’OpenAI vous demande de contacter l’administrateur de votre espace de travail et le code affiché sur votre page de configuration expire.

Le propriétaire ou l’administrateur de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Recherchez « Codex Local » (dans certains espaces de travail, « Codex and Work Local »).
3. Activez « Autoriser les membres à utiliser Codex localement » (ou « Autoriser les membres à utiliser Codex et Work localement ») et « Activer l’authentification par code d’appareil pour Codex CLI ».

Saisissez ensuite le code, ou appuyez sur **Nouveau code** s’il a expiré. Vous n’êtes pas administrateur ? Envoyez ces étapes à la personne concernée. En attendant, **Utiliser l’IA incluse** vous permet de commencer sans vous connecter, si cette option est proposée sur votre page de configuration.

## Limites d’utilisation

Un forfait ChatGPT comprend une limite de 5 heures et une limite hebdomadaire. **Paramètres**, **Modèle** indique la part utilisée pour chacune et la date de leur réinitialisation. Les tâches en arrière-plan s’interrompent bien avant d’atteindre une limite, pour vous laisser de la marge pour vos propres chats. Lorsqu’une limite est atteinte, le haut du tableau de bord indique quand elle sera réinitialisée. Voir [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Apprentissage**, **Compétences**, appuyez sur **Importer**, choisissez **Depuis ChatGPT**, puis appuyez sur **Trouver mes compétences**. Seules les instructions sont importées. Voir [Compétences](skills.md).

## Supprimer la connexion

Choisissez un autre modèle sur votre page de configuration (ou, sur votre ordinateur, connectez-vous à un autre fournisseur de la même façon). Pour révoquer l’accès depuis OpenAI, déconnectez la session dans les paramètres de sécurité de ChatGPT.
