---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c2289071402c44b
---
Dans **Paramètres**, **Modèle** vous indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne précise à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** si un seul modèle s’occupe de tout.

## IA incluse ou votre propre IA

Selon les options de votre compte hébergé, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’option incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons, GPT-6 Luna pour le reste. Votre IA utilise les modèles plus puissants de votre forfait. La barre indique la part de votre utilisation incluse du mois déjà consommée et la date de réinitialisation.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre compte d’IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun de vos modèles n’est connecté, l’option incluse continue de fonctionner. Lorsque vous avez épuisé votre utilisation incluse du mois, **Connecter votre propre modèle** s’affiche aussi.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol. Il répond plus vite que GPT-6.1 Sol, pour le même prix.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne affiche **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste active et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** vous l’indique.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et un e-mail si celui-ci n’a pas déjà été envoyé. En attendant que vous vous reconnectiez, les tâches en arrière-plan sont suspendues. **Se reconnecter** règle le problème en une étape et les tâches reprennent aussitôt.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut. **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et les niveaux proposés par votre compte s’affichent.

Un niveau de réflexion plus élevé donne de meilleures réponses aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine utilise par défaut **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Tout changement s’applique à partir du message suivant.

Pour changer le modèle ou le niveau de réflexion d’un seul chat, appuyez sur le modèle ou le niveau affiché sous la zone de saisie. Choisissez de nouveau l’option Paramètres pour suivre les réglages de Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance utilisent chacun leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de cinq heures et hebdomadaires d’un forfait ChatGPT ou Claude, vous pouvez voir la part utilisée et la date de réinitialisation de chaque limite. Consulter vos messages ne consomme pas votre forfait.

## De la marge pour vos propres chats

Les tâches en arrière-plan laissent de la marge pour vos propres chats. Elles sont mises en pause lorsque vous atteignez environ 65 % de la limite de cinq heures. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’est jamais mise en pause.

Les tâches en arrière-plan n’utilisent jamais GPT-6 Astra. Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, elles utilisent GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol. En effet, GPT-6.2 ne réutilise pas ses instructions mises en cache dans ce cas, ce qui consomme davantage votre forfait. À partir d’OpenClaw 2026.11.10, les tâches en arrière-plan utilisent de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins votre forfait. Ces messages restent accessibles dans les recherches. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT inclut des réinitialisations, Tâches affiche un court message lorsque les tâches en arrière-plan ralentissent : vers 65 % de la limite de cinq heures ou 90 % de la limite hebdomadaire. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de la limite concernée. Si vous n’avez aucune réinitialisation, rien ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre compte ChatGPT.

## Lorsqu’une limite est atteinte

En haut du tableau de bord, un message indique quelle limite a été atteinte et quand elle sera réinitialisée. Les tâches attendent, puis reprennent là où elles en étaient. Rien n’est perdu. Si votre forfait ChatGPT inclut des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée où Codex n’est pas connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous l’indique. La première consultation démarre automatiquement dès que la limite est réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur. La première consultation démarre ensuite automatiquement en quelques minutes.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et les tâches n’attendent pas. En haut du tableau de bord, un message indique « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer le modèle principal

Le modèle principal est utilisé par le reste de The Machine. Sur une Machine hébergée, vous pouvez le changer sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
