---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 62c28f811a7c9bd7
---
**Paramètres**, **Modèle** indique quel modèle d’IA effectue votre **Travail en arrière-plan** et comment vous êtes connecté, par exemple avec ChatGPT.

Sur une Machine hébergée avec une connexion ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Quand The Machine renouvelle elle-même votre connexion ChatGPT, la ligne indique **Session maintenue par The Machine**. Elle renouvelle la connexion à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue régulièrement, votre connexion reste valide et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** vous le signale.

Sur une Machine hébergée, une connexion Claude dure environ un an. Avec `claude auth login`, elle prend fin environ quatre semaines après votre connexion. Trois jours avant, **Vous attend** vous le signale et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et, si vous ne l’avez pas encore reçu, cet e-mail. En attendant que vous vous reconnectiez, les tâches en arrière-plan sont suspendues. **Se reconnecter** suffit pour résoudre le problème, et les tâches reprennent aussitôt.

Un forfait ChatGPT ou Claude personnel peut utiliser vos chats par défaut pour entraîner ses modèles : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais les rend plus lentes et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et utilise le plus de ressources. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons et consomment beaucoup moins de votre forfait. Le changement s’applique à partir du message suivant.

Pour le modifier dans un seul chat, touchez le modèle ou le niveau de réflexion sous sa zone de saisie. Choisissez de nouveau l’option des Paramètres pour suivre les Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance utilisent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 h et hebdomadaires d’un forfait ChatGPT ou Claude, la part utilisée et la date de chaque réinitialisation s’affichent. Consulter ces informations ne consomme pas votre forfait.

## De la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque la limite de 5 h atteint environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’est jamais mise en pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, la version 6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent manifestement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent accessibles dans la recherche. Les messages d’une personne, une facture, une alerte de sécurité ou un code de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose de réinitialisations, Tâches affiche un court message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 h ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après votre confirmation. × masque le message jusqu’à la prochaine réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Les tâches attendent, puis reprennent là où elles en étaient. Rien n’est perdu. Si votre forfait ChatGPT dispose de réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée sans connexion Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et rien n’est suspendu. En haut du tableau de bord, le message indique « Limite ChatGPT atteinte, utilisation du modèle de secours ». Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Modifier le modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, modifiez-le sur votre page de configuration, sous Votre IA. Sur votre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
