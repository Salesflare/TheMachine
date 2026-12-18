---
title: ChatGPT
area: connections
summary: Connectez-vous avec ChatGPT pour utiliser votre Machine avec votre forfait ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f4047f1564407303
---
## À quoi ça sert

Connectez-vous avec ChatGPT pour que votre Machine lise et rédige grâce à ChatGPT, avec votre propre forfait. Nous n’entraînons pas de modèles d’IA : les requêtes sont envoyées directement à OpenAI avec votre compte, selon leurs conditions.

## Se connecter

Sur une Machine hébergée, appuyez sur **Se connecter avec ChatGPT** sur la page de configuration. Vous vous êtes déconnecté depuis ? Appuyez sur **Reconnecter ChatGPT**.

**Étape 1.** Ouvrez [les paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). En bas de la page, activez « Autoriser la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word ». Si l’option est déjà activée, passez à l’étape 2. Vous ne la voyez pas ? Vous utilisez une offre professionnelle : consultez la section ci-dessous.

**Étape 2.** Appuyez sur **Copier le code et ouvrir OpenAI**, puis collez le code sur la page qui s’ouvre. Vous préférez ne pas utiliser ChatGPT ? Appuyez sur **Utiliser un autre service**.

Vous attendez toujours après environ une minute ? Vérifiez à nouveau l’interrupteur dans [les paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). Si le code expire, appuyez sur **Générer un nouveau code**.

Si la page propose **Utiliser l’IA incluse**, appuyez dessus pour commencer sans vous connecter. L’IA incluse fonctionne avec Microsoft Azure OpenAI dans l’UE. Le code reste disponible sous **Connecter aussi ChatGPT** : autorisez la connexion pour que ChatGPT prenne le relais. Si le code expire, l’IA incluse continue de fonctionner et vous pouvez en générer un nouveau.

Sur votre propre ordinateur, lancez `openclaw models auth login` dans un terminal.

## Offres professionnelles

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail décide si ses membres peuvent se connecter avec un code. Tant que cette option n’est pas autorisée, la page d’OpenAI vous demande de contacter l’administrateur de votre espace de travail et le code sur votre page de configuration expire.

Un propriétaire ou un administrateur de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, Autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Recherchez « Codex Local » (dans certains espaces de travail, « Codex et Work Local »).
3. Activez « Autoriser les membres à utiliser Codex localement » (ou « Autoriser les membres à utiliser Codex et Work localement ») et « Activer l’authentification par code d’appareil pour Codex CLI ».

Saisissez ensuite le code, ou appuyez sur **Générer un nouveau code** s’il a expiré. Vous n’êtes pas administrateur ? Envoyez-lui ces étapes. En attendant, **Utiliser l’IA incluse** vous permet de commencer sans vous connecter, si cette option est proposée sur votre page de configuration.

## Limites d’utilisation

Les forfaits ChatGPT comportent une limite sur 5 heures et une limite hebdomadaire. La section **Modèle** des **Paramètres** indique la part utilisée pour chacune et la date de réinitialisation. Les tâches en arrière-plan s’interrompent bien avant d’atteindre une limite, afin de laisser de la marge pour vos propres chats. Quand une limite est atteinte, le haut du tableau de bord indique quand elle sera réinitialisée. Consultez [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Paramètres**, ouvrez **Compétences**, appuyez sur **Importer**, choisissez **Depuis ChatGPT**, puis appuyez sur **Trouver mes compétences**. Seules les instructions des compétences sont importées. Consultez [Compétences](skills.md).

## Le retirer

Choisissez un autre modèle sur votre page de configuration (ou, sur votre propre ordinateur, connectez-vous de la même manière auprès d’un autre fournisseur). Pour révoquer son accès côté OpenAI, déconnectez-vous de la session dans les paramètres de sécurité de ChatGPT.
