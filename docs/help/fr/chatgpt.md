---
title: ChatGPT
area: connections
summary: Connectez-vous avec ChatGPT pour utiliser votre Machine avec votre forfait ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 7c5c7de48c449a5b
---
## À quoi ça sert

Connectez-vous avec ChatGPT : votre Machine l’utilisera pour lire et rédiger, avec votre propre forfait ChatGPT. The Machine n’a pas d’IA à elle : les requêtes sont envoyées directement à OpenAI, sous votre compte et selon ses conditions.

## Se connecter

Sur une Machine hébergée, appuyez sur **Se connecter avec ChatGPT** sur la page de configuration. Vous vous êtes déconnecté depuis ? Appuyez sur **Reconnecter ChatGPT**.

**Étape 1.** Ouvrez les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). Tout en bas, activez « Autoriser la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word ». Si l’option est déjà activée, passez à l’étape 2. Vous ne la voyez pas ? Vous utilisez un forfait professionnel : consultez la section ci-dessous.

**Étape 2.** Appuyez sur **Copier le code et ouvrir OpenAI**, puis collez-y le code. Vous préférez ne pas utiliser ChatGPT ? Appuyez sur **Utiliser autre chose**.

Vous attendez depuis environ une minute ? Vérifiez à nouveau l’option dans les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). Si le code expire, appuyez sur **Nouveau code**.

Si la page propose **Utiliser l’IA incluse**, appuyez dessus pour commencer sans vous connecter. Le code reste affiché sous **Connecter aussi ChatGPT** : approuvez-le et ChatGPT prendra le relais. S’il expire, l’IA incluse continue de fonctionner et vous pouvez obtenir un nouveau code.

Sur votre propre ordinateur, exécutez `openclaw models auth login` dans un terminal.

## Forfaits professionnels

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail décide si ses membres peuvent se connecter avec un code. Tant que cette option n’est pas activée, la page d’OpenAI vous demande de contacter l’admin de votre espace de travail et le code affiché sur votre page de configuration expire.

Un propriétaire ou un admin de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, Autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Recherchez « Codex Local » (ou « Codex et Work Local » dans certains espaces de travail).
3. Activez « Autoriser les membres à utiliser Codex localement » (ou « Autoriser les membres à utiliser Codex et Work localement ») et « Autoriser l’authentification par code d’appareil pour Codex CLI ».

Saisissez ensuite le code, ou appuyez sur **Nouveau code** s’il a expiré. Vous n’êtes pas admin ? Envoyez-lui ces étapes. En attendant, **Utiliser l’IA incluse** vous permet de commencer sans vous connecter, si cette option est proposée sur votre page de configuration.

## Limites d’utilisation

Un forfait ChatGPT comprend une limite de 5 h et une limite hebdomadaire. Dans **Paramètres**, **Modèle** indique la part utilisée pour chacune et leur date de réinitialisation. Les tâches en arrière-plan s’interrompent bien avant d’atteindre une limite, pour préserver de la marge pour vos propres chats. Lorsqu’une limite est atteinte, le haut du tableau de bord indique quand elle sera réinitialisée. Consultez [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Paramètres**, **Compétences**, appuyez sur **Importer**, choisissez **Depuis ChatGPT**, puis appuyez sur **Trouver mes compétences**. Seules les instructions sont importées. Consultez [Compétences](skills.md).

## Supprimer la connexion

Choisissez un autre modèle sur votre page de configuration (ou, sur votre propre ordinateur, connectez-vous à un autre fournisseur de la même façon). Pour révoquer l’accès du côté d’OpenAI, déconnectez-vous de la session dans les paramètres de sécurité de ChatGPT.
