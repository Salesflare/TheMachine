---
title: ChatGPT
area: connections
summary: Connectez-vous avec ChatGPT pour utiliser votre Machine avec votre forfait ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI, Use Included AI instead
translated: e2543466fdd11104
---
## À quoi ça sert

Connectez-vous avec ChatGPT pour que votre Machine lise et rédige avec ChatGPT, dans le cadre de votre propre forfait ChatGPT. The Machine n’a pas d’IA propre : les requêtes sont envoyées directement à OpenAI, avec votre compte et selon les conditions d’OpenAI.

## Se connecter

Sur une Machine hébergée, appuyez sur **Se connecter avec ChatGPT** sur la page de configuration, puis saisissez sur ChatGPT le code qui s’affiche. Vous vous êtes déconnecté depuis ? Appuyez sur **Reconnecter ChatGPT**.

OpenAI refuse le code ? Ouvrez vos [paramètres de sécurité ChatGPT](https://chatgpt.com/settings/security), faites défiler jusqu’en bas et activez l’option « Activer la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word ». Saisissez ensuite à nouveau le code.

Vous ne voyez pas cette option ? Vous utilisez un forfait professionnel : consultez la section ci-dessous.

Sur votre propre ordinateur, exécutez `openclaw models auth login` dans un terminal.

## Forfaits professionnels

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail décide si ses membres peuvent se connecter avec un code. Tant que cette option n’est pas activée, la page d’OpenAI vous demande de contacter l’administrateur de votre espace de travail, et le code de votre page de configuration expire.

Un propriétaire ou un administrateur de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, Autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Trouvez « Codex Local » (dans certains espaces de travail, « Codex and Work Local »).
3. Activez « Autoriser les membres à utiliser Codex en local » (ou « Autoriser les membres à utiliser Codex et Work en local ») et « Activer l’authentification par code d’appareil pour Codex CLI ».

Appuyez ensuite sur **Générer un nouveau code** sur votre page de configuration. Vous n’êtes pas administrateur ? Envoyez-lui ces étapes. En attendant, appuyez sur **Utiliser l’IA incluse à la place** sous le code (ou sur **Utiliser l’IA incluse** une fois le code expiré) pour commencer sans vous connecter. Vous pourrez passer à ChatGPT plus tard.

## Limites d’utilisation

Un forfait ChatGPT comporte une limite sur 5 heures et une limite hebdomadaire. Dans **Paramètres**, **Modèle** indique la part utilisée pour chacune et leur date de réinitialisation. Les tâches en arrière-plan s’interrompent bien avant d’atteindre une limite, pour vous laisser de la marge pour vos propres chats. Lorsqu’une limite est atteinte, le haut du tableau de bord indique quand elle se réinitialise. Consultez [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Paramètres**, **Compétences**, appuyez sur **Importer**, choisissez **Depuis ChatGPT**, puis appuyez sur **Trouver mes compétences**. Seules les instructions sont importées. Consultez [Compétences](skills.md).

## Supprimer la connexion

Choisissez un autre modèle sur votre page de configuration (ou, sur votre propre ordinateur, connectez-vous à un autre fournisseur de la même manière). Pour révoquer l’accès côté OpenAI, déconnectez la session dans vos paramètres de sécurité ChatGPT.
