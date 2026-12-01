---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: b1f7b648785beeff
---
Dans **Paramètres**, **Modèle** indique quel modèle d’IA effectue votre **Travail en arrière-plan** et comment vous êtes connecté, par exemple avec ChatGPT.

Sur une Machine hébergée avec une connexion à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol pour le même prix.

Quand The Machine renouvelle votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste active et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** vous l’indique.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. **Vous attend** vous prévient trois jours à l’avance, et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et un e-mail si celui-ci n’a pas encore été envoyé. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape, et le travail reprend aussitôt.

Par défaut, un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles. **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et les niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé donne de meilleures réponses aux questions difficiles, mais il est plus lent et consomme davantage de votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles, et consomme le plus. Une nouvelle Machine commence avec **Réflexion faible** : de bons résultats pour une consommation bien moindre de votre forfait. Toute modification s’applique à partir du message suivant.

Pour modifier le réglage d’un seul chat, touchez le modèle ou le niveau de réflexion sous la zone de saisie. Choisissez de nouveau l’option Paramètres pour suivre les réglages de Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, la quantité utilisée et la date de réinitialisation de chaque limite s’affichent. Consulter ces informations ne consomme rien de votre forfait.

## Garder de la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause à environ 65 % de la limite de 5 heures. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches consomment environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, ne met jamais le travail en pause.

Le travail en arrière-plan ne s’exécute jamais sur GPT-6 Astra. Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, la version 6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action, afin de moins consommer votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comprend des réinitialisations restantes, la section Tâches affiche une courte ligne lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Elle indique la quantité utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après confirmation. × masque la ligne jusqu’à la prochaine réinitialisation de cette limite. S’il ne vous reste aucune réinitialisation, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations une fois Codex connecté au même compte ChatGPT que votre Machine. D’ici là, les sections Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, vous voyez la limite atteinte et la date de sa réinitialisation. Le travail est mis en attente, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée où Codex n’est pas connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, la section Tâches vous l’indique, et la première consultation démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur ; la première consultation démarre alors automatiquement en quelques minutes.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte, et rien n’est mis en attente. En haut du tableau de bord, le message indique « Limite ChatGPT atteinte, utilisation du modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer le modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, modifiez-le sur votre page de configuration, dans la section Votre IA. Sur votre propre ordinateur, consultez les articles [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
