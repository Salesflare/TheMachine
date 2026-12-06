---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: b57673949ff04127
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle précise à quoi il sert : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** quand un seul modèle s’occupe de tout.

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer de choix à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre IA utilise les modèles plus puissants de votre forfait. La barre indique la part de votre utilisation mensuelle incluse déjà consommée et la date de sa réinitialisation.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota mensuel.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun modèle à vous n’est connecté, l’IA incluse continue de fonctionner. Lorsque votre quota mensuel inclus est épuisé, **Connecter votre propre modèle** s’affiche aussi. Si vous passez à l’IA incluse après avoir atteint la limite de votre propre forfait, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Lorsque The Machine renouvelle automatiquement votre connexion ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** vous l’indique.

Sur une Machine hébergée, une connexion Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous le signale et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et un e-mail si celui-ci n’a pas encore été envoyé. En attendant que vous vous reconnectiez, les tâches en arrière-plan sont suspendues. **Se reconnecter** règle le problème en une étape, et le travail reprend immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce réglage chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et pour l’Aide. Vous ne voyez que les modèles et les niveaux proposés par votre connexion.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais elles sont plus lentes et consomment davantage de votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus de ressources. Une nouvelle Machine utilise par défaut **Réflexion faible** : les résultats sont bons, pour une consommation bien moindre de votre forfait. Les changements s’appliquent à partir du message suivant.

Pour modifier le réglage d’un seul chat, touchez le modèle ou le niveau de réflexion sous sa zone de saisie. Choisissez à nouveau l’option Paramètres pour reprendre les réglages définis dans Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, leur niveau d’utilisation et la date de leur réinitialisation s’affichent. Consulter vos informations ne consomme pas votre forfait.

## Garder de la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il est suspendu lorsque la limite de 5 heures atteint environ 65 %. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches consomment environ un septième du quota hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’est jamais suspendue.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, la version 6.2 ne réutilise pas ses instructions mises en cache, et consomme donc davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise à nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables dans la recherche. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

S’il reste des réinitialisations sur votre forfait ChatGPT, Tâches affiche un court message dès que le travail en arrière-plan ralentit : lorsque la limite de 5 heures atteint environ 65 % ou la limite hebdomadaire, environ 90 %. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après confirmation. × masque le message jusqu’à la réinitialisation de la limite concernée. Si vous n’avez pas de réinitialisations, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex est connecté sur votre Machine au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique quelle limite est atteinte et à quelle date elle est réinitialisée. Le travail est suspendu, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée sans Codex connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous l’indique et la première consultation démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur : la première consultation démarre alors automatiquement en quelques minutes. Si une clé API n’a aucune limite d’utilisation consultable, comme une clé Gemini gratuite, elle est considérée comme limitée lorsque le fournisseur continue de la refuser. Le travail est alors suspendu pendant une demi-heure entre chaque tentative.

Sur une Machine hébergée qui propose l’IA incluse, une fois la limite atteinte, la question suivante s’affiche : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet au travail de reprendre immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse prend le relais uniquement pendant la durée de la limite, et le tableau de bord indique « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18 h 30 ». Une fois la limite réinitialisée, votre propre modèle reprend automatiquement. Lorsque votre quota mensuel inclus est épuisé, la limite suspend à nouveau le travail comme auparavant.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte, sans suspendre le travail. En haut du tableau de bord, un message indique « Limite ChatGPT atteinte, utilisation de votre modèle de secours ». Si le modèle de secours cesse de fonctionner, les suspensions reprennent.

## Modifier le modèle principal

Le modèle principal est utilisé par le reste de The Machine. Sur une Machine hébergée, modifiez-le sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** dans **IA**. Sur votre propre ordinateur, consultez les articles [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
