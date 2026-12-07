---
title: ChatGPT
area: connections
summary: Connectez-vous avec ChatGPT pour utiliser votre Machine avec votre forfait ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Try again, Use Included AI, Use Included AI instead
translated: 145ac64088278c43
---
## À quoi ça sert

Connectez-vous avec ChatGPT pour que votre Machine puisse lire et rédiger grâce à ChatGPT, avec votre propre forfait. The Machine n’a pas d’IA propre : les requêtes sont envoyées directement à OpenAI, avec votre compte et selon ses conditions d’utilisation.

## Se connecter

Sur votre Machine hébergée, appuyez sur **Se connecter avec ChatGPT** dans la page de configuration, puis saisissez sur ChatGPT le code affiché. Vous vous êtes déconnecté ? Appuyez sur **Reconnecter ChatGPT**.

Le code a expiré avant que vous le saisissiez, ou la connexion a expiré ? À l’étape de configuration de l’IA, vous pouvez **Utiliser l’IA incluse**, sans vous connecter, ou **Réessayer** pour obtenir un nouveau code.

OpenAI refuse le code ? Ouvrez vos [paramètres de sécurité ChatGPT](https://chatgpt.com/settings/security), faites défiler jusqu’en bas et activez l’interrupteur « Autoriser la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word ». Saisissez ensuite le code à nouveau.

Vous ne voyez pas cet interrupteur ? Vous utilisez un forfait professionnel : voir ci-dessous.

Sur votre propre ordinateur, exécutez `openclaw models auth login` dans un terminal.

## Forfaits professionnels

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail décide si les membres peuvent se connecter avec un code. Tant que cette option n’est pas activée, la page d’OpenAI vous demande de contacter l’administrateur de votre espace de travail, et le code affiché dans la page de configuration expire.

Un propriétaire ou un administrateur de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, Autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Recherchez « Codex Local » (dans certains espaces de travail, « Codex and Work Local »).
3. Activez « Autoriser les membres à utiliser Codex localement » (ou « Autoriser les membres à utiliser Codex and Work localement ») et « Activer l’authentification par code d’appareil pour Codex CLI ».

Appuyez ensuite sur **Générer un nouveau code** dans la page de configuration. Vous n’êtes pas administrateur ? Envoyez ces étapes à la personne qui l’est. En attendant, appuyez sur **Utiliser l’IA incluse** sous le code (ou après son expiration) pour commencer sans vous connecter. Vous pourrez passer à ChatGPT plus tard.

## Limites d’utilisation

Un forfait ChatGPT comporte une limite de 5 heures et une limite hebdomadaire. Dans **Paramètres**, **Modèle** indique la part utilisée pour chacune et leur date de réinitialisation. Les tâches en arrière-plan s’interrompent bien avant d’atteindre une limite, pour vous laisser de la marge pour vos propres chats. Quand une limite est atteinte, le haut du tableau de bord indique quand elle sera réinitialisée. Voir [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Paramètres**, **Compétences**, appuyez sur **Importer**, choisissez **Depuis ChatGPT**, puis appuyez sur **Trouver mes compétences**. Seules les instructions sont importées. Voir [Compétences](skills.md).

## Le retirer

Choisissez un autre modèle dans la page de configuration (ou, sur votre propre ordinateur, connectez-vous à un autre fournisseur de la même manière). Pour révoquer l’accès du côté d’OpenAI, déconnectez-vous de la session dans vos paramètres de sécurité ChatGPT.
