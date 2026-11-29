---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 03987b180b9f0964
---
**Paramètres**, **Modèle** indique quel modèle d’IA effectue votre **Travail en arrière-plan** et votre méthode de connexion, par exemple avec ChatGPT.

Sur une Machine hébergée avec une connexion à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, pour le même prix.

Sur une Machine hébergée, une connexion à Claude reste valide environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous prévient et vous recevez un e-mail. À l’expiration, vous recevez une notification. Si l’e-mail n’a pas encore été envoyé, vous le recevez aussi. En attendant que vous vous reconnectiez, le travail en arrière-plan est en pause. **Se reconnecter** règle le problème en une étape et le travail reprend aussitôt.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque cette ligne.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats liés aux tâches et pour l’aide. Seuls les modèles et les niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais elles prennent plus de temps et consomment davantage de votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine utilise **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Tout changement s’applique à partir du message suivant.

Pour modifier ce choix dans un seul chat, touchez le modèle ou le niveau de réflexion sous la zone de saisie. Choisissez à nouveau l’option Paramètres pour suivre les Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, cette page indique la part utilisée et la date de chaque réinitialisation. La consultation ne consomme pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque la limite de 5 heures atteint environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches consomment environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, ne met jamais le travail en pause.

Le travail en arrière-plan ne s’exécute jamais sur GPT-6 Astra. Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, 6.2 ne réutilise pas ses instructions mises en cache, ce qui consomme davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise à nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, promotions et notifications d’app qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces éléments restent accessibles dans la recherche. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

S’il vous reste des réinitialisations sur votre forfait ChatGPT, Tâches affiche une courte ligne dès que le travail en arrière-plan ralentit : lorsque la limite de 5 heures atteint environ 65 % ou la limite hebdomadaire environ 90 %. La ligne indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque la ligne jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations une fois Codex connecté au même compte ChatGPT sur votre Machine. En attendant, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

Le haut du tableau de bord indique la limite atteinte et sa date de réinitialisation. Le travail est mis en pause, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT inclut des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans Codex connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

## Avec un modèle de secours

Si votre Machine a un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et rien n’est mis en pause. Le haut du tableau de bord indique : « Limite ChatGPT atteinte, utilisation du modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer le modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, changez-le sur votre page de configuration, dans la section Votre IA. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
