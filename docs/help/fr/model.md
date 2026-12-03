---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: f04021c2e028f26a
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA travaillent pour vous et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne précise à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** quand un seul modèle s’occupe de tout.

## IA incluse ou votre propre IA

Quand votre compte hébergé le permet, **IA** vous laisse choisir **Inclus** ou **Votre IA**, et changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés aux tâches courantes : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour tout le reste. Votre propre IA utilise les modèles plus puissants de votre forfait. La barre indique la part de votre quota mensuel inclus déjà utilisée et la date de sa réinitialisation.

**Votre IA** utilise votre connexion ChatGPT, Claude ou à un autre service d’IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’IA incluse continue de fonctionner. Une fois votre quota mensuel inclus épuisé, **Connecter votre propre modèle** s’affiche aussi. Si vous repassez à l’IA incluse après avoir atteint la limite de votre forfait, le travail reprend tout de suite : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Sur une Machine hébergée avec une connexion ChatGPT, le modèle principal est GPT-6.2 Sol. Il répond plus vite que GPT-6.1 Sol, au même prix.

Quand The Machine renouvelle votre connexion ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** vous le signale.

Sur une Machine hébergée, une connexion Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous le signale et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et cet e-mail s’il n’a pas déjà été envoyé. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend tout de suite.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut. **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine utilise **Réflexion faible** par défaut : les résultats sont bons et votre forfait est beaucoup moins sollicité. Toute modification s’applique à partir du message suivant.

Pour modifier ce réglage dans un seul chat, touchez le modèle ou le niveau de réflexion sous la zone de message. Choisissez de nouveau l’option des Paramètres pour suivre les réglages définis dans Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait impose des limites d’utilisation, comme les limites de 5 h et hebdomadaires d’un forfait ChatGPT ou Claude, la page indique la part utilisée et la date de réinitialisation de chaque limite. La consultation ne consomme pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause quand la limite de 5 h atteint environ 65 %. La vérification des nouveaux messages continue jusqu’à ce que la limite hebdomadaire atteigne environ 90 %. Les autres tâches utilisent environ un septième de la semaine par jour. Une connexion sans limite, comme une clé API, n’entraîne jamais de pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol. GPT-6.2 ne réutilise pas ses instructions mises en cache dans ce cas, ce qui consomme davantage votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

S’il reste des réinitialisations sur votre forfait ChatGPT, Tâches affiche un bref message dès que le travail en arrière-plan ralentit : quand la limite de 5 h atteint environ 65 % ou que la limite hebdomadaire atteint environ 90 %. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine repère et utilise les réinitialisations dès que Codex est connecté au même compte ChatGPT que sur votre Machine. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, vous voyez quelle limite a été atteinte et quand elle sera réinitialisée. Le travail reprend ensuite là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT inclut des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous l’indique et la première consultation démarre automatiquement dès que la limite est réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur. La première consultation démarre alors automatiquement en quelques minutes.

Pendant la configuration, avant l’apparition de vos premières tâches, une Machine hébergée qui propose l’IA incluse vous pose la question suivante une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** vous permet de poursuivre la configuration tout de suite. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal. L’IA incluse prend le relais uniquement le temps que la limite soit atteinte, et le tableau de bord indique : « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Une fois la limite réinitialisée, votre propre modèle reprend automatiquement. Lorsque votre quota mensuel inclus est épuisé, la limite s’applique de nouveau comme avant.

## Avec un modèle de secours

Si votre Machine a un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais dès qu’une limite est atteinte et le travail ne s’interrompt pas. En haut du tableau de bord, vous voyez : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Modifier le modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, vous pouvez le modifier sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
