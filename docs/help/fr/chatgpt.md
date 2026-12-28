---
title: ChatGPT
area: connections
summary: Connectez-vous à ChatGPT pour utiliser votre Machine avec votre abonnement ChatGPT et importer vos compétences ChatGPT.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f2f2781293fd906b
---
## À quoi ça sert

Connectez-vous à ChatGPT pour que votre Machine lise et rédige avec lui, avec votre propre abonnement ChatGPT. Nous n’entraînons pas de modèles d’IA : les requêtes sont envoyées directement à OpenAI, sous votre compte et selon ses conditions.

## Se connecter

Sur une Machine hébergée, sélectionnez **Se connecter avec ChatGPT** sur la page de configuration.

Vous êtes déconnecté par la suite ? Sélectionnez **Se reconnecter** en haut de la section Tâches, ou dans l’e-mail ou le message Telegram correspondant. Tout se passe dans une seule fenêtre : sélectionnez **Copier le code et ouvrir OpenAI**, collez le code sur la page qui s’ouvre, puis revenez ici. Votre Machine pose ensuite une courte question à ChatGPT et vous indique si tout fonctionne. Si le code expire, sélectionnez **Obtenir un nouveau code**. Vous restez connecté avec l’ancienne connexion jusqu’à l’approbation de la nouvelle.

Une carte en haut de la section Tâches vous propose de sélectionner **Se connecter avec ChatGPT** ? Cette méthode ne nécessite pas de code. Dans l’app The Machine, confirmez sur la page ChatGPT, puis revenez. Dans un navigateur, la page vous redirige vers une page qui ne s’ouvre pas : copiez son adresse, revenez ici et sélectionnez **Coller l’adresse**. Un abonnement payant est nécessaire.

Si vous avez choisi l’IA incluse, elle continue à faire le travail. Sélectionnez **Utiliser votre compte ChatGPT** pour changer.

La première fois :

**Étape 1.** Ouvrez les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). En bas de la page, activez « Autoriser la connexion par code d’appareil pour Codex, Excel, PowerPoint et Word ». Si cette option est déjà activée, passez à l’étape 2. Vous ne la voyez pas ? Vous avez un abonnement professionnel : consultez la section ci-dessous.

**Étape 2.** Sélectionnez **Copier le code et ouvrir OpenAI**, puis collez le code sur la page qui s’ouvre. Si OpenAI refuse le code par la suite, la section **OpenAI refuse le code ?** présente les mêmes options. Vous préférez ne pas utiliser ChatGPT ? Sélectionnez **Utiliser une autre option**.

Vous attendez toujours après environ une minute ? Vérifiez de nouveau l’option dans les [paramètres de sécurité de ChatGPT](https://chatgpt.com/settings/security). Si le code expire, sélectionnez **Nouveau code**.

Si la page propose **Utiliser l’IA incluse**, sélectionnez cette option pour commencer sans vous connecter. L’IA incluse fonctionne avec Microsoft Azure OpenAI. Les requêtes peuvent aussi être traitées en dehors de l’UE. Le code reste disponible sous **Connecter aussi ChatGPT** : approuvez-le pour que ChatGPT prenne le relais. S’il expire, l’IA incluse continue de fonctionner et vous pouvez obtenir un nouveau code.

Sur votre propre ordinateur, sélectionnez **Continuer avec ChatGPT** sous **Paramètres**, puis **Modèle**. Si votre Machine utilise OpenClaw sur cet ordinateur, exécutez `openclaw models auth login` dans un terminal.

## Abonnements professionnels

Avec ChatGPT Business, Enterprise ou Edu, l’espace de travail détermine si ses membres peuvent se connecter avec un code. Tant que cette option n’est pas autorisée, la page d’OpenAI vous demande de contacter l’admin de votre espace de travail et le code de la page de configuration expire.

Le propriétaire ou l’admin de l’espace de travail peut activer cette option dans ChatGPT :

1. Ouvrez [Paramètres de l’espace de travail, Autorisations et rôles](https://chatgpt.com/admin/permissions).
2. Recherchez « Codex Local » (ou, dans certains espaces de travail, « Codex and Work Local »).
3. Activez « Autoriser les membres à utiliser Codex localement » (ou « Autoriser les membres à utiliser Codex et Work localement ») et « Activer l’authentification par code d’appareil pour Codex CLI ».

Saisissez ensuite le code, ou sélectionnez **Nouveau code** s’il a expiré. Vous n’êtes pas admin ? Envoyez-lui ces étapes. En attendant, **Utiliser l’IA incluse** vous permet de commencer sans vous connecter, si cette option apparaît sur la page de configuration.

## Limites d’utilisation

Un abonnement ChatGPT comprend une limite de 5 heures et une limite hebdomadaire. La section **Paramètres**, **Modèle** indique la part utilisée pour chacune et la date de réinitialisation. Le travail en arrière-plan s’interrompt bien avant d’atteindre une limite, afin de laisser de la place à vos propres chats. Lorsqu’une limite est atteinte, le haut du tableau de bord indique quand elle sera réinitialisée. Consultez [Modèle](model.md).

## Importer vos compétences ChatGPT

Dans **Apprentissage**, **Compétences**, sélectionnez **Importer**, choisissez **Depuis ChatGPT**, puis sélectionnez **Trouver mes compétences**. Seules les instructions sont importées. Consultez [Compétences](skills.md).

## Supprimer la connexion

Choisissez un autre modèle sur la page de configuration (ou, sur votre propre ordinateur, connectez-vous à un autre fournisseur de la même manière). Pour révoquer l’accès depuis OpenAI, déconnectez-vous de la session dans les paramètres de sécurité de ChatGPT.
