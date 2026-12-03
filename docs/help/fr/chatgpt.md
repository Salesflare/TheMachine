---
title: ChatGPT
area: connections
summary: Connectez-vous avec ChatGPT pour utiliser votre Machine avec votre forfait ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI
translated: 91ad22266718bf77
---
## À quoi ça sert

Connectez-vous avec ChatGPT pour que votre Machine lise et rédige avec ChatGPT, selon votre propre forfait. The Machine n’a pas d’IA à elle : les requêtes sont envoyées directement à OpenAI, avec votre compte et selon ses conditions.

## Se connecter

Sur une Machine hébergée, appuyez sur **Se connecter avec ChatGPT** dans la page de configuration, puis saisissez sur ChatGPT le code qui s’affiche. Vous vous êtes déconnecté par la suite ? Appuyez sur **Reconnecter ChatGPT**.

OpenAI refuse le code ? Ouvrez vos [paramètres de sécurité ChatGPT](https://chatgpt.com/settings/security), faites défiler jusqu’en bas et activez l’option **« Activer la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word »**. Saisissez ensuite à nouveau le code.

Vous ne voyez pas cette option ? Vous avez un forfait professionnel. Consultez la section ci-dessous.

Sur votre ordinateur, exécutez `openclaw models auth login` dans un terminal.

## Forfaits professionnels

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail décide si ses membres peuvent se connecter avec un code. Tant que cette option n’est pas activée, la page d’OpenAI vous demande de contacter l’administrateur de votre espace de travail, et le code affiché dans la page de configuration expire.

Un propriétaire ou un administrateur de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, Autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Repérez **« Codex local »** (dans certains espaces de travail, **« Codex et Work en local »**).
3. Activez **« Autoriser les membres à utiliser Codex en local »** (ou **« Autoriser les membres à utiliser Codex et Work en local »**) et **« Activer l’authentification par code d’appareil pour Codex CLI »**.

Appuyez ensuite sur **Générer un nouveau code** dans la page de configuration. Vous n’êtes pas administrateur ? Envoyez-lui ces étapes. En attendant, appuyez sur **Utiliser l’IA incluse** à la même étape pour commencer sans vous connecter, puis passez à ChatGPT plus tard.

## Limites d’utilisation

Un forfait ChatGPT comporte une limite de 5 heures et une limite hebdomadaire. Dans **Paramètres**, **Modèle** indique la part utilisée pour chacune et l’heure de leur réinitialisation. Le travail en arrière-plan se met en pause bien avant d’atteindre une limite, pour laisser de la marge à vos propres chats. Lorsqu’une limite est atteinte, le haut du tableau de bord indique quand elle sera réinitialisée. Consultez [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Paramètres**, **Compétences**, appuyez sur **Importer**, choisissez **Depuis ChatGPT**, puis appuyez sur **Trouver mes compétences**. Seules les instructions sont importées. Consultez [Compétences](skills.md).

## Supprimer la connexion

Choisissez un autre modèle dans la page de configuration (ou, sur votre ordinateur, connectez-vous de la même manière à un autre fournisseur). Pour révoquer l’accès du côté d’OpenAI, déconnectez la session dans vos paramètres de sécurité ChatGPT.
